---
name: coding-guide
description: Apply personal engineering and writing rules to code, tickets, and project documentation, including design documents and general project documents, even when no code changes are requested. Use rule to maintain the rule library, global to maintain shared personal startup instructions, and learn as an alias for rule. Shared by local Claude Code and Codex.
---

# Coding Guide

Improve engineering work with one maintained rule library. Use it when implementing, modifying, or reviewing code and when drafting, creating, updating, or reviewing tickets and project documentation, including design documents and general project documents. Ticket and document tasks must use this skill even when no code changes are requested. Follow the current user request and project conventions without expanding the task or its permissions. Conversational replies may follow the user's language.

## Repository language

All repository content must be in English, regardless of the input language. This includes instructions, rules, titles, examples, source summaries, comments, metadata, filenames, and commit messages. Translate or paraphrase non-English input into English before saving it. Never copy Chinese text, original quotations, or raw dialogue into the repository. This requirement also applies to future rule additions and edits.

Before completing a repository update, run `python3 scripts/check_language.py` from the skill root and review the changed prose for English. The script detects Chinese characters and common Chinese punctuation; it cannot prove that all prose is English.

## Choose a mode

- **Work** (default): Read the [rule library](references/rules.md), then follow the task workflow below for code, tickets, or project documentation. Do not require a `rule` or `global` command to apply existing rules to normal work.
- **`rule`**: Maintain [references/rules.md](references/rules.md) using the [rule workflow](references/learn.md). Support adding, revising, merging, and removing rules. Bare `rule`, `rule list`, and `rule show` list active rules without writing. For `rule show CG-001`, show that rule and its status. Explain when an ID does not exist; never create it as a side effect of viewing.
- **`global`**: Maintain shared personal startup instructions using the [global workflow](references/global.md). Bare `global`, `global list`, and `global show` display the current instructions and shared-entry status without writing.
- **`learn`**: Backward-compatible alias for `rule`, with the same destination, deduplication, IDs, and permission boundaries. A bare `learn` lists rules, just like a bare `rule`.
- Natural-language requests explicitly targeting personal startup instructions use the global workflow; requests to capture coding lessons use the rule workflow. Clarify an ambiguous destination rather than writing to both.
- Discussing a rule or saying "this approach is useful" does not authorize a repository update.
- On first use, when locating source files, or when host capabilities are limited, read [host adapters](references/hosts.md). `rule`, `global`, and `learn` are input interpreted by this skill, not built-in platform subcommands or separate skills. Treat them as modes when used as the leading command argument or explicitly requested, not merely because the word appears in a coding task.

For example, `/coding-guide rule capture the retry lesson` edits the rule library, while `/coding-guide global add a requirement to report validation results` edits personal startup instructions. In Codex, use `$coding-guide` with the same arguments. These examples do not authorize any edit themselves. Accept requests in any language and save all maintained content in English. Do not maintain project instruction files through either mode.

## Default commit and push

The user has authorized committing and pushing coding-guide maintenance updates by default after validation. Apply this to `rule`, its `learn` alias, `global`, and explicitly requested maintenance of this skill. Do not ask for redundant publication confirmation. Follow the [Git workflow](references/learn.md#git-and-permissions), including its destination and unrelated-change checks. A request for a draft, local-only changes, or no commit/push overrides this default. Read-only requests and no-op updates do not create commits or trigger unrelated pushes. This authorization does not extend to ordinary coding tasks in business repositories.

Both the [coding rule library](references/rules.md) and [personal startup instructions](guidance/global.md) live in this repository and follow the same default commit-and-push workflow. The local Codex and Claude startup entries are symlinks to the shared repository source; preserve them when updating global guidance. Do not add unrelated home-directory files to Git.

## Task workflow

1. Identify the requested artifact: code, ticket, design document, or other project document. Read the latest rule library and select applicable rules using the task, project conventions, source material, and existing implementation where relevant. Respect each rule's conditions and exceptions; leave unrelated rules out of the task.
2. Apply relevant rules before drafting, creating, or changing the artifact. Ticket-writing rules apply to ticket-only work, and document-writing rules apply to document-only work. Keep their scopes distinct: do not put a design-document section set into a ticket or impose a design-only template on every general project document. Follow the user's selected template and the applicable rule's exceptions. If a rule lacks a required assumption or conflicts with the current task, explain the difference and follow the current requirements without silently changing the rule library.
3. Choose validation appropriate to the artifact. For code, use observable outcomes and change risk, reuse project checks, and add tests only when they meaningfully verify behavior or risk. For tickets and documents, check applicable writing rules, scope, required sections, evidence, and unresolved facts. Do not run implementation prerequisites or code tests merely to draft a ticket or document, and do not claim proposed work is implemented or verified.
4. Report the result, completed validation, and actual limitations. Mention rule IDs only when they affected an important decision; do not recite the library. Publishing to an external ticket or document service still requires authorization from the user's actual task and the host's available tools; this skill's selection alone grants no such permission. The English-only repository requirement does not override the requested language of artifacts outside this repository.

When the library is empty, complete the requested task normally without inventing accumulated lessons. A skill's automatic selection is not an enforcement mechanism; mandatory mechanical constraints belong in appropriate project checks.

## Persistence and portability

A lesson persists through a file update, not through model training or shared chat memory. Do not assume access to other conversations. Request the relevant excerpt or summary when evidence is missing. Long conversations may retain older instructions; reread files when refreshing or maintaining this skill.

Keep shared workflows independent of host-specific tools, placeholders, and interface metadata. `agents/openai.yaml` provides optional Codex interface metadata only.
