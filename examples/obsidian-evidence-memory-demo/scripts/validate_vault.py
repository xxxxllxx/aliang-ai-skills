#!/usr/bin/env python3
"""Validate the candidate-only contract used by the synthetic demo vault."""

from __future__ import annotations

import re
import sys
from pathlib import Path


VAULT_ROOT = Path(__file__).resolve().parents[1]
REQUIRED_PATHS = (
    "00-收集箱/AI待整理",
    "00-收集箱/待确认/AI整理",
    "80-系统/AI自动整理规则.md",
    "80-系统/记忆库规范.md",
    "80-系统/记忆库去重与审核规则.md",
    "90-模板/AI候选记忆模板.md",
)
FRONTMATTER_PATTERN = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)


def frontmatter_value(frontmatter: str, key: str) -> str:
    match = re.search(rf"^{re.escape(key)}:\s*(.+)$", frontmatter, re.MULTILINE)
    return match.group(1).strip() if match else ""


def source_files(frontmatter: str) -> list[str]:
    match = re.search(r"^source_files:\s*\n((?:\s+- .+\n?)*)", frontmatter, re.MULTILINE)
    if not match:
        return []
    return [
        line.strip()[2:].strip()
        for line in match.group(1).splitlines()
        if line.strip().startswith("- ")
    ]


def validate_candidate(path: Path) -> list[str]:
    errors: list[str] = []
    content = path.read_text(encoding="utf-8")
    match = FRONTMATTER_PATTERN.match(content)
    if not match:
        return [f"{path}: missing frontmatter"]
    frontmatter = match.group(1)
    memory_id = frontmatter_value(frontmatter, "id")
    if not memory_id.startswith("mem-"):
        errors.append(f"{path}: id must start with mem-")
    if frontmatter_value(frontmatter, "status") != "candidate":
        errors.append(f"{path}: status must be candidate")
    if frontmatter_value(frontmatter, "confidence") != "needs_review":
        errors.append(f"{path}: confidence must be needs_review")
    sources = source_files(frontmatter)
    if not sources:
        errors.append(f"{path}: source_files is required")
    for source in sources:
        if not (VAULT_ROOT / source).is_file():
            errors.append(f"{path}: missing source file {source}")
    for heading in (
        "## Claim",
        "## Direct evidence",
        "## Inference or uncertainty",
        "## Proposed destination",
        "## Review action",
    ):
        if heading not in content:
            errors.append(f"{path}: missing section {heading}")
    return errors


def main() -> None:
    errors: list[str] = []
    for relative_path in REQUIRED_PATHS:
        if not (VAULT_ROOT / relative_path).exists():
            errors.append(f"Missing required path: {relative_path}")
    candidate_dir = VAULT_ROOT / "00-收集箱" / "待确认" / "AI整理"
    candidates = sorted(candidate_dir.glob("*.md")) if candidate_dir.exists() else []
    for candidate in candidates:
        errors.extend(validate_candidate(candidate))
    if errors:
        print("\n".join(errors), file=sys.stderr)
        raise SystemExit(1)
    print(f"Validated {len(candidates)} candidate note(s) at {VAULT_ROOT}")


if __name__ == "__main__":
    main()
