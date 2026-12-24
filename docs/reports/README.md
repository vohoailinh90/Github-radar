# Reports

Hand-written learning reports about one or more repositories each, kept beside the pipeline's generated digests. They are not
produced by `radar.py`, they are not under `digests/` or `export/studio/`, and nothing here is handed to the studio.

Each report is a folder:

| File | What it is |
|---|---|
| `report.md` | The report in Vietnamese. Every claim carries a `[Sn]` label that resolves to a file of the studied repository at a pinned commit. |
| `slides.json` | The slide plan: title, section, sources, layout, tone, speaker notes. The deck is drawn from this and adds no idea of its own. |
| `<name>.pptx` | The deck, drawn on Moda from `slides.json` and exported as PPTX. |
| `deck.json` | The Moda canvas link, how many pages it has, the hash of the `slides.json` it was drawn from, and the studied commit. |

| Report | Studied repository | Commit |
|---|---|---|
| [genai-agents](genai-agents/report.md) | [NirDiamant/GenAI_Agents](https://github.com/NirDiamant/GenAI_Agents) | `1b45571` (2026-10-17) |
| [github-top3](github-top3/report.md) | build-your-own-x, awesome, public-apis | 2026-10-23 snapshot; [source pins](github-top3/sources.json) |
| [awesome-handbook](awesome-handbook/report.md) | [sindresorhus/awesome](https://github.com/sindresorhus/awesome) | `bc98e51`; 8 chapters / 16 lessons (2026-10-24) |
| [top30-claude-plugins](top30-claude-plugins/report.md) | the 30 repos of the "Top 30 Claude Code Plugins" image | READMEs read 2026-10-25; [source pins](top30-claude-plugins/sources.json); 55-page deck |
| [archify](archify/report.md) | [tt-a1i/archify](https://github.com/tt-a1i/archify) | `51a2917` (2026-10-25); 48-page deck |
| [graphify](graphify/report.md) | [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) | `0a8cd4e` (2026-10-27); 32-page deck; not yet reviewed by the VPS team |
| [founder-skill](founder-skill/report.md) | [Jakeschincariol/founder-skill](https://github.com/Jakeschincariol/founder-skill) | `fd9385b` (2026-12-23); 9-page deck; covered by digests of 2026-12-05, 2026-12-09, this is the dedicated report |
| [concat](concat/report.md) | [jub0t/Concat](https://github.com/jub0t/Concat) | `3188d86` (2026-12-23); 9-page deck; covered by a digest of 2026-11-21, this is the dedicated report |
| [mdldm-maitian](mdldm-maitian/report.md) | [CzzzzzzJ/mdldm-maitian](https://github.com/CzzzzzzJ/mdldm-maitian) | `1912eb1` (2026-12-23); 9-page deck; covered by digests of 2026-12-12, 2026-12-16, this is the dedicated report |
| [paperclip](paperclip/report.md) | [paperclipai/paperclip](https://github.com/paperclipai/paperclip) | `c0ad562` (2026-12-23); 9-page deck; covered by digests of 2026-11-28, 2026-12-05, 2026-12-09, 2026-12-12, this is the dedicated report |
| [jeecgboot](jeecgboot/report.md) | [jeecgboot/JeecgBoot](https://github.com/jeecgboot/JeecgBoot) | `909c804` (2026-12-23); 9-page deck; covered by digests of 2026-12-12, 2026-12-16, 2026-12-19, 2026-12-23, this is the dedicated report |

The scan does not write a second post for a repository a report covers. `radar/reports.py` reads `deck.json` and `sources.json` of every folder here and takes each GitHub repository they name (a `source.repo` or `repo` field, or a `github.com/<owner>/<name>` address in any string) as covered, ignoring case; `radar.py run --repo` only warns. So a new report must list the repositories it studied in one of those two files, and every repository it lists counts as covered, including one it only cites. `tests/test_reports.py` fails for a folder that lists none. Nothing is written to `state/seen.json` for a report.

Before starting or changing a report, claim its folder (`python3 scripts/claim.py claim docs/reports/<name>`, see [`docs/claims.md`](../claims.md)): several Claude or Codex sessions can work here at once, and the claim is what keeps two of them from building the same report, or two Moda canvases for it. `deck.json` holds the canvas link: edit that canvas, never create a second.

| [build-your-own-x](build-your-own-x/report.md) | [codecrafters-io/build-your-own-x](https://github.com/codecrafters-io/build-your-own-x) | `aa17439`; overview / 31 groups (2026-10-24) |

The format follows [vohoailinh90/Multiple-report](https://github.com/vohoailinh90/Multiple-report): a lesson, a slide plan and a Moda deck,
checked by a structure gate (sections in order, every `[Sn]` listed and used, slide layouts and text sizes).

| [superpowers](superpowers/report.md) | [obra/superpowers](https://github.com/obra/superpowers) | `2ce8aa1` (2026-10-21); 26-page deck; dedicated report, the repo is also one of the 30 in top30-claude-plugins |
| [mattpocock-skills](mattpocock-skills/report.md) | [mattpocock/skills](https://github.com/mattpocock/skills) | `a496f55` (2026-10-29); 24-page deck; dedicated report, the repo is also one of the 30 in top30-claude-plugins |
| [andrej-karpathy-skills](andrej-karpathy-skills/report.md) | [forrestchang/andrej-karpathy-skills](https://github.com/forrestchang/andrej-karpathy-skills) | `2c60614` (2026-10-31); 16-page deck; dedicated report, the repo is also one of the 30 in top30-claude-plugins |
| [gitnexus](gitnexus/report.md) | [abhigyanpatwari/GitNexus](https://github.com/abhigyanpatwari/GitNexus) | `d8a256a` (2026-10-24); 14-page A4 document on Moda, PDF and PPTX, no `slides.json` (not a 16:9 deck) |
| [firecrawl](firecrawl/report.md) | [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | `033f42f` (2026-11-08); 26-page deck; covered by a digest of 2026-11-07, this is the dedicated report |
| [replica-skill](replica-skill/report.md) | [Jakeschincariol/replica-skill](https://github.com/Jakeschincariol/replica-skill) | `77c9436` (2026-10-03); 30-page deck; covered by a digest of 2026-11-07, this is the dedicated report |
| [ecc](ecc/report.md) | [affaan-m/ECC](https://github.com/affaan-m/ECC) | `d2ef268` (2026-11-06); beginner format (data 2026-11-16); 13-page deck; covered by a digest of 2026-10-21, this is the dedicated report |
| [rea](rea/report.md) | [morluto/rea](https://github.com/morluto/rea) | `8ffea11` (2026-11-16); beginner format; 13-page deck; covered by a digest of 2026-10-17; flags the fork/star ratio as unverified |
| [agent-reach](agent-reach/report.md) | [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) | `c70ae6d` (2026-11-08); beginner format; 13-page deck; covered by a digest of 2026-10-12 |
| [ui-ux-pro-max-skill](ui-ux-pro-max-skill/report.md) | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | `e59ff37` (2026-11-16); beginner format; 13-page deck; covered by a digest of 2026-10-16 |
| [impeccable](impeccable/report.md) | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | `d41d986` (2026-11-16); beginner format; 13-page deck; covered by a digest of 2026-10-16 |

The five "beginner format" reports (ecc, rea, agent-reach, ui-ux-pro-max-skill, impeccable) follow a different brief from the older reports: written for readers who are not IT or AI specialists, facts dated 2026-11-16 from GitHub and the README at a pinned commit, 13 slides (title, summary, quick profile, what it is, how it works, why it is rated high, uses, getting started, risks, who it fits, 30-minute / 7-day plan, glossary, sources), speaker notes on every slide. Each `deck.json` records the post-processing (fonts mapped to Arial, notes added with python-pptx).
| [agent-skills](agent-skills/report.md) | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | `702dac3` (2026-12-22); 29-page deck; dedicated report, the repo is also one of the 30 in top30-claude-plugins |
| [ponytail](ponytail/report.md) | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | `c018488` (2026-12-14); 24-page deck; dedicated report, the repo is also one of the 30 in top30-claude-plugins |
| [understand-anything](understand-anything/report.md) | [KnowifyLab/Understand-Anything](https://github.com/KnowifyLab/Understand-Anything) (formerly Lum1104) | `865ea11` (2026-12-23); 21-page deck; dedicated report, the repo is also one of the 30 in top30-claude-plugins |
| [career-ops](career-ops/report.md) | [career-ops-hq/career-ops](https://github.com/career-ops-hq/career-ops) | `bcb92e2` (2026-12-24); 21-page deck; dedicated report, the repo is also one of the 30 in top30-claude-plugins |
| [last30days-skill](last30days-skill/report.md) | [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | `d95277f` (2026-12-21); 21-page deck; dedicated report, the repo is also one of the 30 in top30-claude-plugins |
| [claude-mem](claude-mem/report.md) | [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) | `1bbfe6f` (2026-12-24); 22-page deck; dedicated report, the repo is also one of the 30 in top30-claude-plugins |
| [headroom](headroom/report.md) | [headroomlabs-ai/headroom](https://github.com/headroomlabs-ai/headroom) | `28b0393` (2026-12-22); 23-page deck; dedicated report, the repo is also one of the 30 in top30-claude-plugins |
| [caveman](caveman/report.md) | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | `95227c7` (2026-12-22); 22-page deck; dedicated report, the repo is also one of the 30 in top30-claude-plugins |
| [gstack](gstack/report.md) | [garrytan/gstack](https://github.com/garrytan/gstack) | `149f572` (2026-12-24); 23-page deck; dedicated report, the repo is also one of the 30 in top30-claude-plugins |
| [bmad-method](bmad-method/report.md) | [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) | `2047f07` (2026-12-22); 25-page deck; dedicated report, the repo is also one of the 30 in top30-claude-plugins |
| [get-shit-done](get-shit-done/report.md) | [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done) | `bdcaab2` (2026-05-31); 26-page deck; dedicated report, the repo is also one of the 30 in top30-claude-plugins |
| [taste-skill](taste-skill/report.md) | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | `bada7b7` (2026-12-17); 23-page deck; dedicated report, the repo is also one of the 30 in top30-claude-plugins |
| [diagram-design](diagram-design/report.md) | [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) | `aadb033` (2026-12-22); 22-page deck; dedicated report, the repo is also one of the 30 in top30-claude-plugins |
| [ppt-master](ppt-master/report.md) | [hugohe3/ppt-master](https://github.com/hugohe3/ppt-master) | `d9bcead` (2026-12-24); 22-page deck; dedicated report, the repo is also one of the 30 in top30-claude-plugins |
| [humanizer](humanizer/report.md) | [blader/humanizer](https://github.com/blader/humanizer) | `772ddef` (2026-12-20); 22-page deck; dedicated report, the repo is also one of the 30 in top30-claude-plugins |
| [i-have-adhd](i-have-adhd/report.md) | [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd) | `658a9d0` (2026-12-10); 22-page deck; dedicated report, the repo is also one of the 30 in top30-claude-plugins |
| [marketingskills](marketingskills/report.md) | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | `52e78c7` (2026-12-21); 23-page deck; dedicated report, the repo is also one of the 30 in top30-claude-plugins |
| [humanizer](humanizer/report.md) | [blader/humanizer](https://github.com/blader/humanizer) | `772ddef` (2026-12-20); 22-page deck; dedicated report, the repo is also one of the 30 in top30-claude-plugins |
| [i-have-adhd](i-have-adhd/report.md) | [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd) | `658a9d0` (2026-12-10); 22-page deck; dedicated report, the repo is also one of the 30 in top30-claude-plugins |
| [marketingskills](marketingskills/report.md) | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | `52e78c7` (2026-12-21); 23-page deck; dedicated report, the repo is also one of the 30 in top30-claude-plugins |
| [hyperframes](hyperframes/report.md) | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | `78b699d` (2026-12-24); 23-page deck; dedicated report, the repo is also one of the 30 in top30-claude-plugins |
| [openmontage](openmontage/report.md) | [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | `4daa056` (2026-12-18); 22-page deck; dedicated report, the repo is also one of the 30 in top30-claude-plugins |
| [skills](skills/report.md) | [anthropics/skills](https://github.com/anthropics/skills) | `719bc4d` (2026-12-22); 21-page deck; dedicated report, the repo is also one of the 30 in top30-claude-plugins |
