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
6. **Verify and deliver**: Reread the target immediately before writing and compare it with the version used to prepare the edit. Reconcile concurrent updates and reallocate new IDs if necessary; stop if changes cannot be separated safely. After writing, inspect the diff, IDs, links, and English wording. Run `python3 scripts/check_language.py` from the skill root. Fix any violations before reporting completion. Report the update, validation status, and whether it was committed or pushed.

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

Capture defaults to editing files and reporting the diff. This also applies to `global` updates. Commit or push only when explicitly authorized, or when an applicable standing authorization exists in the current conversation. Evaluate commit and push authorization separately. A one-time push request does not authorize all future publication. Use English commit messages. The shared personal startup file lives outside this repository in the current installation; updating it does not create a repository diff or Git backup.

Inspect staged content before committing and include only authorized changes. If unrelated edits in the same file cannot be separated safely, preserve the file and explain. On push conflicts, read remote changes and reconcile content; do not force-push or rewrite another contributor's commits.

When the host cannot access or write shared source, clearly label the result an unapplied update proposal. Write the proposal in English so it can be saved directly; include applicability and evidence. Applying it locally still requires reading the latest library, checking duplicates, and assigning the final ID. Never claim that a temporary file, web memory, or proposal was saved to shared source.
