# Repo structure

*Where process lives, where code lives, how agents find both. Draft.*

Follows the [Agent Skills specification](https://agentskills.io/specification), [skill-structure/](../skill-structure/00-findings.md), and GitLab's `AGENTS.md` practice. Do not invent a Daroom-specific skill format.

Related diagram: [repo-topology](diagrams/repo-topology.png).

```mermaid
graph LR
  S[daroom-skills] --> W[Ticket worker]
  S --> C[Cursor IDE]
  B[daroom-backend] --> A[Cloud coding agent]
  F[daroom-front] --> A
  B --> C
  F --> C
```

---

## Discovery is not source of truth

Agents *discover* skills from well-known directories. Humans *review* them in git.

| Runtime | Project discovery | Personal discovery |
| --- | --- | --- |
| Cursor | `.agents/skills/`, `.cursor/skills/` | `~/.cursor/skills/` |
| Claude Code | `.agents/skills/`, `.claude/skills/` | `~/.claude/skills/` |
| Other Agent Skills clients | `.agents/skills/` | `~/.agents/skills/` |
| Hermes / OpenClaw worker | whatever it clones | **never** — personal dirs do not exist on the box |

**Canonical on-disk layout: `.agents/skills/`.** Cursor reads it. Claude Code reads it. The worker reads it. Do not keep a second copy in `.cursor/skills/` — they will drift.

Personal directories (`~/.cursor/skills/`) are for taste: commit voice, PDF workflows. Company process that lives only there dies with the laptop. That is the current state of `jira-task-description`.

---

## Three git homes

Daroom is not Cursor's monorepo. Ticket-pipeline agents and coding agents are different checkouts. Process skills cannot live only inside `daroom-frontend`.

### A. Company skills repository (new)

```text
daroom-skills/
├── README.md
├── LICENSE
├── .cursor-plugin/
│   └── marketplace.json          # so teammates can Install from GitHub
├── evals/
│   └── golden-tickets/           # all-pass bench; not a skill
│       ├── README.md
│       ├── good/
│       ├── bad/
│       ├── unsourced/
│       └── adversarial/
└── .agents/skills/
    ├── dart-ticket-contract/
    ├── dart-naming/
    ├── dart-split/
    ├── dart-definition-of-ready/
    ├── dart-acceptance-criteria/
    ├── dart-domain-routing/
    └── dart-uncertainty/
```

Worker: `git clone` (or a tagged release) at boot, point the runtime at `.agents/skills/`.

Developers: install the same tree as a Cursor plugin, or add the repo as a workspace folder.

This is the first commit of Phase 0. Until it exists, every later agent is loading folklore.

### B. Product repos (already exist)

```text
daroom-backend/
├── AGENTS.md                     # Off Limits, boot, test, MR rules. < 200 lines
├── .agents/skills/
│   ├── daroom-backend-map/
│   ├── daroom-data-model/
│   ├── daroom-test-conventions/
│   └── daroom-branch-mr/
└── scripts/
    └── dev/                      # one command that boots the stack
        └── README.md             # human + agent: how to run tests, migrate, lint

daroom-front-<name>/
├── AGENTS.md
├── .agents/skills/
│   ├── daroom-frontend-map/
│   ├── daroom-test-conventions/
│   └── daroom-branch-mr/
└── scripts/dev/
```

Use product repos for procedures that are **false if the code layout changes**. The frontend map belongs next to the frontend.

Do **not** put `dart-ticket-contract` here. Spec Writer and Reviewer do not check out the frontend.

Before writing `daroom-backend-map` as a wall of prose: ask whether a boot CLI (`scripts/dev` or an `anydev`-style wrapper) would remove the footgun. Cursor documented build flags and it "only helped on the margins." GitLab: environment fixes persist; prompts do not.

### C. This research repo (`ai-native-daroom`)

Fine as a **staging ground** while the operating model is still a draft. Wrong long-term home. Coding agents in `daroom-frontend` will not see it. Graduate process skills to `daroom-skills` before the pipeline is event-triggered.

---

## One skill folder (open standard)

```text
skill-name/                 # kebab-case; must match frontmatter name
├── SKILL.md                # required — YAML + instructions
├── scripts/                # optional — run, do not paste
├── references/             # optional — read when SKILL.md points here
└── assets/                 # optional — templates copied into output
```

Rules that catch real mistakes:

- `SKILL.md` exact case. `name:` matches folder. `[a-z0-9-]`, ≤64 chars.
- `description`: third person, **what + when + trigger phrases**, ≤1024 chars, no `<` `>`.
- Body under **500 lines**. Supporting files linked **one level deep**.
- No `README.md` inside the skill. Humans read the repo README.
- `metadata.owner` set (person or role). Unowned skills rot.
- At least one golden input → output in the body or `references/examples.md`.
- Destructive skills (`disable-model-invocation: true`) — slash-only.
- Validate with `skills-ref validate` in CI on `daroom-skills`.

Worked split of the current laptop skill: [skill-structure/04-example.md](../skill-structure/04-example.md).

First skill to land: `dart-ticket-contract`. Move `jira-task-description` into it. Split Feature / Bug / FE-BE rules into `references/`. The next version **must not ask** فرانت / بک / هر دو — ticket-pipeline agents cannot ask. Read Repo from the intent object or the field.

---

## Context vs skills vs tools

Do not put the brand guide in a skill folder.

| Kind | What | Home | Changes when |
| --- | --- | --- | --- |
| **Context** | Brand guide, strategy, domain map, data-model dump | Drive (living) + Decision Record (frozen) + slices retrieved by `domain:*` | The business changes |
| **Skills** | Procedures | `daroom-skills` or the product repo | The process changes |
| **Tools** | Jira / Drive / Figma / GitLab / Sentry MCP | Gateway + per-agent accounts | The stack changes |

Brand Trust rules load always. Domain maps, data-model slices, and strategy pillars load by `domain:*`. Compression is the wrong lever; selective retrieval is the right one.

`AGENTS.md` is repo context, not a skill. Keep it short. It is indexed with the code.

---

## `AGENTS.md` skeleton (per product repo)

```markdown
# AGENTS

## Boot
- Install: `...`
- Run: `scripts/dev/up` (or the real one-command wrapper)
- Test: `scripts/dev/test`
- Lint: `...`

## Off Limits
- Do not edit CI config unless the ticket says so
- Do not write migrations unless the ticket says so
- Do not merge
- Do not invent product rules; if unknown, stop
- Release Pair: do not release one half while the sibling is unmerged

## Conventions
- Branch: `<type>/DART-<key>-<slug>`
- MR must link the Jira key and paste معیار پذیرش as a checklist
- Evidence pack required (see daroom-branch-mr skill)

## Skills
- `.agents/skills/` in this repo for maps and tests
- Process skills come from daroom-skills (worker clone / Cursor plugin)
```

Copy GitLab's two phrases into this file verbatim: **"Fix the environment, not the prompt"** and **"constraints are multipliers."**

---

## How a skill change lands

Same bar as application code. A skill change that alters ticket shape is a behaviour change.

1. Branch in `daroom-skills` or the product repo.
2. Edit `SKILL.md` / `references/` / `scripts/`.
3. Update the golden example if the output shape changed.
4. Merge request. Reviewer checks: description still routes, links one level deep, scripts still run, example still matches.
5. Worker pulls a **tag** (`dart-ticket-contract@1.x`), not a floating `main`, so the contract cannot drift mid-day.
6. Pin **model version + skill snapshot** on the agent run (Sierra). Rollback is a tag revert.

Optional frontmatter:

```yaml
metadata:
  owner: spec-writer
  version: "1.0"
  runtime: cursor,hermes
```

---

## What each runtime clones

| Runtime | Checkouts |
| --- | --- |
| Ticket-pipeline worker | `daroom-skills` only (plus MCP to Jira, Drive, Figma, Sentry) |
| Cloud coding agent | The **target product repo** named in the Repo field, plus `daroom-skills` if MR conventions live there — prefer product-repo skills for maps |
| Developer laptop | Product repo they are in + Cursor plugin for `daroom-skills` |

Repo field on the ticket is load-bearing. Sentry independently found agents guessing repository names.

---

## Eval tree (not skills, still in git)

`daroom-skills/evals/golden-tickets/` is the Harvey-shaped bench:

- ~50 items to start (good / bad / unsourced / adversarial).
- All-pass: one failed criterion fails the case. Provenance is a **critical** criterion (Intercom).
- Scored weekly against the Spec Writer. First-pass acceptance by the CTO is not a substitute.
- A CTO kickback that names a new failure mode becomes a new fixture in the same PR as the skill fix.

Langfuse (or Phoenix) stores traces. The fixtures live in git so they review like code.

---

## Distribution, ranked

| Method | Use |
| --- | --- |
| Commit into the repo the agent already has | Codebase skills |
| Dedicated skills repo, cloned by the worker | Process skills |
| Cursor plugin / team marketplace | Same process skills on every laptop |
| Sync Skills for Cloud Agents | Personal only — not Daroom process |
| Bake into a worker image | Only if the worker cannot git clone |

Practical setup: **skills repo is canonical**. Worker clones it. Developers install the plugin. One git history, two discovery paths.

---

## Phase 0 bootstrap (do this first)

```text
daroom-skills/
└── .agents/skills/dart-ticket-contract/
    ├── SKILL.md
    ├── references/{feature,bug,split,examples}.md
    └── assets/jira-wiki-skeleton.md
```

Leave a stub in `~/.cursor/skills/jira-task-description/` that says the skill moved. Then add `AGENTS.md` and a test stage to each product repo. Then Jira fields. Then agents.
