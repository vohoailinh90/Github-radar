"""Free-model gateway: the provider table and key names of docs/vps-team.md, over plain HTTPS.

A model id is `<provider>/<model>` exactly as in the VPS team's `team.env` (the first is the
primary, the rest are fallbacks). Text generation needs no agent sandbox, so each call is one
OpenAI-compatible chat completion. A model whose key is missing is skipped, a rate limit or a
server error moves to the next model, and a run that exhausts the list raises `AllModelsFailed`
instead of inventing an answer.
"""

from __future__ import annotations

import json
import os
import re
import time

from .net import HttpError, request_json

# Same names as PROVIDER_KEYS in scripts/team/team.py of claude-agent-routing-template.
PROVIDER_KEYS = {
    "openrouter": "OPENROUTER_API_KEY",
    "google": "GOOGLE_GENERATIVE_AI_API_KEY",
    "mistral": "MISTRAL_API_KEY",
    "groq": "GROQ_API_KEY",
    "deepseek": "DEEPSEEK_API_KEY",
    "nvidia": "NVIDIA_API_KEY",
}
# OpenAI-compatible chat endpoints. Override one with RADAR_BASE_<PROVIDER> (tests, proxies).
BASE_URLS = {
    "openrouter": "https://openrouter.ai/api/v1",
    "google": "https://generativelanguage.googleapis.com/v1beta/openai",
    "mistral": "https://api.mistral.ai/v1",
    "groq": "https://api.groq.com/openai/v1",
    "deepseek": "https://api.deepseek.com",
    "nvidia": "https://integrate.api.nvidia.com/v1",
}
# A provider's own (non-OpenAI) model API, for what its OpenAI-compatible answers leave out: Google's echoes the alias that was
# asked for, so only its native model record says what a `-latest` alias points to. Override with RADAR_NATIVE_<PROVIDER>.
NATIVE_URLS = {"google": "https://generativelanguage.googleapis.com/v1beta"}
# Model-name fragments -> vendor family. Order matters: a distilled model names two families, the base model decides.
FAMILIES = (("deepseek", "deepseek"), ("gemini", "google"), ("gemma", "google"), ("llama", "meta"), ("mixtral", "mistral"),
            ("mistral", "mistral"), ("codestral", "mistral"), ("magistral", "mistral"), ("ministral", "mistral"),
            ("qwen", "qwen"), ("qwq", "qwen"), ("gpt", "openai"), ("claude", "anthropic"), ("glm", "zhipu"), ("kimi", "moonshot"),
            ("phi-", "microsoft"), ("nemotron", "nvidia"), ("command", "cohere"), ("grok", "xai"))


class AllModelsFailed(RuntimeError):
    pass


class UnparseableAnswer(RuntimeError):
    """A model answered, twice, but not with one JSON object. Unlike AllModelsFailed this says nothing about the other
    repositories of the run: the pipeline holds this one and goes on."""


def split_model(model: str) -> tuple[str, str]:
    provider, _, name = model.partition("/")
    if provider not in PROVIDER_KEYS or not name:
        raise ValueError(f"model id {model!r} must be <provider>/<model> with provider in {sorted(PROVIDER_KEYS)}")
    return provider, name


def family(model: str) -> str:
    """The vendor family of a model, so the checker is not the writer's own family (as `team doctor` warns).
    `groq/llama-3` and `openrouter/meta-llama/llama-3:free` are one family; `openrouter/google/gemma` and `google/gemini` too."""
    provider, name = split_model(model)
    low = name.lower()
    for key, vendor in FAMILIES:
        if key in low:
            return vendor
    if provider in ("openrouter", "nvidia") and "/" in low:
        return re.sub(r"[^a-z]", "", low.split("/", 1)[0]) or provider
    return provider


def base_url(provider: str) -> str:
    return os.environ.get(f"RADAR_BASE_{provider.upper()}") or BASE_URLS[provider]


def native_base(provider: str) -> str:
    return os.environ.get(f"RADAR_NATIVE_{provider.upper()}") or NATIVE_URLS[provider]


def has_key(model: str, env: dict | None = None) -> bool:
    env = os.environ if env is None else env
    return bool(env.get(PROVIDER_KEYS[split_model(model)[0]]))


class Gateway:
    """Calls the first usable model; records every attempt so a run report can show them."""

    def __init__(self, *, attempts_per_model: int = 3, backoff: float = 2.0, rate_limit_wait: float = 20.0,
                 overload_wait: float = 30.0, timeout: float = 120.0,
                 sleep=time.sleep, clock=time.monotonic, env: dict | None = None):
        self.attempts_per_model = attempts_per_model
        self.backoff = backoff
        self.rate_limit_wait = rate_limit_wait
        self.overload_wait = overload_wait
        self.timeout = timeout
        self.sleep = sleep
        self.clock = clock
        self.env = os.environ if env is None else env
        self.log: list[dict] = []
        self.dead: set[str] = set()      # models that timed out or refused a connection: not retried for the rest of this run
        # model -> (tokens-per-minute limit, prompt tokens per character), learned from a 413 "Request too large ... Limit N,
        # Requested M" (Groq's free tier): a later request that would need more than the limit is skipped without calling.
        self.token_limits: dict[str, tuple[int, float]] = {}
        # models that answered 503 on every attempt of one call: still asked later (a spike passes), but once and without
        # waiting, so a whole-run outage costs one 30 s + 60 s wait per model, not per call (the job has 60 minutes).
        self.overloaded: set[str] = set()

    def wait_for(self, exc: HttpError, attempt: int) -> float:
        """Seconds to wait before the next try. A 429 is a per-minute window (free tiers cap tokens per minute), so a
        2-second retry would only fail again: wait the server's Retry-After, or at least `rate_limit_wait` per attempt (max 90)."""
        if exc.status == 429:
            return min(90.0, max(exc.retry_after or 0.0, self.rate_limit_wait * attempt))
        if exc.status == 503:
            # "This model is currently experiencing high demand": a spike that lasts longer than a few seconds (scans of
            # 21/11 and 25/11/2026 aborted after 2 s and 4 s retries), so wait `overload_wait` per attempt (max 90).
            return min(90.0, max(exc.retry_after or 0.0, self.overload_wait * attempt))
        return self.backoff * attempt

    def learn_token_limit(self, model: str, exc: HttpError, chars: int, max_tokens: int) -> None:
        """Remember a per-minute token limit that a 413 named, with how many prompt tokens a character cost in that request."""
        found = re.search(r"Limit (\d+), Requested (\d+)", exc.body or "")
        if exc.status != 413 or not found or chars <= 0:
            return
        limit, requested = int(found.group(1)), int(found.group(2))
        prompt = requested - max_tokens if requested > max_tokens else requested
        per_char = prompt / chars
        old = self.token_limits.get(model)
        self.token_limits[model] = (min(limit, old[0]) if old else limit, max(per_char, old[1]) if old else per_char)

    def too_large(self, model: str, chars: int, max_tokens: int) -> int | None:
        """Estimated tokens of a request when it exceeds the limit learned for this model, else None."""
        known = self.token_limits.get(model)
        if not known:
            return None
        estimate = round(chars * known[1]) + max_tokens
        return estimate if estimate > known[0] else None

    def chat(self, models: list[str], system: str, user: str, *, max_tokens: int = 4000,
             temperature: float = 0.3, json_mode: bool = True) -> tuple[str, str]:
        """Return (text, model). Raises AllModelsFailed when no model in the list answers."""
        errors = []
        for model in models:
            provider, name = split_model(model)
            if model in self.dead:
                self.log.append({"model": model, "status": "skipped", "why": "stopped answering earlier in this run"})
                errors.append(f"{model}: stopped answering earlier in this run")
                continue
            key = self.env.get(PROVIDER_KEYS[provider])
            if not key:
                self.log.append({"model": model, "status": "skipped", "why": f"{PROVIDER_KEYS[provider]} not set"})
                continue
            chars = len(system) + len(user)
            estimate = self.too_large(model, chars, max_tokens)
            if estimate is not None:
                why = f"request of ~{estimate} tokens exceeds this model's limit of {self.token_limits[model][0]} tokens per minute"
                self.log.append({"model": model, "status": "skipped", "why": why})
                errors.append(f"{model}: {why}")
                continue
            attempts = 1 if model in self.overloaded else self.attempts_per_model
            for attempt in range(1, attempts + 1):
                payload = {"model": name, "temperature": temperature, "max_tokens": max_tokens,
                           "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]}
                if json_mode and provider != "nvidia":
                    payload["response_format"] = {"type": "json_object"}
                if provider == "groq" and name.startswith("openai/gpt-oss"):
                    # A reasoning model spends max_tokens on thinking first: at the default effort a 900-token check can end with no answer.
                    payload["reasoning_effort"] = "low"
                started = self.clock()
                try:
                    body = request_json(base_url(provider) + "/chat/completions",
                                        headers={"Authorization": f"Bearer {key}"}, payload=payload,
                                        timeout=self.timeout)
                    text = body["choices"][0]["message"]["content"]
                    if not isinstance(text, str) or not text.strip():
                        raise HttpError(502, "empty completion", base_url(provider))
                except (HttpError, KeyError, IndexError, TypeError) as exc:
                    # A 599 is a timeout or a refused connection: the same model would stall again for the full timeout,
                    # so go to the next model instead of retrying (a 5xx or 429 answered quickly and may clear).
                    no_quota = isinstance(exc, HttpError) and exc.status == 429 and any(
                        "limit" in k and "remaining" not in k and v.strip() == "0" for k, v in exc.headers.items())
                    retry = isinstance(exc, HttpError) and exc.retryable and exc.status != 599 and not no_quota
                    entry = {"model": model, "status": "error", "attempt": attempt, "why": str(exc)[:200],
                             "seconds": round(self.clock() - started, 1)}
                    if isinstance(exc, HttpError) and exc.headers:
                        entry["headers"] = exc.headers          # e.g. x-ratelimit-remaining-tokens-minute: tells a size limit from a rate limit
                    self.log.append(entry)
                    errors.append(f"{model}: {exc}")
                    if isinstance(exc, HttpError):
                        self.learn_token_limit(model, exc, chars, max_tokens)
                    if no_quota or (isinstance(exc, HttpError) and exc.status in (404, 599)):
                        self.dead.add(model)         # a stall, a retired model id (404) or a quota of 0 (x-ratelimit-limit-*: 0): not tried again this run
                    if retry and attempt < attempts:
                        self.sleep(self.wait_for(exc, attempt))
                        continue
                    if isinstance(exc, HttpError) and exc.status == 503 and attempt == self.attempts_per_model:
                        self.overloaded.add(model)
                    break
                entry = {"model": model, "status": "ok", "attempt": attempt, "seconds": round(self.clock() - started, 1)}
                served = served_model(body)
                if served:
                    entry["served"] = served
                self.log.append(entry)
                return text, model
        raise AllModelsFailed("no model answered: " + "; ".join(errors[-4:]) if errors else
                              "no model answered: no API key set for any model in " + ", ".join(models))


def served_model(body) -> str:
    """The model id the provider says answered ("" when it does not say). A `-latest` alias moves to a newer model without any
    change here, so the run log keeps what really answered next to how long it took. The text comes from the provider:
    only ASCII id characters, at most 80, so nothing else reaches the stored log."""
    name = body.get("model") if isinstance(body, dict) else None
    return re.sub(r"[^A-Za-z0-9_./:-]", "", name)[:80] if isinstance(name, str) else ""


def parse_json(text: str):
    """The first JSON object in a model answer, tolerating a code fence or chatter around it."""
    text = text.strip()
    fence = re.search(r"```(?:json)?\s*(\{.*\})\s*```", text, re.S)
    candidates = [fence.group(1)] if fence else []
    candidates.append(text)
    start, end = text.find("{"), text.rfind("}")
    if start != -1 and end > start:
        candidates.append(text[start:end + 1])
    for cand in candidates:
        try:
            value = json.loads(cand)
        except json.JSONDecodeError:
            continue
        if isinstance(value, dict):
            return value
    raise ValueError("no JSON object in the model answer")
