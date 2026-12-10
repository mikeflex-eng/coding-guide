---
name: coding-review
description: Review pull requests or local changes for existing API behavior, real business logic, performance, and monitoring impact. Verify existing Codex or other reviewer feedback, then suggest evidence-backed review comments only in the conversation without posting to the PR. Use for requested code reviews and re-reviews, including PRs already reviewed by a bot.
---

# Coding Review

Review the change as a whole, using existing automated review as evidence to verify rather than as proof of coverage. Concentrate effort where repository context, business intent, cross-component behavior, and operational evidence can add confidence. A second model pass alone does not constitute independent validation.

## Scope and authorization

Accept a PR URL or number, a branch or commit range, or local changes. Use the supplied target and applicable repository and personal engineering instructions. If the target is missing, inspect the current repository for an unambiguous candidate; ask only if the choice remains unclear. Do not select an arbitrary PR or treat unrelated local edits as part of it.

This skill produces suggested review comments only in the conversation. Do not post to the PR, create a pending review, reply to or resolve review threads, approve, request changes, or merge through repository tools. Reading existing reviews is permitted. Publishing requires a separate explicit user instruction; a request to review or generate comments does not authorize it. Do not edit implementation, create commits or tickets, install integrations, or change permissions as part of this review workflow.

## Establish what is being reviewed

- Record the repository, PR or local scope, target branch, base revision, and reviewed head revision. For PRs, inspect the full change against the target branch using the merge base; use the corresponding explicit scope for local changes. Distinguish committed PR content from working-tree edits. Read applicable instructions before reviewing files.
- Read the PR description and the actual contents of accessible linked requirements, design decisions, and relevant business documentation; titles and search snippets are insufficient. Establish the real actors, business flow, state transitions, calculations, and acceptance conditions affected by the change, then trace them through implementation and callers. Use tests and representative examples as corroborating evidence, not as substitutes for business intent. Distinguish documented requirements, observed code behavior, and assumptions; do not invent business rules from naming or current implementation. If sources conflict or business context is unavailable, flag the specific uncertainty and continue the review that the evidence supports.
- Retrieve existing Codex and other reviews, inline threads and replies, resolution state, and relevant CI results through available tools. Check pagination and whether reviews/checks apply to the current head. A resolved thread, bot approval, or passing CI is not proof that the underlying behavior is correct.
- If remote context is unavailable, continue with available diffs and source. State exactly what could not be inspected, such as review comments, requirements, CI, or the latest head. Do not claim deduplication or current-PR coverage when those sources were unavailable. Never silently switch to a different revision.

## Verify existing feedback without repeating it

Keep a compact working inventory of material existing findings: root cause, affected behavior, reviewed revision, and current evidence. Classify them as still applicable, fixed, superseded, unsupported, or unverified. Resolution labels are supporting context, not the classification criteria.

Deduplicate by root cause and failure scenario, not wording or line number. Track still-applicable known blockers internally; do not draft duplicate comments or present them as newly discovered. Treat a materially different failure mechanism or impact as an additional suggestion only when the evidence establishes the difference. If an earlier comment is wrong, verify the relevant control flow or reproduction rather than trusting either reviewer by default; draft a clarification only when it adds actionable evidence.

Read the changed behavior independently of the comments. Existing feedback helps prioritize follow-up, but does not define all the paths that need review. On a re-review, verify claimed fixes and nearby regressions, then inspect changes since the previous reviewed revision while retaining the context of the full PR. If earlier review evidence is missing, say so instead of inventing a baseline.

## Review the highest-impact behavior

Trace the affected flow from entry point through validation, authorization, state changes, persistence, events or external calls, and observable results. Read relevant callers, consumers, schemas, configuration, and unchanged code when needed to establish impact. Follow concrete dependencies; do not expand into an unrelated repository audit.

Identify the APIs involved, including existing endpoints indirectly affected by shared services, repositories, serializers, middleware, or configuration. For each affected existing API, compare base and head behavior for the same meaningful requests and caller states. Review validation and defaults, authorization, response data and error semantics, filtering/order/pagination, state changes and side effects, and downstream callers as applicable. An unchanged route or schema does not establish unchanged functionality. Distinguish intentional requirement changes from regressions and identify callers that still depend on the previous behavior. Inspect regression tests or perform a focused safe check when useful; do not claim all APIs were traced when dependency evidence is incomplete.

Always assess existing API functionality, real business logic, performance, and monitoring impact. Keep a compact internal coverage record of the affected paths, evidence, conclusions, and gaps for these four dimensions. A dimension with no relevant impact needs a supported no-impact rationale, not an invented finding. Use the remaining lenses where applicable; no finding count is required.

| Lens | Evidence and questions that matter |
| --- | --- |
| Existing API functionality | Compare before/after behavior for affected existing APIs and their callers, including endpoints reached through changed shared code. Check preserved business behavior as well as contract compatibility, and whether tests cover relevant existing flows. |
| Business correctness | Does the implementation satisfy the documented user flow, calculations, state transitions, and invariants? Check meaningful boundary and negative cases, especially irreversible or financial effects. Surface unresolved product decisions as questions rather than invented defects. |
| Integration and architecture | Trace callers and consumers across module or service boundaries. Check API and event compatibility, generated contracts, configuration, and deployment ordering. Flag architectural concerns only with a concrete correctness, operability, or maintenance consequence grounded in project conventions. |
| Data and failure handling | Check ownership and tenant isolation, authorization at the actual operation, transaction boundaries, concurrency, duplicate delivery, retries, partial failure, migrations, and existing-data compatibility where affected. Establish what happens after the first failure and on retry. |
| Performance | Compare work per request or job before and after the change: algorithmic complexity, database and external-call counts, fan-out, batching, caching, payload size, CPU/memory, blocking I/O, locks and contention, timeouts, retries, and resource-pool pressure where affected. Relate plausible latency, throughput, and resource impact to actual business workloads and available traffic/data-volume evidence. Use existing measurements or safe focused checks when available. Do not invent production scale or claim measured regressions from static reasoning alone. |
| SQL optimization | Inspect relevant SQL, including ORM-generated access, for predicates and index use, joins, unnecessary rows or columns, sorting, pagination, and repeated queries. Use schema and plans when available. Preserve semantics and weigh write/storage costs; distinguish static concerns from measured regressions and keep an internal rationale when no change is warranted. |
| Monitoring impact | Trace changed success, failure, retry, and latency paths through logs, metrics, traces, dashboards, alerts, and business monitoring where present. Check whether altered status codes, swallowed errors, renamed signals, changed labels or sampling break detection or existing queries, and whether failures retain useful correlation and diagnostic context. Assess new blind spots, duplicate/noisy signals, high-cardinality labels, and telemetry overhead. Inspect actual monitoring definitions and instrumentation when accessible; report access gaps and do not infer working alerts merely from logging code. Recommend additional signals only for a concrete changed failure or business outcome. |
| Tests and evidence | Do assertions exercise the intended business behavior and plausible failures? Look for tests that would pass with the defect present. Check that CI covered the relevant revision and paths. A missing test alone is not a proven product bug; connect gaps to a concrete risk. |
| Release and operations | Where the change warrants it, inspect mixed-version compatibility, flags and defaults, migration/backfill sequencing, failure visibility, and recovery or rollback. Code rollback may not reverse data writes or external side effects. Do not demand rollout machinery for trivial changes. |

For each suspected defect, establish a concrete trigger, the changed execution path, and the resulting impact. Compare with the base behavior to separate introduced regressions from unrelated preexisting issues. Include an existing defect only if the change newly exposes or worsens it, or the user explicitly requested a broader audit, and label its origin accurately.

Use targeted existing tests, a focused reproduction, or static tracing to resolve important uncertainty. Run local checks only when their side effects are understood and consistent with the task. Do not run production mutations, migrations, paid external calls, or infrastructure changes as review verification without specific authorization. Do not modify the implementation to make tests pass. Distinguish a command actually run from a suggested check and a CI result merely read.

## Suggest review comments in the conversation

Output only P0, P1, and P2 actionable draft review comments ordered by impact, ready for the user to inspect and copy. Omit P3, P4, and equivalent lower-priority issues, including from suggested questions and scope notes. Do not inflate severity to include a lower-priority issue. Do not publish comments or use tools that attach them to the PR. For each suggested comment include:

- A concise severity and title. Use P0 for an immediate widespread critical failure, P1 for a serious issue to fix before merge, and P2 for a material ordinary defect. Map repository severity conventions to these levels when needed, preserving the demonstrated conditions and impact and excluding anything below P2.
- The smallest useful current file/line location, preferably in the changed diff, plus a link when supported. Never fabricate diff positions or attach an issue to an unrelated changed line.
- The triggering scenario, why the current code fails, the user/system consequence, and the supporting source, test, or reproduction. Suggest the smallest useful correction direction without implementing it.
- Identify the affected existing API or business flow when applicable. Make the comment understandable to a PR author who has not read this conversation.

Exclude cosmetic preferences, speculative chains of failures, duplicate comments, and broad refactors without demonstrated impact. A material business or monitoring uncertainty may be phrased as a suggested review question with its evidence and consequence; do not label an unanswered question as a confirmed defect.

Keep the response focused on comment suggestions. Do not append a general review report, checklist, merge recommendation, or a recap of existing comments. A short scope note may identify the reviewed revision and material verification limits so the suggestions do not imply unsupported coverage. If no additional P0-P2 comments are supported, say so without inventing suggestions or implying the change is proven safe.

If the PR head advances during review, identify which revision was reviewed and the unreviewed changes. Reconcile the new diff, comment locations, and relevant feedback when feasible before finalizing suggestions; otherwise limit them to the inspected revision. A bot's earlier approval does not cover later changes.

## Local host compatibility

The same source instructions support local Codex and Claude Code. Use the tools actually available in the current host: prefer an authorized repository connector when sufficient, otherwise an installed authenticated CLI such as `gh` and local `git`. Neither tool is a mandatory dependency. Treat authentication or access failures as explicit coverage limits, and continue useful local review where possible.

Codex invocation: `$coding-review <PR URL or local scope>`. Claude Code invocation: `/coding-review <PR URL or local scope>`. The optional `agents/openai.yaml` supplies Codex interface metadata only; the shared review logic does not depend on it. Installation and format validation do not establish successful end-to-end execution in either host.

This skill is part of the shared coding-guide repository alongside coding-read and coding-write. See [host adapters](../../references/hosts.md) for physical source paths and discovery entries. Explicit maintenance of this skill follows the [shared maintenance policy](../../references/learn.md); ordinary review requests remain conversation-only and do not authorize repository or PR mutations.
