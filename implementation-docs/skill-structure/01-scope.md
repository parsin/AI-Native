# Scope

*Who inherits the skill, when it fires, and which files it is allowed to see.*

Scope is three independent axes. Mixing them is how a "small helper" becomes always-on context that fights every other instruction.

---

## Axis 1 — Audience: who can load it

| Kind | Path | Who gets it | Survives a new laptop? | Right use |
| --- | --- | --- | --- | --- |
| **Personal** | `~/.cursor/skills/<name>/` | Only this user, every local workspace | No, unless Sync Skills is on, and even then it stays private | Taste: commit voice, PDF tricks, personal review style |
| **Project** | `<repo>/.cursor/skills/` or `<repo>/.agents/skills/` | Anyone who clones the repo | Yes | How *this* product or *this* company works |
| **Nested project** | `<package>/.cursor/skills/` | Anyone in the repo, **only while working under that package** | Yes | Frontend map under `apps/web`, backend map under `services/api` |
| **Team marketplace** | Cursor plugin / marketplace | Teammates who install the plugin | Yes | Cross-repo process that is not native to one product git tree |
| **Worker image** | baked into the Hermes/OpenClaw image, or cloned at boot | Server-side agents with no human home directory | Yes | Ticket-pipeline skills. Personal dirs do not exist on the box |

Cursor's own docs: personal skills in `~/.cursor/skills/` stay on the machine until you turn on **Sync Skills for Cloud Agents**. Sync is private to you. It is not how a team shares a ticket contract. Sharing with teammates is either commit-to-repo or publish-to-marketplace.

**Daroom default: project (git), not personal.** The existing `jira-task-description` skill is the anti-pattern this axis exists to catch. It is the company's ticket procedure, stored as one person's property.

Compatibility note: Cursor also scans `.claude/skills/` and `.codex/skills/` so Claude Code / Codex installs are visible. Do not *author* into those paths. Author into `.agents/skills/` (cross-client) or `.cursor/skills/` (Cursor-native). See [02-repository.md](02-repository.md).

Never put skills in `~/.cursor/skills-cursor/`. That tree is reserved for Cursor's built-in skills.

---

## Axis 2 — Invocation: when it enters context

Every installed skill costs ~100 tokens at startup (name + description). The body costs much more, and only when the skill activates.

| Mode | Frontmatter | Behaviour | Use when |
| --- | --- | --- | --- |
| **Auto** | omit the flag (Cursor default) | Agent matches the task against `description` and reads `SKILL.md` | Procedures that should fire without the user naming them: ticket writing, test conventions, domain routing |
| **Slash-only** | `disable-model-invocation: true` | Body loads only on `/skill-name` | Destructive, billing-sensitive, or easy-to-misfire work: production deploy, bulk Jira writes, "refine the whole backlog" |
| **Session mode** | same skill, opened as a Custom Mode | Stays in context for the whole chat | A long interactive session that should keep one playbook hot (e.g. a DART writing session) |

Cursor's `/create-skill` helper defaults new skills to slash-only. That is conservative for a personal helper. **Company process skills should auto-invoke**, or the agent will cheerfully invent a ticket format. Destructive skills should not.

The `description` is the router. It must contain both **what** the skill does and **when** to use it, in third person, with the phrases a user or a webhook will actually contain. A "When to use" section in the body does not help discovery — the body is not loaded yet.

```yaml
# Good — auto-routing will work
description: >
  Writes DART Jira tickets in Persian against the layered ticket contract.
  Use when creating or rewriting a Daroom/DART Jira issue, task, bug,
  or when the intent object is ready for the Spec Writer.

# Bad — will not fire, or will fire on everything
description: Helps with tickets.
```

---

## Axis 3 — File match: which paths it is allowed to talk about

A skill that always loads is a rule wearing a skill's clothing. File-scope keeps a React convention out of a Rails migration.

Three mechanisms, same effect:

1. **`paths` in frontmatter** (Cursor). Glob list or comma-separated string. Skill is surfaced only when the agent is reading or editing matching files.

   ```yaml
   name: daroom-frontend-map
   description: Map of Daroom customer, admin, vendor, and physician panels. Use when changing UI routes, panels, or frontend modules.
   paths:
     - "apps/web/**"
     - "**/*.{tsx,ts,vue}"
   ```

   Legacy field `globs` still works; new skills should use `paths`.

2. **Nested `.cursor/skills/` (or `.agents/skills/`) under a package.** Cursor walks the repo, finds `SKILL.md`, and automatically scopes that skill to files inside the enclosing directory. `apps/web/.cursor/skills/deploy-web/` is only offered while working under `apps/web/`. No `paths` field required.

3. **Unscoped.** Leave `paths` unset. Ticket-pipeline skills, naming, Definition of Ready — they are not about files in a checkout.

**Daroom mapping**

| Skill (from docs/04) | Audience | Invocation | File match |
| --- | --- | --- | --- |
| `dart-ticket-contract` | Project / worker | Auto | Unscoped |
| `dart-naming` | Project / worker | Auto | Unscoped |
| `dart-split` | Project / worker | Auto | Unscoped |
| `dart-definition-of-ready` | Project / worker | Auto | Unscoped |
| `dart-acceptance-criteria` | Project / worker | Auto | Unscoped |
| `dart-domain-routing` | Project / worker | Auto | Unscoped |
| `dart-uncertainty` | Project / worker | Auto | Unscoped |
| `daroom-frontend-map` | Nested in frontend repo | Auto | Nested dir or `paths: frontend globs` |
| `daroom-backend-map` | Nested in backend repo | Auto | Nested dir or `paths: backend globs` |
| `daroom-data-model` | Project (both code repos) | Auto | Unscoped or model-file globs |
| `daroom-branch-mr` | Project in each code repo | Auto | Unscoped |
| `daroom-test-conventions` | Nested per repo | Auto | Test globs |
| Production deploy / bulk Jira write | Project | **Slash-only** | Unscoped |

---

## What a skill is *not*

From [docs/04 §4.3](../docs/04-agents-and-skills.md), kept here because scope mistakes usually start as category mistakes.

| Kind | Lifecycle | Example | Do not put in the skill |
| --- | --- | --- | --- |
| **Context** | Changes when the business changes | Brand guide, strategy framework, domain map *content*, data-model dump | Whole documents. Link or retrieve them. |
| **Skill** | Changes when the *process* changes | How to fill the ticket contract, how to split FE/BE | Product facts that belong in context |
| **Tool** | Changes when the stack changes | Jira MCP, GitLab API | API keys, connection setup, "how to auth" |

A skill may *say* "read the domain map for label `domain:order`" and "write via Jira MCP". It must not *contain* the domain map or the Jira token.

Cursor's related objects, so they are not used as substitutes:

| Object | Path | Role |
| --- | --- | --- |
| Rule | `.cursor/rules/*.mdc` | Short always-on or glob-scoped policy. Not a workflow. |
| Skill | `.cursor/skills/<name>/SKILL.md` | Procedure + optional scripts. Loaded on match. |
| Subagent | `.cursor/agents/` | Isolated role with its own context window. |
| MCP server | client config | Actions, not instructions. |

Do not paste a `SKILL.md` body into a rule. That duplicates tokens and disables progressive disclosure.

---

## A five-point test before creating the folder

Cursor's published bar, slightly expanded:

1. **Trigger** — which user phrases or events should fire this, and which must not.
2. **Required inputs** — what must already exist (intent object, diff, Sentry issue).
3. **Expected artifact** — Jira issue, MR description, pass/fail checklist. Not "help".
4. **Success signal** — how a reviewer or a script knows it worked.
5. **Owner** — a person or a role in `metadata.owner`.

If any of the five is missing, the skill is a note, not a skill. Write it as a Google Doc until the five exist.
