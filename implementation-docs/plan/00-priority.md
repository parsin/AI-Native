# Prioritized work list

*What to do, in what order, and what may not start yet. Read this before [01-implementation-guide.md](01-implementation-guide.md).*

Priority bands:

| Band | Meaning |
| --- | --- |
| **P0** | Blocks the program. Do not start agents until these land. |
| **P1** | Phase 1. One agent, no ticket creation, quality signal within days. |
| **P2** | Phase 2. Product knowledge → DART tickets. The actual bottleneck. |
| **P3** | Phase 3–4. Sentry intake, then auto-dispatch. Entry-gated. |
| **D** | Deferred on purpose. Do not pull forward. |

Owners are roles, not named people: **CTO**, **CPO**, **eng** (any engineer who can change DART/GitLab/CI), **platform** (Hermes worker, MCP, gateway).

---

## Do this week (week of 20 Sep 2026)

These three are independent of each other. Start all three on day one.

| # | ID | Work | Owner | Why first |
| --- | --- | --- | --- | --- |
| 1 | W-001 | Restore Jira MCP so a live DART project is readable | platform | Every later field, state, and agent writes to Jira. Probe on 20 Sep 2026 returned **zero projects**. |
| 2 | W-010 | Create `daroom-skills` and land `dart-ticket-contract` | eng | Company process currently lives on one laptop (`~/.cursor/skills/jira-task-description`). No Jira needed. |
| 3 | W-004 | Measure the baseline before the process changes | CTO | Cycle time, ticket-writing hours, 20-ticket Definition of Ready audit. The comparison point disappears the moment you change the board. |

Then, same week if Jira is readable: W-003 (inventory live DART), W-012 (CI test stage), W-002 (Drive parent folder).

---

## Critical path

Work on the left must finish before work on the right is allowed to start.

```text
W-001 Jira MCP ──► W-003 inventory ──► W-016 DART states/fields ──► W-025 manual dry-run
W-010 skills repo ──────────────────────────────────────────────┘         │
W-004 baseline ─────────────────────────────────────────────────┘         │
W-012 CI tests (parallel; no Jira needed)                                 │
                                                                          ▼
                                                                   W-040 Refiner (P1)
                                                                          │
                                                                          ▼
                                                              W-050 Workflow A (P2)
                                                                          │
                                                    W-070 Sentry tags ────┤
                                                                          ▼
                                                              W-074 Workflow B (P3)
                                                                          │
                                                     floors held ─────────┤
                                                                          ▼
                                                              W-080 auto-dispatch (P3)
```

**Hard rule:** do not start W-040 until W-025 (a human can run DPROD → DART, or at least DART Draft → Ready for CTO → TODO) works without an agent.

**Hard rule:** do not start W-080 until Phases 1–3 held their acceptance floors. Auto-dispatch from a bad spec multiplies damage.

---

## Full work breakdown

### P0 — Blockers (days, not weeks)

| ID | Work | Owner | Depends on | Done when |
| --- | --- | --- | --- | --- |
| **W-001** | Fix Jira access (Atlassian MCP or `mcp-atlassian`). Dedicated app, not a personal token that expires. | platform | — | `jira_get_all_projects` returns DART (and later DPROD). An agent can read one issue. |
| **W-002** | Create **Daroom Product** Drive parent folder. Share it with agent accounts at folder level. Move or re-share the current research output folder. | CPO | — | `daroom-analyst` can open a linked doc. An unreadable link is treated as a hard stop later; today it must be rare. |
| **W-003** | Inventory live DART: issue types, statuses, transitions, labels, custom fields, sprint scheme, who can transition to TODO. | eng | W-001 | Written reconcilation note in this folder or a Jira comment on the DPROD setup ticket. Blueprint states in [docs/06](../06-integration-specs.md) are *designed*, not verified. |
| **W-004** | Baseline: (1) cycle time Signal→Insight, Decision→Spec, Spec→merged; (2) hours/week spent writing tickets; (3) audit 20 recent tickets against Definition of Ready. | CTO | — | Three numbers plus a 20-row spreadsheet. Do this *before* W-016 changes the board. |

### P0 — Phase 0 foundations (~2 weeks, no agents)

Do in the numbered order inside each group. Groups A–D can run in parallel after W-001/W-010 start.

#### Group A — Skills and repo context

| ID | Work | Owner | Depends on | Done when |
| --- | --- | --- | --- | --- |
| **W-010** | New git repo `daroom-skills`. Canonical tree `.agents/skills/`. First skill: `dart-ticket-contract` split from `jira-task-description` ([skill-structure/04-example.md](../../skill-structure/04-example.md)). | eng | — | MR merged. `skills-ref validate` passes. Golden examples copied. Interactive path may still ask فرانت/بک/هر دو; event-triggered path **must not**. |
| **W-011** | Laptop stub: `~/.cursor/skills/jira-task-description/SKILL.md` says the skill moved. Team installs `daroom-skills` as a Cursor plugin (`.cursor-plugin/marketplace.json`) or workspace folder. | eng | W-010 | No second living copy of the contract. |
| **W-014** | `AGENTS.md` at root of every product repo (`daroom-backend`, each `daroom-front-*`). Boot, test, lint commands, Off Limits, branch/MR rules. < 200 lines. | eng | — | A stranger (or an agent) can boot and test from the file alone. |
| **W-015** | One boot command per product repo (`scripts/dev` or equivalent). Do not skill around a footgun CLI. | eng | W-014 | `scripts/dev/up` and `scripts/dev/test` work on a clean machine. |
| **W-024** | `daroom-skills/evals/golden-tickets/` with the first **20** fixtures: good / bad / unsourced / adversarial. Scoring may still be manual. | CTO + eng | W-010 | 20 fixtures in git. Provenance is a critical criterion. |

#### Group B — Verification (binding constraint)

| ID | Work | Owner | Depends on | Done when |
| --- | --- | --- | --- | --- |
| **W-012** | GitLab CI runs **tests** on every merge request, even if the suite is nearly empty. Build-only is not enough. | eng | — | A failing test fails the MR. An MR with no test job is impossible. |
| **W-013** | Test-count guard: pipeline fails if the suite shrinks without an escape label. | eng | W-012 | Deleting tests without the label is red. |

CI is on the critical path because agents raise code throughput. Without a test stage, the program produces faster, less-verified changes to order and pricing. See [docs/06 §6.0](../06-integration-specs.md).

#### Group C — DART (the ticket is the prompt)

| ID | Work | Owner | Depends on | Done when |
| --- | --- | --- | --- | --- |
| **W-016** | Add pre-TODO states: **Draft → Spec Review → Ready for CTO → TODO**. Keep existing TODO → In Progress → Review → Ready to Release → Done. | eng | W-003 | Developers never need the three new states. TODO still means “approved, ready to work.” |
| **W-017** | Custom fields: **Repo** (select), **Source** (URL), **Release Pair** (text), **Needs Confirmation** (checkbox), **Sentry Fingerprint** (text). | eng | W-003 | Fields exist and are on the create/edit screens for Task and Bug. |
| **W-018** | Labels: `domain:*` (8 DART domains), `src:product` / `src:sentry` / `src:research`, `agent-drafted`, `ready-for-agent`, `needs-breakdown`. Reserve `flag:<name>` but do not build flags. | eng | W-003 | Filters work. `ready-for-agent` is **not** the same as TODO. |
| **W-019** | Workflow permission: **only the CTO** may transition Ready for CTO → TODO. No agent account has this transition. | CTO | W-016, W-021 | A Spec Writer token attempting the transition is rejected. |

#### Group D — Identity, Drive, product board, chat

| ID | Work | Owner | Depends on | Done when |
| --- | --- | --- | --- | --- |
| **W-021** | Per-agent service accounts (not one shared super-bot): Analyst, Spec Writer, Reviewer, Refiner, coding agent. Assignee stays a human. See permissions in the guide. | platform | W-001 | Each account exists in Jira (and GitLab for the coding agent). Scopes match the matrix. |
| **W-020** | Create Jira project **DPROD**. Month-one statuses: Inbox → Triage → Discovery → Ready for Decision → Committed → In Delivery → Validating → Done, plus Parked and Dropped. Fold Shaping into Discovery. | CPO + CTO | W-001 | Board usable. Fast path Triage → Committed documented. |
| **W-022** | DPROD resolutions (`Duplicate`, `Out of territory`, `Invalidated by research`, `Inconclusive`, `Not viable`, `Rejected`, `Reverted`, `Validated`, `Partially validated`) and typed fields (Research Doc, Design, Success Criteria, Decision Record, Validation Report). Blocked is a **flag**, not a status. | CPO | W-020 | Leaving Ready for Decision requires Success Criteria. Commitment writes a Decision Record. |
| **W-023** | Decision Record template in the Drive parent folder. Rocket.Chat channel `#agent-runs` for dead letters and run visibility. Chat is not the system of record. | CPO + platform | W-002 | Template exists. Channel exists. |
| **W-025** | **Exit criterion for Phase 0:** one item through the full flow **manually**. CPO triage + joint decision + human-written DART ticket the CTO approves in about two minutes. | CPO + CTO | W-016–W-023, W-010 | If humans cannot do this, do not add agents. |

**If DPROD slips:** Refiner (P1) only needs DART states + contract. Workflow A can temporarily trigger on a DART epic labelled `needs-breakdown`. Do not delay W-016/W-017 for W-020.

### P1 — Refiner (~1 week, one agent)

| ID | Work | Owner | Depends on | Done when |
| --- | --- | --- | --- | --- |
| **W-030** | LLM gateway (LiteLLM or Portkey) in front of model keys. Cost, routing, logs. Pharmacy: do not send prescription/patient content through an unreviewed vendor. | platform | — | Cursor/Hermes point at the gateway, not at provider keys on laptops. Can land in parallel with late Phase 0. |
| **W-031** | Langfuse (self-host) project for ticket-pipeline traces: prompt, tools, ticket key, model+skill pin, pass/fail. | platform | W-030 | One Spec Writer/Refiner run leaves a trace. |
| **W-032** | MCP hub, **few servers**: Jira (Analyst read; Writer/Refiner write pre-TODO), Drive read, Figma read. No GitHub/Slack/Notion “in case.” | platform | W-001, W-002 | Each agent has ≤5 tools. |
| **W-033** | `dart-ticket-contract/scripts/validate.py`: required headings, non-empty غیر از محدوده, repo+surface present, منبع is a URL, Needs Confirmation mirrors `نیاز به تأیید`. | eng | W-010 | Exit 0 / nonzero with missing sections. Reviewer and Refiner **run** this, they do not re-prompt it. |
| **W-041** | Skills: `dart-definition-of-ready`, `dart-acceptance-criteria`. Still only *after* `dart-ticket-contract` has an owner and a passing example. | eng | W-010, W-025 | Skills in git, golden examples, owners set. |
| **W-040** | Refiner worker on Hermes **local**, polling. Input: existing tickets. Output: contract-compliant edit + diff as a comment (or a proposed description). **Does not create tickets. Does not mark Ready.** | platform | W-025, W-021, W-033, W-041 | Twenty consecutive refined tickets exist. |
| **W-042** | Shadow mode: CTO (or designee) accepts/rejects Refiner output. Kickbacks become a skill patch or a golden-ticket fixture **in the same week**. | CTO | W-040 | Feedback loop is a merge request, not a chat. |
| **W-043** | **Exit:** first-pass acceptance ≥ **70%** on twenty consecutive tickets, and CTO review time per ticket not above baseline. | CTO | W-040, W-004 | Number written down. If 50–70%, hold and fix skills. If <50% two weeks, stop. |

Ask developers in this phase whether incoming tickets are actually better. If not, metrics will not save the program.

### P2 — Workflow A (~3 weeks, three agents)

| ID | Work | Owner | Depends on | Done when |
| --- | --- | --- | --- | --- |
| **W-050** | Intent-object schema (JSON) and Analyst skill pair: `dart-domain-routing`, `dart-uncertainty`. Analyst reads sources; **does not write Jira issues**. | eng | W-043 | Schema in `daroom-skills`. Analyst emits unknowns as a first-class list. |
| **W-051** | Spec Writer: `dart-naming`, `dart-split` (or keep split as `references/split.md` under the contract until volume justifies a second skill). Writes Draft issues via MCP. Never sets sprint, priority rank, or Ready. | eng | W-050, W-017 | A Committed item with `needs-breakdown` produces Draft tickets with labels and fields. |
| **W-052** | Reviewer agent. Mechanical DoR + adversarial read. Kickback to Writer, **cap two iterations**, then remaining defects go to `نیاز به تأیید`. | platform | W-041, W-051 | Incomplete tickets never reach Ready for CTO. |
| **W-053** | Intake adapter: **poll** Jira every few minutes for `needs-breakdown`. Manual “point at this doc” is the same pipeline, not a second workflow. Webhooks wait until Hermes is a server. | platform | W-051 | Idempotent on epic key + intent hash. Dead-letter to `#agent-runs`. |
| **W-054** | Job queue properties: retry ≠ second ticket; Spec Writer crash leaves the issue in **Draft**; CTO cannot approve a half-written spec. | platform | W-053 | Chaos test: kill Writer mid-run, no Ready-for-CTO ticket appears. |
| **W-055** | Domain-scoped context: brand Trust rules always; domain map / strategy pillar / data-model slice by `domain:*`. Do not dump the brand guide into every run. | eng | W-018, W-002 | Token budget per run is a slice, not the corpus. |
| **W-056** | Codebase skills in **product repos** (not `daroom-skills`): `daroom-backend-map`, `daroom-data-model`, `daroom-frontend-map`, `daroom-test-conventions`, `daroom-branch-mr`. | eng | W-014 | Coding agents can name modules and `order_group.proccessable_until_date`-class fields without folklore. Can start during P1. |
| **W-057** | MR evidence pack required: commands, test output or “no tests existed, added N”, معیار پذیرش checklist, model + skill snapshot. | eng | W-012, W-056 | Template in `daroom-branch-mr`. |
| **W-058** | **Exit, both required:** first-pass ≥70% sustained **three weeks**, and Decision → Specification cycle time down vs W-004. | CTO | W-052 | If cycle time has not moved after a month of Phase 2, stop expanding ([docs/08](../08-rollout-and-evidence.md)). |

### P3 — Workflow B then auto-dispatch

| ID | Work | Owner | Depends on | Done when |
| --- | --- | --- | --- | --- |
| **W-070** | Sentry hardening **before** any ticket adapter: `environment` reliable, `release` on every deploy in both repos, frontend source maps, existing noise ignored once. | eng | — | Production filter is a trustworthy tag query. Start this during Phase 2 if people are idle; **do not ship the adapter** until it is done. |
| **W-074** | Workflow B adapter: eligibility (first-seen prod, or threshold, or regression). Dedup on Sentry Fingerprint field. Comment count if open ticket exists. Propose severity; CTO sets priority. **No automated fix.** | platform | W-058, W-070, W-017 | Two weeks with **zero duplicate tickets** and no ticket the CTO calls spam. |
| **W-080** | Pick **one** async coding runtime (Cursor Cloud if the team is already in Cursor; else Claude Code remote or Devin). Human IDEs may stay mixed. | CTO | W-058 | Runtime can boot via `scripts/dev`, cannot merge, is invocable headlessly. |
| **W-081** | Poll `ready-for-agent` **and** status TODO. Coding agent opens branch `<type>/DART-<key>-<slug>`, MR title = ticket title. | platform | W-080, floors of P1–P3 | Last human trigger (paste a Jira link) is gone. CTO can still approve without the label to keep a human on the ticket. |
| **W-082** | Release-pair check at Ready to Release: if Release Pair is set, fail deploy until sibling is also Ready to Release. | eng | W-017 | Pipeline message names the missing sibling. |
| **W-083** | Risk-tiered review: order / payment / allocation / pricing / prescription diffs need a human on the diff. Copy/admin/telemetry may ride CI + author. Agent never merges. | CTO | W-081 | Written table. Enforced as CODEOWNERS or a required reviewer on those paths, not as a prompt. |

### D — Deferred (do not pull into phase one)

| ID | Work | Why it waits |
| --- | --- | --- |
| **D-01** | Trunk-based development + feature flags | No flag infrastructure. Ticket contract already reserves `flag:<name>`. Revisit with open-branch and conflict data. |
| **D-02** | Automated Sentry fixing / Seer auto-PR | Sentry says what broke, not `رفتار درست`. Highest-risk artifact in a pharmacy order flow. |
| **D-03** | PostHog query for Validating | Validating stays human-driven. Agent only compares the report to frozen Success Criteria. |
| **D-04** | Content, CRM, in-product medical guidance | Phase-one safety property (no user-facing agent output) would end. Needs a pharmacist in the review design. |
| **D-05** | Jira/Sentry webhooks | Polling is correct at 20–30 tickets/week. Switch when Hermes is a server and Phase 2 is trusted. |
| **D-06** | DPROD status **Shaping** | Add when you can point at items that were validated but not yet specified. |
| **D-07** | Linear, Slack-as-replacement, Datadog, Notion, Kubernetes-for-AI, second analytics product | Fail the “system of record / choke point / evidence” test at this size. |
| **D-08** | Company-wide mandate, AI usage in performance reviews | Infrastructure and a working intake loop come first. |

---

## Parallelism cheat sheet

Safe to run at the same time:

- W-010 (skills) ∥ W-004 (baseline) ∥ W-012 (CI) ∥ W-002 (Drive) — none of these need each other.
- W-014/W-015/W-056 (repo context) ∥ W-016–W-019 (Jira) once W-001 is up.
- W-030/W-031 (gateway + traces) ∥ late Phase 0.
- W-070 (Sentry tags) ∥ Phase 2, but W-074 waits for both W-070 and W-058.

Do **not** parallelize:

- Agents before W-025.
- Workflow A ticket *creation* before Refiner exit W-043.
- Workflow B before Sentry tags (W-070) — spam is unrecoverable.
- Auto-dispatch before floors hold.

---

## Stop conditions (halt expansion)

From [docs/08](../08-rollout-and-evidence.md):

- First-pass acceptance < 50% for two consecutive weeks.
- Any agent-created ticket reaching implementation contains an **invented product rule** — one occurrence.
- Duplicate or spam Sentry tickets after dedup has shipped.
- Cycle time not improved once Phase 2 has run a month.
- CTO review time per ticket exceeds baseline rather than falling.

Anti-metrics (do not optimize): number of AI tools adopted, volume of agent runs, tickets created, unpublished “accuracy %.”
