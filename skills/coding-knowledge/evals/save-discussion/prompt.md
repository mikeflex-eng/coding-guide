---
tags: [skill-creator]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Summarize and record the discussion below as local knowledge. For this test, use an archive/ subdirectory under the output directory supplied by the test runner, not the real default archive. Write in English and do not publish anything.

Discussion: A toy receipt worker can retry a request after a timeout. We agreed the request should carry the same operation_id on every retry. The receiving service must remember completed operation IDs and return the existing receipt rather than create another receipt. That is a proposed design, not verified behavior of an existing service. We have not decided how long to keep the operation IDs. Use the synthetic input operation_id=sample-42 and amount=25.00 USD consistently. Explain this to a reader with no background, show the normal flow and the duplicate-request branch, and retain what is undecided.
