# Coding Rule Library

Update this file only through an explicitly requested capture or maintenance operation. Do not promote discussion examples into active rules automatically. Detailed validation criteria and historical evidence live in [rule-history.md](rule-history.md).

## Maintenance conventions

- Write every rule and all supporting content in English, even when the source conversation or capture request is in Chinese. Translate or paraphrase the evidence; do not retain original Chinese quotations.
- Use stable IDs such as `CG-001` and `CG-002`. Allocate one above the largest ID actually assigned in active rules or retired records, ignoring example IDs in instructions. Start at `CG-001` when none have been assigned. Never reuse retired IDs.
- Distinguish engineering lessons from personal preferences. Prefer project-local guidance for project-specific requirements; a capture request alone does not authorize editing other project files.
- State applicability and concrete action, with exceptions where useful. Include a validation status, and record detailed validation/evidence in [rule-history.md](rule-history.md).
- Keep only the short background needed to understand a lesson. Remove credentials, personal information, customer data, proprietary code, and raw conversation transcripts.
- Preserve IDs when revising. Record retired IDs after merges or removal, including the merge target or removal reason. Removing rule text does not remove its Git history.

## Quick index

| ID | Scope | Core rule |
| --- | --- | --- |
| `CG-001` | `flex2-spec` contract changes | Update `flex2-spec` and generate/consume the new client before dependent coding; no local substitute DTOs |
| `CG-002` | SQL / ORM queries | Review touched queries for predicates, indexes, joins, pagination, and N+1; distinguish static vs measured |
| `CG-003` | Linear tickets | Keep title and description brief and scoped to what the ticket does; omit design/AC/test plans |
| `CG-004` | Feature / project designs | Follow the standard section order in [project-documents.md](project-documents.md); clarify unclear Must-have items |
| `CG-005` | Project doc destination | Save under Notion `Projects` ([config.json](../config.json)) titled `{issue_identifier} {issue_title}` |
| `CG-006` | Document language | All Notion documents must be English; Obsidian follows its own conversation/vault rules |
| `CG-007` | Pre-PR validation & report | Test in a lower env first and save report as a Notion child of Design; PR carries link only |
| `CG-008` | Full feature lifecycle | Follow Before Design → Notion Design → Implementation → After Implementation ([feature-lifecycle.md](feature-lifecycle.md)) |
| `CG-009` | Implementation | Reuse established code first; deliver the smallest complete change without weakening safeguards |
| `CG-010` | Lower-env selection | Assess `dev` coverage first; get explicit human approval before deploying/testing outside `dev` |
| `CG-011` | API optional inputs | Guard and test absent, explicit `null`, and empty (`[]`/`{}`/`""`) consistently across layers |

## Active rules

### CG-001: Update flex2-spec and generate the client before dependent implementation

- **Type**: Engineering lesson; user-required integration workflow.
- **Applicability**: A coding task depends on an API contract change in `flex2-spec`, in any project consuming that contract.
- **Action**: Update `flex2-spec` first, obtain the new client version, generate or regenerate the client, and consume it before starting dependent implementation. Do not create local API models, duplicate DTOs, or handwritten replacement types. If blocked, report the blocker and pause dependent implementation.
- **Exceptions**: Tasks not changing `flex2-spec` continue with the existing client. Unrelated internal domain models are outside scope.
- **Validation**: Pending real-task validation ([history](rule-history.md#cg-001-update-flex2-spec-and-generate-the-client-before-dependent-implementation)).

### CG-002: Review SQL for optimization opportunities

- **Type**: Engineering lesson; user-required review workflow.
- **Applicability**: A coding task includes SQL-related code (direct SQL, ORM, or query builder).
- **Action**: Review relevant queries for predicates, index usage, join strategy, unnecessary columns/rows, sorting/pagination, and N+1 access. Weigh read gains against write/storage costs. Report concrete opportunities or a no-change rationale, distinguishing evidence from assumptions; never claim measured gains without measurements.
- **Exceptions**: Does not require changing an already suitable query or auditing unrelated database code.
- **Validation**: Pending real-task validation ([history](rule-history.md#cg-002-review-sql-for-optimization-opportunities)).

### CG-003: Keep Linear ticket descriptions brief and scoped to what the ticket does

- **Type**: Personal preference; ticket-writing convention.
- **Applicability**: Creating or rewriting a Linear ticket description in any project.
- **Action**: Keep title and description short, stating only what the ticket will do. Omit background/context, design, implementation details, acceptance criteria, in/out-of-scope lists, risks, and test plans (including collapsible notes sections).
- **Exceptions**: Include a specific item if the user requests it or a chosen ticket template requires it.
- **Validation**: Pending real-task validation ([history](rule-history.md#cg-003-keep-linear-ticket-descriptions-brief-and-scoped-to-what-the-ticket-does)).

### CG-004: Structure feature and project design documents with the standard section set

- **Type**: Personal preference; design-document convention.
- **Applicability**: Explicit feature/project/design document requests, or the Design stage of a full feature under `CG-008`. Do not apply to tickets, PRs, or consultations.
- **Action**: Follow the two-tier section structure in [project-documents.md](project-documents.md#prepare-the-design): use **Lightweight Design** (6 core sections: `Context`, `Problem & Goals`, `In Scope & Out of Scope`, `Design & Implementation Plan`, `Acceptance Criteria`, `How to Test`) for single-service medium features, and **Full Design** (all 12 `Must have` sections plus relevant `Nice to have` sections in exact order) for large, cross-team, money-movement, or architecture-changing work. Ask the user if the tier is uncertain. When a required section in the chosen tier lacks confirmed content or is unclear, ask specific questions before filling it in or marking it `TBD`; never invent owners, dates, or metrics.
- **Exceptions**: A user-selected template, tier, or explicit section list takes precedence.
- **Validation**: Pending real-task validation ([history](rule-history.md#cg-004-structure-feature-and-project-design-documents-with-the-standard-section-set)).

### CG-005: Save project documents under Notion Projects with the Linear ticket title

- **Type**: Personal preference; project-document placement and naming convention.
- **Applicability**: Creating or saving project documentation (including designs) through `coding-write`.
- **Action**: Read destination and title format from [config.json](../config.json) and follow [project-documents.md](project-documents.md). Create the page directly under the configured Notion `Projects` parent, titled `{issue_identifier} {issue_title}` (faithful English translation if non-English, without renaming the Linear issue). Verify parent, title, body, and URL after saving.
- **Exceptions**: Explicit destinations or draft-only requests take precedence; reuse an identified existing design for the same feature. Execution test reports belong directly under the design page (`CG-007`). Report blockers rather than inventing data.
- **Validation**: Pending live Notion/Linear validation ([history](rule-history.md#cg-005-save-project-documents-under-notion-projects-with-the-linear-ticket-title)).

### CG-006: Write every Notion document in English without imposing that requirement on Obsidian

- **Type**: Personal preference; destination-specific document language.
- **Applicability**: Creating or updating any Notion document in any location.
- **Action**: Follow [global.md#document-language](../../../guidance/global.md#document-language). Write Notion titles, headings, body prose, tables, captions, diagram labels, and explanatory quotations in English, preserving technical identifiers and links. Read back to verify when accessible.
- **Exceptions**: Does not apply to Obsidian (follow conversation language and vault rules). Does not authorize translating read-only sources or bulk-rewriting untouched existing content.
- **Validation**: Pending live document validation ([history](rule-history.md#cg-006-write-every-notion-document-in-english-without-imposing-that-requirement-on-obsidian)).

### CG-007: Test in a lower environment before creating a PR and save the report as a Notion child of the design document

- **Type**: Personal preference; pre-PR validation requirement.
- **Applicability**: Before creating any PR (including draft PRs), and during After Implementation in a full feature under `CG-008`.
- **Action**: Follow [pre-pr-validation.md](pre-pr-validation.md) and `CG-010`. Test the proposed revision in a lower environment (local/mock/CI alone is insufficient). Save the English Test Report directly under the design page using `test_reports` in [config.json](../config.json), read back to verify parent/revision/URL, and put **only the report link** in the PR description (never copy the report body/summary into PR text or the design body). Refresh on later invalidating changes.
- **Exceptions**: Missing environment, deployment, design, Notion access, or report persistence blocks PR creation. If deployment requires a PR first, explain the conflict and ask for explicit direction.
- **Validation**: Pending real-task validation ([history](rule-history.md#cg-007-test-in-a-lower-environment-before-creating-a-pr-and-save-the-report-as-a-notion-child-of-the-design-document)).

### CG-008: Develop features through discussion, Notion design, implementation, and tested delivery

- **Type**: Personal preference; staged feature-development workflow.
- **Applicability**: Full feature implementation or material behavior changes. Keep stage-only, ticket-only, document-only, review-only, consultation, and narrow mechanical-edit requests within their actual scope.
- **Action**: Follow [feature-lifecycle.md](feature-lifecycle.md): Before Design (grounded discussion of business/Notion context, interfaces, SQL, monitoring, logging, performance, validation, and alternatives) → Design (English Notion design under `CG-004`–`CG-006`, reviewed before dependent coding) → Implementation (`CG-009` + applicable rules) → After Implementation (`CG-010` + `CG-007` child report). Reuse already approved designs and decisions.
- **Exceptions**: User may explicitly narrow the task/stage; universal pre-PR requirements still apply whenever a PR is requested.
- **Validation**: Pending real-task validation ([history](rule-history.md#cg-008-develop-features-through-discussion-notion-design-implementation-and-tested-delivery)).

### CG-009: Prefer reuse and the smallest complete implementation without weakening safeguards

- **Type**: Engineering lesson; user-requested implementation convention inspired by Ponytail.
- **Applicability**: Implementing, fixing, or refactoring code.
- **Action**: Inspect callers, consumers, tests, fixtures, and configuration first. Prefer established project implementations/conventions, then standard libraries/installed dependencies; add new code or dependencies only when justified. Deliver the complete behavior as a small, understandable change without speculative abstractions, wrappers, or unrelated cleanup. Preserve validation, error handling, security, data safety, accessibility, and requested behavior.
- **Exceptions**: Minimum size never overrides correctness, readability, conventions, or required verification.
- **Validation**: Pending real-task validation ([history](rule-history.md#cg-009-prefer-reuse-and-the-smallest-complete-implementation-without-weakening-safeguards)).

### CG-010: Evaluate dev coverage first and require human approval for another test environment

- **Type**: Personal preference; environment-selection and deployment/testing approval requirement.
- **Applicability**: Planning or executing environment-based tests (including After Implementation and pre-PR validation).
- **Action**: Follow [pre-pr-validation.md#assess-dev-coverage-before-selecting-an-environment](pre-pr-validation.md#assess-dev-coverage-before-selecting-an-environment). Assess `dev` coverage first; if sufficient, deploy and test in `dev`. Otherwise explain the missing coverage, name the proposed environment and scope, and wait for explicit human approval before deploying or testing outside `dev`. Record the assessment and any approval in the Notion test-report child.
- **Exceptions**: Unknown coverage, unavailable `dev` access, or failed deployment does not authorize autonomous fallback. Re-approval is not needed for the same already-approved target and scope.
- **Validation**: Pending real-task validation ([history](rule-history.md#cg-010-evaluate-dev-coverage-first-and-require-human-approval-for-another-test-environment)).

### CG-011: Handle both null and empty values for API inputs

- **Type**: Engineering lesson; user-required API correctness check.
- **Applicability**: Implementing, changing, or reviewing an API endpoint (request parsing, generated models, controller/service mapping, and downstream queries/calls) for optional lists, maps, or strings.
- **Action**: Decide and verify intended behavior for absent, explicit `null`, and empty (`[]`, `{}`, `""`) inputs across every layer, accounting for transport/model defaults (e.g., omitted query param → `null` vs omitted JSON field → `[]`). Guard downstream uses identically (e.g., skip filter for both null and empty), keep GET/POST parity, and add tests for both `null` and empty cases.
- **Exceptions**: When the contract intentionally distinguishes `null` vs empty, document and test that distinction. Required fields rejected by validation need only validation tests.
- **Validation**: Pending real-task validation ([history](rule-history.md#cg-011-handle-both-null-and-empty-values-for-api-inputs)).

## Retired IDs

None yet.
