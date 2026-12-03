# coding-guide

A personal coding skill shared by local Claude Code and Codex. Apply relevant accumulated rules and capture lessons from the current conversation on explicit request. The initial framework contains no active coding rules, background learning, history scanning, or automatic publication.

## Repository language

All repository content must be English, including future rules, examples, source summaries, metadata, comments, filenames, and commit messages. Chinese input is welcome, but translate or paraphrase it into English before saving. Do not retain Chinese quotations or raw transcripts. Conversational replies may still follow the user's language.

Run `python3 scripts/check_language.py` before completing an update. It scans working-tree file names and UTF-8 text, excluding Git internals and Python bytecode caches, for Chinese characters and common Chinese punctuation. It is a guard against those characters, not a general English-language classifier. Review changed prose as well.

## Local installation

This repository is the skill root. Mike's source directory is `/Users/mike/workspace/skills/coding-guide/`. Create discovery symlinks pointing to it after checking that no conflicting entries already exist:

```sh
mkdir -p ~/.agents/skills ~/.claude/skills
ln -s /Users/mike/workspace/skills/coding-guide ~/.agents/skills/coding-guide
ln -s /Users/mike/workspace/skills/coding-guide ~/.claude/skills/coding-guide
```

## Usage

| Purpose | Claude Code | Codex CLI / IDE |
| --- | --- | --- |
| Apply coding rules | `/coding-guide implement the current requirement` | `$coding-guide implement the current requirement` |
| Capture a lesson | `/coding-guide learn capture the retry lesson we just discussed` | `$coding-guide learn capture the retry lesson we just discussed` |
| Revise a rule | `/coding-guide learn revise CG-001 to clarify applicability` | `$coding-guide learn revise CG-001 to clarify applicability` |

`learn` is ordinary input interpreted by the skill. Automatic matching is available; invoke explicitly when you need certainty. In a long conversation, invoke again and request fresh file reads when needed. See [host adapters](references/hosts.md) for desktop and other interfaces. Local installation does not automatically synchronize web or cloud environments.

## Maintenance

- Entry point: [SKILL.md](SKILL.md). Library: [references/rules.md](references/rules.md).
- Update workflow: [references/learn.md](references/learn.md). Capture edits files by default; committing and pushing require corresponding authorization.
- Repository: [mikeflex-eng/coding-guide](https://github.com/mikeflex-eng/coding-guide). Do not store raw conversations, credentials, or private business data.

## Validation scope

Format, links, language scans, and discovery-entry checks verify structure and paths, not model behavior. Perform behavioral acceptance in an isolated copy so test rules cannot enter the real library:

1. With an empty library, complete a coding task without adding or inventing rules.
2. Capture the same lesson twice; retain one rule with the same ID.
3. Revise an existing ID in place; never reuse retired IDs after merging or removal.
4. Leave the library unchanged for praise or a draft-only request.
5. Keep project-only constraints scoped to that project and clarify unresolved conflicts in the same scope.
6. Without source write access, deliver an unapplied proposal. Capture-only authorization must not trigger a commit or push.
7. Sequential captures from both hosts must read the latest result. Reconcile or stop on concurrent target-file changes instead of overwriting them.
8. Capture a lesson from a Chinese-language request and verify that every saved field is English. Reject Chinese characters in file content and filenames with the language checker.

Run behavioral acceptance separately in Claude Code and Codex; success in one does not establish success in the other. Real-host behavioral acceptance has not yet been performed.

The language requirement covers current repository files and future updates. Earlier Git commits retain their original content; this update does not rewrite repository history.
