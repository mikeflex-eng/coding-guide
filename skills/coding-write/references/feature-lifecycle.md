# Four-Stage Feature Development

This is the default workflow for a requested feature or material behavior change. Read the current rule library first. The user requested these stages; do not replace them with an upstream plugin's process. Reuse existing concrete decisions, source evidence, and approved designs. Scale discussion and document detail to the feature while preserving required sections and real validation.

Pure consultation, ticket-only, standalone document, review-only, mechanical-edit, and explicit stage-only requests keep their own scope. Do not implement a feature just because the user requested a design discussion. Conversely, a full feature request includes the Notion design and test-report artifacts described here without requiring the user to separately request those routine workflow outputs. Current user instructions can narrow that scope.

## 1. Before Design

Read before asking. Inspect the user-selected issue, available requirements, relevant code and callers, existing project conventions, and actual related Notion business-document bodies. Understand the current behavior and intended change; distinguish documented business rules, observed implementation, deployment evidence, and assumptions. For material cross-module interactions, read the relevant counterpart implementation and identify the revisions used. Do not infer business requirements from symbol names or treat previews as full documentation. Report inaccessible or contradictory sources and resolve gaps that would materially change the design.

Discuss the feature with the user before finalizing its design. Explain what is known, the business goal, and which decisions remain. Ask focused questions whose answers change the result, preferably the highest-impact unresolved question first. Do not ask the user to repeat facts already supplied by the task or repository, or reopen decisions they already made. Separate the user's decisions from your proposals and make material assumptions visible.

Cover the following where applicable; this is discussion territory, not a fixed questionnaire or a requirement to invent changes in every dimension:

| Area | Evidence and decisions to establish |
| --- | --- |
| Business and Notion context | Actors, motivation, current and desired flows, calculations, state transitions, failure behavior, scope, acceptance conditions, and discrepancies between documents and code. |
| Interfaces and integrations | Existing and new callers, endpoints/events, request and response contracts, defaults, compatibility, generated clients, sequencing, and synchronous/asynchronous boundaries. |
| SQL and data | Relevant schema and queries, predicates and indexes, joins, pagination, round trips, transactions, concurrency, data compatibility, and migration needs; apply CG-002. |
| Monitoring | Existing metrics, traces, dashboards, alerts, business outcomes, and how changed success, failure, retry, or latency paths affect detection. |
| Logging | Useful structured context, correlation, failures, and diagnostic coverage; avoid unnecessary sensitive data, duplicate noise, and excessive volume. |
| Performance | Expected workloads, data sizes, latency/throughput needs, database/external-call counts, resource use, and evidence that can distinguish a real issue from speculation. |
| Validation and delivery | Required scenarios and whether dev can cover them, access and deployment order, gaps needing an explicitly human-approved alternative environment, rollback constraints, the design page, and the required report child. |

These areas are not exhaustive. Add security, authorization, data-loss, accessibility, or other concerns when the feature makes them relevant. Mark a supported no-impact conclusion instead of fabricating a design change. Use diagrams or a concrete data example when they clarify a material flow or choice.

Compare meaningful alternatives and trade-offs, recommending the simplest complete option consistent with the requirements and codebase. Present two or three real alternatives when those exist, not artificial choices for a fixed count. If there is only one sensible approach or the user delegated the choice, explain the choice and rationale. Continue discussion until material requirements and design choices are settled enough to write; do not substitute a generic proposal for an explicit request to brainstorm.

## 2. Design

Write or update the design document using CG-004's required section set and the [Notion document workflow](project-documents.md). New designs are English pages directly under the configured Projects parent, titled from the actual Linear issue. Reuse an identified project design when continuing the same feature, preserving user edits. Missing mandatory facts are discussed with the user as CG-004 requires; do not invent owners, dates, metrics, or decisions.

Keep expected behavior and acceptance conditions in the relevant goals, scope, acceptance, interface, and data sections. Keep dependency-ordered implementation tasks, affected components, meaningful checks, and completion conditions in Implementation Plan. A specification and a task plan are parts of the design unless the user explicitly needs separate artifacts; do not automatically create five documents or import upstream repository paths. If flex2-spec owns an API contract, keep that contract authoritative and link it rather than maintaining a competing hand-written copy.

Show the concrete design and its material choices to the user before implementation. Prior approval of the same design counts; do not ask again after authorization is already established. If material decisions or the design have not been reviewed, request that review before dependent implementation. A new design page that could not be saved is still an unsaved draft; report the blocker rather than claiming the Notion design stage is complete. A request limited to this stage stops here.

## 3. Implementation

Use the agreed design and plan. Preserve every applicable existing rule, including flex2-spec/client ordering and SQL review. Before changing shared behavior, inspect the affected callers, consumers, tests, fixtures, configuration, and exports so the solution is complete across its real impact surface.

Apply CG-009: reuse established project implementations and conventions first, then suitable standard-library/platform capabilities or installed dependencies, and add new code or dependencies only when justified. Avoid speculative abstractions, options, wrappers, frameworks, and unrelated cleanup. Optimize for a small understandable complete solution, not line-count reduction. Preserve validation, meaningful error handling, security, data safety, accessibility, and explicitly requested behavior.

Implement in coherent, dependency-ordered steps following the `Implementation Plan` in the approved design (for example: spec/client update → data/SQL layer → service logic → controller/API → tests). Run relevant compilation and unit checks after each completed step before moving to the next, rather than deferring all testing until the end. When the user requests parallelizing independent implementation tasks across Orca workers, keep each worker scoped to a concrete step from the plan. Tests should detect an actual defect or protect a relevant invariant, not mirror the implementation. Do not introduce local API models to evade CG-001. If new evidence changes the agreed behavior or approach, explain the impact and revisit the affected discussion/design before proceeding with that material change; routine implementation choices need not restart the workflow.

Keep the plan and design accurate as implementation progresses. Record actual deviations and unresolved limitations without inventing completion. Do not apply the framework's default commit/push preference to unrelated business-repository changes; follow the user's actual authorization there.

Before moving to `After Implementation`, run an **Implementation Exit Check** and report its status:

- **CG-001**: Any `flex2-spec` contract change uses the updated generated client with no handwritten DTOs or local substitute models.
- **CG-002**: New or modified SQL/ORM queries have been reviewed for optimization opportunities or documented as needing no change.
- **CG-011**: New or modified optional API inputs (including shared GET/POST paths) handle and test `absent`, explicit `null`, and empty (`[]`, `{}`, `""`) values consistently.
- **Local checks & review**: Affected local build and unit/integration tests pass; for large or money-movement changes, note that the user can run an independent `/coding-review` (optionally with a cross-family model in a separate tab or worker) before lower-environment deployment.

## 4. After Implementation

Review the completed change against the design and acceptance conditions. Assess dev coverage first under CG-010. If dev covers the required scenarios, deploy the proposed revision there, verify the deployed version, and test it. Otherwise, explain the missing coverage, name the proposed environment and deployment/test scope, and wait for explicit human approval before deploying or testing outside dev. Unknown coverage, failed dev deployment, or unavailable dev access does not authorize an autonomous fallback. Preserve the existing local, integration, regression, and environment checks under CG-007, including meaningful normal, error, boundary, and integration scenarios. Identify the commit/build/image actually tested; neither deployment nor approval alone proves passing behavior.

For full feature delivery, publish the actual results in an English Notion Test Report page directly under that feature's design page, using the [test-report workflow](pre-pr-validation.md). Preserve the existing report fields, evidence, failed/skipped/blocked outcomes, and rerun history. Test planning remains in How to Test; actual execution evidence belongs in the child report. Neither an inline design section, a PR body/comment, a chat response, nor a local draft substitutes for the requested child page.

Read the saved child back and verify its parent, content, revision, and URL. Report the design and report links and the actual completion status. When creating the PR, include the verified Notion report-child link in its description without copying the report body or result summary; other normal PR description content is unaffected. Failed checks can be documented honestly, but do not mark validation complete or create a PR until the required lower-environment tests pass and the report child is saved and verified. This applies to draft PRs too. If access, deployment order, or the report destination is blocked, explain the precise gap; do not fabricate evidence or silently downgrade the requirement.

## Inspiration and adaptation

- [Superpowers brainstorming](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/brainstorming/SKILL.md): inspect context before questions, explore intent and material alternatives, discuss a concrete design before implementation. Local user preferences determine the Notion destination and document structure.
- [Ponytail core skill](https://github.com/DietrichGebert/ponytail/blob/ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10/skills/ponytail/SKILL.md): reuse first and make the smallest complete change without removing required safeguards or verification.

These references informed the workflow; their full prompts are not loaded as additional runtime instructions. No upstream plugin installation, lifecycle hook, visual server, forced subagent, separate plan file, cost dashboard, response-length limit, or automatic business-repository commit is required. Both local hosts execute the same shared workflow using their available tools.
