# Aliang AI Skills

Open-source Codex Skills extracted from real Chinese creator and knowledge-work
flows. Each Skill has an explicit scope, a verification step, and boundaries
for actions that could affect accounts, content, or private data.

## Included Skills

### create-publish-chatcut-video-cn

Create or continue an editable Chinese short-form video in ChatCut. The
workflow covers script shaping, narration, Motion Graphics, captions, visual
and audio checks, export, and only then an explicitly authorized Douyin or
Xiaohongshu publishing step.

Use it for:

- Continuing an existing ChatCut project without regenerating assets.
- Producing a 9:16 Chinese talking-head or course-style Motion Graphics video.
- Exporting a verified local MP4.
- Publishing only after the current request explicitly authorizes it.

Prerequisites:

- ChatCut and its Codex plugin are installed and signed in.
- The target platform account is signed in only when publishing is requested.
- ffprobe or macOS mdls is available for export preflight.

### organize-obsidian-memory

Turn Markdown material in an Obsidian inbox into source-linked candidate memory
notes. It uses a candidate-only workflow: every generated note stays
reviewable, retains its source files, and never becomes active memory without
human approval.

Use it for:

- Organizing an Obsidian inbox of notes, chat exports, research fragments, and
  ideas.
- Creating or deduplicating candidate memories with evidence and uncertainty.
- Building a candidate index and validating a vault's memory contract.

It does not read arbitrary folders, rewrite raw source material, or retain
credentials, customer data, or unnecessary private chat content.

## Install

Clone the repository, then copy the Skill folders into Codex's user Skill
directory:

~~~
git clone https://github.com/xxxxllxx/aliang-ai-skills.git
mkdir -p "$HOME/.agents/skills"
cp -R aliang-ai-skills/skills/create-publish-chatcut-video-cn "$HOME/.agents/skills/"
cp -R aliang-ai-skills/skills/organize-obsidian-memory "$HOME/.agents/skills/"
~~~

Restart Codex if the Skills do not appear immediately. Invoke them explicitly:

~~~
$create-publish-chatcut-video-cn
$organize-obsidian-memory
~~~

## Demo Vault

The fully synthetic example at
examples/obsidian-evidence-memory-demo/ shows the candidate-only Obsidian
contract, including a raw note, a source-linked candidate, policies, template,
index builder, and validator.

Run its checks from the demo vault root:

~~~
python3 scripts/validate_vault.py
python3 scripts/build_indexes.py
~~~

## Local Verification

Before publishing a release, run:

~~~
python3 scripts/check_public_release.py
git diff --check
git status --short
~~~

The release check looks for missing public artifacts, unfinished placeholders,
obvious local paths, and common secret patterns. It is a guardrail, not a
substitute for manually reviewing the diff.

## Continuous Validation

GitHub Actions runs the public-release check and validates the synthetic
Obsidian vault on every push and pull request. The generated demo index must
remain reproducible, so a workflow fails if rebuilding it changes a tracked
file.

## Privacy and Safety

Do not commit account cookies, API keys, private conversations, client
materials, source media, or local computer paths. Do not treat an AI summary as
evidence. Do not publish a video, update an account, or promote a memory state
without the user's current authorization.

## Contributions

See [CONTRIBUTING.md](CONTRIBUTING.md). Issues and pull requests are welcome
for reproducible examples, safer validation, and compatibility improvements.

## License

[MIT](LICENSE)
