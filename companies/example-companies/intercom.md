# Intercom

*Customer service platform, now renamed Fin, that rebuilt itself around an autonomous support agent · researched September 2026*

## Snapshot

| | |
| --- | --- |
| Sector | Customer service software / AI agents |
| Scale | ~$400M total ARR with Fin approaching $100M (CEO, March 2026). ~30,000 customers overall; Fin deployed at ~8,000 organisations resolving ~2M customer queries per week (March 2026), rising to "12,000 other organizations" by mid-2026. Founded Dublin, 2011. ~1,000 staff pre-2022, cut 13% and later turned over ~40%. |
| AI-native posture since | McCabe returned as CEO Oct 2022; committed to AI-first within days of ChatGPT's launch (Nov 2022); working Fin prototype in ~6 weeks; Fin shipped March 2023. |
| Evidence quality | **Strong on architecture and process, vendor-inflected on performance.** Intercom publishes unusually detailed engineering writing on how it evaluates and gates its own agent — eval harnesses, escalation logic, groundedness checks, a post-mortem on a cost regression — and its billing documentation is candid enough to expose its own metric's weakness. But resolution rates, the Apex model benchmarks and ARR figures are all self-reported by a company selling the product, with no independent audit. The Salesforce acquisition (~$3.6B, announced 15 June 2026) is regulator-grade evidence of the business outcome, not of the quality claims. |

## 1. What "AI-native" means to them

For Intercom it means **deliberate self-cannibalisation**: destroying the SaaS business you have in order to sell the agent that replaces it. McCabe's March 2026 essay is the clearest primary statement of the doctrine any company has published.

> "We did know that in the face of disruption… the only way to have a place in the future is to destroy your past."

What that meant concretely, in his own list: ripped up the company values and "hired and fired against" new ones; rewrote the mission and **changed company targets to Fin revenue**; replaced "mature and experienced" board members with startup founders; moved R&D focus to **nearly 80% on Fin while Fin was a single-digit percentage of revenue**; built a separate brand on a $1M `.ai` domain and sent 100% of paid traffic there; grew the AI group from ~6 to ~60 PhD-level scientists, paid and promoted above other functions; committed $100M of cash reserves; and invented outcome-based pricing, **deliberately killing ~$60M of ARR** in the migration.

The second half of the doctrine is a claim about where value now sits. On launching the Apex model (March 2026): *"Pre-training is kind of a commodity now. The frontier, if you will, is actually in post-training. Post-training is the hard part. You need proprietary data. You need proprietary sources of truth."*

## 2. How the workflow actually runs

**Fin is the front door; the escalation gate is the product.** A customer message arrives on chat, email, WhatsApp, SMS, phone or Slack. Fin refines and classifies the query, runs safety checks, retrieves from the customer's knowledge base, generates a grounded answer, and checks that answer before sending. It either answers, asks a clarifying question, or escalates.

**Escalation is layered, and the base layer is not configurable.** Per Intercom's documentation, Fin escalates out of the box when:

- the customer clearly asks to speak to a human (Fin **always** escalates; this cannot be overridden by a Procedure)
- Fin detects strong frustration or anger (Fin may attempt a resolution first, then *offer* handoff)
- the customer is stuck in a repetitive loop — defined as three rounds of replies repeating without new information

On top of that sit two configurable mechanisms: **Escalation Rules** (deterministic, data-driven — sentiment = negative, issue type = bug, order value above a threshold, a `vip_customer` attribute) and **Escalation Guidance** (natural-language, scoped to an audience). Workflows then handle post-escalation routing. Rules and Guidance override the default *offer* behaviour but not the default escalation triggers.

**Procedures** are the agentic-action layer: multi-step flows Fin walks through — process a refund, run a return — that can call data connectors and can be configured to terminate in a deliberate handoff.

**Intercom runs its own support on it.** Their support team is Fin's first alpha customer, and the stated gate is blunt: *"if the team wouldn't trust the AI in their own workflows, it simply shouldn't go live."* CMO Archana Agrawal has said Fin handles over an 80% automation rate of all customer queries coming into Intercom itself.

**Engineering org.** The AI group is centralised rather than distributed into product teams, and is explicitly measured on learning, not shipping — "what did you learn this week" rather than "what did you ship this week." Delivery runs through **workstreams**: temporary 10–15 person teams drawn from engineering, ML, sales and marketing, each with a single **DRI** who owns it for weeks or months. Per Bessemer, "almost everybody in R&D at Intercom is working on Fin." The CTO ran a **"2X initiative"** to double R&D output measured in pull requests shipped, which included migrating the front end from Ember.js to React *because "AI is much better at writing React code than Ember code."* They also deploy **forward-deployed engineers** into customer accounts, treating every deployment as a source of product learning rather than customisation.

## 3. Tooling and architecture

**The Fin AI Engine** is a pipeline, not a prompt. Intercom's documentation describes three stages:

1. **Input refinement** — rewrite and contextualise the customer's message; check whether a Workflow or Custom Answer should trigger instead; run safety checks to "filter out anything that Fin shouldn't be answering."
2. **Grounded generation** — a heavily customised RAG architecture. Critically: *"If the output from the model doesn't meet the Fin AI Engine parameters for certainty, then a response is generated to ask the customer to clarify their query."* Abstention takes the form of a clarifying question.
3. **Output validation** — compare the response to the original query; determine whether it answers it well enough; determine whether it is *grounded in the customer's own knowledge sources as the source of truth*. If safety parameters fail at any stage, "Fin will let the customer know that it cannot answer the query and escalate to human support." Protections are mapped against the OWASP LLM Top 10.

**The model stack is now vertical and in-house.** As of March 2026, Intercom announced **Fin Apex 1.0** — a post-trained model that took over as the core answering model for ~100% of English chat and email conversations, displacing GPT and Sonnet. Intercom's published benchmarks: 73.1% resolution vs 71.1% for GPT-5.4 and Claude Opus 4.5; 3.7s responses, 0.6s faster than the nearest competitor; 65% fewer hallucinations than Sonnet 4.6. **These are vendor benchmarks.** Intercom declined to name the base model or its parameter count ("hundreds of billions").

Apex sits inside a **seven-model CX suite**, each model handling one pipeline stage: language detection, issue summarisation (a 14B fine-tune), retrieval, reranking, answer generation, feedback parsing, and **escalation routing** (a ModernBERT transformer). That last one matters: the handoff decision has its own dedicated model rather than being a line in a prompt.

**Operator** (May 2026) is an agent for support operations with 50+ tools and 10 skills that can write help articles, create Procedures, and modify Fin's configuration. Its safety design is the most directly transferable thing in the whole Intercom record: *"every change Operator suggests is presented as a reviewable diff. You see exactly what will change before anything is applied, with the option to accept, reject, or refine. Nothing goes live without your explicit approval."* Alongside it: a **Fin CLI** (so Claude Code or Cursor can drive Fin configuration) and a **Fin API platform** exposing Apex, retrieval and reranker models from $250k/year.

## 4. Human gates and guardrails

**Intercom's central bet is that the routing logic between agent and human is the product, and they instrument it as such.**

**Preventing confident wrong answers** happens in four places:
- *Groundedness as a hard check.* The output stage asks not only "is this right" but "is this grounded in the customer's knowledge base." Apex's spec: "Grounded in your knowledge base, not general data… Answers directly, escalates honestly when it can't."
- *Abstention via clarification.* Below the certainty threshold, Fin asks rather than answers. Their billing rules reinforce this: a conversation that ends with an unanswered clarifying question is **not a billable outcome**.
- *An escalation-routing model*, not a prompt instruction.
- *Content-level guardrails* via Guidance. Intercom's own published example for the highest-stakes category is worth quoting exactly, because it is the pharmacy case: *"If a customer asks for medical advice or indicates they may need urgent medical attention, immediately route the conversation to a human agent. Never provide medical advice."*

**The eval and release stack** ("eval-driven delivery" — explicitly, "the discipline our AI research team uses to build and tune AI products," now exposed to customers):

| Tool | What it does | Isolation |
| --- | --- | --- |
| **Previews** | manual, interactive spot-check with a live event log | the only one that hits live APIs |
| **Batch tests** | up to 50 real past questions; human rates Good/Acceptable/Poor against a root-cause taxonomy | sandboxed — connectors use sample payloads, Procedures never execute |
| **Simulations** | AI plays the customer, runs a full multi-turn conversation, LLM judge returns pass/fail against success criteria | no live API calls |
| **Evals** | named groups of Simulations on one theme; deterministic checks + LLM judge; **any single failed criterion fails the Simulation** | pre-production |
| **Releases** | bundled changes isolated from live Fin; run Evals against them; then A/B, gradual ramp, pause mid-rollout, or one-step rollback | pre-production |
| **Monitors** | scores **every live conversation** against Custom Scorecards; criteria can be marked *critical* so one failure fails the whole evaluation; flagged conversations route to a human Review Queue | production |

Their stated reason for building this: *"at the scale some of our customers run Fin, a 1% regression could affect thousands of conversations a day."* The Monitor examples they publish are revealing about what they consider dangerous — "the customer showed signs of financial vulnerability" and "Fin looped around with the same answer without resolving the issue." And a distinction Daroom should steal verbatim: *"CX Score tells you how customers felt about a conversation. Custom Scorecards tell you whether it met your standards. You need both."*

**Two documented limitations Intercom is honest about, which matter enormously:**

1. **You cannot instruct the agent to escalate when it doesn't know.** From their own docs: *"Guidance can't influence what Fin doesn't know. The instructions in Guidance are checked before Fin searches your help content for an answer. This means a rule like, 'If you don't know the answer, escalate to a human' won't work, because Fin won't know that it doesn't know the answer yet."* Uncertainty handling must be built into the engine, not written as a policy sentence.
2. **Their best-practice advice pushes escalation *down*.** "Write escalation guidance for the narrowest possible situations where human support is truly required." "Use escalation offers sparingly, as they often result in a handover even when unnecessary." "Be careful when creating guidance that offers escalation in every scenario… can lead to a decrease in Fin's resolution rate." This is defensible product advice, and it is also a vendor paid per resolution advising customers to escalate less. Read it with that in mind.

## 5. What they measure, and reported results

The control metric is **resolution rate**: the percentage of conversations Fin resolves without human involvement. It is also the billing unit, which is the single most important structural fact about Intercom — *"If Fin has to escalate to a human, you don't pay."*

| Metric | Value | Source & date | Status |
| --- | --- | --- | --- |
| Resolution rate at launch | ~23–27% (mid-20s) | CMO Agrawal, GTMnow podcast | Company-reported |
| Fin 2 out of the box | 51% | Oct 2024 | Company-reported |
| Average across ~6–7k customers | 66–67% | 2025 | Company-reported |
| Average across ~8k customers | **76%**, ~2M queries/week | Intercom blog, 25 Mar 2026 | Company-reported |
| Top-performing customers | 80–90% | Various 2025–26 | Company-reported |
| Improvement rate | ~+1 percentage point per month since March 2023 | Honeycomb case study, Feb 2026 | Company-reported ("this is not some marketing data tweaked to make Fin appealing") |
| Fin over email, month 1 | 1M+ emails; AI answer on 81%+; auto-resolved 56%+ | Intercom blog, Oct 2024 | Company-reported |
| Apex 1.0 vs frontier models | 73.1% vs 71.1%; 65% fewer hallucinations vs Sonnet 4.6 | Mar 2026 | **Vendor benchmark, base model undisclosed** |
| Price | $0.99 per outcome; $9.99 per sales qualification | fin.ai/pricing | Published list price |
| Enterprise guarantee | 65% resolution floor or **$1M paid back**, above ~250k monthly tickets | Reported from CMO interview | Company-reported |
| Fin ARR | ~$100M, growing ~3.5x; ~half of company revenue | McCabe, Mar 2026 | Company-reported |
| Business outcome | **~$3.6B** Salesforce acquisition, announced 15 June 2026 | Salesforce newsroom + investor relations | **Independently verifiable (regulatory)** |

**Be careful with "resolution rate." It is a weaker metric than it sounds, and Intercom's own billing documentation is where you find out why.** A resolution is either *confirmed* (the customer says it was satisfactory) or **assumed** — "the customer exits the conversation without requesting further assistance," triggered after 24 hours of disengagement. Intercom states it explicitly: *"A customer leaving after receiving Fin's answer without requesting further help is counted as an Assumed Resolution and billed at $0.99."*

That means **a silently frustrated customer who gives up is scored as a success**, unless frustration detection happens to fire first. Intercom's own mitigation advice is to configure escalation rules so Fin hands off proactively on frustration. This is precisely the Klarna failure mode — the inability of an aggregate metric to distinguish "solved" from "gave up" — encoded into the metric's definition. The honest counterweights Intercom does build in: a resolution is clawed back if the customer later returns to the same conversation, even across billing periods; escalations on frustration, loops or human requests are never billed; and no charge applies when Fin explicitly says it has no answer.

**Independently verified:** the acquisition price and the company's existence as a category leader. Everything about Fin's quality is vendor-reported. No third-party audit of resolution rate or hallucination rate appears in the public record.

## 6. What went wrong, and what they walked back

Intercom's failures are less spectacular than Klarna's and better documented, because they published several of them themselves.

**1. The latency regression, and the cost regression hiding behind it (2025).** This is the most useful failure in the file because Intercom wrote the post-mortem. They had deliberately traded speed for capability — dozens of concurrent A/B tests each adding a fraction of a point of resolution rate and a little latency. By early 2025 customers and prospects were complaining Fin was slow. They discovered they had been measuring component performance and *had no end-to-end signal for what a user actually waited for*. Their first attempt at instrumenting time-to-first-token failed: engineers could answer "what" but not "why," because the traces lacked low-level spans. They rebuilt from scratch.

The fix introduced a second failure. An "eager request" optimisation — speculatively starting LLM processing before the normal request flow finished — shaved two seconds off median time-to-first-token. But when a conversation was routed straight to a human (their own example: *"sensitive topics around payments"*), every speculative LLM call was wasted spend. **They found out only when Finance detected a drop in Fin's gross margins during a quarterly review.** In their words: *"We were so focused on Fin's latency that we lost touch with our own business."* The remedy was to put cost-per-interaction into the same distributed traces and adopt an event-based SLO.

**2. The pricing forced migration (2025–2026).** Legacy seat-based customers were moved onto outcome-based pricing. Intercom's public acknowledgement of the structural change: *"Our old pricing sucked for a long time and pissed off customers. Overall the new pricing is more affordable for most, and drastically simpler for everyone."* "For most" is doing real work there. Third-party churn analysis compiled from ~90 public complaints reports SMB customers seeing 7–8x jumps — one from $119 to $854/month, another projecting $1,200 to $10,000/month — with the rollout described as invoice-first rather than opt-in. **These are anecdotal community reports, not audited figures**, and should be weighed as such. The same analysis reports customers disputing those invoices being routed to Fin and receiving two replies in six hours — a single sharply ironic anecdote that is worth noting and not worth over-weighting.

**3. The billable surface quietly widened.** From 12 March 2026, configured Procedure handoffs (`@handoff`) became billable outcomes at $0.99 — a deliberate handoff to a human is now revenue. Intercom's defence is coherent, but it softens the clean original promise that you only pay when Fin resolves something without a human.

**4. Marketing ran ahead of measured performance at launch.** In mid-2023 Intercom's homepage promised Fin would "resolve 50% of support questions instantly." The actual average was in the mid-20s; the out-of-the-box figure did not reach 51% until roughly Q4 2024. The claim became true about eighteen months after it was made.

**5. The cultural bill for the pivot.** Two rounds of layoffs in 2022 (5% in September, 13% cumulative by November — 124 roles), then roughly 40% employee turnover through the transformation, including what McCabe has described as a "soft coup" attempt. In 2023 the company withdrew support for Pride and employee resource groups as part of "deprioritising absolutely everything that does not directly contribute to our success"; McCabe later called those decisions "knee-jerk" and "hasty," and told staff internally there was "a little bit of unnecessary chaos." The $60M of destroyed ARR was chosen; the turnover was partly a consequence.

**6. One uncomfortable finding they published rather than buried.** Fergal Reid, on early Fin evaluation: a customer benchmarking their bot against a competitor **scored it lower for giving no answer than for giving a wrong one**. His conclusion: *"We have to learn what our customers want. We're not the arbiters of what's good or bad for them."* Buyers do not reliably reward abstention. Anyone designing a system whose safest behaviour is to refuse should expect to defend that choice against its own users.

**What they did not walk back:** the AI bet itself. Fin's resolution rate has risen monotonically, the R&D allocation was never reversed, and the company renamed itself after the product before selling to Salesforce for ~$3.6B.

## 7. Relevance to Daroom

**Copy this:**
- **The proposal-diff gate, exactly as Operator implements it.** "Every change presented as a reviewable diff… nothing goes live without your explicit approval." This *is* Daroom's CTO approval gate, and Intercom's framing of why is the argument to reuse: *"An analytics tool that occasionally returns a wrong number is frustrating, but an Agent that occasionally applies a wrong configuration"* is a different class of risk.
- **Eval-driven delivery, ported to Jira tickets.** Build a set of named Evals from real past intake cases — a Sentry-derived crash, an ambiguous product-knowledge question, a ticket that should have been blocked — score each pass/fail with **any single failed criterion failing the whole case**, and re-run the suite after every change to the agent's prompt, guidance or knowledge sources. This is the cheapest thing on this list and the highest-leverage.
- **Releases and rollback discipline.** Bundle changes, test them off the live path, ramp, pause, roll back in one step. Daroom's phase one has no customer exposure, which makes this the ideal moment to build the habit before it is expensive.
- **Custom Scorecards as separate from satisfaction.** "CX Score tells you how customers felt. Custom Scorecards tell you whether it met your standards. You need both." For Daroom: first-pass acceptance rate is the CX Score equivalent; a scorecard asking *did the ticket carry its non-goals, target repo, data-model touchpoints, expected tests and provenance links* is the second axis. **Mark provenance links as a critical criterion** so a ticket missing them fails outright regardless of how good it otherwise looks.
- **The medical guidance rule, verbatim.** Intercom's own published example — *"If a customer asks for medical advice or indicates they may need urgent medical attention, immediately route the conversation to a human agent. Never provide medical advice"* — is a good first draft of Daroom's eventual customer-facing constraint, and it comes from the market leader's own documentation.
- **The DRI pattern.** For a startup, the transferable half of Intercom's workstream model is a single named owner with full autonomy over one problem for weeks or months.

**Do not copy this:**
- **Resolution rate as a headline metric with an "assumed" definition.** Daroom's first-pass acceptance rate has the same latent flaw: a CTO who approves a mediocre ticket because rejecting it is more work is the exact analogue of a customer who leaves without asking for a human. **Define what does not count as acceptance before phase one ships** — e.g. an approval that is followed by a coding-agent clarification request within 48 hours should retroactively decrement it, mirroring Intercom's resolution claw-back.
- **Billing or scoring the handoff as a success.** Making a deliberate handoff a revenue event created an incentive gradient Intercom didn't need. Daroom's version of this mistake would be counting *blocked* work items as productive agent output. A block is a correct outcome; it should be visible and it should not flatter the metric.
- **Pushing escalation down to protect the headline number.** "Use escalation offers sparingly" because they reduce resolution rate is rational for a per-resolution vendor and wrong for a pharmacy.
- **The forced migration pattern, and shipping a claim before the measurement supports it.** "Resolve 50% instantly" at a measured 25% is the Klarna disease in miniature.

**Validates in our blueprint:**
- **Agentic workflows, not chatbots.** Fin's Procedures are event-triggered, produce artefacts and actions, terminate in a defined outcome, and are reviewable in a transcript with a full event log. The industry's most commercially successful agent is built the way Daroom has decided to build.
- **"Any question the agent cannot resolve BLOCKS the work item."** Intercom implements exactly this at the engine level, not the policy level, and their documentation tells you *why the policy level is not enough*: guidance is evaluated before retrieval, so "escalate if you don't know" cannot work as an instruction. Daroom's blocking rule has to be a mechanism in the pipeline — a confidence/groundedness check with a defined threshold — or it will not fire.
- **Abstention as a first-class output.** Fin's below-threshold behaviour is to ask a clarifying question, and that outcome is deliberately made unprofitable to the vendor. The structural lesson: **make the safe behaviour cost nothing.** In Daroom's case, blocking a work item must be frictionless for the agent and not penalised in any dashboard.
- **The human gate as dispatch.** Operator's accept/reject/refine on a diff is the same pattern as approval-equals-dispatch. It works in production at scale.
- **Instrument cost and quality on the same trace.** Intercom's Finance-discovered margin regression is the argument for putting agent run cost next to agent output quality from day one, rather than discovering the answer in a quarterly review.

**Contradicts or challenges our blueprint:**
- **Intercom's case argues that customer-facing agents are viable *now*, with the right architecture.** 76% resolution across 8,000 organisations, 2M queries a week, "including highly complex queries in regulated" industries, and a $3.6B exit. If Daroom's position hardens into "agents must never touch customers," Intercom is the counter-evidence. The honest reading is that the gate, not the model, is what makes it survivable — and Daroom does not yet have the gate.
- **The scale of investment required is sobering.** ~60 PhD-level AI researchers, $100M committed, a custom post-trained model, seven purpose-built models including a dedicated escalation router, years of proprietary evals. Intercom's own CTO wrote a build-vs-buy post whose conclusion is that buying wins when a vendor has invested more than you can justify. **For a small Iranian pharmacy startup, the phase-two answer on customer-facing support is very likely "buy or don't do it," not "build our own."** That deserves to be an explicit decision, not a default.
- **The action layer is where DIY efforts die.** Intercom's own warning: *"You can build a useful read-only tool in weeks… turning it into a production system will take quarters. The action layer is also where you might risk stalling out… Most DIY projects never get there."* Daroom's phase one is deliberately an artefact-producing layer with a human between the artefact and any action, which is the right way to cross this — but the warning applies to phase two.
- **Buyers may not reward abstention.** The customer who scored "no answer" below "wrong answer" is a direct challenge to Daroom's brand rule that "if we do not know something, we must not claim to know it." Daroom should assume users will experience blocking as unhelpful and design the *language* of the refusal as carefully as the logic — "a pharmacist will answer this within X" rather than "I cannot help with that."

**On the customer-facing question specifically.** Intercom's record gives Daroom a concrete readiness checklist, and it is more demanding than Klarna's because it is written by people who made it work. Before any agent output reaches a patient, Daroom would need: **(1) groundedness enforced at generation** — every answer traceable to an approved source, with an explicit refusal when it is not, since a pharmacy's knowledge base is the only defensible source of truth; **(2) a dedicated escalation decision**, not a prompt instruction — Intercom built a separate model for this, and Daroom would at minimum need a deterministic rule set plus a calibrated confidence threshold, because guidance text alone provably cannot detect not-knowing; **(3) non-overridable escalation triggers** — any mention of symptoms, dosage, interactions, pregnancy, paediatric use, or urgency routes to a pharmacist with no configuration able to suppress it; **(4) Monitors-style scoring of every single conversation**, not sampling, with vulnerability signals as flagged criteria — Intercom's chosen example is "the customer showed signs of financial vulnerability," and Daroom's equivalents are clinical; and **(5) a resolution definition that cannot count silence as success.** A patient who asks about an interaction, gets a generic answer, and leaves must never be scored as resolved. On Intercom's own definitions, they would be — and for a pharmacy, that single accounting choice is the difference between a metric and a liability.

## Sources

1. There is exactly one way that SaaS can be saved — Eoghan McCabe, 2 Mar 2026 — https://ideas.fin.ai/p/there-is-exactly-one-way-that-saas — **primary (CEO essay)**
2. Announcing Evals and Releases: Evaluate Fin before, during, and after you go live — 13 Aug 2026 — https://www.intercom.com/blog/announcing-evals-and-releases/ — **primary (engineering blog)**
3. Announcing Monitors: Opening the AI black box — 25 Mar 2026 — https://www.intercom.com/blog/announcing-monitors-opening-the-ai-black-box/ — **primary (engineering blog)**
4. Operator: A look under the hood — 15 May 2026 — https://www.intercom.com/blog/operator-a-look-under-the-hood/ — **primary (engineering blog)**
5. The Fin AI Engine™ — https://www.intercom.com/help/en/articles/9929230-the-fin-ai-engine — **primary (product documentation)**
6. Manage Fin AI Agent's escalation guidance and rules — https://www.intercom.com/help/en/articles/12396892-manage-fin-ai-agent-s-escalation-guidance-and-rules — **primary (product documentation)**
7. Fin Guidance best practices (includes the "Guidance can't influence what Fin doesn't know" limitation) — https://www.intercom.com/help/en/articles/10560969-fin-guidance-best-practices — **primary (product documentation)**
8. Fin AI Agent outcomes — resolution, assumed resolution and billing definitions — https://www.intercom.com/help/en/articles/8205718-fin-ai-agent-outcomes — **primary (product documentation)**
9. Simulations vs. Batch tests vs. Previews — https://www.intercom.com/help/en/articles/14077180-simulations-vs-batch-tests-vs-previews — **primary (product documentation)**
10. Train Fin to behave like your best agents (includes the medical-advice guidance example) — 9 Apr 2025 — https://www.intercom.com/blog/fin-guidance/ — **primary (company blog)**
11. Announcing Fin Apex: The age of vertical models is here — 26 Mar 2026 — https://www.intercom.com/blog/announcing-fin-apex-the-age-of-vertical-models-is-here/ — **primary, but the performance claims are vendor benchmarks**
12. Fin CX Models / Apex 1.0 specification — https://fin.ai/cx-models — **vendor marketing**
13. Fin over email: How we built a multichannel AI agent — 17 Oct 2024 — https://www.intercom.com/blog/fin-over-email-how-we-built/ — **primary (engineering blog)**
14. What really matters when evaluating AI Agents for customer service — Declan Ivory, 22 May 2026 — https://www.intercom.com/blog/what-matters-when-evaluating-ai-agents-for-customer-service/ — **primary (company blog)**
15. How Honeycomb Helped Intercom Observe and Operate Fin.ai — the latency and gross-margin post-mortem — 10 Feb 2026 — https://www.honeycomb.io/resources/case-studies/how-honeycomb-helped-intercom-observe-and-operate-fin-ai — **primary-adjacent (vendor case study co-authored with Intercom engineers)**
16. Salesforce Signs Definitive Agreement to Acquire Fin — 15 June 2026 — https://www.salesforce.com/news/press-releases/2026/06/15/salesforce-signs-definitive-agreement-to-acquire-fin/ — **primary (acquirer press release / investor disclosure)**
17. Salesforce signs definitive agreement to acquire Fin — Eoghan McCabe — https://www.intercom.com/blog/salesforce-signs-definitive-agreement-to-acquire-fin/ — **primary (company blog)**
18. Intercom's playbook for becoming an AI-native business — Bessemer Venture Partners, 21 July 2025 — https://www.bvp.com/atlas/intercoms-playbook-for-becoming-an-ai-native-business — **secondary (investor analysis based on interviews with Intercom staff)**
19. How Intercom built Fin, an AI chatbot — Tamar Yehoshua interview with Fergal Reid, 21 Sept 2023 — https://tamaryehoshua.substack.com/p/how-intercom-built-fin-an-ai-chatbot — **secondary (interview with a primary source)**
20. Intercom's new post-trained Fin Apex 1.0 beats GPT-5.4 and Claude Sonnet 4.6 — VentureBeat, 26 Mar 2026 — https://venturebeat.com/technology/intercoms-new-post-trained-fin-apex-1-0-beats-gpt-5-4-and-claude-sonnet-4-6 — **secondary (journalism; reports the vendor benchmarks and the undisclosed base model)**
21. Restarting the start-up: Why Eoghan McCabe returned to lead Intercom — The Currency, 6 Oct 2023 — https://thecurrency.news/articles/130098/restarting-the-start-up-why-eoghan-mccabe-returned-to-lead-intercom/ — **secondary (long-form interview)**
22. Intercom boss wants 'aggression on all fronts' in €87m AI investment — Irish Times, 14 May 2024 — https://www.irishtimes.com/business/2024/05/14/intercom-boss-wants-aggression-on-all-fronts-amid-extra-94m-ai-investment/ — **secondary (journalism reporting an internal email)**
23. Why has Irish tech firm Intercom been so dogged by 'unnecessary chaos'? — Irish Times, 15 July 2023 — https://www.irishtimes.com/business/2023/07/15/mccabe-returns-to-intercom-with-big-ideas-but-has-to-convince-staff-he-still-has-the-vision/ — **secondary (journalism)**
24. How Intercom rose from the ashes — Lenny's Newsletter with Eoghan McCabe, 21 Aug 2025 (source for the ~40% turnover and "soft coup") — https://www.lennysnewsletter.com/p/how-intercom-rose-from-the-ashes-eoghan-mccabe — **secondary (interview with a primary source)**
25. Intercom's Forced-Migration Revolt: Churn Teardown — RetentionCheck, 23 Apr 2026 — https://retentioncheck.com/blog/intercom-churn-analysis — **secondary (third-party analysis of ~90 anecdotal public complaints; treat as unverified)**
