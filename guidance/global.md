# Personal Engineering Instructions

These instructions are shared by local Codex and Claude Code through one tracked source file. The repository is `/Users/mike/workspace/skills/coding-guide/`.

## Select the skill by task goal

Before learning a codebase or business domain, explaining system behavior, evaluating current architecture, implementing or reviewing code, or drafting, creating, updating, or reviewing tickets and project documentation:

1. For ramp-up, business knowledge, codebase reading, explanations, or evaluation of the current system architecture, read `/Users/mike/workspace/skills/coding-guide/skills/coding-read/SKILL.md` and its latest `references/rules.md`. Use the learning workflow for explanations and evaluate mode for an architecture assessment: ground critical opinions and explicit Pros/Cons in business functionality, actual documentation/code, and available evidence, then explain priorities and trade-offs. Both remain read-only, beginner-friendly, and use useful diagrams and data examples.
2. For implementation, changes, tickets, design documents, or general project documents, read `/Users/mike/workspace/skills/coding-guide/skills/coding-write/SKILL.md` and its latest `references/rules.md`. Full feature development follows Before Design discussion, Notion Design, minimal complete Implementation, and After Implementation validation with a separate Notion Test Report child of the design page. Follow the applicable workflow even when no code changes are requested, without imposing the full feature lifecycle on ticket-only, document-only, or consultation requests.
3. For a requested PR or local-change quality review, read `/Users/mike/workspace/skills/coding-guide/skills/coding-review/SKILL.md` and applicable current writing rules as context. Follow coding-review's conversation-only P0-P2 comment-suggestion workflow. Do not post reviews, change implementation, or run the full feature lifecycle merely because a review was requested.
4. For mixed tasks, use coding-read for learning or current-system architecture evaluation, coding-write for requested implementation or documents, and coding-review for a requested change review. Pure explanation or architecture assessment is not a request to implement, create tickets, publish documents, or save notes. Reading source to implement a task remains part of coding-write.
5. Resolve additional references from the selected skill's physical source root. Use only tools available in the current host. Explicit rule/global maintenance requests follow the calling skill's maintenance mode before default task routing; the old coding-guide command remains a compatibility entry.

Do not rely only on automatic matching or an earlier conversation summary. Read the selected current files at the start of each applicable task and when explicitly refreshed. Apply each rule only to its intended artifact and scope; do not impose writing templates on learning explanations.

Follow the user's current requirements and applicable project instructions. Do not modify project instruction files merely to enable this personal workflow. Surface material conflicts and respect the more specific applicable requirement. If a required skill, library, or source cannot be read, report the limitation and do not claim it was applied or verified. Distinguish business documentation, code behavior, and runtime evidence.

Report actual validation and material limitations, mentioning rule IDs only when they affect an important decision. File paths and symlink checks do not prove that either host executed a workflow correctly.

## Document language

Write all documents created or updated in Notion in English, regardless of the conversation or source language. This applies to every Notion destination and document type, not only project or design pages. Use English for titles, body prose, headings, table text, captions, diagram labels, and explanatory quotations. Translate or paraphrase non-English source material faithfully while preserving technical identifiers and links.

For a Notion page named from a Linear issue, keep the issue identifier unchanged. Use its exact title when already English; otherwise translate the title into English for the Notion page without renaming the Linear issue. Do not copy a non-English ticket title verbatim into a Notion document.

Obsidian documents have no English-only requirement from this guidance. Follow their conversation language, vault rules, and templates. Reading a non-English Notion source does not require translating that source in place. This language preference does not authorize bulk translation or rewriting of unrelated existing pages.

## Maintain shared guidance

Coding-read and coding-write support rule and global. Rule updates only the calling skill's library: coding-read uses CR IDs, coding-write retains CG IDs. Global from either maintains this same shared file. Coding-review keeps its review workflow directly in its SKILL.md and does not add rule/global commands. Capture or change rules and instructions only on an explicit user request; ordinary learning, coding, tickets, documentation, and reviews do not authorize rewriting personal or project guidance.

Repository maintenance is committed and pushed by default after validation under the user's standing preference, unless the user requests a draft, local-only work, no commit, or no push. This does not authorize committing business-project changes or publishing external tickets/documents without the corresponding task request.

Keep this file and all repository content in English even when the request is in Chinese. Conversational explanations may follow the user's language. Do not install background monitoring, integrations, or schedules as a side effect of these workflows.
