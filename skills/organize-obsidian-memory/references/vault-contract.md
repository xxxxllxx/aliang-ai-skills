# Candidate Memory Vault Contract

Use this contract when the target vault has not documented its own equivalent
rules. A user-provided vault policy always takes priority.

## Directory boundary

- Raw input: 00-收集箱/AI待整理/
- Generated candidate notes: 00-收集箱/待确认/AI整理/
- Templates: 90-模板/
- Vault rules: 80-系统/

Read raw input only from the named inbox. Write generated notes only to the
candidate directory. Do not move, rename, delete, or rewrite raw source files.

## Candidate frontmatter

Every generated candidate note needs:

~~~
---
id: mem-YYYY-MM-DD-short-slug
title: Clear claim or decision title
status: candidate
confidence: needs_review
memory_type: preference
source_files:
  - 00-收集箱/AI待整理/source-file.md
created_at: YYYY-MM-DD
---
~~~

Use a meaningful memory_type such as preference, decision, project, person,
workflow, or lesson. Keep status as candidate unless the user explicitly
authorizes another state.

## Note body

Use these sections:

1. Claim: the concise proposed memory.
2. Direct evidence: what the source actually says.
3. Inference or uncertainty: what is not established.
4. Proposed destination: the active note or folder that may eventually own it.
5. Review action: what a person must confirm or reject.

Do not turn summaries, guesses, or assistant opinions into direct evidence.

## Validation contract

When the vault provides scripts, run its index builder and validator from the
vault root. The scripts must never auto-promote a candidate to active memory.
If the scripts are absent, report that limitation instead of inventing a
successful validation result.
