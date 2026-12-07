# DART: switch from time estimates to story points

*Operational guide. Draft. Companion to [02-team-workflow.md](02-team-workflow.md).*

Status: **draft, awaiting adoption**

---

## 1. Purpose

DART currently sizes work with **time estimates** (Original Estimate / remaining time). This guide switches the sprint commitment unit to **story points**, without changing the ticket contract, the CTO gate, or the agent rules.

| Keep | Change |
| --- | --- |
| DART states, Layered ticket, Definition of Ready | Board estimation statistic → Story Points |
| Only CTO: Ready for CTO → TODO | Sprint commitment counted in points, not hours |
| Spec Writer must not set sprint or Ready | Agents must not set **Story Points** (developer commitment) |
| Cycle time as the primary throughput metric | Velocity as the sprint-fill metric |
| Time Spent (optional work log) | Optional; independent of points |

**Two point fields on DART** (live Jira field IDs):

| Field | Jira ID | Who writes it | Role |
| --- | --- | --- | --- |
| **Story Points** | `customfield_10110` | Developers / CTO | Sprint commitment; board Estimation and velocity |
| **Original story points** | `customfield_10103` | AI (estimate skill / Spec Writer tooling) | AI guess only; never the sprint commitment |

Do not treat Original story points as a historical baseline of the human estimate. On DART it is the AI suggestion. Humans may keep or override it when they set Story Points.

DPROD is out of scope. Product items answer "should we build this?" They are not sprint units. Do not point DPROD issues.

---

## 2. Why points for DART

DART tickets are relative delivery work: FE/BE siblings, bugs from Sentry, and feature slices that should stay small enough for one sprint. Relative size fits that better than clock hours:

1. **Relative, not calendar.** "About twice the visit-tag filter ticket" is easier to agree on than "exactly six hours," especially when coding agents change how long implementation takes.
2. **Holds uncertainty.** Ambiguous product rules or an unfamiliar surface can raise the point value without inventing a fake schedule.
3. **Stable under AI.** Hour estimates drift every time agents get faster. Relative size of the *work* usually does not; velocity absorbs the change.
4. **Less like a promise.** Hours read as deadlines. Points read as planning units — better for a board the CTO already gates on quality, not on predicted duration.

Hours remain useful for billing or "must ship before Friday." Answer calendar questions with **velocity + cycle time**, not by converting points back into hours on every ticket.

---

## 3. What does not change in the current method

From [02-team-workflow.md](02-team-workflow.md) and [docs/03](../implementation-docs/03-ticket-contract.md):

- **Two projects.** DPROD owns Decision; DART owns Specification → Implementation → Verification.
- **Board spine.** Draft → Spec Review → Ready for CTO → TODO → In Progress → Review → Ready to Release → Done.
- **CTO gate.** Only the CTO transitions Ready for CTO → TODO. `ready-for-agent` stays a separate label.
- **Ticket is the prompt.** Layers 1–3 and Definition of Ready stay as written. Estimation is **not** a new Layer 1 section and is **not** required for Ready.
- **Agents.** Analyst / Spec Writer / Reviewer / coding agent still must not invent product rules, set business priority, place the sprint, set **Story Points**, or mark Ready. They **may** write **Original story points** as an AI estimate.
- **FE/BE pairs.** Release Pair and the Ready-to-Release check stay. Each sibling remains its own DART issue.
- **Success metrics.** First-pass acceptance, cycle time, rework. Points do not replace those.

**Story Points** is a **sprint planning field**, not a quality field. A well-written 5 and a poorly written 5 are both 5s; the CTO gate still catches the bad one. **Original story points** is a hint for humans, not a commitment.

---

## 4. Scale and reference tickets

Use a short Fibonacci set. Do not invent 4, 6, or 7.

| Points | Meaning for a DART ticket | Rough reference |
| --- | --- | --- |
| **1** | Tiny, clear, one surface, almost no uncertainty | Copy change, telemetry event, trivial config |
| **2** | Small, known pattern, little cross-repo risk | Single-panel UI change against an existing API |
| **3** | Default feature/bug slice: clear scope, tests expected, one repo | Visit-tag filter on one side (FE *or* BE alone) |
| **5** | Larger or less certain: new contract, non-trivial data model, or multi-step flow in one repo | New endpoint + migration, or a non-trivial admin flow |
| **8** | Too big for comfort as one ticket | Split before TODO unless the CTO explicitly accepts it |
| **13** | Not a DART ticket shape | Always split. Re-enter Spec Writer / human breakdown |

**Team reference (fill in during the first pointing session):**

| Points | Named DART example (key + title) |
| --- | --- |
| 1 | _TBD — pick a shipped tiny ticket_ |
| 2 | _TBD_ |
| 3 | _TBD — the default "one side of a paired feature"_ |
| 5 | _TBD_ |

Until those four rows are filled, every estimate is a guess against nothing. Do not start measuring velocity until the reference table exists.

### How to choose a number

Ask, in order:

1. Compared to the **3** reference, is this smaller, similar, or larger?
2. Is uncertainty high (empty `نیاز به تأیید` is required for Ready, but residual risk in a new surface still raises size)?
3. Does the ticket already have a real `خارج از محدوده`? If not, do not point it yet — fix the contract first.
4. Would an honest developer need more than one focused sitting? If yes, lean 5+ and consider split.

Do **not** map "1 point = 2 hours." That recreates time estimation with extra steps.

---

## 5. Who sets points, and when

| Role | Story Points (commitment) | Original story points (AI guess) | When |
| --- | --- | --- | --- |
| Estimate skill / Spec Writer tooling | **No** | **Yes** | After enough description exists to score FE/BE; write AI guess only |
| Analyst / Reviewer agents | **No** | Optional refresh of AI guess | Not a Ready criterion |
| Coding agent | **No** | **No** | Reads the ticket; does not size it |
| Developer (assignee or peer) | **Yes** | May leave AI value as-is | Sprint planning or when pulling into the next sprint |
| CTO | **Yes** (override) | May clear or ignore | Owns Ready → TODO and sprint commitment |
| CPO | No on DART | No on DART | Owns DPROD, not delivery sizing |

**Recommended moment (AI guess):** once Layer 1 is readable enough to score — often Draft or Spec Review. Empty Original story points is fine; do not block Ready on it.

**Recommended moment (Story Points):** after the ticket is contract-complete and either in Ready for CTO or already in TODO, **before** it is pulled into the active sprint. Pointing incomplete Draft tickets encourages false precision. Use the AI value as a starting hint; the human number is authoritative for velocity.

**Optional CTO check at the gate:** if a Ready-for-CTO ticket is already at **8** Story Points, prefer split or explicit acceptance before TODO. This is the same instinct as catching a bad decomposition in a Workflow A set review.

---

## 6. FE/BE pairs and epics

| Object | Point? | Rule |
| --- | --- | --- |
| DART sibling (فرانت) | Yes | Size that side only |
| DART sibling (بک) | Yes | Size that side only |
| DART epic / parent that only groups children | No | Avoid double-counting in the sprint |
| DPROD item | No | Not a sprint unit |
| Sub-tasks under a DART ticket | No | Points live on the parent DART issue |

Release Pair does not require equal points on both sides. A thin FE over a heavy BE is often 2 + 5. Commit both to the same sprint when they must ship together; the release-pair check still governs deploy order.

---

## 7. Sprint planning on points

1. Keep the current sprint cadence (delivery week on DART; do not invent a new ceremony).
2. Capacity = **yesterday's velocity**, not wishful hours. For the first 2–3 sprints after the switch, commit **less** than you think — there is no history yet.
3. Sum Story Points of issues in the sprint. That sum is the commitment.
4. Prefer many 2–3 tickets over a few 8s. The ticket contract's `خارج از محدوده` already pushes this; points make oversized tickets visible in the backlog sum.
5. Mid-sprint: do not re-point to make the burndown look healthy. Re-point only if scope materially changed (and then treat it as a kickback / contract edit).

**Burndown behaviour:** with Story Points, the board typically drops points when the issue is **Done** (or the project's Done-equivalent), not hour by hour. That is expected. Do not re-enable Remaining Estimate just to get a smoother chart.

**Time Spent:** optional. If the team still logs work for retrospectives, keep it. It must not feed the sprint commitment statistic.

---

## 8. Jira configuration (DART)

Instance: `jira.jahat-co.com` (Server/DC). Intent:

1. Add **Story Points** (`customfield_10110`) to DART Bug and Task create/edit/view screens. Live validation: writable on Story and Epic; API write fails on Bug and Task ("not on the appropriate screen").
2. Keep **Original story points** (`customfield_10103`) on DART screens — validated writable on Bug, Task, Story, and Epic; reserved for the **AI guess**.
3. On the DART board → settings → **Estimation**: choose **Story Points** (not Original story points, not Original Time Estimate).
4. Leave time-based Original Estimate visible if people want history; stop requiring it for sprint commit.
5. Do not enable a hidden "hours per point" conversion for reporting. It will be gamed and will fight the reason for switching.
6. Agent / MCP write scopes: allow `customfield_10103`; omit `customfield_10110`.

**Inventory (W-003, revalidated):** Original story points is on DART screens and AI-writable. Story Points is on Story/Epic screens only — still missing from Bug/Task. Before flipping the board Estimation setting, confirm who can edit Story Points and whether any filter or dashboard still sums Original Estimate (hours). Update those filters in the same change.

---

## 9. Migration of in-flight work

| Ticket state | Action |
| --- | --- |
| Done / closed | Leave old time estimates. Do not backfill points. |
| In current sprint, already estimated in hours | Either finish the sprint on hours, **or** point every committed issue once and flip Estimation mid-sprint — pick one sprint as the cutover; do not mix statistics in one burndown. |
| Backlog / TODO / pre-TODO | Point when pulling into the next sprint. No mass backfill required. |
| Draft / Spec Review | Do not point until Definition of Ready is close. |

Recommended cutover: **start of a sprint**. Announce: "from Sprint N, commitment is points; hour fields are legacy."

---

## 10. Metrics after the switch

| Metric | Role | Notes |
| --- | --- | --- |
| **Cycle time** (Decision→Spec, Spec→merged, etc.) | Primary program metric | Unchanged; see [docs/01](../implementation-docs/01-operating-model.md) |
| **First-pass acceptance** | Spec quality | Unchanged |
| **Velocity** (points Done per sprint) | Sprint fill / forecasting | Meaningful after ~3 sprints with a stable scale |
| **Commitment accuracy** (committed vs completed points) | Planning honesty | Prefer under-commit early |
| Hours estimated / remaining | Deprecated for planning | Do not chart as success |

**Anti-metric:** rising velocity alone. Agents can inflate completed points on weak tickets. Pair velocity with first-pass acceptance and rework, same as the rest of the AI-native program.

---

## 11. Rollout checklist

- [x] W-003-style field inventory (revalidated): Story Points = `customfield_10110` (on Story/Epic screens; missing on Bug/Task); Original story points = `customfield_10103` (on Bug/Task/Story/Epic; AI-writable).
- [ ] First pointing session: fill the reference table in §4 with four real DART keys.
- [x] Agree who points (§5): humans → Story Points; AI → Original story points.
- [ ] Partial: Story Points already on Story/Epic screens — remaining: add to Bug and Task create/edit/view screens; then set board Estimation to Story Points.
- [ ] Update sprint filters / dashboards; remove "sum of Original Estimate" as the commitment view; do not sum Original story points into velocity.
- [ ] Cut over at sprint boundary; document Sprint N as the first points sprint.
- [ ] After three sprints: record median velocity; use it as the default commitment ceiling.
- [ ] Optional: if Ready-for-CTO tickets repeatedly arrive as 8+, add a Reviewer or human checklist item "split or justify."

---

## 12. Guardrails (mechanisms)

| Rule | Mechanism |
| --- | --- |
| Agents never set sprint commitment | Omit **Story Points** from agent write scopes |
| AI may suggest size | Agents write **Original story points** only; board Estimation stays on Story Points |
| Points are not Ready criteria | Definition of Ready unchanged; neither field required for Ready |
| No fake hour mapping | Written rule in this doc; no Jira "hours per point" report |
| Oversized tickets get split | 8 = smell, 13 = hard stop before TODO |
| No double count | Point siblings; do not point grouping epics or DPROD; do not add AI + human into velocity |
| Velocity is not quality | Keep first-pass acceptance and cycle time as governance metrics |

---

## 13. Open decisions for the team

Record answers here when adopted:

1. Exact Fibonacci set: stop at 8, or allow 13 only as "must split"?
2. Is pointing required before Ready for CTO, or only at sprint pull?
3. Does the CTO re-point during the gate, or only veto / send back for split?
4. Keep Time Spent logging: yes / no / bugs only?

**Decided:**

- Developer commitment → **Story Points** (`customfield_10110`).
- AI guess → **Original story points** (`customfield_10103`).

---

## Sources

- Current DART method: [02-team-workflow.md](02-team-workflow.md), [04-artifacts.md](04-artifacts.md)
- Ticket contract: [implementation-docs/03-ticket-contract.md](../implementation-docs/03-ticket-contract.md)
- Jira fields / board: [implementation-docs/06-integration-specs.md](../implementation-docs/06-integration-specs.md)
- Metrics: [implementation-docs/01-operating-model.md](../implementation-docs/01-operating-model.md), [implementation-docs/08-rollout-and-evidence.md](../implementation-docs/08-rollout-and-evidence.md)
