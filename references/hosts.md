# Local Host Adapters

## One source and two discovery entries

Maintain one `SKILL.md` and references addressed by relative paths. Locate the skill root using the path provided by the current host, resolving symlinks when necessary. Do not guess the write destination from the current coding project's working directory or edit a third-party cache copy.

Mike's local deployment is `/Users/mike/workspace/skills/coding-guide/`. This path identifies his installation; it is not a universal runtime requirement. For other installations, use the confirmed source directory.

| Host | User-level discovery entry | Invocation |
| --- | --- | --- |
| Claude Code | `~/.claude/skills/coding-guide` | `/coding-guide`, `/coding-guide rule ...`, or `/coding-guide global ...` |
| Codex CLI / IDE | `~/.agents/skills/coding-guide` | `$coding-guide`, `$coding-guide rule ...`, or `$coding-guide global ...` |
| Current desktop host | Use the actual skill picker and available tools | Select coding-guide, then enter the task, `rule ...`, or `global ...`; mention `$coding-guide` directly where supported |

Both discovery entries should be symlinks to the same source. Check existing entries before installation; do not replace another skill. Resolve references from the skill root, not the coding project's current directory.

## Shared personal startup instructions

The canonical English personal instruction source is [guidance/global.md](../guidance/global.md) in the skill repository. In Mike's installation, `/Users/mike/.codex/AGENTS.md` links to `/Users/mike/workspace/skills/coding-guide/guidance/global.md`, and `/Users/mike/.claude/CLAUDE.md` links to `/Users/mike/.codex/AGENTS.md`. Both resolve to the same tracked file. These startup entries require coding-guide and its latest rule library to be read for coding, ticket creation or maintenance, and project-document work (including design and general documents), independently of automatic skill matching. No code change is required to trigger this guidance. They are separate from the skill discovery entries above.

Use [global mode](global.md) to maintain the tracked personal source without breaking either startup link; use [rule mode](learn.md) to maintain the rule library. `learn` remains an alias for `rule`. Both modes commit and push validated updates by default under the user's standing authorization. Do not maintain project startup files or create host-specific copies of shared guidance.

Codex may prefer `AGENTS.override.md` in its home directory. Report a conflicting override rather than silently removing it. These paths describe local Codex and Claude Code; they do not establish web, Cowork, or cloud support.

## Use only capabilities available in the current host

- **Claude Code**: Use its available skill, file, editing, and command tools. Do not require Codex-only tools or depend on Claude-specific argument expansion in shared business logic.
- **Codex**: Use file and command tools actually available in the session. Do not require Claude's Skill tool or treat unexpanded Claude placeholders as real paths or arguments.
- **Other interfaces**: Portable content does not imply portable installation, file access, or execution tools. Do not assume that ordinary web chat, Cowork, or cloud sessions can read local directories. Without shared source access, deliver a proposal through the [learning workflow](learn.md).

The English-only repository requirement is shared by every host. Translate Chinese requests into English repository content; changing hosts does not create a language exception. Conversational replies can still follow the user's language.

## Refresh and history boundaries

Always reread files before maintaining rules. On an explicit refresh request, reread the entry point and library instead of relying only on an old conversation summary. A valid discovery entry proves the installation path, not that the host loaded or executed the latest version. Invoke the skill again or start a fresh conversation when necessary.

Capture uses only evidence accessible in the current conversation by default. It does not scan other chats. This version stores no session IDs, history import progress, or checkpoints and does not promise automatic learning across conversations.
