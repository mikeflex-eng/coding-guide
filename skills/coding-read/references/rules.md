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

## Retired IDs

None yet.
