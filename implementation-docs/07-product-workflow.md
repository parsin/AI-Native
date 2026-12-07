# Step 7 — The Product Project in Jira

*If the whole product workflow moves to Jira: the workflow, the failure paths,
and where documentation actually lives.*

Status: **draft, awaiting approval**
(Rollout and evidence moves to Step 8.)

---

## 7.1 A separate project, not more issue types in DART

Product work should live in its own project — call it `DPROD` — linked to DART
rather than merged into it.

The reason is cadence, not tidiness. A product item lives for weeks and passes
through research and design; a DART ticket lives for days and passes through
code. Putting research items on the same board means they sit in sprints they can
never complete, which corrupts sprint velocity and burndown — the two numbers the
CTO uses to manage delivery. Once those numbers stop meaning anything, sprint
management degrades into guesswork.

Keep the boundary: **`DPROD` owns Signal → Insight → Decision, and the Learning
loop. DART owns Specification detail → Implementation → Verification.** The
handoff is the Commitment gate, and it is the same `needs-breakdown` trigger from
Step 5.

On **Jira Product Discovery** as an alternative: it is purpose-built for the
Inbox-to-Discovery half and has good idea-scoring and prioritization views, but
its workflow customization is deliberately thin — it models ideas with fields and
views rather than states and transitions. Since the failure paths below are the
substance of your question, and they are expressed as states, a normal Jira
project fits better. The agent integration is identical either way, so this is
reversible later.

## 7.2 The core design rule: status is *where*, resolution is *how it ended*

Most Jira workflows fail by adding a status for every failure mode. The state
count then explodes, the board becomes unreadable, and people stop updating it.

Three different kinds of information are usually conflated. Separating them is
what keeps this workflow small enough to actually use:

| Kind | Jira mechanism | Answers |
| --- | --- | --- |
| **Position on the path** | Status | Where is this right now? |
| **Outcome** | Resolution | How did it end, and why? |
| **Orthogonal condition** | Flag or field | Is it blocked? Waiting on whom? |

So "blocked on a pharmacy partner" is a **flag**, not a status — because it can
happen at any stage, and making it a status would require one blocked-variant per
stage. Likewise "duplicate" is a **resolution**, not a status.

## 7.3 The workflow

Nine positions on the path, plus two off-path states.

### Happy path

```
INBOX ─► TRIAGE ─► DISCOVERY ─► SHAPING ─► READY FOR DECISION
                                                    │
                                          ┌─────────┘
                                          ▼
                          COMMITTED ─► IN DELIVERY ─► VALIDATING ─► DONE
                              ▲                            │
                              └────── iterate ─────────────┘
```

### Off-path

```
PARKED   — good idea, wrong time. Re-enterable; returns to TRIAGE.
DROPPED  — terminal. The resolution says why.
```

### What each status means

| Status | Question being answered | Exit requires |
| --- | --- | --- |
| **Inbox** | Nothing yet — it is captured | Someone picks it up |
| **Triage** | Is this even Daroom's problem? | Brand Decision Filter + territory check |
| **Discovery** | Is the need real? | Evidence, or an honest admission there is none |
| **Shaping** | What exactly are we building? | Design + scope + success criteria |
| **Ready for Decision** | Should we build it now? | Go / no-go from the decision gate |
| **Committed** | Accepted into the roadmap | DART tickets generated and approved |
| **In Delivery** | Being built | All DART children released |
| **Validating** | Did it do what we said? | Evidence against the recorded criteria |
| **Done** | It worked | — |

### The three gates and their owners

| Gate | Status transition | Owner | Question |
| --- | --- | --- | --- |
| **Triage** | Inbox → Discovery / Committed / Parked / Dropped | **CPO** | Is this Daroom's problem at all? |
| **Decision** | Ready for Decision → Committed | **CPO + CTO** | Right thing, and can we afford it now? |
| **Specification** | Ready for CTO → TODO in DART | **CTO** | Is this spec buildable as written? |

The Decision gate is deliberately joint. It answers two questions that belong to
different people — the CPO owns whether it is the right thing, the CTO owns
whether it fits the sprint and the architecture. Splitting them across the three
gates also resolves the concentration risk from Step 4: no single person is the
sole gate for the whole pipeline, and the CTO's load stays on specification and
delivery where their two-minute review budget already lives.

Both upstream gates already exist as written documents. The brand guide's §25
Brand Decision Filter is a six-question checklist, and the product strategy
framework's territory rule ("health is a communication territory, not
automatically a product roadmap") resolves most Inbox items on its own. The
Decision gate reuses the framework's Roadmap Decision Rule verbatim — five
reasons to proceed, four reasons to stay in research. Neither needs authoring;
the workflow just gives them a place to be applied and a record that they were.

## 7.4 Failure paths, which are most of the workflow

This is the part the question was really about. Every exit ramp, with the
resolution it carries.

| From | To | Resolution | The scenario |
| --- | --- | --- | --- |
| Inbox | Dropped | `Duplicate` | Already tracked; link to the original |
| Triage | Dropped | `Out of territory` | Fails the Brand Decision Filter — real health idea, not Daroom's |
| Triage | Parked | — | Valid, but nothing to do about it now |
| Triage | **Committed** | — | **Fast path.** Small and obvious; no research needed |
| Discovery | Dropped | `Invalidated by research` | **Research killed it. This is a success.** |
| Discovery | Parked | `Inconclusive` | Cannot tell yet; needs data we do not have |
| Discovery | Triage | — | Turned out to be a different problem than assumed |
| Shaping | Discovery | — | Shaping exposed an unvalidated assumption |
| Shaping | Parked | `Not viable` | Buildable in principle, not affordably |
| Ready for Decision | Shaping | — | Scope or criteria not good enough to decide on |
| Ready for Decision | Parked | — | Right thing, wrong quarter |
| Ready for Decision | Dropped | `Rejected` | Decided against, with a reason recorded |
| Committed | Parked | — | Priority changed before delivery started |
| In Delivery | Committed | — | Descoped or paused mid-flight |
| Validating | **Committed** | — | **Partially worked — iterate.** The loop |
| Validating | Dropped | `Reverted` | Shipped, made things worse, rolled back |
| Validating | Done | `Validated` / `Partially validated` | Evidence supports it |
| Parked | Triage | — | Revisited; re-enters the pipeline |

Three of these deserve comment.

**`Invalidated by research` is a win, and the workflow should say so.** An
organization that treats killed ideas as failed work stops killing ideas, and
then Discovery becomes theatre — research that always concludes "yes, build it."
Counting these separately from `Rejected` makes the distinction visible: one
means we learned something, the other means we decided something.

**The fast path from Triage to Committed is what makes this survivable.** Most
work at a startup is small and obvious. If every item must pass through Discovery
and Shaping, people route around the whole system and it dies within a month. The
fast path needs an explicit rule for when it applies — my suggestion is that it
requires no new user-facing behaviour and fits in one sprint.

**Validating → Committed is the Learning loop from Step 1**, which Step 2
identified as your structural gap. It is a single transition, and it is the only
mechanism here that makes the pipeline a loop rather than a line.

### Blocked is a flag, not a status

Applies at any stage. Pair it with a "Blocked reason" field — awaiting pharmacy
partner, awaiting regulatory clarity, awaiting vendor API, awaiting a decision
elsewhere. This keeps blockage visible without multiplying states, and it makes
"what is stuck and on whom" a single query.

## 7.5 Success criteria are recorded at Commitment, not at Validation

This is the single most important field in the product project.

If success criteria are written when validation happens, validation always
succeeds — the criteria get retrofitted to whatever the data shows. The
Validating status becomes a formality and the Learning loop produces nothing.

So: **leaving Ready for Decision requires a Success Criteria field, and the
Validating status compares against that recorded text and nothing else.**

It is the product-level equivalent of `معیار پذیرش` and `انتظار تست` from Step 3,
and it obeys the same rule that made those work — the check must be written before
the work, by someone who does not yet know the answer.

## 7.6 Where documentation actually lives

Jira is an excellent index and a poor document store. The workflow should reflect
that rather than fight it.

### The rule

> **Drive links for living documents. Attachments for frozen artifacts.**

Jira attachments are versionless. Upload a second revision and both sit there
looking equally authoritative, and an agent reading the issue has no way to tell
which is current — it will pick one. For a research doc that keeps evolving, that
is a defect generator. For a signed vendor contract or a regulation PDF, which
will never change, an attachment is exactly right.

### Typed slots, not a pile

An unlabelled heap of six attachments forces the Analyst to guess which one is
the spec. Give documents named homes instead:

| Field | Type | Populated at | Read by |
| --- | --- | --- | --- |
| Research Doc | URL | Discovery | Analyst |
| Design | URL (Figma) | Shaping | Analyst, Spec Writer |
| Success Criteria | Text | Ready for Decision | Validation reporting |
| Decision Record | Text or URL | Committed | Everyone, later |
| Validation Report | URL | Validating | Decision gate on iterate |
| Reference Material | Attachments | Any | Analyst, when frozen |

Now "read the current design" is a field lookup rather than an inference. This
matters more than it sounds: it is the difference between an agent that reads
your research and one that reads *a* document and writes something plausible.

### The Decision Record freezes what living documents cannot

A Drive doc keeps changing after Commitment. The DART tickets generated from it
do not. So when a doc drifts, the tickets are silently built on a superseded
premise, and nobody notices until review.

The fix is small: **at Commitment, write a Decision Record** — a short frozen
summary of what was decided and on what basis, with the Drive links as they stood.
The living doc stays alive for thinking; the Decision Record is what the
Specification was actually derived from, and what a disagreement gets checked
against three weeks later.

This is also the natural home for the `منبع` links that Step 3 requires on every
DART ticket.

### Decision: keep the existing Drive structure

Research documents stay where they are, in the current Drive structure, and Jira
links to them. Nothing migrates.

This is the right call — migrating documentation alongside a new workflow doubles
the change people have to absorb, and the typed URL fields work identically
whether the target is a new folder or an existing one.

It does carry one consequence that needs a deliberate fix, below.

### The operational trap: agent Drive permissions

A Drive link the `daroom-agent` service account cannot open does not produce an
error the agent surfaces. It produces an agent that proceeds without that context
and fills the gap from general knowledge — confidently, and in a pharmacy.

Two mitigations, both cheap:
- Share the product Drive folder with the service account once, at folder level,
  so new documents inherit access.
- The Analyst must treat an unreadable link as a hard stop that populates
  `نیاز به تأیید`, never as an absent input. This is the same Trust rule from
  Step 3 applied to a new failure mode.

Worth noting that this is not hypothetical: the output folder for this very
research project is currently unreadable by the connected account, which is
exactly the failure being described.

### The scattered-ownership problem, since documents are staying put

Keeping the existing structure means inheriting its ownership pattern, and that
pattern is currently a problem for both agents and humans. A sample of the
product documents in Drive shows them owned by at least three different personal
Gmail accounts — the brand guide and settlement-flow docs under one, the PostHog
findings and post-purchase survey under another, the CRM journey document under a
third.

Two consequences:

- **For agents:** permissions must be granted per-owner and per-folder, so
  coverage will be patchy and will silently regress every time someone creates a
  document in their own space. This is the failure above, at scale.
- **For the company:** documents owned by personal accounts leave when the person
  leaves. That is a business continuity issue independent of anything to do with
  AI.

The fix does not require migration. Designate one **Daroom Product** parent folder,
have new product documentation created inside it, and grant `daroom-agent` access
once at the folder level so everything below inherits. Existing documents can be
moved in gradually — or simply linked and shared individually until they are
superseded.

A Google Workspace shared drive would solve ownership properly, since the
organization rather than an individual owns the files. That is unavailable on
personal Gmail accounts, so the single-parent-folder approach is the practical
substitute. Worth revisiting if Daroom moves to Workspace.

## 7.7 Cross-project mechanics

**Link type:** DART tickets `implement` a DPROD item; the DPROD item
`is implemented by` them. Not parent/child — Jira's hierarchy does not cross
projects cleanly, and a link type survives project reconfiguration.

**Status roll-up**, so nobody maintains two boards by hand:

| DART children | DPROD item moves to |
| --- | --- |
| First child leaves TODO | In Delivery |
| All children reach Done | Validating |
| Any child reverted | Validating, with a flag |

**The trigger stays the same.** Commitment adds `needs-breakdown`, the Analyst
reads the DPROD item plus its typed document fields, and Workflow A from Step 5
proceeds unchanged. Nothing in the agent pipeline needs rewriting for this — the
product project simply gives it a much better-structured input than a Google Doc
someone pointed at.

## 7.8 What the agents do here

Same principle as everywhere: **agents bring evidence, humans decide.** Step 1
marked Insight → Decision as permanently human, and nothing here changes that.

| Stage | Agent contribution | Human keeps |
| --- | --- | --- |
| Inbox | Deduplicate against existing items; suggest domain | — |
| Triage | Apply the Brand Decision Filter and report which questions fail | The verdict |
| Discovery | Summarize documents into an Insight; run Exa for competitor and market checks; state what remains unknown | Whether the need is real |
| Shaping | Draft scope and non-goals; flag missing success criteria | Design and trade-offs |
| Ready for Decision | Check the Roadmap Decision Rule and report against all five criteria | Go / no-go |
| Committed | Generate DART tickets — Workflow A | Approval |
| Validating | Compare the validation report against the recorded Success Criteria | Whether it worked |

**Scope note on Validating.** A metrics source exists — PostHog — but direct
querying is out of scope for now. So the Validating status stays human-driven:
someone produces the validation report, and the agent's contribution is limited to
holding the comparison honest, reading the Success Criteria as recorded at
Commitment and reporting where the report does and does not address them.

That is a smaller contribution than automated metrics, but it preserves the
property that matters. The reason Validating produces nothing in most companies is
not missing data — it is that the criteria get quietly reinterpreted after the
fact. An agent that always reads the frozen criteria first prevents exactly that,
with no metrics integration at all. Direct PostHog querying can be added later
without changing the workflow.

## 7.9 Minimum viable version

The full workflow is right, but adopting eleven statuses at once in a startup is
how workflows get abandoned. A defensible reduction for month one:

**Inbox → Triage → Discovery → Ready for Decision → Committed → In Delivery →
Validating → Done**, plus **Parked** and **Dropped**.

Shaping folds into Discovery at first. Add it when you can point to items that
were validated but not yet specified — which is precisely the signal that the two
stages are answering different questions and need separating.

Everything else — resolutions, the typed document fields, Success Criteria,
Decision Record — should be there from day one. Those are cheap to add and
expensive to backfill.

## 7.10 Resolved

- **Triage gate owner: CPO.** Decision gate becomes CPO + CTO jointly;
  specification gate stays with the CTO. No single person gates the full pipeline.
- **Documentation stays in the existing Drive structure**, linked from Jira via
  typed fields. No migration — but a single parent folder with folder-level access
  for `daroom-agent` is required, for the ownership reasons in 7.6.
- **Validating stays human-driven.** PostHog integration deferred; the agent's
  role is limited to enforcing the frozen Success Criteria.
