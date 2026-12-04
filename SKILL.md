---
name: coding-guide
description: Compatibility entry for explicit requests using the former coding-guide skill name. Forward legacy work, rule, and learn requests to coding-write and global requests to the shared global workflow. Use coding-read for codebase or business learning.
---

# Coding Guide Compatibility Entry

The repository now contains two primary skills: [coding-read](skills/coding-read/SKILL.md) for business and codebase learning, and [coding-write](skills/coding-write/SKILL.md) for code, tickets, and project documentation. Read the selected skill's actual instructions and rule library before proceeding. This file is a compatibility router, not a third rule library or duplicate workflow.

- Legacy coding-guide rule and learn requests maintain the existing writing rules in [coding-write](skills/coding-write/references/rules.md), preserving `CG-` IDs.
- Legacy coding-guide global requests use the [shared global workflow](references/global.md) and [single global source](guidance/global.md).
- Legacy default requests use coding-write unless their explicit goal is learning or understanding a business flow or codebase; use coding-read for that goal. For mixed requests, learn first where needed, then use coding-write for requested deliverables.
- Bare rule, learn, or global requests only display the appropriate content. Do not write merely because this alias was invoked.

Follow [shared maintenance](references/learn.md) for English-only repository content, rule isolation, deduplication, and the user's default commit-and-push authorization. The old [rule path](references/rules.md) is a redirect only; never append rules there. Preserve the two primary skill discovery entries and both personal startup symlinks.
