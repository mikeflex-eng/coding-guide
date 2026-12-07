# Coding Read and Coding Write

Two complementary personal skills in one repository, shared by local Codex and Claude Code:

- **coding-read**: Understand business logic and a codebase using actual Notion documents, source evidence, plain-language teaching, flowcharts, and concrete data-flow examples. Ordinary learning is read-only.
- **coding-write**: Implement or review code and create or revise tickets, design documents, and general project documentation using engineering and writing rules.

The GitHub repository remains [mikeflex-eng/coding-guide](https://github.com/mikeflex-eng/coding-guide), and the local repository remains `/Users/mike/workspace/skills/coding-guide/`. The root coding-guide skill is a compatibility router, not another independent implementation.

## Layout

```text
coding-guide/
  skills/
    coding-read/
      SKILL.md
      references/rules.md
      agents/openai.yaml
    coding-write/
      SKILL.md
      references/rules.md
      agents/openai.yaml
  guidance/global.md
  references/
    learn.md
    global.md
    hosts.md
    rules.md
  scripts/check_language.py
  SKILL.md
```

The nested skills share the root maintenance workflows and global guidance. Keep the whole repository together when installing; each nested directory alone is not a standalone distribution. The root references/rules.md is only a redirect to the canonical writing library.

## Rule and global modes

Both skills support both modes:

| Mode | coding-read | coding-write |
| --- | --- | --- |
| Default | Learn and explain | Produce or review engineering deliverables |
| rule | Maintain only reading rules, using CR IDs | Maintain only writing rules, preserving CG IDs |
| learn | Alias for this skill's rule mode | Alias for this skill's rule mode |
| global | Maintain guidance/global.md | Maintain the same guidance/global.md |

Bare rule, learn, or global displays content without writing. Explicit additions, edits, merges, and removals update only the selected destination. Do not automatically copy lessons across libraries or promote them to global. Existing writing rules CG-001 through CG-004 are retained unchanged. The initial reading rules are CR-001 (business/Notion/code evidence), CR-002 (beginner-oriented teaching), CR-003 (flowcharts), and CR-004 (concrete data-flow examples).

## Usage

| Purpose | Claude Code | Codex CLI / IDE |
| --- | --- | --- |
| Learn a business flow | `/coding-read explain the Direct Deposit flow` | `$coding-read explain the Direct Deposit flow` |
| Capture a reading lesson | `/coding-read rule add ...` | `$coding-read rule add ...` |
| Implement a requirement | `/coding-write implement the service` | `$coding-write implement the service` |
| Create a ticket or project document | `/coding-write create a ticket for this change` | `$coding-write create a ticket for this change` |
| Capture a writing lesson | `/coding-write rule add ...` | `$coding-write rule add ...` |
| Inspect shared global guidance | `/coding-read global` or `/coding-write global` | `$coding-read global` or `$coding-write global` |
| Update shared global guidance | `/coding-read global add ...` | `$coding-write global add ...` |

These are skill-interpreted arguments, not new built-in platform commands. No maintenance command is needed to apply existing rules. Legacy coding-guide rule and learn requests route to coding-write; legacy global uses the same shared destination. Explicit legacy learning requests route to coding-read. A long-running conversation may need a fresh invocation or file refresh after migration.

## Project document delivery

Before creating a PR, including a draft PR, coding-write requires relevant lower-environment testing to pass and the actual Test Report to be saved and verified in the corresponding project's design document. The report belongs in that document, not the PR description or comments; a normal design-document link may be used as a reference. Missing environment access or a missing/inaccessible design document blocks PR creation. See [CG-007's workflow](skills/coding-write/references/pre-pr-validation.md). This requirement does not run business-environment tests merely to maintain this skill without creating a PR.

Coding-write defaults project documentation, including design and general project documents, to a new Notion child page under the Projects destination configured in [skills/coding-write/config.json](skills/coding-write/config.json). The title is the actual Linear issue identifier plus its title, such as `SET-123 create service`. The requested hierarchy is Projects containing the new page, like the user's project1 example. See the [document workflow](skills/coding-write/references/project-documents.md) and CG-005 for lookup, read-back verification, retry behavior, and explicit overrides.

Draft-only requests and explicit destinations take precedence. Code-only and ticket-only tasks do not create Notion pages. The destination is configured, but the live Projects/project1 hierarchy and actual page creation remain unverified until available authorized Notion/Linear access can be used; configuration success alone is not a successful document save.

## Local installation

Resolve the repository's actual location before installing. On Mike's machine, inspect existing entries first and do not overwrite unrelated files or skills. Add these discovery links when absent:

```sh
ln -s /Users/mike/workspace/skills/coding-guide/skills/coding-read ~/.agents/skills/coding-read
ln -s /Users/mike/workspace/skills/coding-guide/skills/coding-write ~/.agents/skills/coding-write
ln -s /Users/mike/workspace/skills/coding-guide/skills/coding-read ~/.claude/skills/coding-read
ln -s /Users/mike/workspace/skills/coding-guide/skills/coding-write ~/.claude/skills/coding-write
```

Create parent discovery directories if missing. Existing coding-guide links continue pointing to the repository root for compatibility. Resolve the physical target of a discovery symlink before traversing shared relative references.

The existing personal startup chain is preserved:

```text
~/.claude/CLAUDE.md -> ~/.codex/AGENTS.md -> /Users/mike/workspace/skills/coding-guide/guidance/global.md
```

The shared global file selects coding-read or coding-write by task goal and requires fresh skill/rule reads. On another machine, inspect and merge existing personal instructions before installing links, and adjust the absolute local paths in global guidance. Do not change business-project AGENTS.md or CLAUDE.md. An existing Codex-home AGENTS.override.md may supersede personal guidance. See [host adapters](references/hosts.md) for capabilities, refresh, and source-access boundaries.

## Maintenance and language

All repository files, examples, comments, metadata, filenames, and commit messages must be English. Translate or paraphrase Chinese capture requests before saving; do not retain raw Chinese quotations or transcripts. The [shared document-language policy](guidance/global.md#document-language) also requires every Notion document to be English, including its title, body, headings, tables, captions, and diagram labels. For Linear-derived page names, translate a non-English issue title while preserving the identifier and leaving the issue unchanged. Obsidian has no English-only requirement here and follows its conversation and vault rules. Conversational explanations and other artifacts follow the user's requested language.

Follow [shared rule maintenance](references/learn.md) and [shared global maintenance](references/global.md). After validation, authorized repository maintenance is committed and pushed by default, unless explicitly opted out. Read-only learning, ordinary engineering tasks, no-op updates, and drafts do not publish unrelated work. Both canonical rule libraries and global guidance are versioned; personal symlinks are installation entries only. Earlier Git commits retain their original content without history rewriting.

## Validation and limits

Run `python3 scripts/check_language.py` from the repository root and validate all three SKILL.md entry points with the available skill-creator validator. Check local Markdown references, both hosts' discovery paths, both personal global paths, and preservation of the existing CG rules. Character scans do not prove English prose; format and path checks do not prove model behavior.

Behavioral acceptance should cover these independent cases in an isolated copy rather than polluting active libraries:

1. A business-learning request reads Notion body content and source code, or explicitly labels unavailable documentation; it explains simply, diagrams the process, and walks one consistent synthetic data example without editing the business system.
2. A code, ticket-only, or document-only request uses coding-write and only relevant writing rules. Design-only templates do not leak into tickets or learning explanations.
3. coding-read rule adds only to the CR library; coding-write rule and legacy coding-guide rule add only to the CG library. Identical recapture is a no-op; revisions keep IDs and retired IDs are not reused.
4. Both global modes edit the same canonical file and preserve both personal links. Neither creates a per-skill or per-host global copy.
5. Bare modes, praise, drafts, and no-op requests do not write or publish. Explicit local-only or no-push intent overrides default maintenance publication.
6. Missing source access, unsupported host tools, link mismatches, or incomplete document/code evidence are reported honestly. No external publication, connector installation, or business-project instruction changes occur just to satisfy a learning request.
7. All four new skill-discovery links and both existing personal links resolve correctly after migration; the legacy router and rule-path redirect remain usable.

Real-host model behavior must be checked separately in Codex and Claude Code. This framework's file/format checks alone do not establish those end-to-end results. Local installation does not enable ordinary web chats, Cowork, cloud, or all operating systems automatically.
