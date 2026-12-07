# Devin artifacts

*What Cognition actually names and persists. Researched September 2026 from `docs.devin.ai` and Cognition blogs.*

An artifact here means a durable object with a type, a home, and a next consumer — not a chat message. Devin’s product is built as a graph of these objects.

---

## 1. Environment layer

These exist before any task. Sessions boot from them; they are not the work itself.

### Blueprint

| | |
| --- | --- |
| What | YAML that *describes* the machine: tools to install, dependencies, commands Devin should know |
| Analogy (theirs) | Dockerfile |
| Home | Settings → Environment → Blueprints (org / repo / enterprise tiers) |
| Who writes | Devin can generate one from a repo; a human approves. Or a human writes it. |
| Sections | `initialize` (build-time installs, saved into the snapshot), `maintenance` (deps; run at build, *surfaced* to the agent at session start but not auto-executed), `knowledge` (lint/test/build commands loaded into context, not executed), optional `post-build` (org/enterprise validation; non-zero exit fails the build), optional `clone` (repo-level git clone overrides) |
| Next consumer | A **build** |

Builds run on save and about every 24 hours to refresh dependencies.

### Snapshot

| | |
| --- | --- |
| What | Frozen, bootable VM image produced by a build |
| Analogy (theirs) | Docker image |
| Rule | One **active** snapshot per organization. Every session boots a **fresh copy**. Session changes do **not** write back to the snapshot |
| Related | **Golden snapshot** (legacy enterprise template). Docs now say use enterprise-tier blueprints instead |

### Secrets, cookies, security profiles

| Artifact | Role |
| --- | --- |
| Secrets | Credentials injected into the environment |
| Browser profile / site cookies | Saved login so later sessions start authenticated |
| Security profile | Reusable restrictions on network, MCP, git, GitHub CLI; bound to orgs, automations, and sessions |
| OIDC | Short-lived cloud credentials, no long-lived keys |

---

## 2. Instruction layer

These tell Devin *how* to do a class of work. They are not a single task.

### Knowledge

| | |
| --- | --- |
| What | A short note (tips, conventions, “how we do X”) retrieved when relevant |
| Like | Onboarding a new engineer |
| Shape | **Trigger description** (when to recall it) + **content** (a handful of sentences). Optional `!macro`. Optional pin: no repo / one repo / all repos |
| Scope | User enable/disable, folder tree, org vs enterprise. Enterprise items can be promoted from org |
| Who writes | Humans; Devin **suggests** new/updated items from chat feedback and from sessions. Suggestions can be edited, regenerated, or dismissed |
| Docs rule | Split small. Devin reads the whole item when retrieved. Do not dump a style guide into one note |
| vs playbook | Knowledge = durable facts and conventions reused across many tasks. Playbook = the procedure for *one repeated task* |

### Playbook

| | |
| --- | --- |
| What | Reusable system prompt for a repeated multi-step job. Cognition: “like a custom system prompt for a repeated task” |
| File form | `.devin.md` (can be dragged onto a new session) |
| Macro | `!triage-bug`, `!fix-bug`, `!add-docs`, etc. Typing the macro attaches the playbook |
| Structure they prescribe | **Outcome** · **Procedure** (imperative steps: setup, task, delivery; MECE) · **Specifications** (postconditions — what must be true when done) · **Advice** (correct Devin’s priors) · **Forbidden actions** · **Required from user** |
| Also | Version history and revert. Optional **structured output schema** (JSON for programmatic consumers). Optional **Devin mode** (e.g. Fast vs Normal) |
| Who writes | Humans, or Devin from successful session links. Failed sessions are fed back to revise the playbook |
| Binding | Attached to a session (blue pill in UI). Synced to Linear/Jira as labels. Referenced by automations (`playbook_id` or `@playbook-name`) |

Cognition’s own examples: `!triage-bug` (investigate only), a separate `!fix-bug` (write fix + regression test + PR), Redshift ingest, Stripe/Plaid/Modal integrations.

### Skill (`SKILL.md`)

Committed in the repo so testing, deploy, and review steps run the same way every session. Plugin marketplace can require skill bundles org-wide. Cognition’s testing post: flaky computer-use login was extracted into a **deterministic testing skill** in the repo; Devin can propose that extraction as a PR.

### AGENTS.md

Repo file of context and instructions, indexed with the codebase.

### Slash command

Org-defined prompt template inserted into chat — lighter than a playbook.

---

## 3. Work layer (one unit of work)

### Session

| | |
| --- | --- |
| What | The live unit of work. One Devin, one VM copy of the snapshot, one prompt (+ optional playbook), a timeline of events |
| How it starts | Web app, Slack, Teams, Linear, Jira, GitHub, CLI, REST API `POST .../sessions`, another Devin, an automation |
| Metadata | `session_id`, tags (e.g. `sentry-auto-triage`), playbook, origin (`webapp` / Slack / API / CLI), repo names, archive flag, `devin_mode`, ACU consumption |
| Children | A coordinator session can spawn **managed Devins** (each own VM, prompt, playbook, tags, ACU cap). Parent can message, sleep, or kill them |
| Persistence | Timeline events are queryable via API. Archiving can cascade to children |

Cognition internally: 659 Devin PRs merged in one week (Feb 2026 blog). By May 2026 they reported **more sessions started asynchronously than interactively**.

### Session prompt (generated)

Not always typed by a human. On a Linear/Jira ticket, tagging Devin makes it **search the codebase, plan, and generate the session prompt**. Ask Devin / DeepWiki is the same pattern: explore first, then start a session from that search so the prompt is already grounded.

### Plan

Written inside the session before implementation (and again as a **test plan** before verification). Cognition’s testing post: the test plan **must be grounded in source, not assumptions** — ungrounded plans invented UI paths that did not exist.

### Timeline annotations (in test mode)

Setup notes, named tests, assertions marked passed / failed / untested. They found Devin “lies less” if it **commits the expected assertion immediately before the action**.

---

## 4. Delivery layer (what humans review)

### Pull request / merge request

The default deliverable. Description is supposed to link the originating ticket or Sentry URL. Devin can use GitHub PR templates.

### Stacked PRs

When one task is too large, Devin can emit an **ordered series of GitHub stacked PRs** (GitHub.com only — not GHES, GitLab, or Bitbucket). Bottom PR targets trunk; each layer diffs only against the layer below. Merge is bottom-up and atomic for open layers below. Devin stays attached: silent conflict resolution unless a real decision is needed; watches CI on every layer. Can unstack.

### Devin Review artifact

A structured view of a PR: logically grouped diff, copy/move detection, **Bug Catcher** findings labeled by confidence (severe vs non-severe vs informational), codebase-aware chat. URL trick: replace `github.com` with `devinreview.com`. Also triggerable via `POST /v3/organizations/{org_id}/pr-reviews` from CI.

### Autofix loop (not a separate stored type, but a pipeline stage)

Review comments, linters, CI failures, security scanners — if a bot comments on the PR, Devin can apply the fix with **no human in the loop for mechanical issues**. Loop: write → catch → bot trigger → fix → CI green → **then** human review.

### Test report

Labeled screenshots at key moments; assertions list.

### Test video

Chaptered recording; dead time compressed; assertions in a chronological list. Posted in the session UI and to Slack if the session started there.

Cognition: “A clean review alone often isn’t enough — engineers want to see the change tested end to end.”

---

## 5. Orchestration layer

### Automation

| | |
| --- | --- |
| What | Binding: **trigger** + optional **conditions** + **action** |
| Triggers | Slack message/reaction · GitHub issue comment / PR / review / check run / push · Linear issue created / label / status / priority / assigned · schedule (cron or one-shot) · inbound webhook |
| Conditions | e.g. label is `Bug`, repo match, comment starts with `/devin`. Linear uses **edge detection** — fires when a ticket *becomes* matching, not on the existing backlog |
| Actions | **Start session** (event payload appended to prompt) · **Message session** (feed events into a long-running session) · **Triage Devin** (persistent Slack monitor) · **Email notification** |
| Limits | ACU cap, invocation cap, concurrency + queue depth (2026). Sessions tagged with `automation_id` |
| Who writes | UI, natural-language (“when CI fails, fix it”), API/Terraform, templates |

Templates in the gallery include: Slack bug triage, daily Sentry error fixes, Datadog alert investigation, CI failure fixer, `/devin` on GitHub issues, CircleCI failure fix.

### Auto-Triage (special automation)

Persistent **parent** Devin on a Slack channel (or similar). Filters noise, deduplicates, spawns **child** sessions per actionable item. Children diagnose, post in-thread, tag owners.

**Scratchpad** — shared long-term memory for parent + children: recently triaged items, routing table (code area → owner), duplicate map. Parent maintains it; children read/update. Corrections in-thread (“that’s not my area”) update routing.

Runs on **untrusted input** (Slack, webhooks, tickets) inside a network-sandboxed VM, with extra prompt-injection / exfiltration protections.

### Schedule

Cron or one-shot session. Cognition uses a **daily** design-system audit (scan yesterday’s merged PRs → Linear tickets / optional fix PRs) and documents a **weekly** auto-triage retrospective that patches playbooks and Knowledge from merged-vs-closed PRs.

### DeepWiki / Ask Devin index

Per-repo index. Ask Devin is Q&A + planning over that index. DeepWiki produces architecture diagrams and source-linked docs.

---

## 6. Feedback layer

| Artifact | Role |
| --- | --- |
| Session Insights | Analysis of a completed session: where ACUs went, dead ends, a revised prompt. New sessions can be started from the improved prompt |
| Knowledge suggestion | Generated from a session or from human corrections in chat |
| Playbook revision | Generated by comparing successful vs failing sessions |
| Session tags | Filter set for retrospectives (`sentry-auto-triage`, repo, automation id) |

---

## 7. Identity and accounting

| Artifact | Role |
| --- | --- |
| Service user | API identity; e.g. `ManageOrgSessions` to create sessions from a webhook |
| ACU (Agent Compute Unit) | Billing/quota. ~15 minutes of active Devin work per ACU in public pricing tables (secondary). Child sessions consume ACUs against the parent automation’s budget |
| Session origin | `webapp` / Slack / API / CLI on the session object |

---

## Artifact flow (compressed)

```
Blueprint  --build-->  Snapshot
Knowledge + Playbook + Skill + AGENTS.md     (always-on context)
     |
Trigger (human | automation | parent Devin)
     |
     v
Session  -->  Plan  -->  code on VM  -->  PR / stacked PRs
     |                         |
     |                         +--> Devin Review --> Autofix --> CI
     |                         +--> Test plan --> annotations --> report + video
     v
Linear/Jira comment, Slack thread, Sentry link in PR
     |
     v
Session Insights / weekly schedule --> patch Playbook and Knowledge
```

The objects that *compound* (improve the next run) are Playbook, Knowledge, Skill, Blueprint, Scratchpad routing table — not the session transcript.
