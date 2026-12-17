---
name: coding-write
description: Develop features through Before Design discussion, Notion Design, minimal complete Implementation, and After Implementation testing with a Notion test-report child page. Also apply relevant rules to code reviews, tickets, and project documentation. Use rule for writing lessons and global for shared personal instructions. Shared by local Codex and Claude Code.
effort: high
---

# Coding Write

Improve engineering deliverables with a maintained rule library. Use this skill for code, tickets, design documents, and other project documents, including ticket-only and document-only work. Use [coding-read](../coding-read/SKILL.md) when the goal is learning a business flow or codebase rather than producing or reviewing an engineering deliverable. Reading code and documents to implement a task remains part of this workflow.

For a requested formal PR or local-change quality review, use [coding-review](../coding-review/SKILL.md), retaining applicable writing rules as context. Its review-only workflow produces P0-P2 suggestions in the conversation without publishing comments or editing implementation; a review request does not trigger this feature-development lifecycle.

## Modes

- **Work** (default): Read the latest [writing rules](references/rules.md), then follow the task workflow below. Do not require a maintenance command to apply existing rules.
- **`rule`**: Maintain only this skill's writing rules through the [shared rule workflow](../../references/learn.md). Preserve existing `CG-001` through `CG-004` IDs and continue the `CG-` namespace; do not renumber them during this rename. Bare `rule`, `rule list`, or `rule show` displays rules without writing; `rule show CG-001` displays that active or retired rule. Viewing a missing ID does not create it.
- **`learn`**: Backward-compatible alias for `rule`, including its read-only bare invocation.
- **`global`**: Use the [shared global workflow](../../references/global.md) to view or maintain [one shared personal instruction file](../../guidance/global.md), the same destination as coding-read global. Bare `global`, `global list`, and `global show` are read-only.

Treat mode words as leading arguments or explicit maintenance intent, not incidental words in a coding task. Explicit add, revise, merge, or remove requests authorize the named edit; praise, discussion, and drafts do not. Accept any input language. Saved repository content must be English under the [shared maintenance conventions](../../references/learn.md). Follow the [shared document-language policy](../../guidance/global.md#document-language): all Notion documents must be English, while Obsidian follows its own conversation and vault rules without an English-only requirement. Conversational replies and other artifacts follow the user's requested language.

## Task workflow

Read the latest [writing rules](references/rules.md), identify the task goal, and load only the additional workflow references needed for that task:

- **Narrow mechanical code edit or bug fix**: Apply `rules.md` directly (especially `CG-001`, `CG-002`, `CG-009`, `CG-011`); do not load design templates or impose the full feature lifecycle. Load [pre-pr-validation.md](references/pre-pr-validation.md) only if creating a PR.
- **Ticket-only task**: Apply `CG-003` (and `CG-006` only if writing to Notion).
- **Standalone design or project document**: Read [project-documents.md](references/project-documents.md) (`CG-004`–`CG-006`).
- **Full feature or material behavior change**: Read [feature-lifecycle.md](references/feature-lifecycle.md) (`CG-008`), loading [project-documents.md](references/project-documents.md) during Design and [pre-pr-validation.md](references/pre-pr-validation.md) during After Implementation / before any PR.

Full feature development, including new functionality and material behavior changes, uses the four-stage lifecycle by default:

| Stage | Required outcome |
| --- | --- |
| Before Design | Read current code and relevant Notion business documents; discuss requirements, interfaces, SQL, monitoring, logging, performance, business logic, and material alternatives before settling the design. |
| Design | Write or update the project design in Notion using CG-004 through CG-006. Keep the specification and implementation tasks in that document; review the concrete design with the user before dependent implementation. |
| Implementation | Implement the agreed design, preserving all applicable rules. Use CG-009's reuse-first, minimal-complete-change principles without removing required behavior or safeguards. |
| After Implementation | Assess dev coverage first under CG-010. If sufficient, deploy the proposed revision to dev and test there. Otherwise, explain the gap and proposed environment, and wait for explicit human approval before deploying or testing outside dev. Deliver the actual report as a separate Notion child of the design page under CG-007. |

The [document workflow](references/project-documents.md), [test-report workflow](references/pre-pr-validation.md), and [configuration](config.json) define the two page levels: Projects contains the design page; the design page contains Test Report pages. Use the [dev-first assessment and approval gate](references/pre-pr-validation.md#assess-dev-coverage-before-selecting-an-environment) before environment deployment or testing; choosing a non-dev target is not an autonomous fallback. Keep report content in the Notion child rather than the design body or PR text. The PR description must include the verified report-child link, without copying its body or result summary. Other normal PR description content is unaffected. Before creating any PR, including a draft, required lower-environment tests must pass and the report child must be saved and verified.

Reuse already established requirements and an existing approved design; do not restart discussion or create duplicate pages merely to satisfy stage labels. Keep ticket-only, document-only, review-only, pure consultation, narrowly scoped mechanical changes, and explicit stage-only requests within their actual scope. They do not automatically authorize an entire feature implementation. A full feature request now includes design and report artifacts by default; a code-only mechanical edit does not create them automatically. The universal pre-PR requirement still applies if a PR is requested, regardless of task size.

For tickets and standalone documents, check applicable writing rules, scope, required sections, evidence, and unresolved facts. Do not impose a design template on tickets or every general document, run implementation tests merely to draft a plan, or claim proposed work was implemented. Surface material conflicts or missing decisions without inventing them.

Report the stage reached, deliverable links, actual validation, and material limits; never equate implementation with verified delivery. Read-only consultation or maintenance of this skill does not itself create live project pages, deploy code, or run business-environment tests. Use available authorized tools for a real feature task; an unreachable service is a coverage or delivery blocker, not proof that a save succeeded.

If the library is empty, perform the task normally without inventing accumulated lessons. Ordinary deliverables do not authorize maintaining project instruction files, capturing new rules, or committing business-project changes under this skill's maintenance policy.

Explicit maintenance of this skill or its rule/global content follows the [default commit-and-push policy](../../references/learn.md#git-and-permissions). Read [host adapters](../../references/hosts.md) when locating sources or handling a host limitation. Skill matching and natural-language rules are not mechanical test or merge gates.
