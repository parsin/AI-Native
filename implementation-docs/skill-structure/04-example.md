# Example

*A generic skill that follows the standard, then the Daroom skill we should create first.*

---

## A. Generic — `review-changes`

Minimal but complete: procedure in `SKILL.md`, checklist loaded only when reviewing, report template copied into the reply.

```text
review-changes/
├── SKILL.md
├── references/
│   └── checklist.md
└── assets/
    └── report.md
```

**`SKILL.md`**

```markdown
---
name: review-changes
description: >
  Reviews staged and unstaged Git changes for defects without editing files.
  Use when the user asks to review uncommitted work, inspect a local diff,
  or check changes before a commit.
compatibility: Requires Git and an agent with local file and shell access.
metadata:
  owner: platform
  version: "1.0"
---

# Review uncommitted changes

## Workflow

1. Run `git status` and `git diff HEAD` (include unstaged and staged).
2. Read [references/checklist.md](references/checklist.md).
3. Produce findings using [assets/report.md](assets/report.md).
4. Do not modify files. Do not commit.

## Rules

- Cite file path and line range for every finding.
- Severity is `critical` / `suggestion` / `nit` only — do not invent a fourth.
- If there is no diff, say so and stop.
```

**`references/checklist.md`** — correctness, security, tests; the long list stays out of the body.

**`assets/report.md`** — the output skeleton the agent fills.

This is the pattern to copy: small body, named supporting files, an artifact (the report), a success signal (checklist applied, no edits), an owner.

---

## B. Daroom first skill — `dart-ticket-contract`

This is the upgrade of `~/.cursor/skills/jira-task-description/` that [docs/04](../docs/04-agents-and-skills.md) already named. Scope, repository, and structure applied:

| Decision | Choice |
| --- | --- |
| Audience | Company project skill, not personal |
| Invocation | Auto (Spec Writer should not invent a format) |
| File match | Unscoped (tickets are not files in a product checkout) |
| Git home | `daroom-skills/.agents/skills/dart-ticket-contract/` |
| Split | Body = workflow + non-negotiable rules; templates and examples in `references/`; paste skeleton in `assets/` |

```text
.agents/skills/dart-ticket-contract/
├── SKILL.md
├── references/
│   ├── feature.md
│   ├── bug.md
│   ├── split.md
│   └── examples.md
└── assets/
    └── jira-wiki-skeleton.md
```

Interactive Cursor use may still ask `فرانت / بک / هر دو` when the user did not say. The event-triggered Spec Writer **must not ask**; it reads the intent object's `surface` (or a label) and follows `references/split.md`. That fork belongs in the workflow, not as a hidden assumption.

### `SKILL.md` (sketch — enough to author from)

```markdown
---
name: dart-ticket-contract
description: >
  Writes short, developer-ready DART/Daroom Jira tickets in Persian against
  the layered ticket contract, as frontend, backend, or a linked FE+BE pair.
  Use when creating or rewriting a Daroom Jira issue, task, bug, or DART
  ticket, or when the Spec Writer receives a structured intent object.
compatibility: Jira wiki markup output. Jira MCP required only when writing
  to Jira rather than returning paste-ready text.
metadata:
  owner: spec-writer
  version: "1.0"
  runtime: cursor,hermes
---

# DART ticket contract

## Overview

Produce one or two paste-ready Jira descriptions (and titles) that a
developer can implement without a meeting. Language is Persian; common
technical terms stay English.

## Workflow

1. Determine issue type: Feature/Task vs Bug.
2. Determine version:
   - Interactive, version not stated → ask فرانت / بک / هر دو, then wait.
   - Event-triggered or version already stated → do not ask.
3. Read the matching template:
   - Feature/Task → [references/feature.md](references/feature.md)
   - Bug → [references/bug.md](references/bug.md)
4. If version is هر دو, also read [references/split.md](references/split.md)
   and emit two self-contained tickets that cross-link in نکات فنی.
5. Fill [assets/jira-wiki-skeleton.md](assets/jira-wiki-skeleton.md).
   Drop unused optional sections. Target ~15–20 lines.
6. Suggest a short Persian title per ticket. Suffix «(فرانت)» / «(بک)»
   when emitting a pair.

For golden input → output pairs see [references/examples.md](references/examples.md).

## Rules

1. Name the **actor** and **surface** (مشتری / ادمین / وندور / پزشک, plus panel).
2. Tie work to a business priority in one sentence when it is not obvious.
3. Acceptance criteria are checkable pass/fail, never wishes.
4. Do not invent product rules. Unknowns become «نیاز به تأیید».
5. Never leave only «طبق دیزاین» — state expected behaviour; link Figma if it exists.
6. Scope to the chosen version. Do not mix FE and BE in one ticket.
7. Prefer bullets. Jira wiki markup (`h3.` / `*`) is the default output.

## Out of scope

Do not set sprint, priority rank, or Ready. Do not mark `ready-for-agent`.
Those are human gates.
```

### What moves out of today's single file

| Today's section in `jira-task-description` | New home |
| --- | --- |
| Ask-first + output rules + workflow | `SKILL.md` |
| Feature / Task template | `references/feature.md` |
| Bug template | `references/bug.md` |
| Scope by version (فرانت / بک / هر دو) | `references/split.md` |
| Three worked examples | `references/examples.md` |
| Empty wiki skeleton | `assets/jira-wiki-skeleton.md` |
| Domain table + recurring priorities | **Not this skill.** That is context (`dart-domain-routing` + the domain map). Link it; do not copy it. |

The domain table in the current skill is the category error from [01-scope.md](01-scope.md): product facts stuffed into a procedure. When pharmacy domains change, the ticket *contract* should not need a diff. Spec Writer loads domain context by label; this skill only says "name the actor and the domain label."

### `references/examples.md` — keep the golden pairs

Copy the three existing examples verbatim (Feature, Bug, هر دو). They are the success signal. When the five new contract sections from Step 3 land, add a fourth example that uses them, and keep the old three until the Reviewer skill can score the new shape.

The Bug example is load-bearing: it is the `proccessable_until_date` / `order_group` incident. That is evidence the data model belongs in a *context* skill (`daroom-data-model`), while this skill only requires the writer to put the actual field name in نکات فنی when it is known.

---

## C. Codebase skill — nested, file-scoped

For contrast, a skill that must **not** live in `daroom-skills`:

```text
# inside daroom-frontend
apps/web/.agents/skills/daroom-frontend-map/
├── SKILL.md
└── references/
    ├── customer.md
    ├── admin.md
    ├── vendor.md
    └── physician.md
```

**Frontmatter**

```yaml
---
name: daroom-frontend-map
description: >
  Map of Daroom web panels, routes, and entry modules. Use when changing
  UI in the customer, admin, vendor, or physician surfaces, or when a
  ticket names a panel and the coding agent must find the code.
metadata:
  owner: frontend
  version: "1.0"
---
```

No `paths` field needed: Cursor scopes nested package skills to `apps/web/` automatically. `SKILL.md` is a table of contents ("customer work → read `references/customer.md`"). Each reference file lists routes, entry points, and "do not touch" zones for that panel.

If the same map must also serve a coding agent that only has the repo root `.agents/skills/`, put it there and add:

```yaml
paths:
  - "apps/web/**"
  - "**/*.{tsx,ts,vue}"
```

---

## D. What "done" looks like for example A or B

A reviewer of the skill MR should be able to tick:

- [ ] Five-point test passes (trigger, inputs, artifact, success signal, owner)
- [ ] Description would fire on a real user sentence *and* on the webhook the pipeline will send
- [ ] Body does not contain the templates — it points at them
- [ ] `references/examples.md` has at least one pair a stranger could grade
- [ ] Interactive vs event-triggered behaviour is explicit
- [ ] No second copy of this folder under `~/.cursor/skills/`

Until those are true, keep iterating on **one** skill. Do not open `dart-naming` as a second folder. Cursor's lesson still holds: extra instructions compete for attention, and a useful catalogue is a pruned catalogue.
