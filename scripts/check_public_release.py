#!/usr/bin/env python3
"""Fail when the pre-release package is missing required files or obvious secrets."""

from __future__ import annotations

import re
import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
REQUIRED_FILES = (
    "README.md",
    "LICENSE",
    "CONTRIBUTING.md",
    ".github/workflows/validate.yml",
    "docs/PRE_RELEASE_CHECKLIST.md",
    "skills/create-publish-chatcut-video-cn/SKILL.md",
    "skills/organize-obsidian-memory/SKILL.md",
    "skills/organize-obsidian-memory/agents/openai.yaml",
    "skills/organize-obsidian-memory/references/vault-contract.md",
    "examples/obsidian-evidence-memory-demo/scripts/validate_vault.py",
    "examples/obsidian-evidence-memory-demo/scripts/build_indexes.py",
)
TEXT_SUFFIXES = {".md", ".py", ".yaml", ".yml", ".json", ".txt"}
SKIPPED_TEXT_FILES = {"scripts/check_public_release.py"}
SENSITIVE_PATTERNS = (
    re.compile(r"/Users/[^/\s]+"),
    re.compile(r"/home/[^/\s]+"),
    re.compile(r"sk-[A-Za-z0-9]{16,}"),
    re.compile(r"(?i)authorization:\s*bearer\s+\S+"),
    re.compile(r"(?i)cookie:\s*\S+"),
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    re.compile(r"(?i)(?:ghp_|github_pat_|xoxb-)[A-Za-z0-9_-]+"),
)


def text_files() -> list[Path]:
    return sorted(
        path
        for path in PROJECT_ROOT.rglob("*")
        if path.is_file()
        and ".git" not in path.parts
        and path.suffix.lower() in TEXT_SUFFIXES
        and path.relative_to(PROJECT_ROOT).as_posix() not in SKIPPED_TEXT_FILES
    )


def validate_skill_metadata(errors: list[str]) -> None:
    skill_path = PROJECT_ROOT / "skills/organize-obsidian-memory/SKILL.md"
    skill_text = skill_path.read_text(encoding="utf-8")
    frontmatter_match = re.match(r"\A---\n(.*?)\n---\n", skill_text, re.DOTALL)
    if not frontmatter_match:
        errors.append("organize-obsidian-memory: missing YAML frontmatter")
        return
    frontmatter = frontmatter_match.group(1)
    if not re.search(r"^name:\s*organize-obsidian-memory\s*$", frontmatter, re.MULTILINE):
        errors.append("organize-obsidian-memory: invalid name")
    description_match = re.search(r'^description:\s*"(.+)"\s*$', frontmatter, re.MULTILINE)
    if not description_match or len(description_match.group(1)) < 40:
        errors.append("organize-obsidian-memory: description is missing or too short")

    metadata_path = PROJECT_ROOT / "skills/organize-obsidian-memory/agents/openai.yaml"
    metadata_text = metadata_path.read_text(encoding="utf-8")
    for required_value in (
        "interface:",
        "display_name:",
        "short_description:",
        "default_prompt:",
        "$organize-obsidian-memory",
    ):
        if required_value not in metadata_text:
            errors.append(f"organize-obsidian-memory: missing metadata value {required_value}")


def main() -> None:
    errors: list[str] = []
    for relative_path in REQUIRED_FILES:
        if not (PROJECT_ROOT / relative_path).is_file():
            errors.append(f"Missing required file: {relative_path}")
    validate_skill_metadata(errors)
    for path in text_files():
        text = path.read_text(encoding="utf-8")
        if "TODO:" in text:
            errors.append(f"Unresolved TODO in {path.relative_to(PROJECT_ROOT)}")
        for pattern in SENSITIVE_PATTERNS:
            if pattern.search(text):
                errors.append(
                    f"Possible sensitive value in {path.relative_to(PROJECT_ROOT)}: {pattern.pattern}"
                )
    if errors:
        print("\n".join(errors), file=sys.stderr)
        raise SystemExit(1)
    print(f"Public-release checks passed for {PROJECT_ROOT}")


if __name__ == "__main__":
    main()
