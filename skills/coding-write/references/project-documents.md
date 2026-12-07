# Project Design and Document Delivery

## Scope and configuration

Read project_documents in [config.json](../config.json) freshly for project designs and general project documents. It is the single source for the default Projects parent, example child name, and Linear-derived title. The user described Projects containing project1; its live layout has not yet been inspected. Verify the actual target at runtime rather than claiming the example was validated during framework maintenance.

A full feature request includes the [Design stage](feature-lifecycle.md#2-design) by default, even without a separate request to write documentation. An explicit request to create or save a project document also uses this destination. Reuse an identified existing design when continuing the same feature. Explicit destinations and draft-only, chat-only, local-only, or stage-limited instructions take precedence. Narrow mechanical code edits, tickets, learning explanations, and framework maintenance do not by themselves create project pages.

Execution test reports have a different parent and title policy: read test_reports in the same configuration and use the [test-report workflow](pre-pr-validation.md). After Implementation and before any PR, CG-007 requires an actual Notion report child of the design page. Do not place the report directly under Projects or embed it in the design body. Preserve existing historical reports rather than migrating or deleting them without a request.

## Prepare the design

1. Establish the actual related Linear issue and its full title from the user, verified current task context, or authorized issue access. If only the issue identifier is known, retrieve the title rather than inventing it. Ask about materially missing or ambiguous issue information before publishing; do not create a Linear issue just to name a document.
2. Use the configured project title template, such as SET-123 create service. This is an illustrative example, not an issue to fetch or a page to create. Include the identifier once; use the exact English issue title or a faithful English translation without renaming the issue. Add its actual link when available; do not invent URLs.
3. Apply CG-004 in a feature's Design stage or an explicitly requested design-level document. Preserve every required section, the established clarification behavior, and meaningful optional sections. Record confirmed expected behavior and acceptance conditions as the specification, and dependency-ordered implementation tasks with validation under Implementation Plan. Do not create separate spec/task/implementation pages unless the user requests them.
4. Distinguish decisions confirmed during Before Design from proposals, open questions, and actual implementation. Do not invent owners, dates, metrics, or decisions, copy the example page as a mandatory template, or impose the design section set on unrelated documents.
5. Apply CG-006 and the [shared language policy](../../../guidance/global.md#document-language): Notion titles, body, headings, tables, captions, and diagram labels are English. Obsidian remains governed by its own language rules.

## Save the design under Projects

1. Use available authorized Notion and Linear tools or an available authenticated browser/app, following [host adapters](../../../references/hosts.md). Do not require tools exclusive to the other host or install integrations as a side effect.
2. Retrieve the exact configured Projects parent ID/URL and inspect the relevant hierarchy, including the example child if accessible. A new design is a real child page under this parent, not a sibling, root page, heading, or link to an unrelated page. Resolve material hierarchy or schema mismatches before writing rather than guessing.
3. For a new feature, create the named English design page and save its prepared content. For a continuation or explicit update, edit the verified existing design, preserving user edits instead of creating duplicates or overwriting project1.
4. Recover a page already created for this same request before retrying uncertain or timed-out creation. Verify identity, parent, title, and content; a same-title page alone is not sufficient proof. Report unresolved ambiguity before another creation attempt.
5. Read the saved design back and verify its actual parent, Linear-derived English title, intended content, and returned URL. Review the concrete design with the user before dependent implementation as the lifecycle requires; prior authorization of the same design need not be repeated. An unsaved or empty page is not completion of the Design stage.

If required source or write access is unavailable, name the specific missing lookup or save, keep any useful draft explicitly unsaved, and resolve the blocker without falsely claiming publication. A default destination is not authorization to change sharing, rename issues, install connectors, or publish unrelated documents.
