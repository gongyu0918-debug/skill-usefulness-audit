from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import sync_bundle


REPO_ROOT = Path(__file__).resolve().parents[1]
SOURCE_BUNDLE_DIR = REPO_ROOT / "skill"
DEFAULT_OUTPUT_DIR = REPO_ROOT / "dist" / "skillhub" / "skill-usefulness-audit"
SKILLHUB_IGNORED_FILES = ("__pycache__", "*.pyc", "LICENSE")

SKILLHUB_DISPLAY_NAME = "Skill Usefulness Audit"
SKILLHUB_SUMMARY_ZH = "审计已安装的 Agent Skills，结合使用记录、重叠度、维护负担、风险信号和可选消融证据，给出保留、收窄、合并或人工复核建议。"
SKILLHUB_DESCRIPTION_ZH = (
    "审计已装 Agent Skills：基于使用、重叠、负担、风险、消融/社区证据给复核建议；"
    "仅限审计、分析或盘点技能；排除代码审查、安全审计、人类技能评估。"
)
SKILLHUB_CHINESE_OVERVIEW = """## 中文说明

这个 Skill 用来盘点已安装的 Agent Skills，按使用记录、功能重叠、维护负担、风险信号，以及可选的消融和社区数据，给出保留、收窄、合并删除候选或人工风险复核建议。

它只生成报告，不会删除、隔离或改写技能。`delete`、`merge-delete`、`quarantine-review` 都只是人工复核建议。

适用场景：

- 清理 Codex、OpenClaw 或其他 Agent 的已安装技能库。
- 对比技能重叠、使用频率和维护负担。
- 检查描述过长、引用污染、脚本异常、重复安装、触发边界或私密文件残留。
- 结合使用记录、历史、消融和社区数据生成可复核报告。

不面向普通仓库代码审查、安全审计或人类技能评估；没有明确要求审计已安装技能时不应调用。

"""

DESCRIPTION_ALIGNMENT_CHECKS = (
    (
        "purpose",
        ("audit", "inventory"),
        ("审计", "盘点"),
    ),
    (
        "evidence",
        ("usage", "overlap", "burden", "risk", "ablation", "community"),
        ("使用", "重叠", "负担", "风险", "消融", "社区"),
    ),
    (
        "trigger",
        ("explicit", "review installed agent skills", "analyze installed skill usage", "structure-only skill inventory"),
        ("审计", "分析", "盘点", "技能"),
    ),
    (
        "exclusions",
        ("ordinary repository code review", "general security audit", "human skills"),
        ("代码审查", "安全审计", "技能评估"),
    ),
)


def assert_description_alignment(english_description: str, chinese_description: str) -> None:
    english_lower = english_description.lower()
    missing: list[str] = []
    for label, english_terms, chinese_terms in DESCRIPTION_ALIGNMENT_CHECKS:
        for term in english_terms:
            if term not in english_lower:
                missing.append(f"english:{label}:{term}")
        for term in chinese_terms:
            if term not in chinese_description:
                missing.append(f"chinese:{label}:{term}")
    if missing:
        raise ValueError("SkillHub description drift: " + ", ".join(missing))


def skillhub_frontmatter(source_text: str) -> str:
    source_frontmatter, body = sync_bundle.parse_frontmatter(source_text)
    english_description = " ".join(str(source_frontmatter.get("description", "") or "").split())
    assert_description_alignment(english_description, SKILLHUB_DESCRIPTION_ZH)

    output_frontmatter = dict(source_frontmatter)
    output_frontmatter["displayName"] = SKILLHUB_DISPLAY_NAME
    output_frontmatter["summary"] = SKILLHUB_SUMMARY_ZH
    output_frontmatter["description"] = SKILLHUB_DESCRIPTION_ZH
    output_frontmatter["license"] = str(output_frontmatter.get("license", "") or "MIT")
    rendered = sync_bundle.safe_dump_frontmatter(output_frontmatter)
    return "---\n" + rendered + "---\n" + inject_skillhub_chinese_overview(body)


def inject_skillhub_chinese_overview(body: str) -> str:
    if "## 中文说明" in body:
        return body
    lines = body.splitlines(keepends=True)
    if lines and lines[0].startswith("# "):
        return lines[0] + "\n" + SKILLHUB_CHINESE_OVERVIEW + "".join(lines[1:])
    return SKILLHUB_CHINESE_OVERVIEW + body


def assert_safe_output_path(output_dir: Path, source_dir: Path) -> None:
    repo = REPO_ROOT.resolve()
    output = output_dir.resolve()
    source = source_dir.resolve()
    if not source.is_dir():
        raise RuntimeError(f"source bundle directory does not exist: {source_dir}")
    if output == source or source in output.parents:
        raise RuntimeError(f"refusing to write SkillHub bundle inside source bundle: {output_dir}")
    if output != repo and repo not in output.parents:
        raise RuntimeError(f"refusing to write SkillHub bundle outside repository: {output_dir}")


def build_skillhub_bundle(source_dir: Path, output_dir: Path) -> None:
    assert_safe_output_path(output_dir, source_dir)
    source_skill = sync_bundle.read_text(source_dir / "SKILL.md")
    skillhub_skill = skillhub_frontmatter(source_skill)

    if output_dir.exists():
        shutil.rmtree(output_dir)
    shutil.copytree(source_dir, output_dir, ignore=shutil.ignore_patterns(*SKILLHUB_IGNORED_FILES))
    sync_bundle.normalize_text_tree(output_dir)
    sync_bundle.write_text(output_dir / "SKILL.md", skillhub_skill)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Build a SkillHub-only Chinese listing bundle.")
    parser.add_argument("--source", type=Path, default=SOURCE_BUNDLE_DIR, help="Synced ClawHub/OpenClaw bundle source.")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT_DIR, help="SkillHub bundle output directory.")
    parser.add_argument("--dry-run", action="store_true", help="Validate and preview without writing files.")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    source_dir = args.source.resolve()
    output_dir = args.output.resolve()
    assert_safe_output_path(output_dir, source_dir)
    source_skill = sync_bundle.read_text(source_dir / "SKILL.md")
    skillhub_skill = skillhub_frontmatter(source_skill)
    if args.dry_run:
        print(f"Would build SkillHub bundle {source_dir} -> {output_dir}")
        print(f"Would write SkillHub SKILL.md ({len(skillhub_skill)} chars)")
        return 0
    build_skillhub_bundle(source_dir, output_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
