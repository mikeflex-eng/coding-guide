# Shared Global Mode

## One destination from both skills

`coding-read global` and `coding-write global` both maintain [guidance/global.md](../guidance/global.md). The compatibility command `coding-guide global` uses this same workflow. There are no separate reading and writing global files. Clearly scope a read-only or write-only requirement within the shared text instead of duplicating the file or applying it to unrelated tasks.

In Mike's local installation, `/Users/mike/.codex/AGENTS.md` links to `/Users/mike/workspace/skills/coding-guide/guidance/global.md`, and `/Users/mike/.claude/CLAUDE.md` links to the Codex entry. Both resolve to the same tracked source. Use [host adapters](hosts.md) to resolve the physical repository root; do not reuse Mike's paths blindly on another machine.

Bare `global`, `global list`, and `global show` only display current instructions and both entry statuses. Do not repair, create, commit, or push anything merely to view it. Explicit add, update, merge, or remove intent authorizes the corresponding content edit within available permissions. Clarify an ambiguous requirement or unresolved conflict; draft-only requests remain unapplied. Use the [calling skill's rule workflow](learn.md) for ordinary reusable lessons instead of silently promoting them to global instructions.

## Update workflow

1. Read the latest canonical global source, both personal entries, and relevant repository edits. Verify that the canonical source is a regular repository file and both entries are symlinks resolving to it. A chain through the Codex entry is valid. Report a mismatch before content edits; repair or migration requires an explicit request and must preserve unrelated instructions.
2. Check for a Codex-home `AGENTS.override.md` and report if it may override the expected global source. Do not remove or change an override as a side effect. File discovery alone does not prove runtime compliance.
3. Translate or paraphrase the requested update into concise English. Deduplicate against the entire shared file, preserve unrelated instructions and the read/write routing, and retain useful conditions or exceptions. Identical recapture is a no-op. Ask about unresolved conflicts instead of adding contradictory requirements.
4. Reread the target before writing; reconcile concurrent edits or stop when unsafe. Edit guidance/global.md directly, preserving both personal symlinks and all skill discovery entries. Do not create per-host copies or change business-project AGENTS.md, CLAUDE.md, permissions, settings, hooks, or CI. A write failure does not authorize changing permissions.
5. Review the diff and wording. Run the repository's `python3 scripts/check_language.py`. Verify that both personal entries still identify the canonical source and return identical updated content. Character checks do not prove English prose. Do not delete unrelated preexisting content to make a check pass without authorization.
6. Follow the [default commit-and-push workflow](learn.md#git-and-permissions), unless the user opted out. Report the canonical file, change, validation, commit, and actual push result. Distinguish saved/published content from host reload; suggest a new session or explicit refresh when needed rather than promising automatic delivery to active conversations.

Without source access or write permission, provide an English unapplied proposal naming the shared destination. Do not claim it was saved or pushed. Rereading is not a lock; serialize edits from both skills and hosts.
