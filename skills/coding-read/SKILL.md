---
name: coding-read
description: Learn or ramp up on a codebase, business domain, or system. Read relevant Notion business documentation and source code, then explain them for a beginner using flowcharts and concrete data-flow examples. Use rule for reading-specific lessons and global for shared personal instructions. Shared by local Codex and Claude Code.
---

# Coding Read

Help the user understand a system's business purpose and actual implementation. Use this skill for codebase reading, onboarding, knowledge learning, and explanations. Use [coding-write](../coding-write/SKILL.md) for implementation, tickets, and project documents, and [coding-review](../coding-review/SKILL.md) for a requested PR or local-change quality review. For mixed requests, explain first and use the appropriate skill for the requested deliverable; do not turn learning into unsolicited implementation or review publication.

## Modes

- **Read** (default): Read the latest [reading rules](references/rules.md), then follow the learning workflow below. Apply these rules even when the user describes the learning goal without explicitly naming this skill.
- **`rule`**: Maintain only this skill's reading rules through the [shared rule workflow](../../references/learn.md). IDs use `CR-001`, `CR-002`, and so on. Bare `rule`, `rule list`, or `rule show` displays rules without writing; `rule show CR-001` displays that active or retired rule. A missing ID is not created by viewing it.
- **`learn`**: Alias for `rule`, including its read-only bare invocation. It means capture a reusable lesson, not start the default codebase-learning workflow.
- **`global`**: Use the [shared global workflow](../../references/global.md) to view or maintain [one shared personal instruction file](../../guidance/global.md), the same destination as coding-write global. Bare `global`, `global list`, and `global show` only display content and link status.

Treat mode words as leading arguments or explicit maintenance intent, not incidental words in a learning question. Explicit add, revise, merge, or remove requests authorize the corresponding maintenance edit; praise, discussion, and draft-only requests do not. Accept any input language. Saved repository content must be English under the [shared maintenance conventions](../../references/learn.md); explanations follow the user's language.

## Learning workflow

1. **Bound the question**: Identify the repository, business flow, and the user's learning goal using available context. Ask only for material missing information. For a broad repository request, provide an initial business map, then develop one coherent flow before expanding. Do not require the user to already know the architecture or terminology.
2. **Ground business context**: Find and actually read relevant Notion business documents using the current host's available, already authorized connector or authenticated browser. Read the relevant body and necessary linked sections, not just titles or previews. Use business documents to identify actors, goals, rules, and intended outcomes. If no related document is found or access is unavailable, report that specific gap and continue with clearly labeled code-only coverage where useful; never invent what Notion says.
3. **Trace implementation**: Follow the relevant entry point through decisions, calls, state transitions, persistence, and external dependencies. Compare the documents with actual source code. Read adjacent code only when needed to explain this flow. Cite precise source locations and document sections; distinguish intended behavior, implemented behavior, and verified runtime behavior. Resolve undocumented gaps explicitly rather than guessing from symbol names.
4. **Teach progressively**: Apply the reading rules. Start with the business problem and a simple plain-language explanation, then show a normal flow, one consistent data example, and evidence-supported branches or failures. Explain terms on first use. Use analogies respectfully and mark where they stop matching the system.
5. **Explain visually**: Include an evidence-grounded business flowchart for a process or system explanation, adding a sequence diagram when call order matters. Use Mermaid or another supported diagram format; provide a readable text alternative if rendering is unavailable. Walk the example's data through inputs, transformations, state or database changes, outputs, and downstream effects.
6. **Close the loop**: Connect the explanation back to the user's question, cite the key code and documentation, and state real uncertainties or mismatches. Scale depth to the question. For broad learning, offer the next useful topic after completing the current explanation; do not force quizzes or pause after every minor step.

The default workflow is read-only for the business repository and external services. Do not change code, execute state-changing database operations, create tickets, publish documents, save notes, or modify personal guidance merely to teach. Such actions require the user's corresponding request. Read-only learning does not trigger a commit or push. Avoid broad or costly runtime checks unless they are necessary and authorized.

Repository maintenance explicitly requested through rule/global follows the [default commit-and-push policy](../../references/learn.md#git-and-permissions). Host differences and local installation paths are described in [host adapters](../../references/hosts.md); do not require another host's exclusive tools or silently install integrations.
