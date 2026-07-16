# Usage And Report Reference

## Common Commands

Audit Codex skills:

```bash
python codex-skill/scripts/skill_usefulness_audit.py audit \
  --skills-root ~/.codex/skills \
  --markdown-out skill-audit-report.md
```

Audit multiple roots and generate an ablation plan:

```bash
python codex-skill/scripts/skill_usefulness_audit.py audit \
  --skills-root ~/.codex/skills \
  --skills-root ~/.codex/plugins/cache \
  --include-system \
  --markdown-out skill-audit-report.md \
  --ablation-plan-out skill-ablation-plan.json
```

## Inputs

| Input | Formats | Useful fields |
| --- | --- | --- |
| `--usage-file` | JSON, JSONL, CSV, TSV | `calls`, `recent_30d_calls`, `recent_90d_calls`, `last_used_at`, `active_days`, `executions`, `script_failures`, `repair_turns`, `reference_loads`, `false_triggers`, `path`, `namespace` |
| `--history-file` | text, JSON, JSONL | Transcript text used as weak mention evidence, never direct calls. |
| `--ablation-file` | JSON, JSONL | Normalized skill-on versus skill-off cases. |
| `--community-file` | JSON, JSONL, CSV, TSV | Ratings, installs, downloads, stars, comments, trends, and freshness. |
| `--report-language` | `auto`, `en`, `zh-CN` | Short-report and Markdown-evidence language; JSON keys and action codes stay stable. |
| `--json-out` | JSON | Optional machine-readable report. Do not paste raw JSON into chat unless requested. |
| `--ablation-plan-out` | JSON | Candidate plan with case limits and model-cost estimates. |

Minimal usage evidence:

```json
[
  {
    "name": "pdf-helper",
    "calls": 12,
    "recent_30d_calls": 4,
    "last_used_at": "2026-06-01",
    "executions": 10,
    "script_failures": 1,
    "reference_loads": 6,
    "false_triggers": 0
  }
]
```

## Reading The Report

- `local_score`: usefulness from usage, uniqueness, and impact.
- `quality_penalty`: capped burden from routing, context, resources, and maintenance.
- `quality_penalty_uncapped`: raw burden before the display/action cap.
- `final_score`: local score after quality burden and health caps.
- `confidence_score`: strength of the available evidence.
- `report_mode`: `strong-evidence`, `partial-evidence`, or `structure-only`.
- `score_breakdown`: machine-readable contribution of each dimension.
- `risk_level`: static hints from command surfaces and credential-like bundled content.
- `action`: conservative human-review recommendation.

`verdict` is only a final-score band. Use `action` and `action_advice` for decisions because risk, confidence, protected capabilities, community signals, and quality burden can make the action stricter than the score band.

### Example Output

| Skill | Score | Action | Why |
| --- | ---: | --- | --- |
| `gmail` | 9.6 | `keep` | recent use, unique API capability |
| `frontend-skill@user` | 4.8 | `merge-or-review` | overlaps with a plugin copy |
| `old-tone-helper` | 2.8 | `delete` | no recent use, high overlap, no ablation gain |
| `bloated-helper` | 5.2 | `review-burden` | high activation, little impact, heavy references/assets |
| `shell-installer` | 6.4 | `quarantine-review` | useful, but has high-risk execution patterns |

Every run prints a short natural-language usefulness report. Its opening paragraph includes the number of audited skills and the total character count plus approximate token count of their loaded entry descriptions. When `--markdown-out` is provided, the same run writes the full score tables and evidence to Markdown. The short report does not expose internal action codes, report modes, risk flags, or tables. JSON output remains optional and is intended for raw evidence or automation. An ablation plan is written only when `--ablation-plan-out` is provided.

## Ablation

The default plan starts with 3 cases, expands to 5, caps at 10, and compares against a 10-case full protocol. Only selected `general` skills should be replayed. API and tool skills stay on the protected-capability branch.

Unknown verdict-only cases are ignored. Cases without `same`, `better`, or `worse` remain usable only when complete skill-on and skill-off pass/score fields allow the result to be inferred.

See `codex-skill/references/ablation-protocol.md` for the normalized replay contract and `codex-skill/references/scoring-rubric.md` for thresholds.

## Safety Boundaries

- Never delete or quarantine automatically.
- Never remove a skill from structure-only evidence.
- Keep history, usage, and raw JSON local unless the user explicitly approves sharing.
- Treat static risk as review evidence, not proof of safety or maliciousness.
- Missing environment variables describe only the current audit process.

## 中文说明

这个 skill 用来审计已经安装的 agent skills。它会汇总每个 skill 的使用情况、功能重复、消融收益、上下文成本、reference/assets 负担、脚本维护负担、静态风险提示和证据置信度，并给出 `keep / review / merge-delete / quarantine-review` 等人工复核建议。

推荐先接入真实 usage 数据，再生成 `--ablation-plan-out`，只对候选 `general` skill 做少量 pairwise 消融。只有历史对话时也能运行，但报告会标为较低置信度。该工具不会自动删除或隔离 skill；结构扫描、风险提示和建议动作都需要人工判断。
