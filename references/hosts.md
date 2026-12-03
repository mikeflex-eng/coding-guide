# Local Host Adapters

## One source and two discovery entries

Maintain one `SKILL.md` and references addressed by relative paths. Locate the skill root using the path provided by the current host, resolving symlinks when necessary. Do not guess the write destination from the current coding project's working directory or edit a third-party cache copy.

Mike's local deployment is `/Users/mike/workspace/skills/coding-guide/`. This path identifies his installation; it is not a universal runtime requirement. For other installations, use the confirmed source directory.

| Host | User-level discovery entry | Invocation |
| --- | --- | --- |
| Claude Code | `~/.claude/skills/coding-guide` | `/coding-guide` or `/coding-guide learn capture the lesson we just discussed` |
| Codex CLI / IDE | `~/.agents/skills/coding-guide` | `$coding-guide` or `$coding-guide learn capture the lesson we just discussed` |
| Current desktop host | Use the actual skill picker and available tools | Select coding-guide, then enter the task or `learn ...`; mention `$coding-guide` directly where supported |

Both discovery entries should be symlinks to the same source. Check existing entries before installation; do not replace another skill. Resolve references from the skill root, not the coding project's current directory.

## Use only capabilities available in the current host

- **Claude Code**: Use its available skill, file, editing, and command tools. Do not require Codex-only tools or depend on Claude-specific argument expansion in shared business logic.
- **Codex**: Use file and command tools actually available in the session. Do not require Claude's Skill tool or treat unexpanded Claude placeholders as real paths or arguments.
- **Other interfaces**: Portable content does not imply portable installation, file access, or execution tools. Do not assume that ordinary web chat, Cowork, or cloud sessions can read local directories. Without shared source access, deliver a proposal through the [learning workflow](learn.md).

The English-only repository requirement is shared by every host. Translate Chinese requests into English repository content; changing hosts does not create a language exception. Conversational replies can still follow the user's language.

## Refresh and history boundaries

Always reread files before maintaining rules. On an explicit refresh request, reread the entry point and library instead of relying only on an old conversation summary. A valid discovery entry proves the installation path, not that the host loaded or executed the latest version. Invoke the skill again or start a fresh conversation when necessary.

Capture uses only evidence accessible in the current conversation by default. It does not scan other chats. This version stores no session IDs, history import progress, or checkpoints and does not promise automatic learning across conversations.
