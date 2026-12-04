# skill-usefulness-audit

Audit your installed agent skills to see what you actually use, how many always-on tokens they cost, and what can be trimmed or removed.

## What it does

- Measures the always-on entry token cost of your installed skills across hosts.
- Counts real recent usage (30-day / 90-day sessions and last-used date) from local session logs.
- Surfaces overlap, unused high-token skills, and basic hygiene issues (broken references, Python syntax errors, leaked secrets) in a short natural-language report.

## How to use

Install via AgentSkills CLI:

```bash
npx skills add gongyu0918-debug/skill-usefulness-audit
```

Or copy this repository into your agent's skills directory (`~/.agents/skills/`, `~/.claude/skills/`, `~/.codex/skills/`, `~/.openclaw/skills/`), then ask your agent:

> Audit my installed skills.

Standalone CLI (Python 3.10+, standard library only):

```bash
python3 scripts/audit.py
```

## How it works

1. **`scripts/audit.py`** scans installed skill roots across hosts (following symlinks and deduplicating by realpath), counts entry/body/reference tokens, runs basic hygiene checks, and scans local JSONL session logs (Antigravity, Claude Code, Codex, OpenClaw, Hermes) read-only for actual `SKILL.md` loads and explicit skill invocations while ignoring system-prompt skill lists.
2. **`SKILL.md`** hands that structured data to your agent, which handles semantic overlap across languages, distinguishes tool/API capabilities from pure-prompt skills, and delivers a concise natural-language recommendation.
