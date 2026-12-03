# Global Mode: Maintain Personal Startup Instructions

## Intent and destination

Use `global` for personal requirements that should apply across coding projects. The current canonical source is `/Users/mike/.codex/AGENTS.md`. `/Users/mike/.claude/CLAUDE.md` is a symlink to that file. Keep this arrangement: there is no second editable copy and no `guidance/global.md` mirror in this repository. The global file is not currently tracked by this repository's Git history.

Bare `global`, `global list`, and `global show` are read-only: display current instructions and whether the two host entries resolve to the same file. Explain missing or divergent entries without creating, repairing, or overwriting them. Requests such as `global add ...`, `global update ...`, `global remove ...`, or equivalent explicit natural-language instructions authorize the named content edit within available permissions. If the request names an unclear target or conflicting requirement, clarify before writing. Drafts and proposals remain unapplied.

This mode does not manage business-project `AGENTS.md`, `CLAUDE.md`, settings, permissions, hooks, or CI. A request to implement this mode does not itself authorize changing the current global instructions. Keep conditional engineering lessons in [rules.md](rules.md) unless the user explicitly requests a global requirement.

## Update workflow

1. **Locate and inspect**: Read [host adapters](hosts.md), the latest canonical file, and both startup entries. For this installation, verify that the canonical path is a regular file and that the Claude entry resolves to it. On another installation, confirm the intended personal paths instead of reusing Mike's paths blindly. If the source or link differs from the expected arrangement, stop content edits and explain the mismatch; repairing installation requires an explicit repair request. Do not overwrite an unrelated file.
2. **Check effective scope**: Check for `/Users/mike/.codex/AGENTS.override.md`; if present, explain that Codex may load it instead. Do not delete or change an override as a side effect of a global update. Even with valid entries, do not claim universal compliance or successful host loading solely from a filesystem check.
3. **Prepare an English update**: Translate or paraphrase input into a concise, actionable cross-project instruction. Preserve its intended conditions and exceptions. Compare meaning against the entire existing file, merge duplicates, and retain unrelated content. Repeating the same instruction without new information produces no file change. Ask about unresolved conflicts rather than accumulating contradictory requirements. Preserve the coding-guide startup reads and shared-source arrangement unless explicitly asked to change them.
4. **Apply to the canonical file**: Reread the file immediately before writing; reconcile concurrent edits or stop when unsafe. Edit `/Users/mike/.codex/AGENTS.md` in place. Never replace the Claude symlink with a regular file or write a separate Claude copy. A request through either host updates the same canonical file. Use the host's normal approval mechanism if the destination is outside writable locations; lack of write access does not authorize permission changes.
5. **Validate**: Review the actual diff and ensure all saved content is English. Use the existing language checker without scanning unrelated home-directory files, for example from the skill root:

   ```sh
   python3 -B - <<'PY'
   from pathlib import Path
   import sys
   sys.path.insert(0, str(Path.cwd() / "scripts"))
   from check_language import FORBIDDEN
   text = Path("/Users/mike/.codex/AGENTS.md").read_text(encoding="utf-8")
   if FORBIDDEN.search(text):
       raise SystemExit("Global instructions contain prohibited characters.")
   print("Global instruction character check passed; review English wording as well.")
   PY
   ```

   Recheck that the Claude entry is still a symlink resolving to the canonical source and that the two entries identify the same file. The check above rejects characters, not arbitrary non-English prose, so review wording too. Do not delete preexisting unrelated content without authorization if it fails validation; report the limitation instead.
6. **Report accurately**: Name the file updated, summarize the change, and report link and language checks. Distinguish file persistence from actual host reload. Recommend a new session or explicit refresh for active conversations rather than claiming they automatically received the edit. Follow the [default commit-and-push workflow](learn.md#git-and-permissions) for any tracked coding-guide maintenance changes in the authorized batch. The current canonical global file itself is external and untracked: report its local-only persistence and lack of Git backup, without an empty commit, automatic mirror, source relocation, or false claim that it was saved to GitHub.

If source access or write permission is unavailable, produce an English unapplied proposal and name the intended destination. Do not claim that it was saved. The reread check reduces accidental overwrites but does not provide locking; serialize edits from the two hosts.
