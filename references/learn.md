# Rule Mode: Capture and Maintain Lessons

## Recognize intent

Use this workflow for `rule` and the backward-compatible `learn` alias. Both maintain only [rules.md](rules.md). Examples include `rule add ...`, `rule capture the lesson we just discussed`, `rule update CG-001 ...`, `rule merge CG-001 and CG-002`, and `rule remove CG-001`. Accept equivalent natural-language requests. An explicit edit intent is required for removal or merging; do not infer it from a request to inspect rules.

Bare `rule` or `learn`, and `rule list` or `rule show`, display active rules without writing; report an empty library honestly. `rule show CG-001` displays the matching active rule or retired record without creating a missing ID. Viewing or listing does not allocate IDs, create files, commit, or push. Other read-only requests and requests for proposals also remain read-only.

Requests can be in any language. An explicit update request authorizes the corresponding file edit within existing permissions; do not ask for redundant confirmation. Research, advice, drafts, and discussion requests do not authorize writing. Use the [global workflow](global.md) only for an explicit request targeting personal startup instructions; never silently promote a coding lesson into a global instruction or write it to both destinations.

If several lessons are plausible and the user has not identified one, ask a short clarification instead of guessing. Missing reproduction or validation evidence need not block capture, but mark the lesson as pending validation rather than claiming it is established.

## Workflow

1. **Read current state**: Locate the shared source using [host adapters](hosts.md). Read the latest [rule library](rules.md), existing edits, and repository status. Do not overwrite or commit unrelated changes.
2. **Extract the lesson in English**: Use only the user-selected material and accessible evidence to identify the problem, applicability, action, and meaningful exceptions. Translate or paraphrase non-English input before writing any repository content, including examples and source summaries. Do not retain Chinese quotations or raw dialogue. A temporarily successful fix does not establish a root cause; do not generalize a project exception into a universal rule.
3. **Check scope**: Put reusable lessons in the library and label personal choices as preferences. Do not generalize project commands, architecture, or business constraints into personal cross-project requirements. Explain when an item is project-only; do not edit, create, or link any project instruction file through this skill.
4. **Check duplicates and conflicts**: Compare meaning across the entire library. Merge useful new information into an existing lesson; make no change if nothing new is added. Preserve the ID for a revision. Clarify unresolved conflicts in the same scope; document boundaries when the scopes differ.
5. **Make a minimal update**: Follow ID allocation conventions. Record retired IDs for merges and removals. Replace "None yet." when adding the first entry, preserving maintenance conventions. Different wording alone does not justify a new rule.
6. **Verify and deliver**: Reread the target immediately before writing and compare it with the version used to prepare the edit. Reconcile concurrent updates and reallocate new IDs if necessary; stop if changes cannot be separated safely. After writing, inspect the diff, IDs, links, and English wording. Run `python3 scripts/check_language.py` from the skill root. Fix any violations, then follow the default commit-and-push workflow below unless the user opted out. Report the update, validation status, commit, and push outcome.

Rereading reduces accidental overwrites but does not provide file locking or atomic updates across processes. Capture sequentially when both hosts are active. If a race cannot be ruled out, deliver an unapplied proposal instead of risking an overwrite.

## Rule format

Preserve the following information; concise rules may combine fields rather than expanding into long documents. All values must be English:

- `CG-ID: Title`
- **Type**: Engineering lesson or personal preference.
- **Applicability**: The concrete situation that triggers this decision.
- **Action**: An actionable decision or procedure.
- **Exceptions**: Include only when meaningful.
- **Validation**: A check or example distinguishing correct from incorrect behavior; label it verified or pending.
- **Evidence**: Short problem background and capture date. Do not invent sources, test results, or root causes.

## Git and permissions

The user's standing preference, established on 2026-12-03, authorizes committing and pushing coding-guide maintenance updates by default after validation. This covers `rule`, its `learn` alias, `global`, and explicit skill maintenance. Do not ask again for each update. A current request for a draft, local-only edits, no commit, or no push takes precedence; honor commit-only requests without pushing. Read-only operations and updates with no new changes do not create empty commits or publish unrelated pending work. This default is scoped to coding-guide maintenance, not business-project code.

After validation, review staged and unstaged changes and commit only the authorized update, using an English commit message. Preserve unrelated edits and their staging; do not use blanket staging. If unrelated changes cannot be separated safely, keep the update local and explain. Do not bundle other pending changes unless they are part of the user's authorized batch.

Push to the existing verified upstream for the current branch. In this installation the intended destination is `origin` at `https://github.com/mikeflex-eng/coding-guide.git`, branch `main`. Verify it before publishing rather than inventing a remote or branch. Check that outgoing commits do not include unrelated work. A missing or unexpected upstream requires clarification; do not change remotes or force-push. On a push conflict, read remote changes and reconcile permitted content without discarding local work or rewriting published commits. If a retry still fails, report the local commit and pending push instead of looping or claiming success. Authentication and filesystem permissions still use the current host's approval mechanism.

Verify the push result and report the commit ID and destination. Distinguish saved-but-uncommitted, committed-but-unpushed, and pushed states when anything fails.

The shared personal startup source is [guidance/global.md](../guidance/global.md), tracked in this repository alongside the rule library. A validated `global` update therefore follows the same default commit-and-push workflow as a `rule` update. Preserve the local Codex and Claude symlinks; they are installation entries, not separate copies to commit. If a host still resolves to an older external source, report the installation mismatch instead of editing it and falsely claiming a Git backup. Do not move, mirror, or publish unrelated personal files.

When the host cannot access or write shared source, clearly label the result an unapplied update proposal. Write the proposal in English so it can be saved directly; include applicability and evidence. Applying it locally still requires reading the latest library, checking duplicates, and assigning the final ID. Never claim that a temporary file, web memory, or proposal was saved to shared source.
