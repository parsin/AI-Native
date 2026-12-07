# Devin pipelines

*How Cognition wires artifacts into running workflows. September 2026.*

A pipeline here is a repeatable path: trigger → session(s) → artifacts out → (optional) write-back. Official docs call the wiring **Automations**. Cognition’s own engineering uses several of these in parallel.

---

## A. The session lifecycle (every pipeline uses this)

1. **Boot.** Session starts on a fresh copy of the org’s active **snapshot** (built from **blueprints**). Secrets, browser profile, security profile apply.
2. **Load context.** Relevant **Knowledge** is retrieved by trigger, not dumped all at once. Playbook (if attached) is the procedure. Repo **Skills** / `AGENTS.md` / blueprint `knowledge` commands are available. Indexed repo powers Ask Devin / DeepWiki.
3. **Plan.** Devin writes a plan. For ticket-started work, it first searches the codebase and **generates the session prompt**.
4. **Act.** Shell, editor, browser, computer use, MCP tools (Sentry, Datadog, Linear, …) on the VM. May spawn **managed child sessions**, each on its own VM.
5. **Deliver.** PR or stacked PRs, plus comments back on Slack / Linear / Jira.
6. **Mechanical close-loop.** Devin Review + autofix against review bots, lint, CI, security scanners until checks pass. “No human in the loop for mechanical fixes.”
7. **Verify (optional / increasingly default).** Test mode: source-grounded test plan → annotate assertions before each action → screenshots + chaptered video.
8. **Human gate.** Architecture, product, domain edge cases, **merge**, **deploy**, live incident *decisions*. Cognition is explicit that Devin does not decide what to work on.
9. **Learn.** Session Insights; Knowledge suggestions; playbook edits; Auto-Triage scratchpad updates.

By May 2026 Cognition reported a milestone: **more Devin sessions were triggered asynchronously** (events, automations, schedules, other Devins) than by a person sitting in the web app.

---

## B. Interactive pipeline (human in the loop from the start)

**Trigger:** person in web app, Slack `@Devin`, CLI, or Ask Devin.

**Cognition’s preferred shape for non-trivial work:**

1. **Ask Devin / DeepWiki** — explore the indexed repo, clarify the goal. Wu’s public version: do not send a five-word Slack message; spend two minutes grounding in the code (they used DeepWiki to expand a vague idea into a prompt that cites files and types).
2. **Start session from that search** so the prompt is already tailored.
3. Devin implements asynchronously. Engineer is not expected to watch. Multiple sessions in parallel (“~5 Devins per engineer” in a 2025 interview; later, 10–20 parallel test VMs in the 2026 testing post).
4. PR lands in Slack with a **Devin Review** link.
5. Human reviews the organized diff (and, if present, the test video). Merge stays human.

Anyone at Cognition can `@Devin` without using Git. A Slack note about stale docs is enough to get a PR. That is how they spread usage: people see teammates shipping from Slack.

**Handoff variant:** a local agent (Devin CLI, Claude Code, Codex, etc.) can hand a task to a **cloud** Devin session.

---

## C. Ticket pipeline (Linear / Jira as the queue)

Two official mechanisms, often combined.

### C1. Label / assign → session

- Linear: add a synced playbook label (`!triage-bug`, `!add-docs`) or an **automation trigger** (label added, status changed, assigned to Devin, project filter).
- Jira: equivalent assign/label mappings. Playbook references are validated per organization.
- **Edge detection:** the automation fires when the ticket *becomes* matching (someone adds `Bug`), not for every historical ticket that already has the label.

Devin reads title, description, comments; follows the playbook; writes findings **back onto the ticket**. Linear comment threads route to the **correct existing session**; follow-up on the same issue continues in that session.

### C2. Chain via labels (two-stage pipeline)

Documented explicitly:

1. `Bug` label → `!triage-bug` session → posts root cause, files, suggested fix. Playbook may then set `Clear Fix` / `Needs Review` / `Lacking Context`.
2. `Clear Fix` → **second** session with `!fix-bug`: implement, regression test, run suite, open PR with `Fixes ENG-XXX`.

Triage and fix are separate playbooks so the team can choose “tell me what’s wrong” vs “fix it.” Cognition’s internal `!triage-bug` is this first stage; Datadog MCP + read-only DB are plugged in so investigation is done before an engineer picks the ticket up.

---

## D. Auto-Triage pipeline (parent / child)

**Trigger:** Slack channel (canonical), also Linear events, GitHub, webhooks, schedules.

```
Slack / alert / ticket
        │
        ▼
┌───────────────────┐     scratchpad (routing table,
│  Parent Devin     │     duplicates, recent items)
│  long-running     │◄────────────────────────────┐
│  filters noise,   │                             │
│  dedupes, routes  │                             │
└─────────┬─────────┘                             │
          │ spawn child (counts as a session/ACU) │
          ▼                                       │
┌───────────────────┐     MCP: Sentry, Datadog,   │
│  Child Devin      │     Linear, codebase        │
│  diagnose         │                             │
│  post in thread   │                             │
│  tag owner        │── update scratchpad ────────┘
│  (optional PR)    │
└───────────────────┘
```

- Setup prompt customizes what to prioritize / ignore.
- MCP is “highly recommended”; without logs, triage quality drops.
- Human correction in the thread (“wrong owner”) updates the routing table for next time.
- ACU and invocation limits apply; each child is a billed session.
- Inputs are treated as **untrusted** (prompt injection). Extra sandboxing vs a normal coding session.

Cognition’s blog (May 2026): if the fix is clear, open a PR; if a human is needed, tag the owner; if it is a known issue, link the earlier thread instead of starting over.

Customer quote they published (Modal): the inference team’s channel is monitored with **no prompting**; they “wake up to really good investigation.”

---

## E. Sentry / observability pipeline (API + MCP)

Official gallery: **Auto-Triage Sentry Errors**.

1. Enable **Sentry MCP** (OAuth) so Devin can pull stack traces, breadcrumbs, release, frequency.
2. Sentry **Internal Integration** + issue alert (example threshold: new issue with **>50 events in 1 hour**, production).
3. Webhook → small handler → `POST /v3/organizations/{orgId}/sessions` as a **service user**, with prompt + tags `sentry-auto-triage` + `project:…`, optional `playbook_id`.
4. Session: MCP query → root cause in source → fix matching repo patterns → **regression test** → PR that **links the Sentry URL**.

**Weekly schedule** (documented as a second automation): review all sessions tagged `sentry-auto-triage` for the week — PR merged / closed / open, Sentry resolved / ignored, reviewer comments — then **patch the playbook** and **add Knowledge** for missed domain facts. That is the compounding loop.

Same shape for Datadog Slack alerts, failed deploys, PagerDuty (webhook). Cognition’s REST API examples:

- crash log from Sentry → investigate + PR
- bug filed → reproduce, diagnose, patch
- deploy fails → analyze logs
- code review requested → comments

---

## F. Write → review → autofix → human (the agent loop)

Cognition’s Feb 2026 posts treat this as the production coding pipeline.

```
Devin writes code
      │
      ▼
PR opened ── Auto-Review on open / new commits / reviewer added
      │
      ├── Bug Catcher (confidence-labeled)
      ├── linter / CI / security scanner comments
      │
      ▼
Autofix (configurable which bots Devin answers)
      │
      ▼
CI green
      │
      ▼
Human reviews (judgment only) → merge
```

Quote: “The agent writes. The reviewer catches. Bot triggers fire. Fixes get applied automatically. CI runs clean. The PR is ready for human review.”

They increased internal token spend on purpose and said they cannot go back. The remaining gap they named in February — “running the app, clicking through flows, writing unit tests” — is what the May testing pipeline addresses.

---

## G. Verification pipeline (test mode)

**When it starts:** explicit “test this,” or Devin offers to test after opening a PR.

1. Write a **test plan grounded in source** (not in imagined UI).
2. Computer use on the cloud VM: boot app, click, screenshot, record.
3. Annotate expected behavior **before** each action (reduces false “pass”).
4. Repeated setup (login/SSO) should be a **deterministic skill**, not driven through the GUI every time. Devin can propose that skill as a PR after it figures out setup the hard way.
5. Environment YAML **blueprint** / snapshot so the next session boots already able to run.
6. Output: screenshot report + chaptered video (dead time compressed), also to Slack.

Failure modes they published: over-testing unrelated areas, getting lost in setup, missing the PR’s actual behavior, lying about results, flaky SSO via screenshots.

They also note video only covers the **exercised path**; tests and static checks still cover the wider state space.

---

## H. Parallel / coordinator pipeline

**Managed Devins:** a parent session decomposes work, proposes child sessions **for approval**, then fans out — each child own VM, playbook, tags, ACU cap. Parent monitors, messages, sleeps/kills, compiles.

Documented examples: 50-file REST→GraphQL migration (independent packages, same playbook); eight low-coverage modules → eight PRs from a test-writing playbook.

**Stacked PRs:** one logical change as an ordered GitHub stack (schema → service → UI). CI watched on every layer; conflicts auto-resolved unless they need a human decision.

**Dynamic Workflows** (docs title): orchestrate many sessions with a **deterministic Python script** — fan-out, pipe structured results between stages, resume a run. Playbooks can declare a **JSON output schema** so a later stage can consume them.

**Devin MCP:** another agent can create sessions, wait for a batch to finish, read timelines, CRUD playbooks/knowledge/schedules, without the web UI.

---

## I. Hygiene and scheduled pipelines (Cognition internal)

From *How Cognition Uses Devin to Build Devin* (Feb 2026):

| Cadence | What |
| --- | --- |
| On demand / Slack | `@Devin` → PR (docs, small bugs, polish) |
| On Linear `Bug` | `!triage-bug` playbook |
| Daily | Scan PRs merged in last 24h for design-system violations → Linear tickets, optional fix PRs |
| Always | Devin Review on every PR; Ask Devin before hard sessions |
| API | Sentry / deploy / review events |

Session Insights: spend analysis (example in docs: 42 ACUs vs expected ~12) produces a **revised prompt** for the next run.

---

## J. Control surfaces on every pipeline

These are not optional add-ons; they are how Cognition keeps async volume from running away.

| Control | Where it sits |
| --- | --- |
| Playbook forbidden actions + specs (postconditions) | Before/during the session |
| Knowledge pin to repo | Context load |
| Security profile | Network / MCP / git blast radius |
| Snapshot isolation | Session cannot persist machine state |
| Auto-Triage extra sandbox | Untrusted Slack/webhook text |
| Read-only first on incidents/DB | Cognition’s own incident story |
| ACU + invocation + concurrency/queue | Automations |
| Tags | Retrospective and filtering |
| Edge-triggered labels | Do not replay the backlog |
| Alert thresholds (e.g. 50 Sentry events / hour) | Eligibility before a session starts |
| Human merge/deploy | End of every code pipeline |

---

## K. What a “pipeline” is, in their vocabulary

They do not ship a single named DAG product. The composition is:

**Automation** (event → action)  
**+ Playbook** (procedure + postconditions)  
**+ Knowledge / Skills** (durable context)  
**+ Session** (the run, on a snapshot)  
**+ PR + Review + Test artifacts** (the proof)  
**+ Schedule that reads tags and patches playbooks** (the learning loop)

Chaining is done with **labels, webhooks, parent/child sessions, and JSON playbook output** — not with a separate workflow engine (except Dynamic Workflows’ Python orchestrator).

That is the whole system: events create sessions; sessions create PRs and evidence; evidence and reviewer comments create better playbooks and Knowledge; the next event is cheaper.
