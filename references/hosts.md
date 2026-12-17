# Shared Local Host Adapters

## Repository and physical roots

This repository is the distribution unit and contains four primary skill directories plus shared maintenance resources. Clone or retain the whole repository; copying a single nested skill directory without its shared references is unsupported.

Mike's repository root is `/Users/mike/workspace/skills/coding-guide/`. Primary sources are `skills/coding-read/`, `skills/coding-write/`, `skills/coding-review/`, and `skills/coding-knowledge/` inside it. These paths describe his local installation, not all machines or cloud environments. Resolve a host-provided skill path to its physical target before resolving `..` links: lexical traversal from a home-directory symlink can otherwise select the wrong shared references. The repository root is two levels above each physical primary skill root.

| Host | Discovery entry | Source relative to repository | Invocation |
| --- | --- | --- | --- |
| Codex | `~/.agents/skills/coding-read` | `skills/coding-read` | `$coding-read`, `$coding-read evaluate ...`, `$coding-read rule ...`, `$coding-read global ...` |
| Codex | `~/.agents/skills/coding-write` | `skills/coding-write` | `$coding-write`, `$coding-write rule ...`, `$coding-write global ...` |
| Codex | `~/.agents/skills/coding-review` | `skills/coding-review` | `$coding-review <PR URL or local scope>` |
| Codex | `~/.agents/skills/coding-knowledge` | `skills/coding-knowledge` | `$coding-knowledge [save] ...`, `$coding-knowledge search ...` |
| Claude Code | `~/.claude/skills/coding-read` | `skills/coding-read` | `/coding-read`, `/coding-read evaluate ...`, `/coding-read rule ...`, `/coding-read global ...` |
| Claude Code | `~/.claude/skills/coding-write` | `skills/coding-write` | `/coding-write`, `/coding-write rule ...`, `/coding-write global ...` |
| Claude Code | `~/.claude/skills/coding-review` | `skills/coding-review` | `/coding-review <PR URL or local scope>` |
| Claude Code | `~/.claude/skills/coding-knowledge` | `skills/coding-knowledge` | `/coding-knowledge [save] ...`, `/coding-knowledge search ...` |

Both hosts' entries for a skill must point to the same source. Keep existing `coding-guide` discovery entries pointing to the repository root for the compatibility router; legacy rule/learn calls still target writing rules. For coding-read and coding-write, learn is an alias for that skill's own rule mode; coding-review and coding-knowledge do not add these maintenance modes. A desktop picker may offer skill mentions instead of the terminal syntax; use the actual available interface.

Before installing, inspect existing entries and refuse to overwrite unrelated skills. After a move, verify all discovery entries rather than only moving source files. Optional `agents/openai.yaml` files are Codex UI metadata; Claude Code uses the same shared SKILL.md instructions without needing corresponding UI metadata.

## Shared personal startup instructions

[guidance/global.md](../guidance/global.md) is the single tracked personal startup source. `/Users/mike/.codex/AGENTS.md` links to it, and `/Users/mike/.claude/CLAUDE.md` links to the Codex entry. These personal entries route learning and current-system architecture evaluation to coding-read, implementation and documents to coding-write, and requested PR/local-change reviews to coding-review. Read the selected skill and applicable current rules. Evaluation is read-only and reports business-grounded criticism, Pros/Cons, and improvement trade-offs rather than only PR comments. These entries are distinct from the discovery entries above.

Coding-read and coding-write global modes maintain this same source, and their rule libraries remain isolated. Coding-review keeps its review workflow directly in its SKILL.md and does not add rule/global modes. Preserve all entry symlinks and do not create host-specific business logic. Do not maintain business-project startup files. A Codex-home AGENTS.override.md may supersede the expected global file; report it rather than deleting it.

## Host capabilities and source access

- **Codex**: Use only file, search, command, connector, or browser capabilities actually available in the current session. Do not require Claude's Skill tool or treat unexpanded Claude placeholders as real values.
- **Claude Code**: Use its available skill, file, command, connector, and browser capabilities. Do not require Codex-only tools or depend on host-specific argument expansion for shared logic.
- **Notion**: Prefer an available authorized connector. Otherwise use an available already-authenticated browser or app, respecting that host's computer-use policy. Read actual relevant document bodies; titles and previews do not establish business facts. Do not install a connector, change accounts, send messages, or expand permissions merely because documentation would help. If access or content is incomplete, name the exact coverage gap and keep conclusions appropriately limited.
- **Orca multi-host & orchestration split**: In Mike's local setup, Claude Code has Notion/Linear/Slack MCP connectors configured, whereas Codex does not. Run stages that read or write Notion designs, Test Reports, or Linear tickets (`Before Design`, `Design`, `After Implementation`) in **Claude Code** by default (or via an available authenticated browser when using Codex). When dispatching **Codex** as an Orca worker under `/orchestration`, prefer scoping it to code-only Stage 3 implementation + local unit tests after design approval, or to an independent code-only `/coding-review`.
- **Other interfaces**: Local source installation does not establish ordinary ChatGPT/Claude web, Cowork, cloud, or all-OS compatibility. Without filesystem access, do not claim a maintenance update was saved. Deliver an unapplied proposal instead.

All repository content stays English even when input is Chinese. Explanations follow the user's language. Default commit/push applies to explicitly requested framework maintenance, not ordinary learning or engineering deliverables.

## Refresh and history

Read current skill and rule files at the start of an applicable task and when explicitly refreshed; do not rely only on old summaries. Neither skill scans other conversations or imports history automatically. Initial skill and global-path validation does not prove actual model execution. Check host loading and real task behavior separately in each host, especially after this rename or a long conversation retaining old instructions.
