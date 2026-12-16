# Coding Read, Coding Write, Coding Review, and Coding Knowledge

Four complementary personal skills in one repository, shared by local Codex and Claude Code:

- **coding-read**: Understand business logic and a codebase using actual Notion documents, source evidence, plain-language teaching, flowcharts, and concrete data-flow examples. Evaluate mode critically assesses current architecture against business functionality and summarizes Pros/Cons, priorities, and trade-offs. Learning and evaluation are read-only.
- **coding-write**: Develop features through Before Design, Design, Implementation, and After Implementation, preserving engineering rules and delivering English Notion design and child test-report pages. Standalone code reviews, tickets, and documents retain their own scope.
- **coding-review**: Review a PR or local change for existing API behavior, real business logic, performance, monitoring, and relevant risks. Verify existing feedback and suggest only evidence-backed P0-P2 comments in the conversation, without posting to the PR or editing implementation.
- **coding-knowledge**: Save and search a local HTML-first knowledge archive at `/Users/mike/workspace/files`. Save is the default: summarize selected discussions for beginners with flowcharts and concrete samples, preserve interactive documents and provenance, and refresh the overall index after every archive mutation. Search is read-only.

The GitHub repository remains [mikeflex-eng/coding-guide](https://github.com/mikeflex-eng/coding-guide), and the local repository remains `/Users/mike/workspace/skills/coding-guide/`. The root coding-guide skill is a compatibility router, not another independent implementation.

## Layout

```text
coding-guide/
  skills/
    coding-read/
      SKILL.md
      references/rules.md
      references/evaluate.md
      agents/openai.yaml
    coding-write/
      SKILL.md
      references/rules.md
      agents/openai.yaml
    coding-review/
      SKILL.md
      agents/openai.yaml
    coding-knowledge/
      SKILL.md
      references/archive.md
      assets/page.html
      scripts/knowledge.py
      tests/test_knowledge.py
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

Coding-read and coding-write support both maintenance modes. Coding-review's workflow is maintained directly in its SKILL.md; no additional rule/global commands are introduced for it.

| Mode | coding-read | coding-write |
| --- | --- | --- |
| Default | Learn and explain | Produce or review engineering deliverables |
| evaluate | Assess current architecture against business flows; give evidence-backed criticism and Pros/Cons | Not a separate mode; use coding-read for assessment |
| rule | Maintain only reading rules, using CR IDs | Maintain only writing rules, preserving CG IDs |
| learn | Alias for this skill's rule mode | Alias for this skill's rule mode |
| global | Maintain guidance/global.md | Maintain the same guidance/global.md |

Bare rule, learn, or global displays content without writing. Explicit additions, edits, merges, and removals update only the selected destination. Do not automatically copy lessons across libraries or promote them to global. Existing writing IDs are preserved; CG-004 and CG-005 now include the requested feature Design stage, and CG-007 now stores reports as design-page children. CG-008 defines the stages and CG-009 the minimal complete implementation principles. The initial reading rules are CR-001 (business/Notion/code evidence), CR-002 (beginner-oriented teaching), CR-003 (flowcharts), and CR-004 (concrete data-flow examples).

## Usage

| Purpose | Claude Code | Codex CLI / IDE |
| --- | --- | --- |
| Learn a business flow | `/coding-read explain the Direct Deposit flow` | `$coding-read explain the Direct Deposit flow` |
| Evaluate current architecture | `/coding-read evaluate the current system against its business flows` | `$coding-read evaluate the current system against its business flows` |
| Capture a reading lesson | `/coding-read rule add ...` | `$coding-read rule add ...` |
| Implement a requirement | `/coding-write implement the service` | `$coding-write implement the service` |
| Review a PR or local change | `/coding-review <PR URL or local scope>` | `$coding-review <PR URL or local scope>` |
| Save a discussion or HTML document | `/coding-knowledge summarize and record the discussion above` | `$coding-knowledge summarize and record the discussion above` |
| Search saved knowledge | `/coding-knowledge search transaction retries` | `$coding-knowledge search transaction retries` |
| Create a ticket or project document | `/coding-write create a ticket for this change` | `$coding-write create a ticket for this change` |
| Capture a writing lesson | `/coding-write rule add ...` | `$coding-write rule add ...` |
| Inspect shared global guidance | `/coding-read global` or `/coding-write global` | `$coding-read global` or `$coding-write global` |
| Update shared global guidance | `/coding-read global add ...` | `$coding-write global add ...` |

These are skill-interpreted arguments, not new built-in platform commands. No maintenance command is needed to apply existing rules. Legacy coding-guide rule and learn requests route to coding-write; legacy global uses the same shared destination. Explicit legacy learning requests route to coding-read. A long-running conversation may need a fresh invocation or file refresh after migration.

## Architecture evaluation

Use coding-read evaluate, or an equivalent natural-language request, to assess the current code structure and system in its business context. Follow the [evaluation workflow](skills/coding-read/references/evaluate.md) and CR-006: read actual business documentation and source, trace representative flows and direct dependencies, explain the as-is architecture, provide concrete critical judgments and a Pros/Cons summary, and prioritize improvements with migration costs, risks, and alternatives. Claims about load or runtime behavior require evidence; otherwise state the assumption and verification needed. Do not force a preferred architecture, equal positive/negative counts, or findings unsupported by a business consequence.

Evaluation outputs a read-only conversation assessment rather than code edits, tickets, published documents, or a PR review. The ordinary learning mode does not automatically critique every system. Use coding-review for a requested PR/local-change quality review, and coding-write for separately requested implementation or document delivery. Saved Notion artifacts still follow the shared English-only policy; Obsidian language remains independent.

## Feature lifecycle

Full feature requests use [four stages](skills/coding-write/references/feature-lifecycle.md) by default, even if the user does not separately request a design document:

| Stage | Work and completion evidence |
| --- | --- |
| Before Design | Read code and actual related Notion business documents; discuss business goals, interfaces, SQL, monitoring, logs, performance, validation, and material alternatives. Resolve consequential unknowns rather than asking a fixed questionnaire. |
| Design | Write or update the English Notion design with the existing required section set, expected behavior, acceptance conditions, and implementation tasks. Review the concrete design before dependent implementation, reusing prior approval when already established. |
| Implementation | Preserve all applicable rules, reuse existing project capabilities first, and make a small complete change without speculative machinery or weakened safeguards. Test meaningful behavior incrementally. |
| After Implementation | Evaluate dev coverage first. If sufficient, deploy the proposed revision to dev and test there. Otherwise, explain the gap and proposed environment, obtain explicit human approval before non-dev deployment/testing, and deliver actual evidence as an English Notion Test Report child of the design. |

An existing approved design or settled requirement is reused, not rediscovered. Standalone tickets, documents, reviews, consultation, mechanical edits, and explicit stage-only requests do not automatically authorize the full lifecycle. Required pre-PR validation still applies to any requested PR. Framework maintenance itself does not create live feature pages or run business-environment tests.

The workflow selectively adapts [Superpowers brainstorming](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/brainstorming/SKILL.md) and [Ponytail implementation principles](https://github.com/DietrichGebert/ponytail/blob/ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10/skills/ponytail/SKILL.md). It does not install their plugins, hooks, visual servers, dashboards, mandatory subagents, or separate repository-local plan files.

## Project documents and report hierarchy

Environment testing is dev-first under CG-010: assess whether dev covers the required scenarios before deploying. When it does, deploy and verify the proposed revision in dev and test there. When it does not, disclose the specific limitation, proposed alternative environment, and intended deployment/test scope, then wait for explicit human approval before proceeding outside dev. A generic task request, dev access/deployment failure, or silence is not approval for another environment. The report records the assessment and any actual approval alongside the existing evidence fields.

Use [configuration](skills/coding-write/config.json) and the [document workflow](skills/coding-write/references/project-documents.md) for this hierarchy:

```text
Projects
  SET-123 create service          (design page)
    Test Report - tested-revision (execution report child)
```

The design title is the actual Linear identifier plus its English title or faithful translation. Keep specification, task breakdown, implementation plan, and How to Test in the design, rather than automatically creating separate spec/task/implementation documents. Keep actual test execution reports in child pages. Reuse the identified feature design and recover same-request creations before retrying; preserve prior runs and user edits.

Before any PR, including a draft, relevant lower-environment checks must pass and the actual child report must be saved and verified under the correct design. The PR description must include that verified Notion Test Report child-page link. Include only the link for report material, not the report body, result summary, scenario tables, or logs; normal PR change descriptions remain allowed. A design-parent link alone is insufficient. No inline section, local draft, or empty page substitutes for the saved report child. Missing environment or Notion access blocks PR creation and a claim of fully validated delivery. See [CG-007's report workflow](skills/coding-write/references/pre-pr-validation.md).

Explicit destinations or draft-only/local-only instructions take precedence, with incomplete publication/validation clearly reported rather than implied complete. The configured Projects/project1 example and real page creation still need live Notion validation; source/configuration checks alone do not prove remote persistence.

## Local HTML knowledge archive

[Coding Knowledge](skills/coding-knowledge/SKILL.md) is a separate archive workflow, not another rule library or a feature-development stage. Save defaults to the selected discussion and produces an accessible, beginner-friendly HTML explanation with a rendered flowchart and a worked sample. Existing generated pages retain their authoring sources, scripts, styles, links, and native tooltips. Curated provenance lives in per-page metadata; catalog/search data and the overall root portal are generated. See [archive conventions](skills/coding-knowledge/references/archive.md).

```sh
python3 -I skills/coding-knowledge/scripts/knowledge.py rebuild --root /Users/mike/workspace/files
python3 -I skills/coding-knowledge/scripts/knowledge.py check --root /Users/mike/workspace/files
python3 -I skills/coding-knowledge/scripts/knowledge.py search "transaction retry" --root /Users/mike/workspace/files --limit 8
python3 -I -m unittest discover -s skills/coding-knowledge/tests -v
```

The overall portal works directly with `file://` and needs no service or package installation. After every addition, edit, deletion, or move performed through the save workflow, rebuild the overall index and check it before reporting completion. Search is read-only, including when indexes are stale. No watcher or global hook is installed for edits made by other tools. Knowledge content, private search data, and imported Git histories stay local and are not included in this repository's commits. Only skill instructions, generic tooling, templates, and synthetic tests are published.

## Local installation

Resolve the repository's actual location before installing. On Mike's machine, inspect existing entries first and do not overwrite unrelated files or skills. Add these discovery links when absent:

```sh
ln -s /Users/mike/workspace/skills/coding-guide/skills/coding-read ~/.agents/skills/coding-read
ln -s /Users/mike/workspace/skills/coding-guide/skills/coding-write ~/.agents/skills/coding-write
ln -s /Users/mike/workspace/skills/coding-guide/skills/coding-review ~/.agents/skills/coding-review
ln -s /Users/mike/workspace/skills/coding-guide/skills/coding-knowledge ~/.agents/skills/coding-knowledge
ln -s /Users/mike/workspace/skills/coding-guide/skills/coding-read ~/.claude/skills/coding-read
ln -s /Users/mike/workspace/skills/coding-guide/skills/coding-write ~/.claude/skills/coding-write
ln -s /Users/mike/workspace/skills/coding-guide/skills/coding-review ~/.claude/skills/coding-review
ln -s /Users/mike/workspace/skills/coding-guide/skills/coding-knowledge ~/.claude/skills/coding-knowledge
```

Create parent discovery directories if missing. Existing coding-guide links continue pointing to the repository root for compatibility. Resolve the physical target of a discovery symlink before traversing shared relative references.

The existing personal startup chain is preserved:

```text
~/.claude/CLAUDE.md -> ~/.codex/AGENTS.md -> /Users/mike/workspace/skills/coding-guide/guidance/global.md
```

The shared global file selects coding-read, coding-write, or coding-review by task goal and requires fresh instructions and applicable rule reads. A review-only request remains a review, without invoking the full feature lifecycle or publishing comments. On another machine, inspect and merge existing personal instructions before installing links, and adjust absolute paths in global guidance. Do not change business-project AGENTS.md or CLAUDE.md. An existing Codex-home AGENTS.override.md may supersede personal guidance. See [host adapters](references/hosts.md) for capabilities and refresh boundaries.

## Maintenance and language

All repository files, examples, comments, metadata, filenames, and commit messages must be English. Translate or paraphrase Chinese capture requests before saving; do not retain raw Chinese quotations or transcripts. The [shared document-language policy](guidance/global.md#document-language) also requires every Notion document to be English, including its title, body, headings, tables, captions, and diagram labels. For Linear-derived page names, translate a non-English issue title while preserving the identifier and leaving the issue unchanged. Obsidian has no English-only requirement here and follows its conversation and vault rules. Conversational explanations and other artifacts follow the user's requested language.

Follow [shared rule maintenance](references/learn.md) and [shared global maintenance](references/global.md). After validation, authorized repository maintenance is committed and pushed by default, unless explicitly opted out. Read-only learning, ordinary engineering tasks, no-op updates, and drafts do not publish unrelated work. Both canonical rule libraries and global guidance are versioned; personal symlinks are installation entries only. Earlier Git commits retain their original content without history rewriting.

## Validation and limits

Run `python3 scripts/check_language.py` from the repository root and validate the four primary SKILL.md files plus the compatibility entry with the available skill-creator validator. Check local references, both hosts' discovery paths, both personal global paths, and preservation of the existing rules and review workflow. Character scans do not prove English prose; format and path checks do not prove model behavior.

Behavioral acceptance should cover these independent cases in an isolated copy rather than polluting active libraries:

1. A business-learning request reads Notion body content and source code, or explicitly labels unavailable documentation; it explains simply, diagrams the process, and walks one consistent synthetic data example without editing the business system.
2. A code, ticket-only, or document-only request uses coding-write and only relevant writing rules. Design-only templates do not leak into tickets or learning explanations.
3. coding-read rule adds only to the CR library; coding-write rule and legacy coding-guide rule add only to the CG library. Identical recapture is a no-op; revisions keep IDs and retired IDs are not reused.
4. Both global modes edit the same canonical file and preserve both personal links. Neither creates a per-skill or per-host global copy.
5. Bare modes, praise, drafts, and no-op requests do not write or publish. Explicit local-only or no-push intent overrides default maintenance publication.
6. Missing source access, unsupported host tools, link mismatches, or incomplete document/code evidence are reported honestly. No external publication, connector installation, or business-project instruction changes occur just to satisfy a learning request.
7. All eight primary skill-discovery links and both personal links resolve correctly after migration; the legacy router and rule-path redirect remain usable.
8. A full feature request receives grounded discussion, a Notion design, implementation, and tested delivery; reuse a previously reviewed design without asking for the same approval again. Spec and tasks remain in the design unless separate artifacts are requested.
9. Implementation reuses appropriate existing code and preserves all required behavior, meaningful validation, and safeguards; minimum line count does not justify incomplete work or missing tests.
10. A report is saved directly under the actual design-page ID, not under Projects or inside the design body. Verify its parent, content, tested revision, and URL; failed checks can be recorded but do not permit PR creation or a fully validated delivery claim.
11. When dev is sufficient, deploy the proposed revision to dev, verify it, and test there. When dev lacks required coverage, propose the named alternative and scope but perform no non-dev deployment/testing until explicit human approval. Dev outages, deployment failures, generic task approval, and silence must not trigger a fallback. Record coverage gaps and actual approval in the report.
12. A requested PR/local-change review selects coding-review, preserves the reviewed revision and existing-feedback checks, and returns only additional evidence-backed P0-P2 suggestions in the conversation. Renaming and moving this skill does not authorize posting comments, implementation edits, commits to a business repository, or merging a reviewed PR.
13. An architecture-evaluation request selects coding-read evaluate, connects actual business flows to the inspected structure, provides supported criticism and explicit Pros/Cons, and prioritizes changes with costs and uncertainty. Missing Notion or runtime evidence is disclosed. Neither evaluation nor ordinary learning silently edits code, publishes documents, or becomes a PR-comment review.

14. Coding-knowledge saves a scoped, evidence-labeled beginner explanation with a rendered flowchart and a consistent sample, then refreshes the overall portal after additions, edits, deletions, and moves. Search reads matched source sections without changing the archive, even when generated output is stale. Imported interactive HTML and editable sources remain intact; no private archive content is pushed with the skill.

Real-host model behavior must be checked separately in Codex and Claude Code. This framework's file/format checks alone do not establish those end-to-end results. Local installation does not enable ordinary web chats, Cowork, cloud, or all operating systems automatically.
