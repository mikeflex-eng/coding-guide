# Project Design and Document Delivery

## Scope and configuration

Read project_documents in [config.json](../config.json) freshly for project designs and general project documents. It is the single source for the default Projects parent, example child name, and Linear-derived title. The user described Projects containing project1; its live layout has not yet been inspected. Verify the actual target at runtime rather than claiming the example was validated during framework maintenance.

A full feature request includes the [Design stage](feature-lifecycle.md#2-design) by default, even without a separate request to write documentation. An explicit request to create or save a project document also uses this destination. Reuse an identified existing design when continuing the same feature. Explicit destinations and draft-only, chat-only, local-only, or stage-limited instructions take precedence. Narrow mechanical code edits, tickets, learning explanations, and framework maintenance do not by themselves create project pages.

Execution test reports have a different parent and title policy: read test_reports in the same configuration and use the [test-report workflow](pre-pr-validation.md). After Implementation and before any PR, CG-007 requires an actual Notion report child of the design page. Do not place the report directly under Projects or embed it in the design body. Preserve existing historical reports rather than migrating or deleting them without a request.

## Prepare the design

1. Establish the actual related Linear issue and its full title from the user, verified current task context, or authorized issue access. If only the issue identifier is known, retrieve the title rather than inventing it. Ask about materially missing or ambiguous issue information before publishing; do not create a Linear issue just to name a document.
2. Use the configured project title template, such as SET-123 create service. This is an illustrative example, not an issue to fetch or a page to create. Include the identifier once; use the exact English issue title or a faithful English translation without renaming the issue. Add its actual link when available; do not invent URLs.
3. Apply CG-004 in a feature's Design stage or an explicitly requested design-level document. Choose the tier matching the task scope (ask if uncertain; a user-specified tier or section list always takes precedence):

   - **Lightweight Design** (default for single-service, medium-scope features): include all 6 core sections below in order, plus any optional sections from the full table only when they add real value (do not force questions or `TBD` for omitted optional sections).
     1. `Context` — Background, current state, and why the work is happening now
     2. `Problem & Goals` — The problem to solve and expected outcome
     3. `In Scope & Out of Scope` — Explicit delivery boundary to prevent scope creep
     4. `Design & Implementation Plan` — Approach, interfaces, SQL/monitoring/logging impacts, and dependency-ordered implementation tasks
     5. `Acceptance Criteria` — Verifiable completion conditions
     6. `How to Test` — Test scenarios, edge cases, and lower-environment coverage plan

   - **Full Design** (for large, cross-team, money-movement, or architecture-changing features): use the standard 20-section table below in exact order, including every `Must have` section and relevant `Nice to have` sections.

   For any required section in the chosen tier that lacks confirmed content or is unclear, ask the user specific questions before filling it in or marking it `TBD`; never invent owners, dates, or metrics. Keep expected behavior and acceptance conditions in the relevant sections, and dependency-ordered implementation tasks with validation under `Design & Implementation Plan` / `Implementation Plan`. Do not create separate spec/task/implementation pages unless the user requests them. If `flex2-spec` owns an API contract, keep that contract authoritative and link it rather than maintaining a competing hand-written copy.

   | Category | Priority | Section | Content |
   | --- | --- | --- | --- |
   | Must have | P0 | Context | Project background, current state, and why the work is happening now |
   | Must have | P0 | Problem & Goals | The problem to solve and the expected outcome |
   | Must have | P0 | In Scope | What this effort explicitly delivers |
   | Must have | P0 | Out of Scope | What this effort explicitly does not do, to prevent scope creep |
   | Must have | P0 | Acceptance Criteria | Verifiable completion conditions that define when the work can be accepted |
   | Must have | P1 | Users & Use Cases | Target users, core usage scenarios, and flows |
   | Must have | P1 | Ownership & Stakeholders | Owner, contributors, reviewers, and decision makers |
   | Must have | P1 | Design | Overall approach, system interactions, and interface or data design |
   | Must have | P1 | Implementation Plan | How the work will land, task breakdown, and implementation order |
   | Must have | P1 | Dependencies & Constraints | Prerequisites, external collaboration, and schedule or technical limits |
   | Must have | P1 | Risks & Mitigations | Main risks, their impact, and how to avoid or respond to them |
   | Must have | P1 | How to Test | Test approach, key scenarios, edge cases, and validation environments |
   | Nice to have | P2 | Success Metrics | Post-launch metrics, baseline, target values, and observation period |
   | Nice to have | P2 | Non-functional Requirements | Performance, security, privacy, availability, and compatibility requirements |
   | Nice to have | P2 | Milestones & Deliverables | Phases, deliverables per phase, and key dates |
   | Nice to have | P2 | Rollout & Rollback | Release, gradual rollout, data migration, and rollback plan |
   | Nice to have | P2 | Observability & Operations | Logging, monitoring, alerting, troubleshooting, and maintenance ownership |
   | Nice to have | P2 | Open Questions | Unresolved questions, their owners, and resolution deadlines |
   | Nice to have | P3 | Alternatives & Trade-offs | Alternatives considered, the selection rationale, and accepted trade-offs |
   | Nice to have | P3 | Decision Log & References | Key decisions, plus links to related documents, design files, and discussions |
4. Distinguish decisions confirmed during Before Design from proposals, open questions, and actual implementation. Do not invent owners, dates, metrics, or decisions, copy the example page as a mandatory template, or impose the design section set on unrelated documents.
5. Apply CG-006 and the [shared language policy](../../../guidance/global.md#document-language): Notion titles, body, headings, tables, captions, and diagram labels are English. Obsidian remains governed by its own language rules.

## Save the design under Projects

1. Use available authorized Notion and Linear tools or an available authenticated browser/app, following [host adapters](../../../references/hosts.md). Do not require tools exclusive to the other host or install integrations as a side effect.
2. Retrieve the exact configured Projects parent ID/URL and inspect the relevant hierarchy, including the example child if accessible. A new design is a real child page under this parent, not a sibling, root page, heading, or link to an unrelated page. Resolve material hierarchy or schema mismatches before writing rather than guessing.
3. For a new feature, create the named English design page and save its prepared content. For a continuation or explicit update, edit the verified existing design, preserving user edits instead of creating duplicates or overwriting project1.
4. Recover a page already created for this same request before retrying uncertain or timed-out creation. Verify identity, parent, title, and content; a same-title page alone is not sufficient proof. Report unresolved ambiguity before another creation attempt.
5. Read the saved design back and verify its actual parent, Linear-derived English title, intended content, and returned URL. Review the concrete design with the user before dependent implementation as the lifecycle requires; prior authorization of the same design need not be repeated. An unsaved or empty page is not completion of the Design stage.

If required source or write access is unavailable, name the specific missing lookup or save, keep any useful draft explicitly unsaved, and resolve the blocker without falsely claiming publication. A default destination is not authorization to change sharing, rename issues, install connectors, or publish unrelated documents.
