# Lower-Environment Validation Before PR Creation

Apply CG-007 before creating any PR, including a draft. This is a pre-creation requirement, not a task to defer until after opening the PR. Updating this skill without creating a PR does not trigger a business-environment test run.

## Establish the environment and report destination

Use project conventions to identify the designated non-production environment and a deployment that contains the proposed changes. Do not assume a particular environment name or that the current deployment includes the local revision. Clarify material ambiguity. Local unit tests, mocks, and CI results can supplement but do not replace tests against that lower environment.

Locate the corresponding project's existing design document using the related Linear issue, supplied document link, or verified task context. Read it before editing, preserving its plan, earlier reports, and user content. [Project-document conventions](project-documents.md), CG-005, and CG-006 govern the destination, naming, and language where applicable. Reuse the existing document for the report instead of creating a duplicate project page. In Notion, write the report in English.

If the design document is missing, ambiguous, or inaccessible, resolve that gap before creating the PR. Do not silently choose another document or substitute a local draft or PR description for a successfully saved design-document report. If the environment can only be deployed after a PR exists, explain that ordering conflict and obtain explicit direction rather than creating a draft PR as a workaround.

## Execute and record actual results

Run tests relevant to the proposed change in the designated lower environment, including material normal and error scenarios. Use the project's established validation approach. Record the exact commit, build, or image under test and enough environment information to establish what was exercised. Report failed, skipped, pending, and blocked checks accurately; never infer success from a deployment or passing local tests alone.

Save a `Test Report` section or subsection in the design document with:

- Environment and service or endpoint tested.
- Tested commit, build, or image version and its relationship to the proposed changes.
- Execution date and time, with timezone where material.
- Scenarios, execution method, expected outcomes, and actual results.
- Supporting logs, traces, request IDs, screenshots, or test-run links when available, without secrets or sensitive raw data.
- Remaining limitations, skipped checks, failures, or blockers.

Keep `How to Test` as the plan when present; distinguish it from executed evidence. Preserve earlier runs and identify the tested revision so stale evidence is not presented as current. Read back the saved section and confirm the document URL, report content, and current revision. A report prepared only in chat or a failed remote save does not satisfy persistence.

## Gate and handoff

Create the PR only after relevant lower-environment testing passes and the design-document report is saved and verified. Keep the report and its result summary out of the PR description and comments. A normal reference link to the design document may be included without duplicating the report.

If subsequent changes invalidate the evidence, rerun affected checks and refresh the design-document report before treating that revision as validated. When blocked, explain the precise gap and stop PR creation rather than claiming completion. A project-doc-only request without PR creation still follows its ordinary document workflow; it does not require executing tests merely to write a plan.
