# Repository

*Where the source of truth lives, versus where an agent happens to find the files.*

Two different questions get collapsed into "put it in `.cursor/skills/`":

1. **Discovery** — which directory does this runtime scan at startup?
2. **Source of truth** — which git tree can take a merge request when the procedure changes?

Personal directories answer (1) and fail (2). That is the current Daroom state.

---

## Discovery paths (runtimes we actually use)

From [Cursor](https://cursor.com/docs/skills.md) and the [Agent Skills client guide](https://agentskills.io/client-implementation/adding-skills-support.md). The open spec defines *what is inside* a skill folder, not *where the folder sits*. Clients converged on this scan list:

| Scope | Path | Cursor | Claude Code | Codex / others | Server worker |
| --- | --- | --- | --- | --- | --- |
| Project, Cursor-native | `<repo>/.cursor/skills/` | yes | no | no | only if the worker checks out this repo |
| Project, cross-client | `<repo>/.agents/skills/` | yes | yes | yes | same |
| Project, Claude-native | `<repo>/.claude/skills/` | yes (compat) | yes | no | same |
| Personal, Cursor | `~/.cursor/skills/` | local; Cloud Agents only after Sync Skills | no | no | **never** |
| Personal, cross-client | `~/.agents/skills/` | local, not synced to Cloud Agents | varies | yes | **never** |
| Personal, Claude | `~/.claude/skills/` | compat | yes | no | **never** |

Cursor walks these trees recursively. Category folders are allowed:

```text
.agents/skills/
├── tickets/
│   ├── dart-ticket-contract/SKILL.md
│   └── dart-naming/SKILL.md
└── review/
    └── dart-definition-of-ready/SKILL.md
```

The skill's identity is the folder that **contains** `SKILL.md` (`dart-naming`), not `tickets`. `name:` in frontmatter must match that folder.

Monorepos may also place a `.cursor/skills/` (or `.agents/skills/`) *inside a package*. Those skills are auto-scoped to that package's files ([01-scope.md](01-scope.md) axis 3).

**Author into `.agents/skills/` when one skill must serve Cursor and a non-Cursor agent.** Duplicate copies in `.cursor/skills/` *and* `.agents/skills/` will drift. Cursor reads both; pick one.

---

## Source of truth (git)

A skill that is not in git is not company infrastructure. It cannot be reviewed, it cannot be pinned to a worker image, and it cannot be recovered.

Three viable topologies. Daroom wants the hybrid.

### A. Skills inside each product repo

```text
daroom-frontend/
├── .agents/skills/
│   ├── daroom-frontend-map/
│   ├── daroom-test-conventions/
│   └── daroom-branch-mr/
└── …
```

**Use for:** procedures that are false if the code layout changes. The frontend map belongs next to the frontend.

**Do not use for:** the ticket contract. Spec Writer and Reviewer do not check out `daroom-frontend`.

### B. One company skills repository

```text
daroom-skills/                    # dedicated git repo
├── README.md                     # for humans; not inside each skill
├── .agents/skills/
│   ├── dart-ticket-contract/
│   ├── dart-naming/
│   ├── dart-split/
│   ├── dart-definition-of-ready/
│   ├── dart-acceptance-criteria/
│   ├── dart-domain-routing/
│   └── dart-uncertainty/
└── .cursor-plugin/               # optional: Cursor marketplace install
    └── marketplace.json
```

Developers: add the repo as a Cursor marketplace / plugin, or clone it next to their workspaces.  
Ticket-pipeline worker: `git clone` (or submodule) at boot, point the runtime at `.agents/skills/`.  
Change process: merge request, same as code.

This is what [docs/04 §4.5](../docs/04-agents-and-skills.md) asked for: "move skills into a git repository and load them from there."

### C. This research repo as a staging ground

`ai-native-daroom` can hold the first versions under `.agents/skills/` while the operating model is still being designed. It is the wrong long-term home: coding agents working in `daroom-frontend` will not see it unless they are also given this checkout.

Fine as a bootstrap. Graduate process skills to `daroom-skills` (or equivalent) before the pipeline goes event-triggered.

### Recommended hybrid

| Skill class | Git home | Discovery |
| --- | --- | --- |
| Ticket / review / analyst procedures | `daroom-skills` (new repo) | Worker clone + Cursor plugin |
| Codebase maps, test conventions, MR format | the product repo they describe | `.agents/skills/` at repo root or nested under the package |
| Personal productivity | not git (or a private dotfiles repo) | `~/.cursor/skills/` |

Cursor itself keeps ~150 skills *in the monorepo* and prunes them. That works because their coding agents and their product *are* the same git tree. Daroom's ticket agents and coding agents are different checkouts, so process skills cannot live only in the product repos.

---

## How a change should land

Same bar as application code. A skill change that alters ticket shape is a behaviour change.

1. Branch in the skills repo (or product repo).
2. Edit `SKILL.md` / `references/` / `scripts/`.
3. Update the golden example if the output shape changed.
4. Open a merge request. Reviewer checks: description still routes, links are one level deep, scripts still run, example still matches.
5. Ticket-pipeline worker pulls `main` (or a tagged release) on a known cadence. Do not bind production agents to an unpinned `main` if you cannot tolerate mid-day contract drift — tag `dart-ticket-contract@1.x`.

Optional `metadata` for that workflow:

```yaml
metadata:
  owner: spec-writer
  version: "1.0"
  runtime: cursor,hermes
```

The open spec treats `metadata` as an arbitrary string map. Use it. Cursor will ignore keys it does not know.

---

## Distribution options, ranked for Daroom

| Method | When it is enough | Failure mode |
| --- | --- | --- |
| **Commit into the repo the agent already has** | Codebase skills | Ticket agents never see them |
| **Dedicated skills repo, cloned by the worker** | Process skills on Hermes/OpenClaw | Developers must also install it locally |
| **Cursor plugin / team marketplace** | Same skills on every developer laptop without a second clone | Server workers do not install Cursor plugins |
| **Sync Skills for Cloud Agents** | *Your* personal skills on *your* Cloud Agents | Not shared; not for Daroom process |
| **Bake into the worker image** | Air-gapped or no-git workers | Slow to update; use tags + clone instead unless you must |

Practical setup: **skills repo is canonical**. Worker clones it. Developers install the same tree as a Cursor plugin (or add it as a workspace folder). One git history, two discovery paths.

To publish for Cursor teammates, the repo needs `.cursor-plugin/marketplace.json`. Without that, "Import from GitHub" will not expose the skills as a plugin. Cloning the repo as a folder still works.

---

## What the skills repo is not

- It is not the brand guide, the strategy framework, or the data-model dump. Those are **context**, retrieved by domain label ([docs/04 §4.6](../docs/04-agents-and-skills.md)).
- It is not an MCP server. Jira write access stays a permissioned tool.
- It is not a dumping ground for prompts that failed in chat. A skill earns a folder when the five-point test in [01-scope.md](01-scope.md) passes.

---

## Bootstrap commit (phase one)

Docs/04 called this the first commit of phase one, before any agent work. Concretely:

```text
daroom-skills/
├── README.md
├── LICENSE
└── .agents/skills/
    └── dart-ticket-contract/     # see 04-example.md
        ├── SKILL.md
        ├── references/
        └── assets/
```

Move `~/.cursor/skills/jira-task-description/` into that folder, split as in [04-example.md](04-example.md), delete or leave a stub on the laptop that says "this skill moved." Until that commit exists, every later agent is loading folklore.
