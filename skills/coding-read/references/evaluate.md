# Evaluate: Business-Grounded Architecture Assessment

Use this workflow for coding-read evaluate or an equivalent request to assess the current code structure or system architecture. Read the latest [reading rules](rules.md), including CR-006. Apply the existing business-document, beginner-explanation, diagram, data-example, and counterpart-code rules where relevant.

## Scope and evidence

Identify the system, repository, modules, and business capabilities being assessed. Use the current context to resolve a clear target; ask only when material ambiguity remains. Bound a broad request to a useful set of representative business flows and direct dependencies, state that scope, and do not claim to have audited unread repositories or the entire deployed estate.

Read actual relevant Notion business-document bodies and the source implementing those capabilities. Establish actors, business outcomes, invariants, normal and failure flows, important constraints, and known non-functional needs. Trace the current entry points, dependencies, data ownership, state changes, persistence, events, and deployment boundaries before judging the structure. Inspect relevant counterpart code under CR-005 rather than inferring an external module from a caller or client stub.

Record the branch/commit or working-tree scope actually inspected, documentation sections, and material gaps. A repository's newest code, a design document, and the deployed version are different evidence. Use accessible existing traffic, latency, failure, team, or operational information where it informs a conclusion; do not invent production scale, incidents, requirements, ownership, or measurements. If a source is inaccessible or the business intent is uncertain, continue the useful assessment with explicit limits and identify the evidence needed to resolve them.

## Reconstruct the current architecture

Explain what the system does for the business, then show how the relevant modules and services cooperate. Use an as-is component/flow diagram and walk one consistent, clearly synthetic example through important transformations, state transitions, calls, and storage. Cite the code and documentation supporting the map. Keep current behavior, undocumented assumptions, and proposed changes visually and verbally distinct.

Go beyond a directory listing: explain where business decisions live, which component owns data and state, and why a boundary matters. Follow evidence-supported failure or alternate paths when they expose coupling, consistency, or operational implications. Explain technical terms in plain language; do not replace the evaluation with a call-stack dump or force an artificial example where none is meaningful.

## Evaluate fitness to the actual business

Use these lenses where relevant, stating a supported no-impact or unknown conclusion when appropriate. They are prompts for analysis, not a mandatory finding count or a requirement to recommend changes in every category.

| Lens | Questions tied to business outcomes |
| --- | --- |
| Business responsibility and module boundaries | Are business rules and invariants owned in clear places? Does a single business change require unrelated modules to change together? Are important decisions duplicated or hidden in infrastructure glue? |
| Coupling, cohesion, and dependency direction | Which components depend on each other, and what does that make hard to change, test, or release? Are shared abstractions useful or merely spreading implementation details? |
| Interfaces and cross-module behavior | Do APIs/events and generated contracts express the actual workflow? How are compatibility, synchronous/asynchronous sequencing, and failures handled on both sides? |
| Data, consistency, and safety | Who owns state? Do transactions, concurrency, retries, idempotency, migrations, and partial failure protect the relevant business invariant and prevent data loss or duplication? |
| Performance and capacity | What work happens per request/job, including SQL, fan-out, external calls, locks, memory, and queues? Relate static concerns to actual known data volumes and workloads; distinguish plausible risk from measured impact. |
| Security and isolation | Where are trust boundaries, authorization decisions, tenant/data isolation, and sensitive information handled? Explain actual business exposure rather than asserting a generic security concern. |
| Monitoring and operations | Can operators observe the business outcome, identify a failed stage, correlate logs/traces, detect latency/failure changes, and recover? Inspect actual definitions when available rather than equating a log statement with working monitoring. |
| Testability and changeability | Can important business cases and failures be exercised with meaningful tests? Which dependencies, hidden state, or mixed responsibilities make regression checks and local reasoning difficult? |
| Deployment and evolution | How do service/module boundaries, flags, contracts, migrations, rollout/rollback, and ownership affect safe delivery? Does the structure support known upcoming needs without speculative machinery? |
| Complexity and proportionality | Does each layer, dependency, configuration surface, or architectural pattern solve an actual constraint? Could a smaller change preserve useful properties without a broad rewrite? |

Do not judge by personal style or assume that microservices, a monolith, an event bus, a particular folder layout, or more layers is inherently better. Existing simplicity may be a strength, and an apparent limitation may be an intentional trade-off. Assess both the benefit and cost under the same explicit business context.

## Be critical, specific, and balanced

For each material criticism, identify the current structural decision, concrete code/document evidence, affected business flow, triggering situation, and consequence. Explain whether it is a demonstrated defect, an architectural limitation, an intentional trade-off, or a hypothesis needing runtime evidence. State material uncertainty and what would verify it. Terms such as tightly coupled, unscalable, or hard to maintain require an explanation of the actual dependency and business cost, not just a label.

Retain supported strengths as well as weaknesses. Summarize explicit Pros and Cons for the current architecture; do not pad either side to create equal counts or praise the system merely to agree with the user. If evidence for a claimed benefit or cost is missing, say so. Strategic architecture feedback is not restricted to coding-review's P0-P2 PR-comment format, but speculative concerns must not be presented as established defects.

Recommend improvements in a useful order based on business impact, confidence, implementation/migration cost, dependencies, and operational risk. Prefer targeted changes that preserve existing strengths over an unexplained rewrite. For meaningful alternatives, explain what improves, what becomes worse, and when the cost is justified. Label suggestions as recommendations rather than user decisions or committed tasks. Do not infer an owner, deadline, performance target, or approval.

## Deliver the assessment in the conversation

Adapt the depth to the request while covering:

1. Business purpose, assessment scope, inspected revisions, and important evidence gaps.
2. The as-is architecture and a representative business/data flow, with a useful diagram.
3. Material critical observations with evidence, concrete business consequences, and uncertainty.
4. A Pros and Cons summary, preferably a comparison table linking benefits and costs to their conditions and sources.
5. Prioritized recommendations and alternatives, including migration/operational trade-offs and the measurements or decisions still needed.

Explain the judgment clearly rather than only teaching how the code works. A conclusion that the current structure fits the actual requirements is valid when supported; do not invent defects to appear critical. Optional improvement priorities are not a requirement to assign arbitrary numerical scores.

The default output is a read-only conversation assessment, not a code edit, ticket, saved project document, or published PR review. Do not run deployments, migrations, mutating queries, load tests, paid calls, or broad external scans merely to strengthen the assessment. Existing read-only operational evidence can be used within available permissions, with incomplete access disclosed. If the user later requests an implementation, document publication, or a specific PR review, use coding-write or coding-review for that distinct task without claiming this assessment authorizes those actions.
