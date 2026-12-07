# Step 1 — The Operating Model

*What "AI-Native" means for Daroom, stated precisely enough to build on.*

Status: **draft, awaiting approval**

---

## 1.1 Why this needs a definition first

"AI-Native" is currently a direction, not a definition. Without an operational
definition it degrades into a slogan, and the company ends up buying tools
instead of changing how work moves. Everything in this blueprint depends on a
definition sharp enough to answer one question: *given any workflow in the
company, is it AI-Native or not?*

Three maturity levels separate the answer.

**AI-Assisted.** A person does the work and consults AI in a chat window.
Output quality is a function of that individual's prompting skill. Nothing is
captured, so nothing compounds — the same problem gets re-solved next week by
someone else from scratch. Most companies are here and call it AI adoption.

**AI-Augmented.** AI is embedded inside specific tools: completion in the IDE,
generation in Figma, summarization in the docs tool. Better, because the context
is closer to the work. Still human-triggered, still one person at a time, and
still confined to a single stage of the pipeline. The handoffs between stages —
where Daroom actually loses time — remain fully manual.

**AI-Native.** Work is represented as structured artifacts that move through a
pipeline. Agents are triggered by events rather than by people. Each
transformation writes a durable artifact into a system of record. Humans stop
producing intermediate artifacts and start deciding at gates. Capability
accumulates in skills and context rather than in individual habit.

This blueprint targets the third level, and treats the first two as the states
we are migrating out of.

## 1.2 The load-bearing rule: workflow, not chatbot

"Do not use AI as chatbot" is the strongest statement on the whiteboard, and it
is worth converting from a preference into a test. A unit of AI work qualifies
as an agentic workflow only if it has all four properties:

1. **Event-triggered.** It starts because something happened in a system — a
   Sentry issue was created, a Jira ticket got a label, a merge request opened,
   a survey response landed. Not because a person opened a window and typed.
2. **Artifact-producing.** It ends by writing something durable into a system of
   record — a Jira issue, a merge request, a Google Doc, a Figma frame, a CRM
   segment. Not a message that scrolls away.
3. **Terminating.** It has a defined completion condition, so you can tell
   success from failure without reading a transcript.
4. **Reviewable.** It has a named reviewer or an automated check that gates its
   output before that output becomes someone else's input.

Anything failing this test is AI use, not AI-Native work. The test is also the
acceptance criterion for every workflow we design in later steps.

## 1.3 The central abstraction: the work object

Daroom's work, regardless of team, moves through the same seven stages. Naming
them gives us a common vocabulary and, more importantly, tells us which system
owns which stage.

| Stage | What it is | System of record |
| --- | --- | --- |
| **Signal** | Something happened that might matter | Sentry, PostHog, NPS/surveys, support calls, search demand |
| **Insight** | Signal interpreted into a claim about reality | Google Docs |
| **Decision** | A claim accepted as worth acting on | Jira (as prioritized epic/ticket) |
| **Specification** | The decision made precise enough to build | Jira ticket body + Figma frames |
| **Implementation** | The specification built | GitLab |
| **Verification** | Proof the thing works and does no harm | CI/CD, Sentry, analytics |
| **Learning** | What we now know that we didn't | Google Docs (feeding Signal again) |

Two consequences follow immediately.

**Agents transform between stages; they do not own stages.** An agent's job is
Signal → Insight, or Decision → Specification. The system of record stays the
source of truth. This keeps every agent action auditable and makes agents
replaceable without data loss.

**Google Docs is not documentation — it is the context layer.** The whiteboard
lists "company knowledge, product idea, surveys, reports" under Google Doc. In
an AI-Native setup those documents stop being things people occasionally read
and become the context loaded into every agent run. The brand guide and product
strategy framework are the two highest-leverage assets Daroom owns for this
purpose, because they are already written as decision rules rather than
description.

## 1.4 Why company-wide, and why *not* starting with engineering

The whiteboard is explicit that this is company-wide ("تمام شرکت", "فقط واحد
مهندسی نیست"). There is a sharper argument for it than fairness.

Engineering is the *worst* place to start, for two reasons that are both good
news. Coding agents already work well, so the marginal gain from a formal
program there is small — engineers will adopt them regardless. And engineering
has the tightest verification loop in the company: tests, CI, code review, and
Sentry all catch agent mistakes cheaply.

The stages *before* engineering have the opposite profile. Signal → Insight →
Decision → Specification is where Daroom's cycle time is longest, where output
quality varies most by person, and where a mistake is most expensive because it
propagates into weeks of correctly-built wrong work. There is no CI for a bad
specification. That is exactly the branch your notebook drew separately: research
idea → competitor comparison → edge cases → design brief → Jira ticket.

So the sequencing principle is: **automate the front of the pipeline first,
because that is where the leverage and the risk both concentrate.**

## 1.5 Human decision gates

The characteristic failure of an agent mesh is *unreviewed compounding*: agent A
produces a flawed artifact, agent B consumes it as fact, and by the time anyone
notices, the error is three systems deep and looks authoritative. Guarding
against this is not a matter of trusting agents more or less — it is a matter of
placing gates deliberately.

Proposed rule: **a human gate is mandatory wherever an artifact becomes
committed, or wherever medical or brand risk exists.**

Committed means: merged to main, published to users, sent to a customer, or
accepted into the roadmap. Everything upstream of a commitment point can run
agent-to-agent.

The medical and brand condition is not optional for Daroom, and the brand guide
already writes the guardrails for us:

- *Trust* — "اگر چیزی را نمی‌دانیم، ادعای دانستن نکنیم." An agent that cannot
  cite a source must say so rather than generate a plausible claim.
- *Fear* — "Real risk can be communicated. Manufactured anxiety cannot."
- *Boundaries* — "مرز پزشک، داروساز و پلتفرم را رعایت کنیم." No agent output
  substitutes for professional medical judgment.
- The **Brand Decision Filter** (§25 of the brand guide) is a six-question
  checklist. It is already in the exact form a reviewer agent needs.

This is the part of the blueprint that makes an AI-Native pharmacy different
from an AI-Native SaaS company. It gets its own step later.

## 1.6 What we are optimizing, and the anti-metric

The product strategy framework already contains the right governing rule:
*"Discovery is encouraged. Implementation requires evidence."* We reuse it
rather than invent a new one — an AI-Native rollout is subject to the same
roadmap decision rule as any other Daroom initiative.

Candidate measures:

- **Cycle time per stage transition** — signal to insight, decision to spec,
  spec to merged. The primary number.
- **First-pass acceptance rate** — share of agent-produced artifacts a human
  reviewer approves without material edits. Measures whether context and skills
  are good enough.
- **Rework rate** — share of shipped work traced back to a defective
  specification. Measures whether the front of the pipeline actually improved.
- **Human time reallocated** — hours moved from producing intermediate artifacts
  to deciding and reviewing. The real point of the exercise.

The anti-metric, to be stated explicitly so nobody optimizes it: **number of AI
tools adopted, or volume of agent runs.** Both go up when the system is working
and when it is failing.

## 1.7 Open questions for Step 2

- Which teams beyond product and engineering are in scope for phase one —
  content/SEO, CRM, support, operations?
- Who are the named reviewers at each gate, in practice, today?
- What is the current honest cycle time from idea to shipped ticket? We need a
  baseline or "evidence" is unmeasurable.
