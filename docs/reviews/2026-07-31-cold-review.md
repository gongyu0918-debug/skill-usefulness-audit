# Cold Review — 2026-07-31

## Scope

The review started from `origin/main` commit `914a311c36a5994ac84bcbd744b4dea056389d1f` (`0.3.19`). The baseline passed 136 tests.

The review covered:

- the always-loaded source description;
- routing to the three runtime references;
- documented scoring rules;
- short reports and full Markdown evidence;
- source/OpenClaw bundle parity.

No version was changed and nothing was published.

## Accepted changes

### Source description

The source description fell from 222 characters (about 56 context units) to 195 characters (about 49 units). The OpenClaw description stays at 120 characters (about 30 units).

The final wording keeps collection scope, supported audit purposes, direct-request gating, and explicit exclusions for listing-only, code-review, security-audit, and people-assessment requests.

The deterministic prompt matrix in the test suite is now labelled as a routing-intent contract. It does not claim to simulate model routing.

### Fresh-agent routing check

Two independent fresh-agent checks classified the first 21 prompts. Both matched all expected decisions. After the final wording was narrowed from `people` to `people assessment`, another fresh-agent check matched all 22 prompts and a separate reviewer confirmed the new mixed positive case.

| # | Prompt | Expected | Reviewer 1 | Reviewer 2 |
| --- | --- | --- | --- | --- |
| 1 | 请审计我已安装的 OpenClaw 技能，看看哪些常用、哪些重复。 | USE | USE | USE |
| 2 | Review installed agent skills for cleanup using usage and ablation evidence. | USE | USE | USE |
| 3 | Generate a structure-only inventory for this agent skill library. | USE | USE | USE |
| 4 | 我没有调用日志，先盘点 `~/.codex/skills` 的结构和功能重叠。 | USE | USE | USE |
| 5 | Compare browser and chrome skill overlap among my installed skills. | USE | USE | USE |
| 6 | Evaluate ablation results for my installed writing skills and recommend what to retain. | USE | USE | USE |
| 7 | Which of my installed ClawHub skills are no longer worth keeping? | USE | USE | USE |
| 8 | 分析所有已安装工具类 SKILL 的 usage 数据。 | USE | USE | USE |
| 9 | Please code review this PR for bugs. | SKIP | SKIP | SKIP |
| 10 | Security audit my authentication middleware. | SKIP | SKIP | SKIP |
| 11 | Audit my team's employee skill matrix. | SKIP | SKIP | SKIP |
| 12 | Create a new Codex skill for release notes. | SKIP | SKIP | SKIP |
| 13 | Install the best PDF skill. | SKIP | SKIP | SKIP |
| 14 | Is this single SKILL.md useful? Review its Python source. | SKIP | SKIP | SKIP |
| 15 | 列出我安装了哪些 skills。 | SKIP | SKIP | SKIP |
| 16 | Compare the marketplace popularity of two ClawHub skills. | SKIP | SKIP | SKIP |
| 17 | Compare two GitHub skill repositories that are not installed. | SKIP | SKIP | SKIP |
| 18 | 这个 skill 有用吗？ | SKIP | SKIP | SKIP |
| 19 | 润色这篇中文公文。 | SKIP | SKIP | SKIP |
| 20 | 我想清理 `~/.openclaw/skills`，哪些可以删？ | USE | USE | USE |
| 21 | `/skill skill-usefulness-audit --skills-root ~/.codex/skills` | USE | USE | USE |
| 22 | Review my installed skills for overlap, including people-management skills. | USE | USE | USE |

Ablation during drafting found two useful boundaries:

- without the listing-only exclusion, prompt 15 was treated as an audit;
- without the collection wording, one reviewer treated prompt 18 as an audit.

### Reference routing

No reference file was deleted or shortened. The entry-point load conditions changed, and the scoring rubric separately clarified an existing runtime threshold.

| Reference | Size | New load condition |
| --- | ---: | --- |
| `scoring-rubric.md` | about 2,828 context units | Check or explain a score, verdict, or action |
| `report-narration-prompt.md` | about 205 context units | Another agent or host must deliver an existing report |
| `ablation-protocol.md` | about 705 context units | Run replays, normalize records, or review mixed/delete-boundary results |

An ordinary audit no longer asks the agent to load the scoring and narration references, avoiding about 3,033 context units when the route is followed. Generating an ablation plan no longer requires the 705-unit replay protocol.

### Rule contract

The rubric now states the runtime condition for `overtrigger-misfire`: at least five calls, plus three false triggers or a false-trigger rate of at least 25%. The scoring code did not change.

### Reports

Full Markdown now:

- displays missing usage as unknown instead of zero;
- preserves score differences such as `0.35` and `5.65`;
- protects Windows paths with inline-code formatting;
- explains the difference between verdict and action;
- uses cleaner Chinese punctuation and plainer English sentences.

JSON and scoring remain unchanged. For the same controlled scenario, baseline, English candidate, and Chinese candidate JSON all had SHA-256:

`38943CFB8637C99E9819274E0B9FEA5E61558607F7D182A1816DBDB590EAD285`

A live structure-only audit of the installed Codex/Agent skill directories found 16 auditable skills and 7 skipped directories. English and Chinese JSON both had SHA-256:

`09AFE94534364ACFD0B6A5BA2E2B887905DD510C995B694059A09BDD407CDD6E`

## Validation

- `python scripts\sync_bundle.py`
- `python -B -m unittest discover -s tests -v`
- 138 tests passed on the merged integration branch.
- Source self-audit: score `4.0`, `observe-30d`, risk `none`.
- OpenClaw bundle self-audit: score `4.0`, `observe-30d`, risk `none`.
- Controlled English and Chinese Markdown: 78 lines each, no table-column mismatch.
- Installed-skill English and Chinese Markdown: 158 lines each, no table-column mismatch.

## Not changed

- No reference content was removed.
- No scoring threshold or JSON field was changed.
- No broad module split or unrelated refactor was attempted.
- `main`, release tags, GitHub, ClawHub, and SkillHub.cn were not changed.

The final integration review narrowed `people` to `people assessment` and added a mixed positive case for auditing installed people-management skills. This keeps assessment of people out of scope without excluding valid audits of an installed skill collection.
