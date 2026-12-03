---
name: coding-guide
description: Apply accumulated personal engineering rules when writing, changing, or reviewing code. Capture and maintain lessons from the current conversation when the user requests learn, rule updates, or lesson capture. Shared by local Claude Code and Codex.
---

# Coding Guide

Improve coding decisions with one maintained rule library. Follow the current user request and project conventions without expanding the task or its permissions. Conversational replies may follow the user's language.

## Repository language

All repository content must be in English, regardless of the input language. This includes instructions, rules, titles, examples, source summaries, comments, metadata, filenames, and commit messages. Translate or paraphrase non-English input into English before saving it. Never copy Chinese text, original quotations, or raw dialogue into the repository. This requirement also applies to future rule additions and edits.

Before completing a repository update, run `python3 scripts/check_language.py` from the skill root and review the changed prose for English. The script detects Chinese characters and common Chinese punctuation; it cannot prove that all prose is English.

## Choose a mode

- **Code** (default): Read the [rule library](references/rules.md), then follow the coding workflow below.
- **Capture or maintain**: When the user explicitly requests `learn`, capture, revision, merging, or removal of rules, read the [learning workflow](references/learn.md) and the latest rule library first. Input may be in any language; saved content must be English.
- Discussing a rule or saying "this approach is useful" does not authorize a repository update.
- On first use, when locating source files, or when host capabilities are limited, read [host adapters](references/hosts.md). Text such as `learn` after the skill name is interpreted by this skill, not a built-in platform subcommand.

## Coding workflow

1. Use the task, project conventions, and existing implementation to select applicable rules. Respect each rule's conditions and exceptions; leave unrelated rules out of the task.
2. Apply relevant rules before making the associated design or implementation decision. If a rule lacks a required assumption or conflicts with the current task, explain the difference and follow the current requirements without silently changing the rule library.
3. Choose validation based on observable outcomes and change risk. Reuse project checks; add tests only when they meaningfully verify a specific behavior or risk.
4. Report the result, completed validation, and actual limitations. Mention rule IDs only when they affected an important decision; do not recite the library.

When the library is empty, complete the coding task normally without inventing accumulated lessons. A skill's automatic selection is not an enforcement mechanism; mandatory mechanical constraints belong in appropriate project checks.

## Persistence and portability

A lesson persists through a file update, not through model training or shared chat memory. Do not assume access to other conversations. Request the relevant excerpt or summary when evidence is missing. Long conversations may retain older instructions; reread files when refreshing or maintaining this skill.

Keep shared workflows independent of host-specific tools, placeholders, and interface metadata. `agents/openai.yaml` provides optional Codex interface metadata only.
