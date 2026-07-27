# Project Maintenance Notes

## Release Split

- License the GitHub repository and `codex-skill/` multi-agent edition under MIT. Keep the generated ClawHub/OpenClaw package in `skill/` under MIT-0 using `scripts/templates/clawhub/LICENSE`; do not let bundle sync overwrite this split.
- Keep the GitHub repository as the full multi-agent edition. The root README and `codex-skill/` may document Codex, OpenClaw, Hermes, Claude Code, and other host-specific metadata when supported.
- Keep the ClawHub bundle in `skill/` as the OpenClaw-only edition. Do not include Hermes, Claude Code, Codex install routes, host-compatibility sections, or other-agent metadata in the ClawHub package.
- Keep runtime `SKILL.md` files free of store copy, install and publish commands, release checks, test commands, cross-host redirects, and packaging disclaimers. Put public purpose and install routes in `README.md`; keep maintenance and release procedures in this file or `docs/maintainer-guide.md`.
- Keep the GitHub README concise, user-facing, and English. Keep the SkillHub.cn entry body and description in natural Chinese; leaf references may remain English.
- Do not remove the skill's usage instructions, bilingual explanation, scoring notes, or user-facing description copy just to make the ClawHub package shorter. Only remove or rewrite other-agent entry points from the ClawHub bundle.
- Avoid adding literal destructive-command rule lists to the bundled references or OpenClaw package when the same goal can be handled with lighter structural checks. This reduces unnecessary platform moderation risk.

## Sync And Publish

- Edit source files in `codex-skill/`, then run `python scripts\sync_bundle.py` to regenerate the OpenClaw bundle in `skill/`.
- Before publishing, verify that `skill/` contains only OpenClaw-facing metadata and routes, and that tests pass.
- Publish ClawHub from the generated `skill/` directory only:

```powershell
$version = Get-Content .\VERSION -Raw
$version = $version.Trim()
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

- After publishing, inspect the package and confirm the latest version, moderation status, three individual topics, all five individual tags (`latest`, `audit`, `skills`, `ablation`, `openclaw`), and local-versus-remote file hashes.
- Keep SkillHub packaging on `skillhub-<version>-package-filter`; merge the validated `main` release into that branch, run `scripts\sync_skillhub_bundle.py`, validate the generated `dist\skillhub\skill-usefulness-audit` directory, then publish that directory only.
- Keep skills.sh packaging on `skills-sh-<version>-package`; merge the validated `main` release into that branch, run `scripts\sync_skills_sh_bundle.py`, and validate the `skills/` collection root locally and through the GitHub direct path.

## 0.3.13 Modification Chain

- Starting baseline: GitHub/ClawHub/SkillHub `0.3.12`, local and remote `main` at `9aa2c09c38e0d368d18ec126bf91e67dbf97fe30`.
- Accepted scope: only reproduced classification, tokenization, fenced-container, script-suffix, credential, private-key, scoped-install, report-language, and report-context-summary issues.
- Baseline evidence: `python -B -m unittest discover -s tests -v` ran 116 tests successfully; source and bundle self-audits both returned `observe-30d`, score `3.9`, risk `none`, and expected `description-bloat`.
- Candidate evidence: the focused regression set ran 17 tests successfully; the full suite ran 124 tests successfully; source and bundle self-audits stayed aligned at the same score/action/risk baseline.
- A/B result: all seven reproduced 0.3.12 defects changed to the intended 0.3.13 result, and final review closed three candidate regressions covering how-to classification, two-space list-fence boundaries, and structured example credentials. Neighboring controls for real operational skills, real credentials, complete keys, header-only keys, top-level fences, prose-only risk wording, `.sh`, plain API classification, and internal `node.js` punctuation remained unchanged.
- Report behavior: agents pass `zh-CN` or `en` from the current user invocation; `auto` also accepts `SKILL_AUDIT_REPORT_LANGUAGE` or locale hints. Markdown starts with a natural-language Skill count and approximate per-turn description token load; JSON field names and scoring remain stable.
- Release gates: do not publish unless the release branch is only ahead of `origin/main` by this change, `git diff --check` passes, bundle sync is clean, all tests pass, and independent review finds no unresolved regression.

## 0.3.14 External Review Follow-up

- Review source: `skill-usefulness-audit 0.3.13 review报告.md`, assessed against GitHub `main` commit `7fa7339e538ba192a5710e48f58bacd353056a0c`.
- Accepted: document that only fenced code in `SKILL.md` is scanned as commands; extend the rubric contract test to every emitted verdict/action; restore `risk_quality.read_text` after wrapper scans with `try/finally`.
- Reproduced before fixing: the new rubric contract failed on undocumented values, and a patched wrapper call left `risk_quality.read_text` as a `MagicMock` after return.
- Rejected or deferred: shortening the routing description, glob-excluding every library module, broad God-module splits, full dependency injection, one-shot `import *` removal, host-profile conversion, and a main-branch all-package gate. These lacked a product regression or had a larger cross-package/API risk than the verified issue.
- Validation: the focused four-test set and the full 124-test suite passed; source and OpenClaw bundle self-audits remained `observe-30d`, score `3.9`, risk `none`, with expected `description-bloat`.
- Release target: publish the validated follow-up as `0.3.14` from `codex/release-0.3.14`, then align GitHub `main`, tag `v0.3.14`, GitHub Release, ClawHub latest, `skillhub-0.3.14-package-filter`, and `skills-sh-0.3.14-package` to that release lineage.

## Recent 0.3.x Review Baseline

- The `0.3.13` release starts from the aligned `0.3.12` baseline. After publication, GitHub `main`, tag `v0.3.13`, GitHub Release, ClawHub latest, SkillHub, and the two dedicated package branches must agree on the release version and source lineage.
- The 0.3.1-0.3.2 hardening round fixed subprocess double-counting, high-risk review retention, structure-only `insufficient-evidence`, opt-in ablation plans, prompt-bloat pressure, and Windows-friendly test temp directories.
- The 0.3.5-0.3.7 parser and compatibility rounds fixed CJK and kana/hangul identity preservation, no-PyYAML block-list and inline-list parsing, nested OpenClaw metadata, duplicate install visibility, broken/meaningless contract detection, and reference pollution checks.
- The 0.3.8 release fixed Hermes v0.17.0 install-scan false positives, nested inline-list fallback parity, trailing inline-list comma parity, and verified ClawHub install through an isolated `HERMES_HOME`.
- The 0.3.10 release fixed `.env`/`*.env` private-content detection, `SKILL.md` fenced-code risk scanning, and scoring-rubric drift.
- The 0.3.11 release clarified installed-skill risk wording, delete-candidate reasons, skipped-directory explanations, and zh-CN trigger labels without changing scoring fields.
- The 0.3.12 release fixed fenced-code risk-scan bypasses, executable-risk scanning in `assets/`/`config`, documentation-only tool/API over-protection, and private-key header-only false positives.
- When reviewing self-audit behavior, compare source and bundle paths: `python codex-skill\scripts\skill_usefulness_audit.py audit --skills-root codex-skill` and `--skills-root skill` should not diverge just because audit-definition support files are scanned from the other edition.
- Keep accepting only reproducible product bugs. Treat `description-bloat` as an expected self-audit signal unless it causes an actual routing regression.
