# Lower-Environment Validation and Test Report Child Pages

Apply CG-007 before any PR creation, including drafts, and in After Implementation for a full feature delivery. Preserve the existing testing requirements; the report destination has changed from an inline design section to a separate English Notion child page. Maintaining this framework without a real feature/PR task does not itself deploy code, run business-environment tests, or create live pages.

## Establish the environment and design parent

Use project conventions to identify the designated non-production environment and a deployment containing the proposed changes. Do not assume an environment name or that a deployment includes the local revision. Clarify material ambiguity. Local unit tests, mocks, and CI can supplement but do not replace actual lower-environment checks.

Locate and read the corresponding project's actual Notion design page through the related Linear issue, supplied link, or verified task context. Reuse the feature's existing design. [Project-document conventions](project-documents.md), CG-005, and CG-006 govern design location, identity, and English language. Preserve its plan, content, and previous report navigation. A How to Test section is a plan, not proof that tests ran.

Read test_reports in [config.json](../config.json). For execution reports the parent is this actual design page, not the configured Projects page. Do not apply the generic project-document parent or title format to a report. If the design is missing, ambiguous, or inaccessible, resolve the gap before claiming delivery or creating a PR. If deployment requires a PR first, explain that ordering conflict and obtain explicit direction rather than using a draft PR as an automatic workaround.

## Execute the existing required tests

Run relevant project checks and lower-environment tests for the proposed change, including material normal, error, boundary, and integration scenarios. Keep tests proportionate and meaningful, preserving existing applicable requirements. Record the actual commit, build, or image and enough environment context to establish what was exercised. Never infer success from a build, deployment, or passing local tests alone.

Prepare the executed report with all existing fields:

- Environment and service or endpoint tested.
- Tested commit, build, or image and its relationship to the proposed changes.
- Execution date and time, including timezone where material.
- Scenarios, execution method, expected outcomes, and actual results.
- Supporting logs, traces, request IDs, screenshots, or run links when available, without secrets or sensitive raw data.
- Remaining limitations, skipped or failed checks, and blockers.

Record failed, skipped, pending, and blocked results honestly. A failed run may have a saved report, but it is not successful validation. If later changes invalidate evidence, rerun the affected checks and refresh the relevant report rather than presenting stale evidence as current.

## Save a Notion child report

1. Use the host's available authorized Notion connector, or an available authenticated browser/app under its normal policy. Verify the design page's actual ID and current children before writing.
2. Format an English title from the configured report template and the actual tested revision, such as Test Report - abc1234. The example is illustrative. If distinct runs for the same revision need separate reports, add a meaningful verified run date or identifier rather than overwriting earlier results.
3. Create the report as a direct child of the design page and save the executed evidence. Do not put it under Projects, at workspace root, beside the design, or only in the design body. Existing inline reports are historical: do not delete or migrate them without an explicit request; new delivery follows the child-page arrangement.
4. On retries or uncertain creation results, locate and verify any child already created for this same request before attempting another creation. Reuse the verified report for updates to that same run; do not duplicate it or overwrite another run merely because the title matches. Preserve earlier runs and their tested revisions.
5. Read the saved page back. Confirm its parent ID equals the actual design page ID, its English body contains the intended evidence and revision, and its returned URL identifies the report rather than the parent. Confirm navigation from the design through the child relationship; a normal link may be used without copying the report into the design body.

The design's How to Test plan remains in the parent. Actual execution reports are separate child documents. A chat draft, local file, empty page, inline report section, or failed remote save does not satisfy this delivery requirement.

## Gate and handoff

Create the PR only after required lower-environment checks pass and the report child is saved and verified. Include the actual verified Notion Test Report child-page URL in the PR description with a clear label such as Test Report. For test-report material, include only that link: keep the report body, result summary, scenario tables, logs, and other report content out of the PR description and comments. A link to the design parent alone does not replace the report-child link. This restriction does not remove the normal problem/change description or other ordinary PR content. After creation or an authorized PR-description update, verify that the saved description contains the correct report URL and no duplicated report content. If a later validated run uses a different report child, update the link to the report for the reviewed revision.

For the feature handoff, provide both the design-page URL and actual report-child URL, the tested revision, result, and real remaining limits. Missing environment access, deployment, design identity, Notion access, or report persistence blocks PR creation and a claim of fully validated delivery. Continue useful independent investigation where possible, but do not fabricate success or silently replace the requested destination. A standalone document request does not run tests merely to write a plan.
