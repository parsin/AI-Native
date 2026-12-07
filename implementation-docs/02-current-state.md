# Step 2 — Current State and the Bottleneck

*Where the 3 weeks go, what already exists, and what the first target is.*

Status: **draft, awaiting approval**

---

## 2.1 Scope: tech team first, and the pain confirms the model

Phase one is the tech team. Operations work is light, and product plus tech is
where the volume is. Coding agents are already in daily use.

The stated pain is not writing code. It is **managing Jira tickets and turning
product knowledge into well-structured, AI-friendly tasks.** That pain sits
exactly at the Decision → Specification transition from Step 1 — the front of
the pipeline. So "start with tech" and "automate the front of the pipeline
first" are the same instruction here, not competing ones. The tech team's
*intake* is the target, not its output.

One structural advantage matters more than it looks: **the review gate already
exists.** The CTO reviews Jira tasks and manages sprints. We are not inventing a
process or asking anyone to adopt a new habit — we are changing what arrives at
a desk that is already staffed. This is the cheapest possible place to introduce
agent-authored artifacts.

## 2.2 The baseline, decomposed

Idea to ship is roughly **3 weeks**:

| Phase | Duration | Stages (Step 1 vocabulary) |
| --- | --- | --- |
| Research + design | **2 weeks** | Signal → Insight → Decision → Specification |
| Development + release | **1 week** | Implementation → Verification |

Two things follow, and they both point the same way.

**There is a ceiling on optimizing development.** The dev week is already
partly AI-accelerated, because coding agents are in use. Whatever remains to
squeeze there is less than one week and shrinking on its own. The two-week front
end is 67% of cycle time and is essentially untouched by AI today. Optimizing
the wrong side of this split is the most likely way for an AI-Native program to
produce impressive activity and no change in the number that matters.

**The ticket is an interface, so its defects propagate rather than accumulate.**
A slow ticket costs you the time it took to write. A *wrong* ticket costs you the
development week that was spent building the wrong thing, plus the next full
cycle to correct it. Ticket quality therefore has leverage well beyond its own
duration in the timeline — it is the one artifact in the pipeline where a defect
multiplies instead of adding.

This is the quantitative case for making the ticket the first target.

## 2.3 Where the handoffs are manual today

| Transition | How it happens today | Artifact | Automation verdict |
| --- | --- | --- | --- |
| Signal → Insight | Ad hoc; someone notices something | Google Doc, or nothing durable | High potential, needs data access — later phase |
| Insight → Decision | Product and CTO discussion | Prioritized roadmap item | **Keep human.** This is judgment, and the strategy framework's decision rule already governs it |
| Decision → Specification | Manual writing; the stated pain | DART Jira ticket (+ Figma) | **Highest leverage. This is the target.** |
| Specification → Implementation | Coding agent plus developer | Merge request in GitLab | Already partly automated |
| Implementation → Verification | CI/CD plus review, Sentry in prod | Pipeline result | Partly automated |
| Verification → Learning | Rarely closes the loop | — | Structural gap |

Note that Specification is **co-owned by Jira and Figma**, which is why your
whiteboard lists a "Design to Tech" tasks workflow as its own problem. Two weeks
of research *and design* means the Figma side is inside the bottleneck, not
adjacent to it.

## 2.4 The two candidate workflows converge on one artifact

You named two starting points. They are less different than they appear.

**Workflow A — Product knowledge → DART ticket.** Input is unstructured:
strategy docs, product ideas, survey results, research findings. Low volume,
human-paced. Requires product judgment and carries ambiguity. No noise problem.

**Workflow B — Sentry issue → DART bug ticket.** Input is highly structured:
stack trace, frequency, affected user count, release, breadcrumbs. Higher
volume, machine-paced. Little ambiguity, but a real noise problem — without
deduplication and thresholds it will produce ticket spam, which destroys trust
in the whole system faster than bad ticket quality would.

Both terminate at **the same artifact** (a DART ticket) passing **the same gate**
(CTO review) into **the same consumer** (a coding agent, then a developer).

So the thing to build is not workflow A or workflow B. It is a single **Ticket
Specification Engine** with two intake adapters. Your whiteboard already implies
this — "Product to Jira skill" on one side, "Sentry → uses Hermes to create Jira
task" on the other, both landing in Jira. Recognizing them as one engine means
the hard work (what makes a good DART ticket) is done once and the intakes become
comparatively cheap.

It also means the sequencing question — A first or B first — is not urgent yet.
Both depend on defining the ticket contract, which is Step 3.

## 2.5 What already exists: the `jira-task-description` skill

This is the most valuable asset found so far, and it is further along than the
whiteboard suggests. It already encodes:

- The **DART domain map** — ویترین/مشتری, سفارش و تخصیص, پنل وندور, پنل ادمین/CRM,
  پنل پزشک, لجستیک/تماس, مالی, زیرساخت
- **Recurring business priorities** to frame «اولویت بیزنس»
- Two templates, **Feature/Task** and **Bug**, in Jira wiki markup
- The **FE / BE / both** split convention, with cross-linked sibling tickets
- Language rules: Persian prose, English technical terms
- Two rules that are genuinely hard-won: acceptance criteria must be
  **checkable** pass/fail, and **«do not invent product rules — mark نیاز به
  تأیید»**

That last rule is the brand guide's Trust value expressed as an engineering
constraint, and it should survive into every agent we build.

There are exactly two gaps, and naming them precisely is the point of this step.

### Gap 1 — It is a chatbot

Measured against the four-part test from Step 1, the skill fails three parts:

| Test | Status |
| --- | --- |
| Event-triggered | ✗ A person opens a window and pastes input |
| Artifact-producing | ✗ Returns text for a human to paste into Jira |
| Terminating | ✗ Explicitly *blocks* on an interactive question: "Ask first (required) — فرانت؟ بک؟ هر دو؟" |
| Reviewable | ✓ The CTO reviews the resulting ticket |

This is the AI-Assisted level from Step 1, and it is the single clearest example
in the company of the thing the notebook page warns against. The fix is
mechanical, not conceptual: trigger from an event, infer FE/BE from the input
rather than asking, and write to Jira through MCP instead of returning text.

### Gap 2 — It is written for a human reader, not an agent executor

The skill targets ~15–20 lines and says to skip unused sections. That is correct
for a human developer, who can fill any gap by asking a colleague. A coding
agent cannot ask, so it does one of two things with a gap: stops, or guesses.

What a coding agent needs that the current template does not carry: which
repository and service, which modules or files are likely affected, which data
model objects are touched, what tests should exist afterward, and — most
importantly — explicit **non-goals**, because scope creep is the characteristic
failure of an unsupervised coding agent.

There is a real tension here: complete enough for an agent versus short enough
for a human to review quickly. Resolving it is Step 3's job, and I think the
answer is a layered ticket rather than a longer one.

## 2.6 Blockers on the critical path

**The Jira MCP connection is still erroring.** This is no longer a
nice-to-have — both workflows write to Jira, so it is the critical path for the
entire phase-one program. It should be fixed before Step 5.

To specify the ticket contract precisely, I need the real DART configuration:
issue types in use, workflow states and transitions, the existing label
taxonomy, any custom fields, and how sprints are structured. Without Jira access
I can design the contract in the abstract, but it will need reconciliation later.

## 2.7 Open questions for Step 3

1. **Repository layout** — how many repos and services? Frontend and backend
   separate, or a monorepo? This determines the ticket's target field and bears
   directly on the "branching problem" you listed for GitLab.
2. **The coding agent** — which one, and how does it receive a task today?
   Does a human paste the ticket, or does it read Jira?
3. **Gate ordering** — does the CTO review the ticket *before* the coding agent
   starts, or does the agent draft an implementation that gets reviewed
   alongside the ticket?
4. **Where product knowledge lives** — Google Docs only, or also Figma,
   meetings, Rocket.Chat threads? This defines Workflow A's intake surface.
