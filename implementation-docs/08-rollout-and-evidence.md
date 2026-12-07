# Step 8 — Rollout, Guardrails, and Evidence

*Phases with numeric exit criteria, the safety layer, and the conditions for stopping.*

Status: **draft, awaiting approval — final step**

---

## 8.1 The safety property that comes free from starting here

Phase one automates the tech team's intake. That choice was made in Step 2 on
leverage grounds, but it carries a safety property worth making explicit, because
it is the reason this rollout can move quickly:

> **In phase one, no agent output reaches a user.**

Everything agents produce is either read by an employee (a Jira ticket) or is code
that passes CI and human review before release. No agent writes user-facing copy,
medical guidance, CRM messages, or content. For a company operating in health,
that boundary removes the entire class of risk that would otherwise require a
compliance process before anything could ship.

It also means the guardrails in 8.4 are about *internal correctness* — not
patient safety directly, but the integrity of the specifications that eventually
become code touching medicine orders.

When phase one later extends toward content, CRM, or in-product guidance, this
property disappears and the guardrail set has to grow accordingly. That is the
right moment to involve a pharmacist in the review design, and it is explicitly
out of scope here.

## 8.2 The principle governing the phase order

**Prove the process manually before automating it.**

Every phase below is ordered so that the human version of a workflow runs first
and the agent replaces a step that already works. This is not caution for its own
sake — an agent automating a broken process produces broken output faster, and the
resulting failure is much harder to diagnose because it is unclear whether the
agent or the process is at fault.

Concretely: Phase 0 contains no agents at all.

## 8.3 Phases

### Phase 0 — Foundations · ~2 weeks · no agents

| Work | Why it is first |
| --- | --- |
| Skills moved into a git repository | Step 4.5 — company infrastructure, not personal property |
| CI runs tests on every merge request | Step 6.0 — the stage must exist before it can fill |
| DART: three new states, custom fields, labels, gate permission | Nothing can be drafted into a workflow that has no draft state |
| DPROD project created with statuses, resolutions, typed document fields | Step 7 |
| `daroom-agent` service account created and permissioned | Step 6.1 |
| Single Daroom Product Drive parent folder, shared with the service account | Step 7.6 |
| **Baseline measured** | Without it, "requires evidence" is unmeasurable |

The baseline needs three numbers recorded before anything changes: cycle time per
stage transition, the current time spent writing tickets, and a sampled quality
audit of twenty recent tickets against the Definition of Ready. That last one is
the honest comparison point for everything that follows — without it, agent
tickets get compared against a flattering memory of human ones.

**Exit criterion:** a person can run one item through the full DPROD → DART flow
manually, end to end, and the CTO can approve its ticket in about two minutes.
If that does not work with humans, it will not work with agents.

### Phase 1 — Refiner · ~1 week · one agent

Upgrade newly created tickets to contract compliance. No new triggers, no ticket
creation, input already exists.

**Why first:** it is the only agent whose output can be compared directly against
a human-authored original, which makes the first quality signal available within
days instead of weeks. It also cannot create spurious tickets — the worst it can
do is propose a bad edit that the CTO rejects.

**Exit criterion:** first-pass acceptance ≥ **70%** across twenty consecutive
tickets, and CTO review time per ticket not above baseline.

### Phase 2 — Workflow A · ~3 weeks · three agents

Analyst, Spec Writer, and Reviewer, triggered by `needs-breakdown` on a Committed
DPROD item. Polling, not webhooks.

**Exit criteria, both required:**
- First-pass acceptance ≥ **70%** sustained over three weeks
- Decision → Specification cycle time measurably reduced against baseline

### Phase 3 — Sentry · ~2 weeks · one new adapter

Configuration hardening first: reliable `environment` tags, `release` on every
deploy in both repos, frontend source maps, and existing noise triaged once.
Then the bug intake adapter with deduplication.

**Exit criteria:**
- Zero duplicate tickets over two weeks of operation
- No ticket the CTO would characterize as spam

Ordering note: the config work is unglamorous and has a hard dependency on it.
If it slips, Phase 3 waits — shipping the adapter against unreliable tags produces
exactly the spam that makes the whole program lose credibility.

### Phase 4 — Auto-dispatch · ongoing

The coding agent picks up `ready-for-agent` tickets by query rather than by a
developer sending a link. This removes the last human trigger and completes the
transition described in Step 1.

**Entry criterion, not exit:** Phases 1–3 held their acceptance floors. Dispatching
automatically from specifications that are not yet trusted multiplies the problem
rather than the throughput.

### Deferred, deliberately

- Trunk-based development with feature flags — revisit with real conflict data
- Automated bug fixing — requires an agent to decide correct behaviour
- PostHog querying for Validating
- Content, CRM, and any user-facing agent output — requires a wider guardrail set

## 8.4 Guardrails

Most of these are the brand guide's own rules, converted from prose into
mechanisms. That is deliberate: a guardrail nobody can enforce is a value
statement, and Daroom already has the values written down.

| Brand guide rule | Mechanism |
| --- | --- |
| «اگر چیزی را نمی‌دانیم، ادعای دانستن نکنیم» | `نیاز به تأیید` non-empty blocks the gate, enforced as a field query |
| «مرز پزشک، داروساز و پلتفرم را رعایت کنیم» | No agent authors medical guidance; phase one produces no user-facing output at all |
| Trust — claims must be defensible | `منبع` required on every ticket; an unreadable source link is a hard stop, never an absent input |
| §25 Brand Decision Filter | The Triage gate checklist, applied by the CPO |
| Roadmap Decision Rule | The Decision gate checklist, applied jointly |

Plus the structural guardrails from earlier steps:

- **Only the CTO transitions Ready for CTO → TODO**, enforced in workflow
  permissions. It is simultaneously the gate and the dispatch.
- **Agents never set business priority or sprint placement.**
- **Agents act as `daroom-agent`**, never as a person, so the audit trail stays
  truthful and access is revocable.
- **The Reviewer→Writer loop is capped at two iterations**, then a human is pulled
  in. An uncapped loop is how a runaway token bill happens.
- **No agent writes to Drive** in phase one.

## 8.5 Measurement

### The control variable

**First-pass acceptance rate** — the share of agent-drafted tickets the CTO
approves without a material edit.

"Material" needs defining or the metric turns to mush: a change that alters
**scope, acceptance criteria, or technical touchpoints**. Wording, typos, and
title polish do not count.

| Rate | Meaning | Action |
| --- | --- | --- |
| ≥ 70% | Working | Expand to the next phase |
| 50–70% | Marginal | Hold scope, improve skills and context |
| < 50% for two weeks | Failing | **Stop expanding.** Fix the contract |

The floor exists because the arithmetic turns against you fast. At 25 tickets a
week, 70% acceptance means roughly 7 need edits — under two hours on top of an
hour of review. At 40% acceptance it is 15 tickets and several hours, at which
point the CTO is doing more work than before and the program has moved the work
without shrinking it.

### Also tracked

- **Cycle time per stage transition**, especially Decision → Specification
- **Rework rate** — shipped work traced back to a defective specification
- **Human hours reallocated** from writing artifacts to deciding and reviewing
- **Open branch count and merge conflict frequency** — the early warning for the
  branching decision deferred in Step 6

### Anti-metrics

State these explicitly so nobody optimizes them: **number of AI tools adopted**,
**volume of agent runs**, and **number of tickets created**. All three rise when
the system is working and when it is failing.

## 8.6 What success actually looks like, honestly

The baseline is three weeks: two of research and design, one of development and
release.

The realistic phase-two outcome is **three weeks to roughly two to two and a half
weeks**, and it is worth being precise about where that comes from and where it
does not.

Agents compress the *specification* portion of the front end — turning decided
product intent into buildable tickets. They do not compress research judgment, and
they do not compress design work in Figma. Both of those are real and remain
human-paced. The development week barely moves, because coding agents already
compress it.

So anyone expecting three weeks to become one should be corrected early. The
durable gains are elsewhere and are larger than the clock:

- **Specification quality becomes consistent** rather than varying by author,
  which reduces the rework that currently shows up as an entire extra cycle.
- **The test suite starts growing** with every ticket, which is what makes rising
  code throughput safe rather than dangerous.
- **The Learning loop closes** for the first time, via Validating.
- **Capability accumulates in skills and context** rather than in individual
  habit — so the second year is better than the first without anyone trying.

Cycle time is the number to report. Rework rate and first-pass acceptance are the
numbers that say whether the improvement is real.

## 8.7 Risks, ranked

1. **The verification gap.** Agents raise code throughput while automated tests
   are near-absent, so faster production of less-verified changes to a pharmacy's
   order flow. Mitigated in Phase 0 and only there — this is why CI comes before
   any agent.
2. **The CTO becomes the bottleneck.** Mitigated by the Reviewer agent, the
   acceptance floor, and the three-way gate split from Step 7.
3. **Agents fill gaps from general knowledge.** A Drive link the service account
   cannot read produces confident invention, not an error. Mitigated by the
   hard-stop rule and folder-level permissions.
4. **Sentry ticket spam.** Unrecoverable once people start ignoring agent tickets.
   Mitigated by deduplication shipping before the adapter.
5. **Merge conflicts scale with throughput.** Monitored via open branch count;
   the trunk-based decision waits for that data.
6. **Adoption.** If developers do not experience the change as better, the metrics
   will not save it. Ask them directly in Phase 1 rather than inferring.
7. **Document ownership across personal accounts.** A continuity risk independent
   of AI, surfaced by this work.

## 8.8 Stop conditions

Halt expansion and reassess if any of these occur:

- First-pass acceptance below 50% for two consecutive weeks
- Any agent-created ticket reaching implementation containing an invented product
  rule — a single occurrence, because the safety property in 8.4 has failed
- Duplicate or spam tickets appearing after deduplication has shipped
- Cycle time not improved once Phase 2 has been running for a month
- CTO review time per ticket exceeding baseline rather than falling

## 8.9 The first three things to do

1. **Fix the two broken connections.** Jira MCP is on the critical path for
   everything; the Drive output folder needs sharing with the connected account.
2. **Move the skills into git.** One commit, immediate effect, no dependencies.
3. **Measure the baseline** — cycle time per stage, ticket-writing time, and a
   twenty-ticket quality audit — before anything changes, because the comparison
   point disappears the moment the process does.
