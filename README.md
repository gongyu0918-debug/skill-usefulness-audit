# skill-usefulness-audit

Your agent has too many skills. This shows which ones still earn their place.

[![Release](https://img.shields.io/github/v/release/gongyu0918-debug/skill-usefulness-audit)](https://github.com/gongyu0918-debug/skill-usefulness-audit/releases/latest)
[![Validate Bundle](https://github.com/gongyu0918-debug/skill-usefulness-audit/actions/workflows/validate-bundle.yml/badge.svg)](https://github.com/gongyu0918-debug/skill-usefulness-audit/actions/workflows/validate-bundle.yml)
[![ClawHub](https://img.shields.io/badge/ClawHub-skill--usefulness--audit-f97316)](https://clawhub.ai/gongyu0918-debug/skills/skill-usefulness-audit)

`skill-usefulness-audit` inventories installed agent skills and reports whether they are actually being used. It prints a short natural-language result and can save the full Markdown evidence with usage, overlap, ablation impact, context cost, bundle hygiene, confidence, and optional community signals.

It never deletes or quarantines skills. Actions such as `delete`, `merge-delete`, and `quarantine-review` are recommendations for manual review.

## Install

| Host | Route |
| --- | --- |
| OpenClaw | `openclaw skills install @gongyu0918-debug/skill-usefulness-audit` |
| Codex | Copy `codex-skill/` into a Codex skills directory or run the bundled script from this repository. |
| Hermes | Copy `codex-skill/` to `~/.hermes/skills/skill-usefulness-audit/`. |
| Claude Code | Copy `codex-skill/` to `~/.claude/skills/skill-usefulness-audit/`. |

The ClawHub package in `skill/` is OpenClaw-only. The multi-agent source of truth is `codex-skill/`.

## Safe First Run

Start with a structure-only inventory:

```bash
python codex-skill/scripts/skill_usefulness_audit.py audit \
  --markdown-out skill-audit-report.md
```

Do not delete skills based only on a structure-only report. Add real `--usage-file` evidence before cleanup decisions, then use ablation only for selected `general` skills near a decision boundary.

This single run prints a short natural-language result and writes the detailed evidence to `skill-audit-report.md`. The opening paragraph reports the loaded skill entry descriptions in characters and approximate tokens. Raw JSON is not produced by this first run. Use `--report-language zh-CN` for Chinese output and `--report-language en` for English.

## What The Report Covers

- Recent and lifetime usage, with transcript mentions kept as weak evidence.
- Functional overlap and duplicate-install identity.
- Skill-on versus skill-off impact for eligible general skills.
- Description, reference, asset, script, and maintenance burden.
- Static execution and credential-like content hints.
- Confidence, missing evidence, community prior, and conservative actions.

Static checks are lint-style evidence, not a security proof. History and usage files may contain sensitive conversations, local paths, project names, and customer data. Keep them local and redact secrets before sharing reports. Missing env means not configured in the current audit process, not proof that the skill is broken in every host.

## Borrowed Idea Gate

Change one borrowed idea at a time. Record its source, expected benefit, baseline command, ablation command, and rollback condition. Keep the change only when the same fixture improves without making unrelated skills stricter.

This tool does not automatically replay historical conversations. It creates an ablation plan and reads normalized result files that you provide. The standard output is already the short chat result; do not expand it back into the full evidence report. Do not paste raw JSON unless the user asks for it.

## Repository Layout

| Path | Purpose |
| --- | --- |
| `codex-skill/` | Multi-agent runtime source. |
| `skill/` | Generated OpenClaw/ClawHub bundle. |
| `scripts/` | Bundle synchronization and maintenance helpers. |
| `tests/` | Regression and compatibility suite. |
| `docs/` | Detailed usage, maintenance, and historical review evidence. |

Historical review packets live under [`docs/reviews/`](docs/reviews/). They are evidence, not runtime inputs.

## Documentation

- [Usage and report reference](docs/usage.md)
- [Maintainer and release guide](docs/maintainer-guide.md)
- [Historical review evidence](docs/reviews/README.md)
- [Changelog](CHANGELOG.md)

## License

The GitHub repository and `codex-skill/` multi-agent edition use the [MIT License](LICENSE). The generated `skill/` ClawHub/OpenClaw package remains under MIT-0; its license is maintained separately by the bundle sync process.

## Development Smoke

```bash
python scripts/sync_bundle.py
git diff --exit-code -- skill/
python -B -m unittest discover -s tests -v
python -B codex-skill/scripts/skill_usefulness_audit.py audit --skills-root codex-skill
python -B codex-skill/scripts/skill_usefulness_audit.py audit --skills-root skill
```
