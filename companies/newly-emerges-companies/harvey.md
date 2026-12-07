# Harvey

*Legal AI for law firms and in-house teams · researched September 2026*

## Snapshot

| | |
| --- | --- |
| Sector | Legal / professional-services AI |
| Founded | 2022 (Winston Weinberg, Gabriel Pereyra) |
| Scale | ~$190–200M ARR by early 2026 (press); valuation path $5B (Jun 2025) → $8B (Dec 2025) → $11B (Mar 2026, reported). 1,000+ firms and corporate legal departments (Jan 2026). Allen & Overy / Ashurst among design partners |
| AI-native posture since | Day one. Founded to apply GPT-3/4 to legal work; never operated as a traditional legal-tech vendor |
| Evidence quality | **Strong** on product and evaluation process (first-party eval posts + long founder interviews); **moderate** on internal engineering org (less published than Cognition/Sierra) |

Harvey is in this set because law is the closest analogue to pharmacy: high-stakes knowledge work, process data that does not exist on the internet, and a professional who remains accountable for the output.

## 1. What "AI-native" means to them

Weinberg (FT, May 2026) on the trajectory they always intended:

> products moving "from a productivity tool for an individual user to a system for an enterprise… a bunch of agents… which work with the humans at the institution and start to do more and more of the work."

On what the models cannot learn from the web:

> "the process data for a lot of these tasks doesn’t exist on the internet… how do you do disclosure schedules or what is market… Those are not things that are just kind of like on Reddit somewhere."

Their answer is not "train on all the contracts." It is: hire domain experts to write the steps, chain models on those steps, and only then fine-tune if a gap remains.

The three-part skeleton of every workflow: **intent → context → work product.** Route to the right task, retrieve the right internal and external documents, then assemble the deliverable.

## 2. How the workflow actually runs

**Founding eval (the original loop).** They took 100 questions from r/legaladvice, ran a long chain-of-thought prompt over California landlord-tenant statutes, and showed question-answer pairs to three attorneys *without saying it was AI*. On 86/100, at least two of three said they would send the answer with zero edits. That was the go decision — an eval before a company.

**Design partners, not a backlog.** "The best way that we’ve handled this internally is we’ve actually let the law firms do a lot of the discovery for us." Joint projects with a company and its law firm, scored on three things: repeatable, technically possible, and **appetite** — "you have to make sure that the in-house team is actually okay with AI handling that use case."

**Expand, then collapse.** They build a vertical agentic workflow that does one high-value task end-to-end (extract reps and warranties; compare case law), then collapse those workflows into one surface so uploading a share-purchase agreement offers the relevant chain. Horizontal "AI patterns" (research, clause extraction, regulatory research — they cite ~15 action types) are the factory line; practice-area workflows are the assemblies.

**Human review is the existing muscle, not a new one.** Weinberg: a client question is already broken into subcomponents, first-year does the work, second-year reviews, … partner sends. Agents occupy the first-pass slot. "It’s not like a new muscle." The product requirement is that the lawyer can walk back through *where* a mistake was made and verify it — "This is the difference between coding and law. You can test code."

**Workflow Builder (2025).** After a year of Assistant + Vault, customers (Ashurst named) build their own proprietary workflows so partners are not stuck at "I don’t know what to start with." Off-the-shelf workflows plus firm IP.

**Pricing is being split on purpose.** Seat-based for the productivity suite; outcome-based only "for very small things that you can ensure have the exact same level of accuracy as a human, or better." They will not automate an entire M&A; they will first-pass pieces of diligence.

## 3. Tooling and architecture

- Assistant, Vault (document analysis), Workflow Builder
- **BigLaw Bench** and **BigLaw Bench: Arena** — internal eval. Arena is pairwise lawyer preference (LMArena-style), 3–10 lawyers per pair, tens of thousands of votes per month, Elo plus tagged "preference drivers" (Alignment, Trust, Presentation, Intelligence)
- **Legal Agent Benchmark (LAB)**, open-sourced May 2026 — long-horizon tasks with a client matter, a required work product, and **all-pass grading**: every rubric criterion must pass or the task fails. A memo that finds 8 of 10 risks is not 80% useful
- Model routing across frontier models; they **scrapped a proprietary legal LLM** around late 2025 when frontier reasoning models beat it on their own bench (secondary reporting)
- Applied Legal Researchers (ALRs) on staff who compete to build variants and interpret evals
- Ethical walls / permissioning across firm + client as the hard infrastructure problem

## 4. Human gates and guardrails

- Lawyer in the loop for anything that is not yet at human-or-better accuracy
- Permissioning and ethical walls before agentic multiplayer across firms
- Trust as a product requirement: citations so the user can verify; "if you can’t evaluate these systems, you’re not really going to be able to prove that this works better"
- Localization: German-language Austrian questions returning German law was a found failure, then a product requirement
- Outcome pricing withheld until accuracy is locked

## 5. What they measure, and reported results

| Claim | Source type |
| --- | --- |
| 86/100 answers sent "as is" by ≥2 of 3 attorneys in the founding test | Founder interview (TechCrunch, 2025) — **company origin story, not a published protocol** |
| Tens of thousands of Arena preference votes per month; Harvey variants preferred to GPT-5 / Claude 4.5 baselines on legal tasks in one published cycle | First-party blog (Nov 2025) — **company-run, lawyers as graders** |
| ~74% of "final, expert lawyer-quality work product" (quoted in secondary coverage of proprietary-model era) | Vendor / partner marketing — treat sceptically |
| ~$190–200M ARR early 2026; $11B valuation | Secondary; company-originated |
| Revenue mix: 4% corporate → 33% corporate within 2025 | Founder (TechCrunch) |
| ~half of Am Law 100 (secondary, 2026) | Secondary |

They are unusually honest that **eval is the moat and also the unsolved problem.** Weinberg: "eval is going to be one of the hardest things to solve, everywhere" and is why vertical companies will exist.

## 6. What went wrong, and what they walked back

**The proprietary-model bet was abandoned.** Secondary 2026 analysis: in 2023–24 they fine-tuned a legal LLM; by late 2025 it was losing to frontier models on BigLaw Bench. They shifted the moat to workflow architecture and routing. This is a real reversal, even if they frame it as maturation.

**"ChatGPT wrapper" years.** Weinberg, on the record: for 2023–24 "a lot of the power behind the product is honestly the model, plus front-end work." The hard product is 100k-document rooms + email + statutes with high accuracy.

**Permissioning is unsolved at the multiplayer layer.** Ethical walls across a firm serving Sequoia and Kleiner on parallel deals: "if you get it wrong, you’re going to have disastrous impacts." They sequenced security first; the scaled version was still "in process" as of the Nov 2025 interview.

**Elo hides margin.** Their own Arena post: Elo does not capture *how much* better a winner is. They had to add qualitative preference-driver coding to interpret results.

**All-pass grading is a rejection of blended scores.** LAB's design is a walk-back of "74% as good as a lawyer" style metrics: incomplete risk lists are failures, not partial credit.

## 7. Relevance to Daroom

**Copy this**
- **Domain experts write the steps; models are chained on top.** Daroom's product rules and pharmacy constraints are exactly "process data that does not exist on the internet." The ticket contract is the first encoding of those steps.
- **All-pass grading.** A ticket that is right on UI and wrong on a dosing rule is a fail, not 90%. Apply this to first-pass acceptance: missing non-goals, missing tests, or unsourced claims fail the ticket.
- **Eval before scale.** Their company started with 100 labeled questions. Daroom should freeze a set of golden tickets (good / bad / adversarial) before the Spec Writer is allowed to gate anything.
- **Lawyer-in-the-loop as existing muscle.** Daroom already has CTO review of tickets. Do not invent a new ritual; occupy the first-pass slot inside the ritual that exists.
- **Appetite is a third gate.** Repeatable + possible is not enough; the owner has to be *willing* to let AI handle that use case. That is CPO at Triage and CTO at dispatch.
- **Trust preference driver.** Harvey's graders prefer outputs they can verify (citations). Provenance links in the ticket are the same design.

**Do not copy this**
- Outcome-based pricing for medical or pharmacy tasks
- Letting agents talk to patients because "the professional reviews it later" — law firms already had a review pyramid; patients do not
- Building a proprietary medical LLM as the moat (they already watched that lose)

**Validates in our blueprint**
- Insight → Decision stays human: "what should we do in this particular instance?" is the value, not "what is the law?"
- Needs Confirmation: if the agent cannot cite a source, it has failed Trust, Harvey's strongest preference driver after Intelligence
- Phase one not customer-facing: Weinberg will not outcome-price a workflow until it is as accurate as a human

**Contradicts or challenges our blueprint**
- **Eval is the actual product investment.** Harvey staffs Applied Legal Researchers whose job is to grade and compete. Daroom's control metric is first-pass acceptance by one CTO. That does not produce a bench, an Elo, or a claw-back. Without a labeled set, we will not know if the Spec Writer is improving.
- **They collapsed a custom model.** Vertical process + routing beat a fine-tuned domain model. Argument against Daroom ever training its own medical model as a shortcut.
- **Expand/collapse vs. one ticket template.** They build many sharp workflows and then unify the UX. A single layered ticket may be right for phase one and too coarse later (DPROD journeys are closer to their "expand").

## Sources

1. Introducing BigLaw Bench: Arena — https://www.harvey.ai/blog/introducing-biglaw-bench-arena — **primary** (Nov 2025)
2. Introducing Harvey’s Legal Agent Benchmark — https://www.harvey.ai/blog/introducing-harveys-legal-agent-benchmark — **primary** (May 2026)
3. Inside Harvey (Weinberg) — https://techcrunch.com/2025/11/14/inside-harvey-how-a-first-year-legal-associate-built-one-of-silicon-valleys-hottest-startups/ — **primary** (founder interview)
4. Sequoia Training Data: Winston Weinberg — https://sequoiacap.com/podcast/training-data-winston-weinberg — **primary**
5. FT: Why AI will force lawyers to change their fee structure — https://www.ft.com/content/47eafdcb-5a0a-4515-a07a-70e89ad2fa78 — **primary** (May 2026)
6. Workflow Builder / Ashurst — https://legaltechnology.com/harvey-launches-workflow-builder-we-speak-with-winston-weinberg-and-ashurst-about-the-tool-that-helps-legal-teams-leverage-their-own-ip/ — **secondary**
7. Valuation / ARR compilation — https://agentmarketcap.ai/blog/2026/04/05/ai-agent-startup-valuations-cursor-sierra-harvey — **secondary**
