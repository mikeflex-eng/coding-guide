---
name: coding-guide
description: Compatibility entry for explicit requests using the former coding-guide skill name. Forward legacy work, rule, and learn requests to coding-write and global requests to the shared global workflow. Use coding-read for learning or architecture evaluation and coding-review for requested change reviews.
---

# Coding Guide Compatibility Entry

The repository contains four primary skills: [coding-read](skills/coding-read/SKILL.md) for business and codebase learning, [coding-write](skills/coding-write/SKILL.md) for engineering deliverables, [coding-review](skills/coding-review/SKILL.md) for requested PR or local-change reviews, and [coding-knowledge](skills/coding-knowledge/SKILL.md) for saving and searching the local HTML knowledge archive. Read the selected skill's actual instructions and applicable rule library before proceeding. This file is a compatibility router, not an additional rule library or duplicate workflow.

- Legacy coding-guide rule and learn requests maintain the existing writing rules in [coding-write](skills/coding-write/references/rules.md), preserving `CG-` IDs.
- Legacy coding-guide global requests use the [shared global workflow](references/global.md) and [single global source](guidance/global.md).
- Legacy default requests use coding-write for implementation, tickets, and documents, coding-read for explicit learning or current-system architecture evaluation, and coding-review for requested PR or local-change review. An explicit coding-guide evaluate request forwards to coding-read evaluate. For mixed requests, select the appropriate workflow without turning read-only evaluation or review into implementation or publication.
- Explicit local knowledge archival or retrieval requests use coding-knowledge: save is its default, search is read-only, and every archive mutation refreshes the overall index. Do not confuse archiving a discussion with implementing its proposed changes.
- Bare rule, learn, or global requests only display the appropriate content. Do not write merely because this alias was invoked.

Follow [shared maintenance](references/learn.md) for English-only repository content, rule isolation, deduplication, and the user's default commit-and-push authorization. The old [rule path](references/rules.md) is a redirect only; never append rules there. Preserve all primary skill discovery entries and both personal startup symlinks.
