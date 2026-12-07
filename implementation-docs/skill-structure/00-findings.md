# Best structure for an AI skill

*What a skill is, where it lives, how the folder is laid out, and a worked example. September 2026.*

This folder answers a narrower question than [docs/04](../docs/04-agents-and-skills.md). That document lists *which* skills Daroom needs. This one says *how to package one* so Cursor, Claude Code, and a server-side agent can all load the same procedure.

| File | Contents |
| --- | --- |
| [01-scope.md](01-scope.md) | Who gets the skill, when it fires, which files it applies to |
| [02-repository.md](02-repository.md) | Where the source of truth lives in git, vs where agents discover it |
| [03-structure.md](03-structure.md) | Canonical folder, `SKILL.md` frontmatter, progressive disclosure |
| [04-example.md](04-example.md) | A complete generic skill, plus how `jira-task-description` should be split |

Sources: [Agent Skills specification](https://agentskills.io/specification), [Anthropic engineering post](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills) (16 Oct 2025; open-standard update 18 Dec 2025), [Cursor skills docs](https://cursor.com/docs/skills.md), [anthropics/skills](https://github.com/anthropics/skills).

---

## The short answer

A skill is a **folder**, not a prompt. The folder is named in kebab-case, contains a required `SKILL.md`, and optionally `scripts/`, `references/`, and `assets/`. Agents load it in three stages: name + description always, the body when the task matches, supporting files only when the body points at them.

**Scope** decides who inherits it, when it auto-fires, and which files it is allowed to talk about. **Repository** decides who can review a change to it. Put company process in git. Keep personal taste in `~/.cursor/skills/`. **Structure** is the open Agent Skills standard — do not invent a Daroom-specific format. **Example** is the unit of quality: a skill without a concrete input → output pair will drift.

The current `jira-task-description` skill fails the repository test (it lives only on one laptop) and is starting to fail the structure test (templates, domain map, and workflow are one file). The format itself is otherwise correct.

---

## Four decisions, in order

### 1. Scope — three axes, not one folder choice

| Axis | Options | Default for Daroom |
| --- | --- | --- |
| **Audience** | Personal (`~/.cursor/skills/`) · Project (in the repo) · Team marketplace | Project, in git |
| **Invocation** | Auto from `description` · Slash-only (`disable-model-invocation: true`) | Auto for process skills; slash-only for deploy / write-to-Jira / anything destructive |
| **File match** | Unscoped · `paths:` globs · nested `.cursor/skills/` under a package | Unscoped for ticket skills; nested or `paths` for codebase maps |

Do not conflate a skill with context (a brand guide) or a tool (Jira MCP). Context is retrieved, skills are versioned, tools are permissioned — [docs/04 §4.3](../docs/04-agents-and-skills.md).

### 2. Repository — discovery path ≠ source of truth

Agents *discover* skills from well-known directories. Humans *review* them in git.

| Runtime | Project discovery | Personal discovery |
| --- | --- | --- |
| Cursor | `.cursor/skills/`, `.agents/skills/` | `~/.cursor/skills/`, `~/.agents/skills/` |
| Claude Code | `.claude/skills/`, `.agents/skills/` | `~/.claude/skills/` |
| Codex / other Agent Skills clients | `.agents/skills/` | `~/.agents/skills/` |
| Hermes / OpenClaw (server) | whatever the worker clones | nothing — personal dirs do not exist on the box |

Use **`.agents/skills/`** as the canonical on-disk layout when the same skill must load in Cursor *and* a server-side agent. Cursor also reads `.cursor/skills/`; prefer one, not both copies.

Daroom's hybrid (see [02-repository.md](02-repository.md)):

- **Process skills** (ticket contract, naming, Definition of Ready) → a company skills git repo, cloned by ticket-pipeline agents, installed by developers.
- **Codebase skills** (`daroom-frontend-map`, test conventions) → nested inside the product repo they describe.
- **Personal taste** (your commit voice, your PDF workflow) → `~/.cursor/skills/`. Never company process.

### 3. Structure — one folder, three load levels

```
skill-name/                 # kebab-case; must match `name:` in frontmatter
├── SKILL.md                # required — YAML frontmatter + instructions
├── scripts/                # optional — run, do not paste into context
├── references/             # optional — read only when SKILL.md says so
└── assets/                 # optional — templates copied into output
```

`SKILL.md` required fields: `name` (≤64 chars, `[a-z0-9-]`, match folder) and `description` (≤1024 chars, **what** + **when** + trigger phrases). Keep the body under **500 lines**. Link supporting files one level deep. No `README.md` inside the skill folder.

Cursor extras that the open spec does not define, and that we should use: `paths`, `disable-model-invocation`, `metadata.owner`.

### 4. Example — ship with a golden pair

Every skill needs at least one input → output in the body or in `references/examples.md`. Cursor's own bar, from the company research: a useful skill has "a clear trigger, required inputs, expected artifact, success signal, and owner." Skills without those five get pruned; they had ~150 in the monorepo and treated pruning as hygiene, not failure.

---

## What not to copy from the current laptop skill

`~/.cursor/skills/jira-task-description/` is one `SKILL.md` of ~243 lines. That size is fine. The problems are elsewhere:

1. It is personal-scoped. If the laptop dies, Daroom's ticket contract dies with it — [docs/04 §4.5](../docs/04-agents-and-skills.md).
2. Domain map, Feature template, Bug template, and the FE/BE split rules will not stay under 500 lines once the five new contract sections land. Split now, before the upgrade.
3. It asks the user a question (`فرانت / بک / هر دو`). Ticket-pipeline agents are event-triggered and cannot ask. The next version must read that from the intent object or a label, and only ask in interactive Cursor use.

The worked split is in [04-example.md](04-example.md).

---

## Authoring rules that survive contact with agents

Drawn from Anthropic's skill-creator, the open spec, and Cursor's public practice:

1. **Write the description for the router, not the reader.** It is the only text loaded for every skill at startup. Third person. Trigger phrases the user (or the webhook payload) will actually contain.
2. **Assume the model is smart.** Put only what it would not already know: Daroom names, Persian conventions, checkable templates, scripts that must be deterministic.
3. **Prefer a script over a paragraph** when the step is fragile (validate a ticket against the contract, extract PDF fields). Scripts run; their source stays out of context.
4. **One concern per skill.** `dart-naming` is not `dart-ticket-contract`. Cursor prunes; we should too.
5. **Owner on the skill.** `metadata.owner` is a person or a role. Unowned skills rot.
6. **Do not skill around a bad interface.** Cursor's finding: documenting footgun build commands "only helped on the margins." Fix `anydev`-style CLIs first; then write the skill that says "run `anydev test`."

---

## Decision for Daroom

Start with one process skill in git, not a catalogue.

1. Create `dart-ticket-contract` in a skills repository under `.agents/skills/dart-ticket-contract/` using the layout in [03-structure.md](03-structure.md).
2. Move the content of `jira-task-description` into it, split as in [04-example.md](04-example.md).
3. Load that repo in Cursor (project or plugin) and clone it onto the ticket-pipeline worker.
4. Treat every later skill the same way: scope first, then repository, then folder, then a golden example. Do not add the eleventh skill until the first one has an owner and a passing example.
