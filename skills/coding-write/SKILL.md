---
name: coding-write
description: Implement, modify, or review code and create, update, or review tickets and project documentation, including design and general documents, using personal engineering rules. Use rule for writing-specific lessons and global for shared personal instructions. Shared by local Codex and Claude Code.
---

# Coding Write

Improve engineering deliverables with a maintained rule library. Use this skill for code, tickets, design documents, and other project documents, including ticket-only and document-only work. Use [coding-read](../coding-read/SKILL.md) when the goal is learning a business flow or codebase rather than producing or reviewing an engineering deliverable. Reading code and documents to implement a task remains part of this workflow.

## Modes

- **Work** (default): Read the latest [writing rules](references/rules.md), then follow the task workflow below. Do not require a maintenance command to apply existing rules.
- **`rule`**: Maintain only this skill's writing rules through the [shared rule workflow](../../references/learn.md). Preserve existing `CG-001` through `CG-004` IDs and continue the `CG-` namespace; do not renumber them during this rename. Bare `rule`, `rule list`, or `rule show` displays rules without writing; `rule show CG-001` displays that active or retired rule. Viewing a missing ID does not create it.
- **`learn`**: Backward-compatible alias for `rule`, including its read-only bare invocation.
- **`global`**: Use the [shared global workflow](../../references/global.md) to view or maintain [one shared personal instruction file](../../guidance/global.md), the same destination as coding-read global. Bare `global`, `global list`, and `global show` are read-only.

Treat mode words as leading arguments or explicit maintenance intent, not incidental words in a coding task. Explicit add, revise, merge, or remove requests authorize the named edit; praise, discussion, and drafts do not. Accept any input language. Saved repository content must be English under the [shared maintenance conventions](../../references/learn.md). Follow the [shared document-language policy](../../guidance/global.md#document-language): all Notion documents must be English, while Obsidian follows its own conversation and vault rules without an English-only requirement. Conversational replies and other artifacts follow the user's requested language.

## Task workflow

1. Identify the requested artifact: code, ticket, design document, or other project document. Select applicable rules using the task, project conventions, source material, and relevant implementation. Respect every rule's applicability and exceptions; leave unrelated rules out of the task.
2. Apply rules before drafting or changing the artifact. Ticket rules apply to ticket-only tasks and document rules to document-only tasks. Do not impose a design-document section set on a ticket or every general document. Follow the user's chosen template and rule-specific exceptions. Surface material conflicts or missing assumptions without silently rewriting the library.
   For project-document creation or saving, also read the [destination and naming workflow](references/project-documents.md) and [configuration](config.json). By default, create a new Notion child page under the configured Projects parent and title it from the related Linear issue. Explicit draft-only or destination instructions override this default; code-only and ticket-only tasks do not create pages automatically.
3. Validate the requested outcome. For code, reuse appropriate project checks and add tests when they meaningfully verify behavior or risk. For tickets and documents, check scope, applicable writing rules, required sections, evidence, and unresolved facts. Do not execute implementation prerequisites or code tests merely to draft an artifact; do not represent proposed work as implemented or verified.
   Before creating any PR, including a draft PR, apply CG-007 and the [pre-PR validation workflow](references/pre-pr-validation.md): complete the relevant lower-environment tests and save the actual Test Report in the project's design document. Keep the report out of the PR description. Do not create the PR while testing or report persistence is blocked.
4. Report the result, actual validation, and material limitations. Mention rule IDs when they affected important decisions, without reciting the entire library. An external ticket or document action needs authorization from the user's actual task and available host tools; skill selection alone grants no publication permission.

If the library is empty, perform the task normally without inventing accumulated lessons. Ordinary deliverables do not authorize maintaining project instruction files, capturing new rules, or committing business-project changes under this skill's maintenance policy.

Explicit maintenance of this skill or its rule/global content follows the [default commit-and-push policy](../../references/learn.md#git-and-permissions). Read [host adapters](../../references/hosts.md) when locating sources or handling a host limitation. Skill matching and natural-language rules are not mechanical test or merge gates.
