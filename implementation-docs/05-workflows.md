# Step 5 — The Workflows End-to-End

*Workflow A (epic → tickets), Workflow B (Sentry → bug ticket), and what they share.*

Status: **draft, awaiting approval**

---

## 5.1 The shared spine

Both workflows are the same pipeline with different intake adapters, as
established in Step 2. Writing the spine once means Workflow B costs a fraction
of Workflow A.

```
  event detected
        │
        ▼
  [intake adapter]  ──►  job queue  ──►  Analyst  ──►  intent object
                                                            │
                                                            ▼
                                                       Spec Writer
                                                            │
                                                            ▼
                                                        Reviewer
                                                     ┌──────┴──────┐
                                                  kickback       pass
                                                     │             │
                                                     └──► Writer   ▼
                                                              CTO GATE
                                                                  │
                                                        + ready-for-agent
                                                                  │
                                                                  ▼
                                                          Coding agent
                                                                  │
                                                                  ▼
                                                        MR ─► CI ─► release
```

Everything above the CTO gate is agent-to-agent. Everything below is the existing
development process, largely unchanged.

## 5.2 Design the trigger as swappable

Hermes runs locally today and moves to a server after testing. That transition
should not require touching agent logic, so the intake adapter is a real
component rather than a detail.

| Phase | Mechanism |
| --- | --- |
| Now (local) | **Poll.** Query Jira every few minutes for the trigger label; query Sentry for new issues since last cursor. |
| Later (server) | **Webhook.** Jira and Sentry push events to an endpoint. |

The contract between them is identical: both produce a job on a queue carrying an
issue key or a Sentry fingerprint. Nothing downstream knows which mechanism fired.

Polling is not a compromise here — for a 20–30 ticket per week volume, a
five-minute poll is indistinguishable from a webhook in practice, and it avoids
needing a public endpoint, request signing, and retry semantics before the value
is proven. It is the right phase-one choice even if the server were ready.

Three properties the queue must have, because every one of them will otherwise
bite:

- **Idempotency.** A retry must not create a second ticket. Key on epic key plus
  intent hash for Workflow A, and on Sentry fingerprint for Workflow B.
- **A dead-letter path.** A job that fails three times surfaces somewhere a human
  actually looks — a Rocket.Chat channel is sufficient. Silent failure is how
  trust in the system dies.
- **No partially-written tickets in a reviewable state.** If the Spec Writer dies
  halfway, the ticket must stay in Draft. The CTO must never be able to approve an
  incomplete spec, because approval is also dispatch.

## 5.3 Workflow A — epic → tickets

**Primary trigger:** a Jira epic gets the label `needs-breakdown`.
**Secondary trigger:** a human points the Analyst at a specific document.

Both funnel into the same intake so behaviour is identical either way. The manual
path is an escape hatch, not a separate workflow — worth keeping, because the
first weeks will need it.

### Steps

1. **Detect.** Poll finds `needs-breakdown` on epic `DART-123`. Enqueue.
2. **Analyst reads everything reachable.** The epic description; its PDF and DOCX
   attachments; Google Docs linked from it; Figma frames linked from it; the
   domain-scoped slice of context selected by the epic's `domain:*` label. Exa
   only if external research is genuinely needed — competitor behaviour, a
   standard, a regulation.
3. **Analyst decomposes.** Produces N intent objects, each with domain, actor,
   surface, requested change, business reason, provenance links, and unresolved
   questions.
4. **Spec Writer creates issues.** Each intent becomes one ticket or a linked
   FE/BE pair, in **Draft** status, linked to the parent epic, `agent-drafted`
   labelled, fields populated. Pairs share a `release-pair` key.
5. **Reviewer checks each.** Definition of Ready mechanically, then the
   adversarial read. Kickback loops to the Writer, capped at two iterations —
   after that the remaining defect goes into `نیاز به تأیید` and a human is
   pulled in. An uncapped loop is how a runaway token bill happens.
6. **CTO gate.** The epic's proposed breakdown arrives as a set. The CTO reads
   Layer 1 of each and approves, rejects, or merges/splits tickets.
7. **Approval dispatches.** `ready-for-agent` goes on, the coding agent picks up.

### The decomposition question

Breaking an epic into tickets involves judgment, so it is worth being explicit
about why an agent is allowed to do it. Under Step 1's rule, Insight → Decision is
permanently human and Decision → Specification is agent work. An epic *is* already
a decision — it exists because someone put it on the roadmap. Decomposing it is
specification, so it falls on the agent side of the line.

But it changes the review experience: the CTO reviews a **set**, not a ticket, and
the most valuable thing they can catch is a wrong decomposition — two tickets that
should be one, or one that hides three days of unscoped work. That judgment should
be explicitly part of the gate rather than assumed.

An epic producing six tickets is roughly twelve minutes of review at the
two-minute target, which fits comfortably in the weekly budget from Step 4.

## 5.4 Workflow B — Sentry → bug ticket

Structurally identical below the intake, and genuinely easier in one respect and
harder in another.

**Easier:** the input is structured. A stack trace names the repo, the file, and
often the function, so `نقاط تماس فنی` is close to free — this is the field
Workflow A has to infer.

**Harder, and this is the important asymmetry:** *Sentry tells you what broke, not
what should have happened.* The Bug template's `وضعیت فعلی` can be written
mechanically from the trace. `رفتار درست` cannot — it is a product question. So
Sentry-sourced tickets will frequently and correctly block on
`نیاز به تأیید`, and that is a feature. A bug ticket that guesses the intended
behaviour and hands it to a coding agent is the most dangerous artifact this whole
design can produce.

### Noise control comes before anything else

Ticket spam would destroy confidence in the system faster than mediocre ticket
quality ever could, and it is unrecoverable — once people start ignoring
agent-created tickets, they ignore all of them. So the filter is not a refinement,
it is the first thing built.

**Fire only on:**
- an issue seen for the first time in production, or
- an issue crossing a frequency or affected-user threshold, or
- a regression — previously resolved, now back.

**Never fire on:** non-production environments, issues already linked to an open
DART ticket, issues explicitly ignored in Sentry, or known client-side noise
(network failures, browser extensions, cancelled requests).

**Deduplicate on Sentry fingerprint.** If a DART ticket already references that
fingerprint, add a comment with the updated occurrence count instead of creating
anything. This single rule prevents the majority of spam.

### Severity from evidence, priority from the CTO

Severity can be proposed from evidence rather than guessed, and Daroom already has
the rubric. The `jira-task-description` skill's recurring business priorities map
directly onto it:

| Evidence | Proposed severity |
| --- | --- |
| Breaks order flow, allocation, or pricing correctness | Highest — this is «صحت و پایداری جریان سفارش», the first listed priority |
| Financial correctness: commission, discount, vendor payout | Highest — «صحت مالی» |
| Blocks admin follow-up or vendor pricing | High |
| Storefront or search degradation | Medium–high, scaled by affected users |
| Cosmetic, or a single user affected | Low |

The agent proposes with the evidence attached; the CTO confirms. Same division of
labour as everywhere else — the agent brings evidence, the human makes the call.

### Automated fixing: not in phase one

The whiteboard points toward automating the fix, and it should stay pointed there
rather than happen yet. The reason is specific rather than general caution: an
automated fix requires the agent to have decided what the correct behaviour is,
and Sentry cannot tell it. In a pharmacy's order and pricing flow, an agent
inferring intended behaviour from a stack trace and shipping it is the single
highest-risk element in this entire design.

What phase one *should* automate is everything up to the gate: detection,
deduplication, triage, evidence gathering, and a well-formed bug ticket with the
trace analysed and the touchpoints named. That alone removes most of the toil,
and it leaves the one irreducibly human judgment — what should this do instead —
where it belongs.

## 5.5 Jira status flow

Proposed states. This needs reconciling against the real DART workflow, which I
have not been able to read.

```
Draft ──► In Review (agent) ──► Ready for CTO ──► Ready for Dev ──► In Progress
  │              │                     │            (ready-for-agent)      │
  │              └──► kickback ────────┘                                   ▼
  │                                                                   MR Review
  └──────────► Blocked: Needs Confirmation ◄─── (any stage)               │
                                                                          ▼
                                                                        Done
```

Two rules make this safe:

1. **Only the CTO can transition Ready for CTO → Ready for Dev.** That transition
   is both the gate and the dispatch, so no agent may perform it.
2. **Needs Confirmation blocks the transition.** Enforced as a field check, not a
   convention.

## 5.6 What changes for the developer

Worth stating plainly, because adoption depends on it.

Today: a developer receives a ticket, finds it underspecified, reconstructs
context, and sends the link to the coding agent.

After: the ticket arrives already specified, already scoped, with repo and
touchpoints named, non-goals stated, and test expectations set. The coding agent
is dispatched automatically on approval.

The developer's work shifts from reconstructing intent to reviewing an
implementation. That is a genuine improvement rather than a reorganization, and
it is the thing to check with the team early — if developers do not experience it
as better, the program has a real problem regardless of what the metrics say.

## 5.7 Open questions for Step 6

1. What are the real DART workflow states and transitions? Needed to reconcile
   5.5.
2. Is Sentry covering both frontend and backend, and is the environment tag
   reliable enough to filter on?
3. Does GitLab CI already run on merge requests, and what does it check?
