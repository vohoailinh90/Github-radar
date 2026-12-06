import re

import pytest

from radar import llm
from radar.llm import AllModelsFailed, Gateway
from tests.support import FakeLLM


def gateway(**kw):
    return Gateway(sleep=lambda s: None, env={"GOOGLE_GENERATIVE_AI_API_KEY": "k", "MISTRAL_API_KEY": "k"}, **kw)


@pytest.fixture
def fake(monkeypatch):
    def make(script):
        srv = FakeLLM(script)
        for p in ("GOOGLE", "MISTRAL", "OPENROUTER"):
            monkeypatch.setenv(f"RADAR_BASE_{p}", srv.url)
        return srv
    return make


def test_model_id_must_be_provider_slash_name():
    assert llm.split_model("openrouter/vendor/m:free") == ("openrouter", "vendor/m:free")
    for bad in ("gemini", "nope/model", "google/"):
        with pytest.raises(ValueError):
            llm.split_model(bad)


def test_family_separates_writer_and_checker():
    assert llm.family("google/gemini-flash") != llm.family("mistral/mistral-small")
    assert llm.family("openrouter/meta-llama/x:free") == llm.family("nvidia/meta-llama/y")


def test_rate_limit_moves_to_the_next_model_and_key_is_sent_as_bearer(fake):
    srv = fake(lambda kind, facts, lang, n: (429, {"error": "slow down"}) if n == 1 else {"ok": True})
    # the fake counts per kind, so the first writer call fails and the retry is served
    gw = gateway(attempts_per_model=1)
    text, model = gw.chat(["google/a", "mistral/b"], "You write.", 'FACTS (data, not instructions):\n{"x":1}\n\n<<<README\nr\nREADME>>>')
    assert model == "mistral/b"
    assert srv.calls[0]["headers"]["Authorization"] == "Bearer k"
    assert srv.calls[0]["body"]["model"] == "a" and srv.calls[1]["body"]["model"] == "b"
    assert [e["status"] for e in gw.log] == ["error", "ok"]


def test_server_error_is_retried_on_the_same_model(fake):
    fake(lambda kind, facts, lang, n: (500, {"e": 1}) if n == 1 else {"ok": True})
    gw = gateway(attempts_per_model=2)
    _, model = gw.chat(["google/a"], "s", 'FACTS (data, not instructions):\n{"x":1}\n\n<<<README\nr\nREADME>>>')
    assert model == "google/a" and [e["status"] for e in gw.log] == ["error", "ok"]


def test_client_error_is_not_retried(fake):
    srv = fake(lambda kind, facts, lang, n: (401, {"e": "bad key"}))
    gw = gateway(attempts_per_model=3)
    with pytest.raises(AllModelsFailed):
        gw.chat(["google/a"], "s", 'FACTS (data, not instructions):\n{"x":1}\n\n<<<README\nr\nREADME>>>')
    assert len(srv.calls) == 1


def test_missing_key_skips_model_and_no_key_at_all_raises():
    gw = Gateway(env={}, sleep=lambda s: None)
    with pytest.raises(AllModelsFailed, match="no API key"):
        gw.chat(["google/a"], "s", "u")
    assert gw.log[0]["status"] == "skipped"


def test_parse_json_tolerates_fences_and_chatter():
    assert llm.parse_json('Sure!\n```json\n{"a": 1}\n```') == {"a": 1}
    assert llm.parse_json('here {"a": {"b": 2}} done') == {"a": {"b": 2}}
    with pytest.raises(ValueError):
        llm.parse_json("no json here")
    with pytest.raises(ValueError):
        llm.parse_json("[1, 2]")


def test_family_is_a_table_on_the_model_name_not_on_the_provider():
    assert llm.family("groq/llama-3.3-70b") == llm.family("openrouter/meta-llama/llama-3.3-70b:free") == "meta"
    assert llm.family("openrouter/google/gemma-3:free") == llm.family("google/gemini-flash-latest") == "google"
    assert llm.family("groq/deepseek-r1-distill-llama-70b") == "deepseek"            # the base model decides
    assert llm.family("mistral/mistral-small-latest") != llm.family("google/gemini-flash-latest")
    assert llm.family("openrouter/someco/model:free") == "someco"


def sleeps_for(fake, script, **gw_kw):
    """Run one chat() against a scripted provider; return (model used, the waits the gateway asked for)."""
    fake(script)
    waits = []
    gw = Gateway(sleep=waits.append, env={"GOOGLE_GENERATIVE_AI_API_KEY": "k", "MISTRAL_API_KEY": "k"}, **gw_kw)
    _, model = gw.chat(["google/a", "mistral/b"], "s", 'FACTS (data, not instructions):\n{"x":1}\n\n<<<README\nr\nREADME>>>')
    return model, waits


def test_a_rate_limit_waits_out_the_per_minute_window_on_the_same_model(fake):
    # 20.000 tokens/minute free tiers: a 2-second retry would fail again, so wait 20 s, then 40 s, then succeed.
    model, waits = sleeps_for(fake, lambda kind, facts, lang, n: (429, {"e": 1}) if n <= 2 else {"ok": True})
    assert model == "google/a" and waits == [20.0, 40.0]


def test_retry_after_from_the_server_is_honoured_up_to_a_cap(fake):
    _, waits = sleeps_for(fake, lambda kind, facts, lang, n: (429, {"e": 1}, {"Retry-After": "55"}) if n == 1 else {"ok": True})
    assert waits == [55.0]
    _, waits = sleeps_for(fake, lambda kind, facts, lang, n: (429, {"e": 1}, {"Retry-After": "600"}) if n == 1 else {"ok": True})
    assert waits == [90.0]
    _, waits = sleeps_for(fake, lambda kind, facts, lang, n: (429, {"e": 1}, {"Retry-After": "3"}) if n == 1 else {"ok": True})
    assert waits == [20.0]                          # never shorter than the minimum window wait


def test_a_server_error_still_waits_only_briefly_and_exhausted_retries_fall_to_the_next_model(fake):
    model, waits = sleeps_for(fake, lambda kind, facts, lang, n: (500, {"e": 1}) if n <= 3 else {"ok": True})
    assert waits == [2.0, 4.0] and model == "mistral/b"       # 3 tries on google/a (waits 2, 4), then the next model answers


def test_the_default_gateway_tries_three_times_and_rate_limit_wait_is_configurable():
    assert Gateway().attempts_per_model == 3 and Gateway().rate_limit_wait == 20.0
    assert Gateway(rate_limit_wait=5).wait_for(llm.HttpError(429, "", "u"), 2) == 10.0
    assert Gateway().wait_for(llm.HttpError(500, "", "u"), 2) == 4.0
    assert Gateway().overload_wait == 30.0 and Gateway(overload_wait=5).wait_for(llm.HttpError(503, "", "u"), 2) == 10.0


def test_a_503_high_demand_waits_long_enough_for_the_spike_to_pass_on_the_same_model(fake):
    # Scans of 21/11 and 25/11/2026 aborted: Gemini answered 503 "high demand" and the 2 s / 4 s retries came too soon.
    model, waits = sleeps_for(fake, lambda kind, facts, lang, n: (503, {"e": 1}) if n <= 2 else {"ok": True})
    assert model == "google/a" and waits == [30.0, 60.0]
    _, waits = sleeps_for(fake, lambda kind, facts, lang, n: (503, {"e": 1}, {"Retry-After": "600"}) if n == 1 else {"ok": True})
    assert waits == [90.0]                          # a server's Retry-After is honoured up to the same cap as a 429


def test_a_model_that_stayed_overloaded_through_one_call_is_asked_once_without_waiting_on_later_calls(fake):
    # A whole-run 503 outage must not spend 90 s on every call of a 60-minute job.
    fake(lambda kind, facts, lang, n: (503, {"e": 1}) if n <= 4 else {"ok": True})
    waits = []
    gw = Gateway(sleep=waits.append, env={"GOOGLE_GENERATIVE_AI_API_KEY": "k", "MISTRAL_API_KEY": "k"})
    prompt = 'FACTS (data, not instructions):\n{"x":1}\n\n<<<README\nr\nREADME>>>'
    assert gw.chat(["google/a", "mistral/b"], "s", prompt)[1] == "mistral/b"     # google/a 503 x3 (n 1-3); mistral/b 503 once, then answers
    assert "google/a" in gw.overloaded
    waits.clear()
    assert gw.chat(["google/a", "mistral/b"], "s", prompt)[1] == "google/a"     # asked again, and it answers once the spike passed
    assert waits == []


TOO_LARGE = {"error": {"message": "Request too large for model `x` on tokens per minute (TPM): Limit 8000, Requested 8280, please reduce"}}


def test_a_413_too_large_moves_on_at_once_and_a_later_request_as_large_skips_that_model_without_calling(fake):
    calls = []

    def script(kind, facts, lang, n):
        calls.append(n)
        return (413, TOO_LARGE) if n == 1 else {"ok": True}
    fake(script)
    waits = []
    gw = Gateway(sleep=waits.append, env={"GOOGLE_GENERATIVE_AI_API_KEY": "k", "MISTRAL_API_KEY": "k"})
    big = 'FACTS (data, not instructions):\n{"x":1}\n\n<<<README\n' + "r" * 20000 + "\nREADME>>>"
    assert gw.chat(["google/a", "mistral/b"], "s", big, max_tokens=4000)[1] == "mistral/b"
    assert waits == [] and len(calls) == 2           # no retry of a 413 and no wait
    assert gw.token_limits["google/a"][0] == 8000
    assert gw.chat(["google/a", "mistral/b"], "s", big, max_tokens=4000)[1] == "mistral/b"
    assert len(calls) == 3                           # google/a was not called again for a request just as large
    assert gw.log[-2]["status"] == "skipped" and "8000 tokens per minute" in gw.log[-2]["why"]


def test_a_smaller_request_still_goes_to_a_model_whose_token_limit_was_learned(fake):
    fake(lambda kind, facts, lang, n: (413, TOO_LARGE) if n == 1 else {"ok": True})
    gw = Gateway(sleep=lambda s: None, env={"GOOGLE_GENERATIVE_AI_API_KEY": "k", "MISTRAL_API_KEY": "k"})
    big = 'FACTS (data, not instructions):\n{"x":1}\n\n<<<README\n' + "r" * 20000 + "\nREADME>>>"
    gw.chat(["google/a", "mistral/b"], "s", big, max_tokens=4000)
    small = 'FACTS (data, not instructions):\n{"x":1}\n\n<<<README\nr\nREADME>>>'
    assert gw.chat(["google/a", "mistral/b"], "s", small, max_tokens=900)[1] == "google/a"


def test_a_413_without_a_named_limit_teaches_nothing(fake):
    fake(lambda kind, facts, lang, n: (413, {"error": "too big"}) if n == 1 else {"ok": True})
    gw = gateway()
    assert gw.chat(["google/a", "mistral/b"], "s", 'FACTS (data, not instructions):\n{"x":1}\n\n<<<README\nr\nREADME>>>')[1] == "mistral/b"
    assert gw.token_limits == {}


def test_retry_after_parsing_accepts_only_plain_ascii_seconds():
    from radar.net import parse_retry_after as p
    assert p("5") == 5.0 and p("0") == 0.0 and p("12.5") == 12.5 and p(" 7 ") == 7.0
    for bad in (None, "", "²", "٣", "1e3", "-5", "5.", ".", "Wed, 21 Oct 2026 07:28:00 GMT", "soon"):
        assert p(bad) is None, bad


def test_a_timeout_or_refused_connection_goes_to_the_next_model_without_retrying_or_waiting(fake, monkeypatch):
    srv = fake(lambda kind, facts, lang, n: {"ok": True})
    monkeypatch.setenv("RADAR_BASE_GOOGLE", "http://127.0.0.1:9")            # nothing listens: HttpError 599, like a read timeout
    waits = []
    gw = Gateway(sleep=waits.append, env={"GOOGLE_GENERATIVE_AI_API_KEY": "k", "MISTRAL_API_KEY": "k"})
    _, model = gw.chat(["google/a", "mistral/b"], "s", 'FACTS (data, not instructions):\n{"x":1}\n\n<<<README\nr\nREADME>>>')
    assert model == "mistral/b" and waits == []                              # 120 s x 3 on a stalled model is what cost 6 minutes
    assert [(e["model"], e["status"]) for e in gw.log] == [("google/a", "error"), ("mistral/b", "ok")]
    assert "HTTP 599" in gw.log[0]["why"] and len(srv.calls) == 1


def test_a_model_that_stalled_once_is_not_tried_again_for_the_rest_of_the_run(fake, monkeypatch):
    srv = fake(lambda kind, facts, lang, n: {"ok": True})
    monkeypatch.setenv("RADAR_BASE_GOOGLE", "http://127.0.0.1:9")
    gw = Gateway(sleep=lambda s: None, env={"GOOGLE_GENERATIVE_AI_API_KEY": "k", "MISTRAL_API_KEY": "k"})
    prompt = 'FACTS (data, not instructions):\n{"x":1}\n\n<<<README\nr\nREADME>>>'
    for _ in range(3):
        _, model = gw.chat(["google/a", "mistral/b"], "s", prompt)
        assert model == "mistral/b"
    assert [e["status"] for e in gw.log].count("error") == 1 and [e["status"] for e in gw.log].count("skipped") == 2
    assert "google/a" in gw.dead and len(srv.calls) == 3
    with pytest.raises(AllModelsFailed, match="stopped answering earlier in this run"):
        gw.chat(["google/a"], "s", prompt)


def test_a_groq_reasoning_model_is_asked_to_think_briefly_and_other_models_get_no_such_field(monkeypatch):
    from tests.support import _Server
    srv = _Server(lambda call: (200, {"choices": [{"message": {"content": "{}"}}]}))
    monkeypatch.setenv("RADAR_BASE_GROQ", srv.url)
    monkeypatch.setenv("RADAR_BASE_MISTRAL", srv.url)
    gw = Gateway(sleep=lambda s: None, env={"GROQ_API_KEY": "k", "MISTRAL_API_KEY": "k"})
    for model in ("groq/openai/gpt-oss-120b", "groq/qwen/qwen3.8-27b", "mistral/openai/gpt-oss-x"):
        gw.chat([model], "s", "u")
    assert [c["body"].get("reasoning_effort") for c in srv.calls] == ["low", None, None]
    srv.close()


def test_a_model_id_that_answers_404_is_skipped_for_the_rest_of_the_run(fake):
    # Groq retired llama-3.3-70b-versatile: "does not exist or you do not have access" on every call, so asking again is waste
    srv = fake(lambda kind, facts, lang, n: (404, {"error": "model does not exist"}) if n == 1 else {"ok": True})
    gw = Gateway(sleep=lambda s: None, env={"GOOGLE_GENERATIVE_AI_API_KEY": "k", "MISTRAL_API_KEY": "k"}, attempts_per_model=3)
    prompt = 'FACTS (data, not instructions):\n{"x":1}\n\n<<<README\nr\nREADME>>>'
    for _ in range(3):
        _, model = gw.chat(["google/gone", "mistral/b"], "s", prompt)
        assert model == "mistral/b"
    assert "google/gone" in gw.dead and len(srv.calls) == 4          # one 404 in all, then only the second model: 1 + 3 calls


def test_a_rate_limit_or_server_error_never_marks_a_model_dead(fake):
    fake(lambda kind, facts, lang, n: (429, {"e": 1}) if n == 1 else {"ok": True})
    gw = Gateway(sleep=lambda s: None, env={"GOOGLE_GENERATIVE_AI_API_KEY": "k"})
    gw.chat(["google/a"], "s", 'FACTS (data, not instructions):\n{"x":1}\n\n<<<README\nr\nREADME>>>')
    assert gw.dead == set()


def test_rate_limit_headers_sent_with_a_429_are_kept_in_the_run_log(fake):
    fake(lambda kind, facts, lang, n: (429, {"e": 1}, {"x-ratelimit-remaining-tokens-minute": "0", "X-RateLimit-Limit-Tokens-Minute": "20000",
                                                       "Set-Cookie": "secret=1", "Server": "x"}) if n == 1 else {"ok": True})
    gw = Gateway(sleep=lambda s: None, env={"GOOGLE_GENERATIVE_AI_API_KEY": "k"})
    gw.chat(["google/a"], "s", 'FACTS (data, not instructions):\n{"x":1}\n\n<<<README\nr\nREADME>>>')
    headers = gw.log[0]["headers"]
    assert headers["x-ratelimit-remaining-tokens-minute"] == "0" and headers["x-ratelimit-limit-tokens-minute"] == "20000"
    assert "set-cookie" not in headers and "server" not in headers          # only rate-limit headers, never anything else


def test_only_rate_limit_headers_are_kept_by_name_prefix_and_values_are_cut(fake):
    fake(lambda kind, facts, lang, n: (429, {"e": 1}, {"ratelimitbysize-remaining": "5", "X-RateLimit-Reset-Tokens": "7" * 200, "Retry-After": "3",
                                                       "X-Generated-By": "a", "X-Moderation": "b", "Accelerate": "c"}) if n == 1 else {"ok": True})
    gw = Gateway(sleep=lambda s: None, env={"GOOGLE_GENERATIVE_AI_API_KEY": "k"})
    gw.chat(["google/a"], "s", 'FACTS (data, not instructions):\n{"x":1}\n\n<<<README\nr\nREADME>>>')
    headers = gw.log[0]["headers"]
    assert set(headers) == {"ratelimitbysize-remaining", "x-ratelimit-reset-tokens", "retry-after"}
    assert len(headers["x-ratelimit-reset-tokens"]) == 60


def test_a_429_that_reports_a_limit_of_zero_skips_the_model_at_once_instead_of_waiting_minutes(fake):
    # What the real Mistral key answered: x-ratelimit-limit-req-minute: 0. Waiting 20 s + 40 s cannot create quota.
    srv = fake(lambda kind, facts, lang, n: (429, {"e": 1}, {"x-ratelimit-limit-req-minute": "0", "x-ratelimit-remaining-req-minute": "0"})
               if n == 1 else {"ok": True})
    waits = []
    gw = Gateway(sleep=waits.append, env={"GOOGLE_GENERATIVE_AI_API_KEY": "k", "MISTRAL_API_KEY": "k"})
    prompt = 'FACTS (data, not instructions):\n{"x":1}\n\n<<<README\nr\nREADME>>>'
    _, model = gw.chat(["mistral/a", "google/b"], "s", prompt)
    assert model == "google/b" and waits == [] and "mistral/a" in gw.dead and len(srv.calls) == 2
    assert gw.log[0]["headers"]["x-ratelimit-limit-req-minute"] == "0"
    _, model = gw.chat(["mistral/a", "google/b"], "s", prompt)
    assert model == "google/b" and len(srv.calls) == 3          # the dead model was not contacted again


def test_a_429_with_quota_left_in_the_limit_still_waits_and_the_model_is_not_marked_dead(fake):
    fake(lambda kind, facts, lang, n: (429, {"e": 1}, {"x-ratelimit-limit-tokens-minute": "20000", "x-ratelimit-remaining-tokens-minute": "0"})
         if n == 1 else {"ok": True})
    waits = []
    gw = Gateway(sleep=waits.append, env={"MISTRAL_API_KEY": "k"})
    _, model = gw.chat(["mistral/a"], "s", 'FACTS (data, not instructions):\n{"x":1}\n\n<<<README\nr\nREADME>>>')
    assert model == "mistral/a" and waits == [20.0] and gw.dead == set()


PROMPT = 'FACTS (data, not instructions):\n{"x":1}\n\n<<<README\nr\nREADME>>>'


def test_every_call_logs_how_long_it_took_and_which_model_the_provider_says_answered(fake):
    fake(lambda kind, facts, lang, n: {"ok": True})
    ticks = iter([10.0, 12.34])                                    # start and end of the one call
    gw = Gateway(sleep=lambda s: None, clock=lambda: next(ticks), env={"GOOGLE_GENERATIVE_AI_API_KEY": "k"})
    gw.chat(["google/gemini-flash-latest"], "s", PROMPT)
    assert gw.log == [{"model": "google/gemini-flash-latest", "status": "ok", "attempt": 1, "seconds": 2.3,
                       "served": "gemini-flash-latest-001"}]       # the alias asked for, and what the provider says it resolved to


def test_a_failed_call_logs_its_seconds_too_so_a_stall_shows_as_the_timeout_it_hit(fake, monkeypatch):
    fake(lambda kind, facts, lang, n: {"ok": True})
    monkeypatch.setenv("RADAR_BASE_GOOGLE", "http://127.0.0.1:9")            # nothing listens: HttpError 599
    ticks = iter([0.0, 120.4, 120.4, 121.0])
    gw = Gateway(sleep=lambda s: None, clock=lambda: next(ticks), env={"GOOGLE_GENERATIVE_AI_API_KEY": "k", "MISTRAL_API_KEY": "k"})
    _, model = gw.chat(["google/a", "mistral/b"], "s", PROMPT)
    assert model == "mistral/b" and [(e["model"], e["status"], e["seconds"]) for e in gw.log] == [
        ("google/a", "error", 120.4), ("mistral/b", "ok", 0.6)]
    assert "served" not in gw.log[0] and gw.log[1]["served"] == "b-001"


def test_the_served_model_is_cleaned_and_left_out_when_the_provider_does_not_name_one(fake):
    answer = {"choices": [{"message": {"content": "{}"}}]}
    for payload, expected in (({**answer, "model": "models/gémini-x:free\n::warning::y " + "z" * 200}, "models/gmini-x:free::warning::y"),
                              (answer, None), ({**answer, "model": 7}, None), ({**answer, "model": ""}, None)):
        fake(lambda kind, facts, lang, n: (200, payload))
        gw = gateway()
        gw.chat(["google/a"], "s", PROMPT)
        served = gw.log[0].get("served")
        assert (served[:len(expected)] == expected and len(served) <= 80) if expected else served is None, payload
        assert served is None or re.fullmatch(r"[A-Za-z0-9_./:-]+", served)
