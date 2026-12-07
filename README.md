# skill-usefulness-audit

See which of your installed agent skills you actually use, how much context they quietly eat every turn, and which ones are worth trimming or dropping.

## What it does

Every installed skill loads its description into every conversation, whether you use it or not. This skill gives you a short, plain-language checkup:

- **Context cost** — how many always-on tokens your installed skills spend on every turn.
- **Real usage** — which skills actually ran in the last 30 / 90 days and when each was last used, read locally from your session history.
- **Cleanup advice** — overlapping skills, unused high-token skills, and broken files (dead links, Python syntax errors, or accidentally bundled secrets), without flagging specialized tools or APIs just because they run rarely.

## How to use

Add this skill to your agent, then ask:

> Audit my installed skills.

It is strictly read-only—it never deletes or edits any skill on its own.

## How it works

1. A lightweight, zero-dependency Python script gathers the objective facts locally: installed skills across your agents (including symlinks), their token sizes, basic file checks, and real activations from local session logs (ignoring system-prompt skill lists).
2. Your agent reads that summary and handles the judgment—spotting overlap across languages, separating specialized tools from plain-prompt skills, and replying with a concise recommendation in your language.
