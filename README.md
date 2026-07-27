# skill-usefulness-audit

[![Release](https://img.shields.io/github/v/release/gongyu0918-debug/skill-usefulness-audit)](https://github.com/gongyu0918-debug/skill-usefulness-audit/releases/latest)
[![ClawHub](https://img.shields.io/badge/ClawHub-skill--usefulness--audit-f97316)](https://clawhub.ai/gongyu0918-debug/skills/skill-usefulness-audit)
[![SkillHub](https://img.shields.io/badge/SkillHub-skill--usefulness--audit-2563eb)](https://skillhub.cn/skills/skill-usefulness-audit)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)

An installed skill should earn the context and maintenance it consumes.

Skill Usefulness Audit shows which agent skills are used, which ones overlap, and which ones may no longer be worth keeping. It starts with a short natural-language report and can save the full evidence as Markdown.

## What it checks

- Recent and lifetime usage, with transcript mentions treated as weak evidence.
- Functional overlap and duplicate installs.
- Side-by-side results with and without an eligible general skill.
- Context cost, bundle size, maintenance burden, and broken resources.
- Confidence and missing evidence behind every recommendation.

The audit never changes installed skills. Cleanup actions remain recommendations for manual review.

## Install

| Host | Route |
| --- | --- |
| OpenClaw | `openclaw skills install @gongyu0918-debug/skill-usefulness-audit` |
| Codex | Copy `codex-skill/` into your Codex skills directory. |
| Hermes | Copy `codex-skill/` to `~/.hermes/skills/skill-usefulness-audit/`. |
| Claude Code | Copy `codex-skill/` to `~/.claude/skills/skill-usefulness-audit/`. |

The `skill/` directory is the generated OpenClaw package. The multi-agent source is in `codex-skill/`.

## Quick start

```bash
python codex-skill/scripts/skill_usefulness_audit.py audit \
  --skills-root ./skills \
  --markdown-out ./skill-audit-report.md
```

This prints the short report and writes the detailed evidence to `skill-audit-report.md`. Use `--report-language zh-CN` for Chinese or `--report-language en` for English.

A structure-only run is useful for inventory, but it is not enough to justify deletion. Add a `--usage-file` when real usage records are available. Ablation is reserved for selected general skills near a decision boundary; API and tool skills are not judged by pretending they are unavailable.

## Output

The first paragraph gives the number of audited skills and the estimated characters and tokens loaded from their entry descriptions. The rest explains, in plain language, what is commonly used, what needs more evidence, and what deserves a closer look.

The optional Markdown report contains scores, evidence gaps, overlap details, burden, and static risk notes. JSON is available for tools that need structured data.

## Repository

| Path | Contents |
| --- | --- |
| `codex-skill/` | Multi-agent runtime source |
| `skill/` | Generated OpenClaw package |
| `docs/` | Usage, maintenance, and review evidence |
| `scripts/` | Packaging and maintenance tools |
| `tests/` | Regression suite |

See the [usage guide](docs/usage.md), [maintainer guide](docs/maintainer-guide.md), [review archive](docs/reviews/README.md), and [changelog](CHANGELOG.md).

## License

The repository and `codex-skill/` use the [MIT License](LICENSE). The generated `skill/` package keeps its separate MIT-0 license.
