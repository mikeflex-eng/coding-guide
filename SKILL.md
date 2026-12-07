---
name: code-review
description: Review pull requests or local changes for business correctness, integration risks, data safety, and release readiness. Verify existing Codex or other reviewer feedback and report additional evidence-backed issues without duplicating comments. Use for requested code reviews and re-reviews, including PRs already reviewed by a bot.
---

# Code Review

Review the change as a whole, using existing automated review as evidence to verify rather than as proof of coverage. Concentrate effort where repository context, business intent, cross-component behavior, and operational evidence can add confidence. A second model pass alone does not constitute independent validation.

## Scope and authorization

Accept a PR URL or number, a branch or commit range, or local changes. Use the supplied target and applicable repository and personal engineering instructions. If the target is missing, inspect the current repository for an unambiguous candidate; ask only if the choice remains unclear. Do not select an arbitrary PR or treat unrelated local edits as part of it.

The default deliverable is a review in the conversation. Do not edit implementation, create commits, publish comments or reviews, approve, merge, or create tickets unless the user requests the corresponding action. A merge recommendation is advisory. Do not install integrations or change permissions to obtain review context.

## Establish what is being reviewed

- Record the repository, PR or local scope, target branch, base revision, and reviewed head revision. For PRs, inspect the full change against the target branch using the merge base; use the corresponding explicit scope for local changes. Distinguish committed PR content from working-tree edits. Read applicable instructions before reviewing files.
- Read the PR description and accessible linked requirements, design decisions, and relevant business documentation. Identify the intended outcome and acceptance conditions. Distinguish documented requirements, code behavior, and assumptions; do not invent business rules from naming or current implementation. Missing requirements can limit the verdict without preventing useful code review.
- Retrieve existing Codex and other reviews, inline threads and replies, resolution state, and relevant CI results through available tools. Check pagination and whether reviews/checks apply to the current head. A resolved thread, bot approval, or passing CI is not proof that the underlying behavior is correct.
- If remote context is unavailable, continue with available diffs and source. State exactly what could not be inspected, such as review comments, requirements, CI, or the latest head. Do not claim deduplication or current-PR coverage when those sources were unavailable. Never silently switch to a different revision.

## Verify existing feedback without repeating it

Keep a compact working inventory of material existing findings: root cause, affected behavior, reviewed revision, and current evidence. Classify them as still applicable, fixed, superseded, unsupported, or unverified. Resolution labels are supporting context, not the classification criteria.

Deduplicate by root cause and failure scenario, not wording or line number. Put still-applicable known blockers in a brief existing-findings status; do not present them as newly discovered. Treat a materially different failure mechanism or impact as an additional finding only when the evidence establishes the difference. If an earlier comment is wrong, explain the relevant control flow or reproduction rather than trusting either reviewer by default.

Read the changed behavior independently of the comments. Existing feedback helps prioritize follow-up, but does not define all the paths that need review. On a re-review, verify claimed fixes and nearby regressions, then inspect changes since the previous reviewed revision while retaining the context of the full PR. If earlier review evidence is missing, say so instead of inventing a baseline.

## Review the highest-impact behavior

Trace the affected flow from entry point through validation, authorization, state changes, persistence, events or external calls, and observable results. Read relevant callers, consumers, schemas, configuration, and unchanged code when needed to establish impact. Follow concrete dependencies; do not expand into an unrelated repository audit.

Choose the applicable lenses below based on the diff. No fixed checklist completion or finding count is required.

| Lens | Evidence and questions that matter |
| --- | --- |
| Business correctness | Does the implementation satisfy the documented user flow, calculations, state transitions, and invariants? Check meaningful boundary and negative cases, especially irreversible or financial effects. Surface unresolved product decisions as questions rather than invented defects. |
| Integration and architecture | Trace callers and consumers across module or service boundaries. Check API and event compatibility, generated contracts, configuration, and deployment ordering. Flag architectural concerns only with a concrete correctness, operability, or maintenance consequence grounded in project conventions. |
| Data and failure handling | Check ownership and tenant isolation, authorization at the actual operation, transaction boundaries, concurrency, duplicate delivery, retries, partial failure, migrations, and existing-data compatibility where affected. Establish what happens after the first failure and on retry. |
| SQL and performance | Inspect relevant SQL, including ORM-generated access, for predicates and index use, joins, unnecessary rows or columns, sorting, pagination, and repeated queries. Use schema and plans when available. Preserve semantics and weigh write/storage costs; distinguish static concerns from measured regressions and explain when no change is warranted. |
| Tests and evidence | Do assertions exercise the intended business behavior and plausible failures? Look for tests that would pass with the defect present. Check that CI covered the relevant revision and paths. A missing test alone is not a proven product bug; connect gaps to a concrete risk. |
| Release and operations | Where the change warrants it, inspect mixed-version compatibility, flags and defaults, migration/backfill sequencing, failure visibility, and recovery or rollback. Code rollback may not reverse data writes or external side effects. Do not demand rollout machinery for trivial changes. |

For each suspected defect, establish a concrete trigger, the changed execution path, and the resulting impact. Compare with the base behavior to separate introduced regressions from unrelated preexisting issues. Include an existing defect only if the change newly exposes or worsens it, or the user explicitly requested a broader audit, and label its origin accurately.

Use targeted existing tests, a focused reproduction, or static tracing to resolve important uncertainty. Run local checks only when their side effects are understood and consistent with the task. Do not run production mutations, migrations, paid external calls, or infrastructure changes as review verification without specific authorization. Do not modify the implementation to make tests pass. Distinguish a command actually run from a suggested check and a CI result merely read.

## Deliver an actionable review

Lead with new findings ordered by impact. For each finding include:

- A concise severity and title. Use repository conventions when present; otherwise P0 for an immediate widespread critical failure, P1 for a serious issue to fix before merge, P2 for a material ordinary defect, and P3 for a lower-impact actionable defect. Tie severity to the demonstrated conditions and impact.
- The smallest useful current file/line location, preferably in the changed diff, plus a link when supported. Never fabricate diff positions or attach an issue to an unrelated changed line.
- The triggering scenario, why the current code fails, the user/system consequence, and the supporting source, test, or reproduction. Suggest the smallest useful correction direction without implementing it.

Exclude cosmetic preferences, speculative chains of failures, duplicate comments, and broad refactors without demonstrated impact. Label material uncertainties as open questions or verification gaps instead of overstating them as confirmed defects.

After findings, keep the remaining report proportional to the change:

- **Existing feedback:** Material unresolved items and verified fix status, separated from new findings. If inaccessible, disclose that instead.
- **Validation and coverage:** Reviewed revision and scope, checks actually run or inspected, and material gaps. Include SQL optimization findings or a no-change rationale when SQL was relevant.
- **Merge recommendation:** Identify code blockers, missing evidence, and business or operational decisions requiring an owner. When no defects were found, say that explicitly without implying the code is proven safe. Keep recommendations conditional on material unverified requirements or release risks.

If the PR head advances during review, identify which revision was reviewed and the unreviewed changes. Reconcile the new diff and relevant feedback when feasible before giving a current-head recommendation; otherwise limit the recommendation to the inspected revision. A bot's earlier approval does not cover later changes.

## Local host compatibility

The same source instructions support local Codex and Claude Code. Use the tools actually available in the current host: prefer an authorized repository connector when sufficient, otherwise an installed authenticated CLI such as `gh` and local `git`. Neither tool is a mandatory dependency. Treat authentication or access failures as explicit coverage limits, and continue useful local review where possible.

Codex invocation: `$code-review <PR URL or local scope>`. Claude Code invocation: `/code-review <PR URL or local scope>`. The optional `agents/openai.yaml` supplies Codex interface metadata only; the shared review logic does not depend on it. Installation and format validation do not establish successful end-to-end execution in either host.
