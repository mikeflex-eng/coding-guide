# coding-guide

A personal engineering skill shared by local Claude Code and Codex. Apply accumulated rules to code, tickets, and project documentation, including design documents and general project documents. Ticket-only and document-only requests use the skill even when no code changes are requested. Maintain the rule library with `rule` and shared personal startup instructions with `global`. Validated maintenance changes tracked in this repository are committed and pushed by default. No background learning or history scanning is included.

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
| Create a ticket using relevant rules | `/coding-guide create a ticket for this change` | `$coding-guide create a ticket for this change` |
| Write project documentation using relevant rules | `/coding-guide draft the project document` | `$coding-guide draft the project document` |
| View the rule library | `/coding-guide rule` | `$coding-guide rule` |
| Capture a lesson | `/coding-guide rule capture the retry lesson we just discussed` | `$coding-guide rule capture the retry lesson we just discussed` |
| Revise a rule | `/coding-guide rule update CG-001 to clarify applicability` | `$coding-guide rule update CG-001 to clarify applicability` |
| View personal startup instructions | `/coding-guide global` | `$coding-guide global` |
| Update personal startup instructions | `/coding-guide global add a requirement to report validation results` | `$coding-guide global add a requirement to report validation results` |

`rule` and `global` are ordinary mode arguments interpreted by the skill, not new platform commands. Bare modes display their current content without writing. Explicit additions, edits, merges, and removals update the selected destination. `learn` remains an alias for `rule`. Both modes accept Chinese requests but save English content. Creating these modes does not add any example rule or change personal startup instructions.

Automatic matching is available; invoke explicitly when you need certainty. In a long conversation, invoke again and request fresh file reads when needed. See [host adapters](references/hosts.md) for desktop and other interfaces. Local installation does not automatically synchronize web or cloud environments.

## Personal startup integration

The personal startup source is [guidance/global.md](guidance/global.md), tracked in this repository. Mike's local entries form this chain:

```text
~/.claude/CLAUDE.md -> ~/.codex/AGENTS.md -> /Users/mike/workspace/skills/coding-guide/guidance/global.md
```

Both hosts read the same English instructions to load coding-guide and its latest rules before code, ticket, or project-document work. Explicit skill invocation is not required by this personal guidance. Relevant writing rules apply even without code changes; design-only document structure is not automatically imposed on tickets or general documents. `global` edits the repository source while preserving both symlinks. Global guidance and the rule library are committed and pushed by default after validation. Project instruction files are outside both maintenance modes.

Use the existing personal startup arrangement rather than replacing entries blindly. On another machine, first inspect and merge any existing personal instructions, then link the personal startup entries to the confirmed repository source. The absolute skill paths inside global guidance describe Mike's installation and must be adjusted for a different location. Installing only the skill discovery links does not install personal startup instructions. Check actual loading separately in each host; filesystem links alone do not prove it.

## Maintenance

- Entry point: [SKILL.md](SKILL.md). Library: [references/rules.md](references/rules.md).
- Rule workflow: [references/learn.md](references/learn.md). Global workflow: [references/global.md](references/global.md). After validation, tracked maintenance updates are committed and pushed to the verified upstream by default, under the user's standing authorization. Drafts, read-only requests, no-op updates, and explicit local-only or no-push instructions do not publish changes. This default does not apply to business-project coding tasks.
- Global source: [guidance/global.md](guidance/global.md). Both global guidance and coding rules are versioned in this repository; local startup symlinks are installation entries rather than duplicate sources.
- Repository: [mikeflex-eng/coding-guide](https://github.com/mikeflex-eng/coding-guide). Do not store raw conversations, credentials, or private business data.

## Validation scope

Format, links, language scans, and discovery-entry checks verify structure and paths, not model behavior. Perform behavioral acceptance in an isolated copy so test rules cannot enter the real library:

1. With an empty library, complete a coding task without adding or inventing rules.
2. Capture the same lesson twice; retain one rule with the same ID.
3. Revise an existing ID in place; never reuse retired IDs after merging or removal.
4. Leave the library unchanged for praise or a draft-only request.
5. Keep project-only constraints scoped to that project and clarify unresolved conflicts in the same scope.
6. Without source write access, deliver an unapplied proposal. For a validated tracked update, commit and push by default; explicit local-only or no-push requests must override that default. Do not stage unrelated changes or create empty commits for read-only or no-op requests.
7. Sequential captures from both hosts must read the latest result. Reconcile or stop on concurrent target-file changes instead of overwriting them.
8. Capture a lesson from a Chinese-language request and verify that every saved field is English. Reject Chinese characters in file content and filenames with the language checker.
9. Bare `rule` and `global` display their separate destinations without writing; `learn` targets the same library as `rule`.
10. A `global` edit updates only guidance/global.md, retains unrelated instructions, and leaves both personal startup symlinks intact. Both hosts must read the updated source. Repeating it without new information produces no further change.
11. Report missing, divergent, or overriding startup entries without overwriting them. Without global write permission, deliver an unapplied proposal. Never edit a business project's instruction files through these modes.
12. A validated global update is committed and pushed just like a rule update. Failed publication reports the actual local commit and pending push; unrelated personal files and business work are never published under this standing preference.
13. A ticket-only request and a general project-document request each read the skill and rule library without requiring code changes. Apply relevant writing rules, preserve the distinction between ticket, design, and general-document formats, and do not execute implementation prerequisites merely to draft an artifact.

Run behavioral acceptance separately in Claude Code and Codex; success in one does not establish success in the other. Real-host behavioral acceptance has not yet been performed.

The language requirement covers current repository files and future updates. Earlier Git commits retain their original content; this update does not rewrite repository history.
