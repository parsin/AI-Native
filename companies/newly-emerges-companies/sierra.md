# Sierra

*Builds enterprise customer-experience agents · researched September 2026*

## Snapshot

| | |
| --- | --- |
| Sector | Customer-service / CX agents |
| Founded | February 2024 (Bret Taylor, Clay Bavor) |
| Scale | ~$100M ARR in ~7 quarters; ~$200M ARR reported in 2026; $10B valuation (Sep 2025) then ~$15.8B with a $950M round (May 2026, press). Customers include Sonos, SiriusXM, WeightWatchers, Cigna, ADT |
| AI-native posture since | Day one. The company was founded to invent an "Agent Development Life Cycle" because the SDLC does not apply to agents |
| Evidence quality | **Strong** — first-party technical posts by the founders on development, release, QA, monitoring, and the agent-engineer role |

## 1. What "AI-native" means to them

Taylor and Bavor, June 2024:

> "AI agents break all the rules we’ve come to expect from software – and they’ve broken the typical software development life cycle in the process."

Traditional software is "rule-based, deterministic, fast, cheap, and rigid." Agents are "goal-based, non-deterministic, slow, expensive, and flexible" with "absolutely no change management process for upgrades." Their answer is a new lifecycle, not a chatbot bolted onto Zendesk.

The operating principle for the agent itself:

> "Agents built on Sierra are creative, but in the moments that matter, like processing an order or upgrading a plan, deterministic safeguards ensure that your business logic is strictly and deterministically enforced."

Put more simply: "in the same way you would give your employees a handbook, you need to give your AI agent a manual."

## 2. How the workflow actually runs

This is the most fully documented **agent product process** of any born-AI-native company in the set. It is how Sierra *and their customers* build agents, and it is also how Sierra staffs itself (dedicated agent engineer + PM per deployment).

**1. Design workshop (90 minutes).** CX and IT map "journeys" — a journey is a user goal such as return a package or debug a speaker. They "run toward complexity": Q&A is the least valuable slice; the work that was previously unsolvable (satellite radio refresh, multi-system speaker troubleshooting) is the point.

**2. Journey specs = the agent's instruction manual.** A returns spec names policies by customer segment *and* the APIs that execute a return. They model "the policy behind the policy" — e.g. 30-day window, but loyal customers up to 45 days.

**3. Build in Agent SDK, not prompts.** Developers declare goals and **guardrails the agent cannot cross** ("orders can only be returned within 30 days") in a declarative language, composed as skills, abstracted from the underlying LLM so a model upgrade does not require rewriting the agent. For regulated language they can **bypass the LLM entirely** and emit exact text.

**4. Immutable releases.** Each release is a snapshot of source, prompts, **model version**, and an immutable copy of the knowledge the agent may use. Rollback is instant. A/B testing of two releases is a first-class operation. When they upgrade Agent OS, they run **every live customer's regression suite**.

**5. QA is a subject-matter job, every day.** "Evaluating a conversation is rarely a technical task." CX teams annotate samples daily in Experience Manager: correct decision? correct tone? missing knowledge? If wrong, what should it have done? Each annotated conversation becomes a **conversation test** against mock APIs. The suite runs in parallel before every release — TDD for agents.

**6. Launch, then the learning actually starts.** Unpredictable requests ("my dog chewed my shoes") appear only in production. CX reviews quality; eng debugs integrations; they meet weekly. Conversations are auto-tagged and sampled as volume grows. They claim that within weeks, agents often fully resolve most inquiries; on some complex journeys, **>90% fully resolved** (company-reported).

**7. Always-on monitors, themselves evaluated.** LLM-as-judge monitors review every conversation (looping, frustration, false transfers, plus custom monitors such as "unauthorized investment advice" or "route sensitive healthcare calls to a clinical pathway"). Each monitor is trained on hand-labeled examples; multiple models must agree with team labels; **rationale is shown to a human** before action. The 2026 loop: Monitors surface → Explorer explains → Ghostwriter edits the agent.

## 3. Tooling and architecture

- **Agent OS** + Agent SDK (declarative skills, deterministic API orchestration)
- **Experience Manager** — observability, evaluation, reporting for technical and non-technical users
- **Agent Studio** — natural-language custom monitors
- Supervisors / second-layer models for real-time oversight, especially in healthcare and financial services
- Dedicated **agent engineer + product manager per customer deployment**
- Outcome-based pricing (per resolution), not seats

## 4. Human gates and guardrails

- Business logic that matters is **not left to the model** — it is a deterministic guardrail
- Regulated utterances can skip the LLM
- Humans (CX, not only engineers) annotate production samples daily; manual review "is still just as important as AI-based tooling"
- Monitors do not silently change the agent; a reviewer sees the rationale
- Rollback of an entire agent (model + knowledge + prompts) as one unit
- Healthcare-relevant: they build **custom supervisors** for regulated environments and cite healthcare routing as a monitor example

Sierra is customer-facing by design. That is the opposite of Daroom's phase-one rule. Their architecture is what you would need *before* reversing that rule.

## 5. What they measure, and reported results

| Claim | Source type |
| --- | --- |
| >90% full resolution on some complex journeys, "within a few weeks" of launch | Company-reported, Jul 2024 blog; no methodology, no independent audit |
| $100M ARR in ~7 quarters from a Feb 2024 founding | Secondary (press / investor blogs, 2025–26) |
| ~$200M ARR in 2026; $10B then ~$15.8B valuation | Secondary; treat as company-originated |
| Serving millions of consumers/month by mid-2024 (Sonos, WeightWatchers, SiriusXM named) | First-party |

No CSAT-by-segment, no independent resolution audit, no published false-resolution claw-back (the Klarna/Intercom failure mode). Outcome pricing makes "resolved" the revenue event, so the definition of resolved is load-bearing and unpublished in the sources reviewed.

## 6. What went wrong, and what they walked back

**The 10% failure mode is named in the founding post.** "90% of the time, they’re magical. 10% of the time, they hallucinate and go haywire – making up airfares or even making up case law." The entire ADLC exists because that 10% is unacceptable.

**Prompt-only agents were rejected.** They describe "inscrutable, almost impossibly complex workflows of agents built on prompt engineering" as the thing the SDK is designed to avoid.

**Naive function-calling is not production-grade.** Their agent-engineer post: ReAct / basic tool-calling "don’t perform sufficiently for production workflows" that need APIs in a particular order.

**Growth constraint is people.** Secondary reporting in 2026: Sierra still runs forward-deployed implementations — "engineers building bespoke integrations for each enterprise customer" — behind a low-code pitch. The high-touch delivery model is the ceiling. This is a services-shaped cost structure, not a fully self-serve agent factory.

**No public reversal of the product thesis** was found. Searched first-party blogs and 2025–26 coverage.

## 7. Relevance to Daroom

**Copy this**
- **Declarative guardrails for anything that must not be wrong.** Returns-within-30-days is their example; Daroom's equivalents are formulary rules, prescription constraints, and "if we do not know, we do not claim." Those belong in code, not in a prompt.
- **Immutable releases.** Agent + prompts + model version + knowledge snapshot, with rollback. Directly applicable when Daroom versions skills and the ticket template.
- **Every production miss becomes a regression test.** This is the closed loop Daroom's Reviewer currently lacks.
- **QA owned by the domain expert, not the engineer.** For Daroom: CPO/pharmacist judgment on product tickets; CTO on technical tickets. Sierra is explicit that "knowing whether an AI agent behaved correctly" is not an engineering task.
- **Evaluate the evaluator.** Monitors are labeled, multi-model-agreed, and rationale-visible. If Daroom's Reviewer agent starts gating, it needs the same treatment (Anthropic's shadow mode is the sibling idea).
- **Bypass the LLM when the words must be exact.** Brand-guide and medical-boundary language should not be generated.

**Do not copy this**
- Putting an agent in front of patients in phase one
- Outcome-pricing "resolution" as the north-star metric (Klarna's trap, and Sierra has not published the claw-back)
- A forward-deployed agent-engineer per workflow — Daroom cannot staff this
- Starting with the hardest customer-facing journeys. Sierra can, because CX mistakes cost refunds. Pharmacy mistakes cost people.

**Validates in our blueprint**
- The four-part test (event-triggered, artifact-producing, terminating, reviewable) maps onto their release + conversation-test + monitor loop.
- "Blocks rather than guesses" as a *mechanism*: their guardrails fire because they are not model instructions.
- Brand values Trust / Clarity: they designed for the 10% failure, not the 90% demo.

**Contradicts or challenges our blueprint**
- **They start in production complexity, we start in internal intake.** Their lesson is "the magic is in the hard journeys." For a pharmacy that is a later-phase lesson, not a phase-one one — but it does argue against forever scoping to ticket-drafting.
- **The unit of quality is a conversation (or a journey), graded by a domain expert against a spec.** Daroom's unit is a ticket graded by the CTO. If we ever let agents draft product decisions, CPO annotation of a sample is the Sierra move.
- **Model upgrades are a change-management problem.** They snapshot the model version into the release. Daroom's Hermes/OpenClaw stack will silently change behavior when the underlying model moves, unless we pin and regression-test the same way.

## Sources

1. The Agent Development Life Cycle — https://sierra.ai/blog/agent-development-life-cycle — **primary** (Taylor & Bavor, Jun 2024)
2. Shipping and scaling AI agents — https://sierra.ai/blog/shipping-and-scaling-ai-agents — **primary** (Jul 2024)
3. Who monitors the monitors? — https://sierra.ai/blog/agent-monitoring — **primary** (May 2026)
4. Meet the AI agent engineer — https://sierra.ai/blog/meet-the-ai-agent-engineer — **primary** (Jul 2024)
5. Sierra valuation / ARR — https://agentmarketcap.ai/blog/2026/04/05/ai-agent-startup-valuations-cursor-sierra-harvey — **secondary**
6. 2026 ARR table — https://terencekok.com/blog/who-actually-makes-money-from-ai-enterprise-revenue/ — **secondary**
