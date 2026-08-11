# Contributing

Contributions should make a real Codex workflow more reusable, safer, or
easier to verify.

## Before opening a pull request

1. Keep each Skill narrowly scoped and give its `SKILL.md` a clear trigger.
2. Add or update a synthetic example when a workflow writes files or changes
   user state.
3. Preserve explicit confirmation for publishing, account changes, deletion,
   or memory promotion.
4. Do not commit customer materials, private conversations, credentials,
   cookies, local paths, or source media.
5. Run the repository checks:

~~~
python3 scripts/check_public_release.py
python3 examples/obsidian-evidence-memory-demo/scripts/validate_vault.py
python3 examples/obsidian-evidence-memory-demo/scripts/build_indexes.py
git diff --check
~~~

## Pull request notes

Explain the user problem, the files changed, and the evidence used to verify
the behavior. Do not claim platform compatibility, production usage, security
coverage, or outcomes that you have not verified.
