# Project Document Destination and Naming

## Scope and configuration

Read `project_documents` in [config.json](../config.json) freshly before creating project documentation. It is the single source for the default Notion parent, reference child name, and title format. The user supplied this destination and described the desired relationship as Projects containing project1. That example's live structure has not yet been inspected; do not claim its properties or layout were verified.

A request to create or save project documentation, including design and general project documents, uses this default destination without asking the user to choose a location again. Explicit destinations and draft-only, chat-only, or local-only instructions take precedence. A code-only task, a ticket-only task, a learning explanation, or maintaining this skill does not by itself request a new Notion page.

## Prepare the title and document

1. Identify the actual related Linear issue from the user's request or verified current task context. Obtain its identifier and full title from the issue itself through available authorized tools, or use an unambiguous identifier and exact title the user supplied. If only an identifier is given, retrieve its title rather than inventing one. If the issue is missing or ambiguous and the title cannot be established, ask for the relevant issue information before publishing; do not create a Linear issue just to name the document.
2. Format the Notion title using the configured template, for example `SET-123 create service`. The example is illustrative, not a real issue to fetch or a page to create. Include the issue identifier once and preserve the ticket title rather than substituting a generic title such as Design Doc or project1. Include the issue link in the document when its actual URL is available; do not fabricate an issue URL.
3. Apply the writing rules appropriate to the requested document. In particular, keep CG-004's required-section and clarification behavior for a document within that rule's scope. This destination preference does not justify inventing missing owners, dates, acceptance criteria, or design decisions, or copying the example child's body as a mandatory template.

## Create the actual child page

1. Use the current host's authorized Notion connector, or an available already-authenticated browser/app when the connector cannot perform the task. Use available Linear access for ticket lookup. Follow [host adapters](../../../references/hosts.md) and the current host's permission rules; do not require Codex-only or Claude-only tool names.
2. Open or retrieve the exact configured parent by its supplied ID/URL. Inspect its current hierarchy and the example child when accessible. The requested relationship is a new page under Projects, like the user's project1 example: not a sibling page, a workspace-root page, a heading appended to Projects, or merely a link to an unrelated page. Do not guess a database schema or silently choose another parent if the actual target differs; resolve a material mismatch before writing.
3. Create a new child page for the requested new document, using the configured parent and Linear-derived title, and save the prepared content. An explicit update request should edit the identified existing page instead of creating a new one. Do not overwrite another document or the project1 example merely because its title resembles this task.
4. Recover any page already created for this same request before retrying a timed-out or uncertain creation. Verify its parent, title, and content rather than creating duplicates or assuming an unrelated same-title page is the result. If the outcome remains ambiguous, report it before another creation attempt.
5. Read the saved result back and verify its actual parent relationship, exact title, content, and returned page URL. Report the usable Notion link. A created empty page is not a successfully saved document, and a parent-page URL is not the new page's URL.

If Notion or Linear access is unavailable, explain which lookup or write could not be performed, keep any useful draft clearly labeled as unsaved, and request the missing connection or issue information only when necessary. Never claim a live hierarchy check or page creation succeeded without evidence. Setting this preference does not itself create a document or change sharing permissions.
