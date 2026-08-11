# Obsidian Evidence Memory Demo

This is a synthetic vault. It contains no real chats, people, customer data,
accounts, tokens, or private notes.

It demonstrates the contract used by the organize-obsidian-memory Skill:

1. Put raw Markdown material in 00-收集箱/AI待整理/.
2. Create source-linked candidate notes in 00-收集箱/待确认/AI整理/.
3. Keep every generated note at status: candidate and confidence: needs_review.
4. Validate the structure before a person reviews or promotes anything.

Run from this demo vault root:

~~~
python3 scripts/validate_vault.py
python3 scripts/build_indexes.py
~~~

The index builder only rewrites 80-系统/候选记忆索引.md. It does not modify
raw sources or change candidate status.
