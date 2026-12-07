# What Daroom must have

*Team workflow draft · September 2026*

Daroom is a small pipeline company in a high-blast-radius domain. That sentence is the whole design. Cognition, Sierra, and Harvey are the species to copy. Lovable and Perplexity are the species to admire and not imitate. Shopify, Duolingo, and Coinbase prove that a mandate can move a large org; they do not prove that Daroom should start with one.

The test for any unit of AI work, from [docs/01](../docs/01-operating-model.md):

1. **Event-triggered** — starts because something happened in a system.
2. **Artifact-producing** — ends by writing into a system of record.
3. **Terminating** — success and failure are distinguishable without a transcript.
4. **Reviewable** — a named human or a check gates the output.

Anything that fails this test is a chatbot habit. Useful. Not the operating model.

## The unit of work

The unit of work is a **DART ticket that a coding agent can execute without a meeting**, approved by the CTO, returned as a merge request with evidence.

Product work lives one step upstream as a **DPROD item** that answers "should we build this?" Delivery work lives in DART and answers "is this spec buildable as written?" Mixing them on one board corrupts sprint numbers and hides research.

## What the team must have (minimum)

These are load-bearing. If one is missing, the rest degrades into chat.

| Must have | Why |
| --- | --- |
| Two Jira projects, DPROD and DART, linked, not merged | Cadence. Product items live weeks; DART tickets live days. |
| Three human gates with named owners | Unreviewed compounding is the characteristic failure of an agent mesh. |
| Layered ticket contract | CTO reads ~10 lines. Agent reads the rest. Same artifact. |
| `نیاز به تأیید` as a field that blocks Ready | "Do not invent product rules" is theatre unless the ticket cannot proceed. |
| Skills in git, not on a laptop | Company infrastructure. Reviewable. Recoverable. Same version on every runtime. |
| CI that runs tests on every MR | Without it, agents raise throughput of unverified pharmacy code. |
| Evidence on the returning MR | Clean CI is not proof. Cognition found unverified async PRs become unmanageable. |
| Risk tier on the diff, not only on the spec | Order, payment, prescription paths need a human on the diff. Everything else can ride CI. |
| Eligibility gate on Sentry | Event-triggered without a filter becomes "runs on everything." |
| Per-agent identities, minimum scopes | Shared `daroom-agent` cannot enforce "Analyst cannot write to Jira." |
| Golden ticket bench, all-pass | A single CTO approve/reject is anecdote. Harvey would not ship on it. |
| Feedback loop: kickback → skill or eval case | Without this, first-pass acceptance has no mechanism to rise. |
| Phase-one rule: no agent output reaches a user | Klarna and Coinbase are the external argument. Sierra is the later shopping list. |

## Three gates

| Gate | Transition | Owner | Question |
| --- | --- | --- | --- |
| **Triage** | Inbox → Discovery / Committed / Parked / Dropped | CPO | Is this Daroom's problem? |
| **Decision** | Ready for Decision → Committed | CPO + CTO | Right thing, and can we afford it now? |
| **Specification** | Ready for CTO → TODO | CTO | Is this spec buildable as written? |

A fourth check is not a product gate: **risk-tiered MR review**. Low-risk MRs ride CI plus the author. Order, payment, and prescription paths require a human on the diff. The coding agent cannot merge.

Only the CTO may perform Ready for CTO → TODO. That transition is the gate and the dispatch. If an agent can do it, the review model is decorative.

## Risk tiers (write this table, then stop arguing case by case)

| Tier | Surface | Agent posture | Human |
| --- | --- | --- | --- |
| 0 | Internal drafts, ticket prose, research summaries | Fully automated once the contract holds | CTO on DART tickets; CPO on DPROD verdicts |
| 1 | Low-risk code (copy, admin UI, telemetry) | Agent implements; CI verifies | Author + CI |
| 2 | Order, payment, allocation, pricing, prescription data | Agent implements; evidence required | Human reviews the diff |
| 3 | Patient-facing copy, medical guidance, CRM to users | **Not in phase one** | Pharmacist / CPO when this phase exists |

Coinbase's useful idea is this table. Coinbase's useless idea is firing people for not creating a tool account.

## What we measure, and what we refuse to measure

**Control metric:** first-pass acceptance — share of agent-drafted tickets the CTO approves without a material edit (scope, acceptance criteria, or technical touchpoints). Segment by complexity. Claw back if the ticket is later reopened, amended mid-implementation, or produces a defect.

| Rate | Action |
| --- | --- |
| ≥ 70% | Expand |
| 50–70% | Hold scope, fix skills and context |
| < 50% for two weeks | Stop expanding. Fix the contract |

**Also track:** cycle time per stage, rework rate, revert rate, branch age at merge, human hours moved from writing to deciding.

**Anti-metrics:** number of AI tools adopted, volume of agent runs, tickets created, percentage of code written by AI, unpublished "accuracy %" figures.

## What this is not

- Not a company-wide mandate. Infrastructure and a working intake loop come first.
- Not "AI usage" in performance reviews. Duolingo ran that experiment and killed it.
- Not customer-facing agents. Sierra spent a year on compiled guardrails before customers talked to an agent. Daroom has not built that machinery.
- Not Lovable's anti-structure. Healthcare is high-ambiguity in the world and must be low-ambiguity in the system.
- Not one shared super-agent. Fewest agents that each own a distinct decision: Analyst, Spec Writer, Reviewer, Refiner, plus the coding agent already in use.

## Sequencing (do not skip Phase 0)

1. **Phase 0** — skills in git, CI runs tests, DART states and fields, DPROD project, per-agent accounts, Drive parent folder, baseline measured. No agents.
2. **Phase 1** — Refiner on existing tickets. Exit: ≥70% first-pass on twenty consecutive tickets.
3. **Phase 2** — Workflow A (Committed DPROD → tickets). Polling, not webhooks.
4. **Phase 3** — Sentry intake after environment tags are trustworthy. Zero duplicates for two weeks.
5. **Phase 4** — coding agent picks up `ready-for-agent` by query. Entry criterion: Phases 1–3 held their floors.

Prove the process with humans before an agent replaces a step. Shopify's memo was the last step, not the first.

## Forcing function

If acceptance sits at 65% — above the floor, below expansion — the CTO decides within two weeks: fix the contract, or hold. The date and the number are written down. Waiting without a named owner is how Phase 1 never ends.

## Diagrams

![Operating map](diagrams/operating-map.png)

![Specification pipeline](diagrams/spec-pipeline.png)

![Product delivery](diagrams/product-delivery.png)

![Repo topology](diagrams/repo-topology.png)

![Artifact flow](diagrams/artifact-flow.png)

## Related

- Workflow detail: [02-team-workflow.md](02-team-workflow.md)
- Copy / do not copy: [01-copy-and-not-copy.md](01-copy-and-not-copy.md)
- Repos: [03-repo-structure.md](03-repo-structure.md)
- Artifacts: [04-artifacts.md](04-artifacts.md)
