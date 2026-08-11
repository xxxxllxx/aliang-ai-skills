# Pre-release checklist

Run these checks from the repository root before any push or release:

~~~
python3 scripts/check_public_release.py
python3 examples/obsidian-evidence-memory-demo/scripts/validate_vault.py
python3 examples/obsidian-evidence-memory-demo/scripts/build_indexes.py
git diff --check
git status --short
~~~

Review the diff manually before publishing:

- No real Obsidian vault, chats, customers, account data, keys, cookies, or
  local computer paths appear in the repository.
- The example vault contains only fabricated content.
- Candidate notes remain candidate with confidence: needs_review.
- Run a compatible Skill validator against skills/organize-obsidian-memory when
  one is available in the local Codex environment.
- The root README describes inputs, outputs, limits, and installation.
- The validation workflow covers the public-release check and synthetic demo.
- The release description names real changes and does not claim usage, stars,
  security review, or compatibility that has not been verified.

Suggested first release: v0.2.0, with the existing Chinese short-video Skill
and the new evidence-first Obsidian memory Skill.
