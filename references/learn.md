# Shared Rule Maintenance and Publication

## Select the rule library before editing

Coding-read and coding-write support `rule` and its `learn` alias, each with a separate canonical library. Coding-review's instructions are maintained directly in its SKILL.md on an explicit maintenance request; it does not introduce a third rule library or rule/global commands.

| Calling skill | Canonical library relative to repository root | ID namespace |
| --- | --- | --- |
| coding-read | `skills/coding-read/references/rules.md` | `CR-` |
| coding-write | `skills/coding-write/references/rules.md` | `CG-`, retained for compatibility |
| coding-guide compatibility entry | coding-write library | `CG-` |

Resolve the calling skill's physical source root using [host adapters](hosts.md); shared references live outside each skill directory but inside this same repository. Do not infer the target from the business project's current working directory. Do not write to the legacy [rules.md](rules.md) redirect, duplicate a rule into both libraries, or apply one skill's rule namespace to the other. If a lesson belongs to the other skill or its destination is ambiguous, explain the distinction and clarify before editing a different library. Reading and writing libraries can refer to each other without sharing mutable copies.

## Recognize intent

Support explicit additions, revisions, merges, and removals, such as `rule add ...`, `rule update CR-001 ...`, or `rule remove CG-001` within the selected library. Equivalent natural-language requests are valid. A reference to an ID from the other library does not authorize moving or renumbering it. Existing writing rule IDs and content survive the skill rename.

Bare `rule`, `learn`, `rule list`, or `rule show` displays the selected library without writing. `rule show <ID>` displays the active rule or retired record (including its detailed entry in `rule-history.md` when present), or reports that it does not exist. Viewing does not allocate IDs, create files, commit, or push. Requests for research, suggestions, drafts, or discussion remain read-only. Praise alone is not a capture request.

A request explicitly targeting personal startup instructions uses [global mode](global.md), which has one shared destination regardless of the calling skill. Do not automatically promote a lesson into global instructions or edit project instruction files.

## Repository-wide conventions

All saved repository content must be English, including titles, examples, evidence summaries, metadata, comments, filenames, and commit messages. Accept input in any language and translate or paraphrase it before saving. Do not copy Chinese quotations, raw transcripts, secrets, personal data, or proprietary business code into the repository. The [shared document-language policy](../guidance/global.md#document-language) also requires all Notion documents to be English. Obsidian follows its conversation and vault rules without an English-only requirement; conversational replies and other artifacts follow the user's requested language.

Within the selected library, use stable IDs. Allocate one above the largest ID actually assigned in active or retired records, ignoring illustrative IDs in instructions. Reading begins at `CR-001`; writing retains `CG-001` and continues that sequence. Revisions retain IDs. Merges or removals record the retired ID and target or reason; never reuse it. Deleting current text does not erase Git history.

Each rule records type (engineering lesson or personal preference), applicability, action, meaningful exceptions, validation method and status, and concise evidence with capture date. When the target library separates a `Quick index` and a `rule-history.md` archive (such as `coding-write`), keep `rules.md` concise (one-line `Quick index` row + `Type`, `Applicability`, `Action`, `Exceptions`, and validation status link) and place detailed validation criteria and historical evidence in `rule-history.md`. Short rules can combine fields. Distinguish verified findings from assumptions and pending real-task validation. A successful workaround does not establish a root cause.

## Update workflow

1. **Read current state**: Read the calling skill, its latest rule library (and `rule-history.md` if present), and relevant existing edits. Inspect repository status and identify unrelated changes before planning an update.
2. **Extract and scope**: Use the user-selected discussion and accessible evidence to write an English rule. Ask only when the intended lesson or scope is materially unclear. Do not generalize a project-only command, architecture decision, or business constraint into a universal rule. Explain project-only scope without editing the business project's instruction files.
3. **Deduplicate and reconcile**: Compare meaning across the selected library. Merge new evidence into an existing rule when appropriate; identical recapture is a no-op. Clarify unresolved same-scope conflicts; preserve distinct applicability when both statements can hold.
4. **Apply minimally**: Reread the target immediately before writing and reconcile any concurrent edits, including new IDs. Stop if edits cannot be separated safely. Preserve unrelated changes, active rules, and retired records. If the library uses a `Quick index` and `rule-history.md`, update all three together (`Quick index` + concise rule in `rules.md` + detailed validation/evidence in `rule-history.md`). The reread check reduces accidental overwrites but does not provide file locking; serialize captures across hosts.
5. **Wire workflow triggers if needed**: Check whether the new or revised rule affects a specific stage, gate, or template. When needed so the rule actually fires at the right time, update the calling skill's workflow references (such as `SKILL.md` on-demand routing, `feature-lifecycle.md` / `Implementation Exit Check`, `project-documents.md`, or `pre-pr-validation.md`) rather than leaving the rule isolated in `rules.md`.
6. **Validate**: Inspect the diff, IDs, rule scope, English wording, and references. Run `python3 scripts/check_language.py` from the repository root. For structural changes, validate all affected skill entry points and shared references; verify both hosts' discovery entries and personal links when installation changes. Never claim a host end-to-end test from format or path checks alone.
7. **Publish and report**: Follow the default Git workflow below unless the user opts out. Report the changed library, rule IDs, any wired workflow files, actual validation status, commit, and push outcome.

When source access or write permission is unavailable, deliver an English unapplied proposal naming the intended library. Applying it later still requires fresh reads, duplicate checks, and final ID allocation. Do not claim that a temporary file, web memory, or proposal was saved to shared source.

## Git and permissions

The user's standing preference authorizes committing and pushing maintenance changes to these skills, their existing rule libraries, shared global guidance, and this framework after validation. No repeated publication confirmation is needed. A request for a draft, local-only work, no commit, or no push overrides the default; honor commit-only requests without pushing. Read-only learning, ordinary engineering deliverables, review-only tasks, viewing commands, and no-op captures do not create empty commits or publish unrelated pending work. This authorization does not extend to business repositories or external ticket/document creation.

Review staged and unstaged changes and include only the authorized update, with English commit messages. Preserve unrelated edits and staging; do not use blanket staging or publish unrelated outgoing commits. If changes cannot be safely separated, keep the update local and explain.

The existing authorized remote is `https://github.com/mikeflex-eng/coding-guide.git`, normally `origin/main`. Verify the current branch, upstream, and outgoing commits before publication. Follow an explicit branch-and-merge request when present; publish the completed result to the requested destination. Do not invent or change remotes, force-push, discard local work, or rewrite published commits. For a push conflict, read remote changes and reconcile permitted content; if a retry still fails, report the local commit and pending push instead of looping or claiming success. Authentication and filesystem writes use the current host's permission mechanism.

The [global source](../guidance/global.md) is tracked in this same repository. Either skill's global update follows this publication workflow. Personal startup symlinks and skill discovery symlinks are installation entries, not extra copies to commit. Do not add unrelated home-directory files.

Verify publication and distinguish saved-but-uncommitted, committed-but-unpushed, and pushed states. Keep installation and actual host execution claims separate.
