# Coding Read Rule Library

Maintain this library through coding-read rule or its learn alias using the [shared workflow](../../../references/learn.md). Reading rule IDs use the `CR-` namespace. Do not capture a lesson without explicit user intent, copy it into the writing library, or promote it to global instructions automatically.

## Active rules

### CR-001: Explain business meaning by comparing Notion documentation with source code

- **Type**: Personal preference; evidence-grounded learning workflow.
- **Applicability**: Learning a codebase, business domain, or system flow, including ramp-up and knowledge-learning requests.
- **Action**: Start with the business problem, actors, goals, and relevant business rules. Find and actually read related Notion document bodies and relevant source code. Trace the entry point, decisions, dependencies, persistence, and outcomes. Explain how the implementation supports the business process. Cite the documents and precise code locations used. Distinguish documented intent, implemented behavior, and observed runtime evidence; explicitly identify mismatches and unknowns.
- **Exceptions**: If relevant Notion documents cannot be found or read, state the coverage gap and label a useful code-only explanation as such. Titles, previews, and inferred meanings are not document evidence. Access problems do not authorize installing connectors, changing accounts, or inventing content.
- **Validation**: Pending real-task validation. A flow explanation connects business purpose to concrete code and actual document content, or explicitly states missing documentation. Unverified deployment status and document/code differences remain visible.
- **Evidence**: User requirements captured on 2026-12-03: combine business logic and related Notion business documentation with code when ramping up or learning a repository.

### CR-002: Teach from first principles with plain language and progressive detail

- **Type**: Personal preference; beginner-oriented explanation style.
- **Applicability**: Explanations produced during codebase or business-domain learning.
- **Action**: Assume no prior domain knowledge. Begin with what the system does and why it exists, then explain one concrete flow before introducing implementation detail. Define unfamiliar business and technical terms on first use. Prefer short, connected explanations and useful analogies; explain their limits. Relate classes and methods back to their business role instead of presenting a call-stack dump. Use respectful adult language rather than a childish tone. Scale depth to the user's question and develop large topics in coherent stages.
- **Exceptions**: Follow an explicit request for advanced detail or a concise answer. Do not force quizzes, repeat material already understood, or block progress with questions that available context answers.
- **Validation**: Pending real-task validation. A newcomer can follow the business story and key decisions without unexplained jargon; code details clarify that story rather than replacing it.
- **Evidence**: User requirements captured on 2026-12-03: explain learning material very simply, as if teaching someone with no background.

### CR-003: Show the process with an evidence-grounded flowchart

- **Type**: Personal preference; visual learning convention.
- **Applicability**: Explaining a business process, system interaction, or nontrivial code execution flow.
- **Action**: Include a readable flowchart covering the relevant entry, main steps, key decisions, and outcomes. Use a sequence diagram when call order or synchronous versus asynchronous interactions need explanation. Prefer supported Mermaid diagrams; use clear business labels and connect them to code in nearby prose. Keep diagrams scoped to the question. Mark hypothetical or undocumented steps rather than depicting them as established behavior.
- **Exceptions**: A single factual definition need not have an artificial flowchart. If diagram rendering is unavailable, provide a readable text flow. Add diagrams only when they explain a real relationship or flow.
- **Validation**: Pending real-task validation. Each depicted step and branch is supported by the cited code or documentation, or clearly marked as illustrative or uncertain; the happy path and material decision points are understandable.
- **Evidence**: User requirements captured on 2026-12-03: draw flowcharts when explaining business logic and code.

### CR-004: Walk one consistent example through the data flow

- **Type**: Personal preference; concrete learning convention.
- **Applicability**: Explaining a process that receives, transforms, stores, or passes data.
- **Action**: Use one concrete example consistently from input to output. Show important fields and values, where they originate, relevant validation and transformations, branch decisions, state or database changes, and downstream results. A small stage/input/action/output table can complement the flowchart. Include an evidence-supported alternate or failure path when it helps explain the question. Use synthetic, clearly labeled values instead of sensitive production data, and use actual field names only when verified from sources.
- **Exceptions**: Mark illustrative fields or payloads as conceptual when the actual schema is unavailable. Do not invent authoritative schemas, query results, business rules, or runtime observations. A concept with no meaningful data flow does not require a contrived example.
- **Validation**: Pending real-task validation. The same example can be traced across the explanation and diagram with consistent values and states; observed facts, synthetic values, and unknowns remain distinguishable.
- **Evidence**: User requirements captured on 2026-12-03: use data-flow examples to make repository and business learning understandable.

### CR-005: Read the latest counterpart implementation and explain cross-module interactions

- **Type**: Personal preference; cross-module learning convention.
- **Applicability**: The flow being explained interacts with another module, service, or repository.
- **Action**: Identify the counterpart and read the relevant code on both sides of the interaction, not just the caller, generated client, interface, or documentation. Verify the counterpart's latest relevant source using the user's requested branch or version, or its current default branch when none is specified. Refresh remote references when needed and permitted, and inspect the source without switching branches, discarding local edits, or merging into a business checkout merely to read it. Cite the branch or version and commit actually inspected; do not describe an unrefreshed local checkout as latest. Explain the business purpose, trigger, caller-to-callee path, request or event data, callee decisions, state changes and side effects, response or downstream event, and how the caller uses the result. Cover material synchronous/asynchronous boundaries, errors, retries, and idempotency where supported by code. Extend the flowchart or sequence diagram and the consistent data example from CR-003 and CR-004 across this boundary.
- **Exceptions**: Limit reading to code needed for the interaction rather than recursively auditing all dependencies. If the consuming project uses an older dependency or contract than the counterpart's latest code, distinguish the versions and explain compatibility differences; latest source does not prove the deployed behavior. If counterpart source or freshness cannot be verified, name the module, missing evidence, and resulting limits. Do not substitute a client stub or an inferred implementation and claim complete interaction coverage.
- **Validation**: Pending real-task validation. An explanation identifies inspected source revisions on both sides, traces concrete data across the boundary, and supports the interaction details with counterpart code. Missing access, version differences, and runtime uncertainty are explicit.
- **Evidence**: Explicit user instruction captured on 2026-12-03: when a flow interacts with another module, read the relevant latest code in that module and explain the interaction in detail. No counterpart repository was refreshed or analyzed during rule capture.

### CR-006: Evaluate architecture against business functionality and summarize evidence-backed pros and cons

- **Type**: Personal preference; architecture-evaluation workflow.
- **Applicability**: An explicit evaluate request or equivalent request to assess the current code structure and system architecture, rather than ordinary explanation alone.
- **Action**: Follow the [evaluation workflow](evaluate.md). Use actual business functionality, relevant Notion documentation, current source, counterpart implementations, and available operational evidence to assess architectural fitness. Critically examine responsibilities and boundaries, dependencies and interfaces, data consistency, performance, monitoring/logging, testability, operability, and other relevant constraints. Independently assess the user's suggestions as proposals to test, not conclusions to endorse. Evaluate their assumptions, business fit, expected benefits, costs, and failure modes against the actual system and established engineering principles and industry practice; explain where those principles apply and where local constraints justify a different choice. State whether to adopt, adjust, reject, or defer each material proposal, with evidence, trade-offs, and any missing information needed to decide. Connect each material opinion to concrete evidence and business impact. Explain supported strengths and weaknesses in an explicit Pros and Cons summary, distinguish bugs from intentional trade-offs and unverified hypotheses, and prioritize improvements with alternatives, costs, and risks. Retain the beginner-friendly explanation, diagrams, and concrete data examples where useful.
- **Exceptions**: Do not agree merely because the user proposed an approach or disagree merely to appear independent. Respect explicit business requirements and task constraints while distinguishing them from proposed technical solutions; surface material conflicts rather than silently overriding them. Industry common sense is a reasoning aid, not a substitute for system evidence or a universal best-practice mandate; state uncertainty and verify material technology-specific claims when needed. Do not impose a preferred architecture, manufacture findings or equal pros/cons counts, infer production behavior from source alone, or present missing evidence as a confirmed defect. Ordinary reading does not automatically request an architecture critique. Evaluation is read-only and does not authorize implementation, ticket creation, documentation publication, or PR comments. A revision-specific change review uses coding-review instead.
- **Validation**: Pending real-task validation. The assessment maps business functions to the actual system, gives specific critical judgments and a supported Pros/Cons summary, explains improvement priorities and trade-offs, and makes source scope and uncertainty explicit. When the user proposes a change, the assessment tests its assumptions and business fit, applies relevant engineering principles with their limits, and gives a reasoned recommendation instead of echoing the proposal. For example, a proposed service extraction must be assessed against actual business boundaries, consistency requirements, and operational costs rather than accepted because microservices are common. It performs no unsolicited mutations or external publication.
- **Evidence**: Explicit user instruction captured on 2026-12-10: add evaluate capability to coding-read to assess the current code structure and system from an architecture perspective, grounded in business functionality, with critical opinions and a summary of pros and cons. On 2026-12-16, the user additionally required independent evaluation of their suggestions based on actual business circumstances and industry common sense rather than automatic agreement. No business-repository evaluation was performed during this rule update.

## Retired IDs

None yet.
