# Coding Write Rule History and Detailed Validation

This archive retains the full `Validation` criteria and historical `Evidence` for active rules in [rules.md](rules.md). Keep operational rule summaries in `rules.md` and consult this file during rule audits or maintenance.

## CG-001: Update flex2-spec and generate the client before dependent implementation

- **Validation**: Pending real-task validation. For a task requiring a contract change, confirm that the specification was updated, the new client version was obtained and used to generate the client, and the consuming project resolves the required generated types before dependent implementation begins. Confirm that no local replacement API models were introduced.
- **Evidence**: Explicit user instruction captured on 2026-12-03: complete the `flex2-spec` update and new-version client generation before dependent coding, without introducing local model substitutes. No generation, release, or consuming-project tests were performed during capture.

## CG-002: Review SQL for optimization opportunities

- **Validation**: Pending real-task validation. Confirm that relevant SQL was reviewed and findings or a no-change rationale were reported. For implemented optimizations, verify equivalent results and compare execution plans or representative performance measurements where available; do not claim measured gains without measurements.
- **Evidence**: Explicit user instruction captured on 2026-12-03: review SQL-related code for optimization opportunities. No SQL execution or performance benchmark was performed during capture.

## CG-003: Keep Linear ticket descriptions brief and scoped to what the ticket does

- **Validation**: Pending real-task validation. A compliant description reads as a few sentences or bullets about the ticket's goal and contains none of the excluded sections. A description with root-cause analysis, proposed code, acceptance criteria, or test plans does not comply.
- **Evidence**: Explicit user instruction captured on 2026-12-03, after a ticket was created with long problem, root-cause, proposed-fix, pre-merge, acceptance-criteria, and agent-notes sections.

## CG-004: Structure feature and project design documents with the standard section set

- **Validation**: Pending real-task validation. A compliant document matches the chosen tier (all 6 core sections for Lightweight Design, or all 12 Must have sections in order for Full Design), with no fabricated owners, dates, or metrics, and each unclear required section was raised with the user before it was filled in or marked TBD. A document missing a required heading for its tier, or one that fills an unclear section with guesses, does not comply.
- **Evidence**: Explicit user instructions captured on 2026-12-03 provided the section list, priorities, and clarification requirement. On 2026-12-07 the user additionally required a Notion Design stage for full feature development; that stage now uses this same section set without imposing it on unrelated ticket or consultation tasks. On 2026-12-17, the user approved splitting CG-004 into Lightweight Design (6 core sections for single-service medium features) and Full Design (12 Must-have sections for large/cross-team/money-movement work) to avoid unnecessary ceremony on routine features.

## CG-005: Save project documents under Notion Projects with the Linear ticket title

- **Validation**: Pending live Notion/Linear validation. A successful document save has a new child-page URL, the configured parent relationship, and the verified Linear-derived title and intended content. The project1 example and configured parent were supplied by the user but could not be inspected during capture.
- **Evidence**: Explicit user instruction captured on 2026-12-04: project documentation should default to a new page under the specified Notion Projects page, matching the Projects/project1 relationship, with a title based on the Linear ticket identifier and title.

## CG-006: Write every Notion document in English without imposing that requirement on Obsidian

- **Validation**: Pending live document validation. New Notion document content and titles are English, including translated Linear-derived titles where needed; authorized edits are English and remaining non-English source content is disclosed. Obsidian language is governed independently, not forced to English by this rule.
- **Evidence**: Explicit user instruction captured on 2026-12-04: all documents written to Notion must be English; documents written to Obsidian have no such requirement.

## CG-007: Test in a lower environment before creating a PR and save the report as a Notion child of the design document

- **Validation**: Pending real-task validation. Dev coverage was assessed, any required non-dev target and scope received explicit human approval before deployment/testing, and required checks passed for the identified deployed revision. The actual report was saved and read back as a direct Notion child of the correct design page before PR creation. The PR description links to that report child, not merely the design parent, and contains no copied report body or result summary. A verified report link is compliant and required.
- **Evidence**: On 2026-12-07 the user required lower-environment testing before PR creation, then selected a separate Notion report child under the design. The user subsequently clarified that the PR description must carry the report's Notion link rather than its contents. No actual environment tests, Notion writes, or PR creation occurred during maintenance.

## CG-008: Develop features through discussion, Notion design, implementation, and tested delivery

- **Validation**: Pending real-task validation. A full feature has grounded discussion and decisions, an actual Notion design, implementation consistent with that design, and real test evidence in the verified report child. Report incomplete stages accurately. No extra spec, task, or implementation document is created merely to satisfy stage names.
- **Evidence**: Explicit user instruction captured on 2026-12-07: add Before Design, Design, Implementation, and After Implementation stages; borrow Superpowers brainstorming, preserve existing rules and tests, and save design and child test report in Notion.

## CG-009: Prefer reuse and the smallest complete implementation without weakening safeguards

- **Validation**: Pending real-task validation. The complete impact surface is handled, relevant behavior and safeguards remain, and the change introduces no unjustified machinery. Validate behavior with appropriate evidence rather than using line count as proof of quality.
- **Evidence**: Explicit user instruction captured on 2026-12-07: preserve current implementation rules while borrowing Ponytail's principles to prevent AI overdesign and overimplementation.

## CG-010: Evaluate dev coverage first and require human approval for another test environment

- **Validation**: Pending real-task validation. The record shows a concrete dev-coverage assessment; either the actual proposed revision was deployed and tested in dev, or the human explicitly approved the named alternative and scope before any non-dev deployment/testing. The report and PR gate retain the existing evidence, persistence, and link-only PR requirements.
- **Evidence**: Explicit user instruction captured on 2026-12-08: first evaluate whether dev can cover testing, deploy and test in dev when it can, otherwise state why dev cannot cover it and propose the necessary environment, which requires human approval.

## CG-011: Handle both null and empty values for API inputs

- **Validation**: Pending real-task validation. A compliant change shows the decided behavior for absent, null, and empty values on each optional input it touches, with tests or real requests covering those cases on every endpoint that shares the logic. A change where only one of null or empty is guarded, or where an omitted JSON field yields a 500, does not comply.
- **Evidence**: Explicit user instruction captured on 2026-12-09, after a lower-environment GET/POST parity run found that the new JSON-body search endpoint returned 500 whenever one optional list filter was omitted or empty, while an explicit null worked. Source review confirmed the data-access check guarded only null. Runtime behavior indicated that the omitted JSON field arrived as an empty list; the generated model source was not inspected. The GET form passed null and failed only when sent an empty value.
