# Maintainer And Release Guide

## Source And Bundle

Edit `codex-skill/`, then regenerate `skill/`:

```powershell
python -B scripts\sync_bundle.py
git diff --check
git diff --exit-code -- skill\
python -B -m unittest discover -s tests -v
```

The ClawHub bundle must contain only OpenClaw-facing metadata and routes. Do not move `codex-skill/`, `skill/`, `tests/`, or `scripts/sync_bundle.py`; CI and release checks use those paths.

The GitHub repository and `codex-skill/` use MIT. The generated ClawHub package must keep MIT-0 from `scripts/templates/clawhub/LICENSE`; `scripts/sync_bundle.py` enforces this split on every sync.

## ClawHub Publish

Publish only from the generated `skill/` directory:

```powershell
$version = (Get-Content .\VERSION -Raw).Trim()
$sha = git rev-parse HEAD
$tag = "v$version"

clawhub --no-input skill publish .\skill `
  --owner gongyu0918-debug `
  --slug skill-usefulness-audit `
  --name skill-usefulness-audit `
  --version $version `
  --tags "latest,audit,skills,ablation,openclaw" `
  --topics "audit,ablation,agent-skills" `
  --source-repo gongyu0918-debug/skill-usefulness-audit `
  --source-commit $sha `
  --source-ref $tag `
  --source-path skill `
  --changelog "<short changelog>"
```

## Post-Publish Gate

Inspect the exact version and do not treat a successful upload as sufficient proof:

```powershell
clawhub inspect @gongyu0918-debug/skill-usefulness-audit `
  --version $version `
  --files `
  --json
```

Confirm all of the following:

- `latestVersion.version` and `tags.latest` equal `$version`.
- Individual `audit`, `skills`, `ablation`, and `openclaw` tags each equal `$version`; no combined tag replaces them.
- Topics are three individual values: `audit`, `ablation`, and `agent-skills`.
- Moderation and security results are reviewed.
- Every published file hash matches `skill/`; registry-generated files are identified separately.
- GitHub `main`, the release tag, GitHub Release, and package source commit share the intended lineage.

## Regression Matrix

Before release, run:

```powershell
python -B -m unittest discover -s tests -v
python -B codex-skill\scripts\skill_usefulness_audit.py audit --skills-root codex-skill
python -B codex-skill\scripts\skill_usefulness_audit.py audit --skills-root skill
python -B scripts\sync_bundle.py
git diff --exit-code -- skill\
git diff --check
```

The source and bundle self-audits should agree unless a documented host-specific transformation explains the difference.
