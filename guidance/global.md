# Personal Engineering Instructions

These instructions are shared by local Codex and Claude Code through one tracked source file. The repository is `/Users/mike/workspace/skills/coding-guide/`.

## Select the skill by task goal

Before learning a codebase or business domain, explaining system behavior, implementing or reviewing code, or drafting, creating, updating, or reviewing tickets and project documentation:

1. For ramp-up, business knowledge, codebase reading, or explanations, read `/Users/mike/workspace/skills/coding-guide/skills/coding-read/SKILL.md` and its latest `references/rules.md`. Follow its learning workflow, combining accessible business documentation with code, beginner-friendly explanation, diagrams, and concrete data flow.
2. For implementation, changes, quality reviews, tickets, design documents, or general project documents, read `/Users/mike/workspace/skills/coding-guide/skills/coding-write/SKILL.md` and its latest `references/rules.md`. Follow its task workflow even when no code changes are requested.
3. For mixed tasks, use coding-read for the learning portion and coding-write for requested engineering deliverables. Pure explanation is not a request to implement changes, create tickets, publish documents, or save notes. Reading source to implement a task remains part of coding-write.
4. Resolve additional references from the selected skill's physical source root. Use only tools available in the current host. Explicit rule/global maintenance requests follow the calling skill's maintenance mode before default task routing; the old coding-guide command remains a compatibility entry.

Do not rely only on automatic matching or an earlier conversation summary. Read the selected current files at the start of each applicable task and when explicitly refreshed. Apply each rule only to its intended artifact and scope; do not impose writing templates on learning explanations.

Follow the user's current requirements and applicable project instructions. Do not modify project instruction files merely to enable this personal workflow. Surface material conflicts and respect the more specific applicable requirement. If a required skill, library, or source cannot be read, report the limitation and do not claim it was applied or verified. Distinguish business documentation, code behavior, and runtime evidence.

Report actual validation and material limitations, mentioning rule IDs only when they affect an important decision. File paths and symlink checks do not prove that either host executed a workflow correctly.

## Maintain shared guidance

Both skills support rule and global. Rule updates only the calling skill's library: coding-read uses CR IDs, coding-write retains CG IDs. Global from either skill maintains this same shared file. Capture or change rules and instructions only on an explicit user request; ordinary learning, coding, tickets, and documentation do not authorize rewriting personal or project guidance.

Repository maintenance is committed and pushed by default after validation under the user's standing preference, unless the user requests a draft, local-only work, no commit, or no push. This does not authorize committing business-project changes or publishing external tickets/documents without the corresponding task request.

Keep this file and all repository content in English even when the request is in Chinese. Conversational explanations may follow the user's language. Do not install background monitoring, integrations, or schedules as a side effect of these workflows.
