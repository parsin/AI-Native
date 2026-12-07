# Shopify

*Global commerce platform and payments infrastructure for merchants · researched September 2026*

## Snapshot

| | |
| --- | --- |
| Sector | E-commerce SaaS / payments |
| Scale | ~7,600 employees at end of 2025 (down from 8,100 a year earlier); FY2025 revenue $11.56B (+30%), GMV $378.4B (+29%), free cash flow $2.0B |
| AI-native posture since | Memo sent internally ~20 March 2025, published by the CEO on X on 7 April 2025. AI tool adoption tracked internally since GitHub Copilot rollout in 2022. |
| Evidence quality | **Strong.** The memo is primary and self-published in full by the CEO. Financials are SEC-filed and audited. The weak link is productivity attribution: Shopify has never published a metric tying the mandate to an outcome, and the "50% of code is AI-written" figure is self-reported with no stated definition. |

## 1. What "AI-native" means to them

Tobi Lütke's framing is a **skill and expectation standard**, not a process design. The memo's title is the thesis: "Reflexive AI usage is now a baseline expectation at Shopify." Reflexive is doing something without consciously deciding to.

His own language:

> "Using AI effectively is now a fundamental expectation of everyone at Shopify… Frankly, I don't think it's feasible to opt out of learning the skill of applying AI in your craft; you are welcome to try, but I want to be honest I cannot see this working out today, and definitely not tomorrow. Stagnation is almost certain, and stagnation is slow-motion failure. If you're not climbing, you're sliding."

> "What we have learned so far is that using AI well is a skill that needs to be carefully learned by… using it a lot… The call to tinker with it was the right one, but it was too much of a suggestion."

He frames AI as a *multiplier* on existing talent — "we see the tools become 10X themselves" — rather than a substitute for it. The memo closes with "Everyone means everyone. This applies to all of us—including me and the executive team."

By 2026 the framing shifted from adoption to leverage. On the Q2 2026 call, management said Shopify has "moved from a place of just reflexive use of AI to a place of AI leverage," and President Harley Finkelstein said, "In 2026, AI is now Shopify's native language. We bet early on AI and forced its adoption."

## 2. How the workflow actually runs

**This is a cultural mandate plus an infrastructure investment, not a defined workflow.** That distinction matters and Shopify does not pretend otherwise: the memo prescribes expectations and one stage-gate, and leaves the rest to self-direction ("Learning is self directed, but share what you learned").

The parts that are actually specified:

1. **Prototype stage is AI-first.** "AI must be part of your GSD Prototype phase. The prototype phase of any GSD project should be dominated by AI exploration." (GSD = "Get Shit Done," Shopify's internal project tracking method.) This is the one place the memo touches a defined work stage.
2. **Headcount gate.** "Before asking for more Headcount and resources, teams must demonstrate why they cannot get what they want done using AI. What would this area look like if autonomous AI agents were already part of the team?" This is a resource-allocation gate, not a delivery gate.
3. **Performance review gate.** "We will add AI usage questions to our performance and peer review questionnaire."
4. **Cadence.** "We'll dedicate time to AI integration in our monthly business reviews and product development cycles."
5. **Shared learning.** Slack channels such as `#revenue-ai-use-cases` and `#ai-centaurs` for prompt sharing.

The claimed effect on engineering, per Finkelstein on the Q1 2026 call: engineers are now "directing, reviewing and making calls" while AI handles execution, and the company shipped 300+ products and features in 2025 with flat headcount.

## 3. Tooling and architecture

Named in the memo: `chat.shopify.io` (internal chat, predates the memo by years), an internal "proxy," GitHub Copilot, Cursor, and Claude Code — "all pre-tooled and ready to go."

Built since:

- **Internal LLM proxy** — a single gateway that every AI request routes through, giving centralized cost control, usage analytics, and model routing without forcing a single tool on engineers.
- **Internal MCP servers** exposing company data to models; Shopify later open-sourced a **Dev MCP Server** (Winter '26 Edition) covering Admin, UI extensions, Liquid, and Hydrogen so agents can scaffold apps and generate validated code.
- **River** — a Slack-native AI programming partner Shopify built for itself and describes as "core to how we work."
- **Tangle** — open-source ML experimentation platform with step-level caching.
- Merchant-facing: **Sidekick** (admin assistant), **Shopify Magic** (generative features), **Shopify Catalog** (a structured index of 1B+ products that AI agents query directly), and the **Universal Commerce Protocol** co-announced with Google on 11 January 2026.

Model selection is explicitly cost-tiered: "We use the best model for the job. We use frontier intelligence where it matters. We use less expensive models where it's simply not needed."

## 4. Human gates and guardrails

Thin, and mostly economic rather than safety-oriented. The memo contains **no** restriction on what AI may not touch, no review requirement, no data-handling clause, and no customer-facing safety gate. The only named controls are the headcount justification and the performance-review question.

What exists operationally:

- The LLM proxy as a chokepoint for cost and usage visibility. Per a Bessemer write-up of Shopify's platform team, they added **spend alerts at $250/day per user** *after* discovering individual engineers burning tens of thousands of dollars of tokens per week — an after-the-fact control, by their own account.
- Human judgment is positioned as the reviewing layer: "AI handles execution while humans handle judgment."

On the merchant side the guardrails are weaker still. In a February 2026 Shopify Community thread, Shopify support told a merchant there is **no setting** to stop Sidekick hallucinating catalog data or to enforce negative SEO constraints, and that Sidekick should be treated as a prose assistant rather than an exact-data tool.

## 5. What they measure, and reported results

Company-reported, from audited filings (primary):

| Metric | FY2024 | FY2025 |
| --- | --- | --- |
| Revenue | $8,880M | $11,556M (+30%) |
| GMV | $292,275M | $378,441M (+29%) |
| Operating income | $1,075M | $1,468M (+37%) |
| Free cash flow | $1,597M | $2,007M (17% margin) |

Q2 2026 (company-reported): revenue $3,583M (+34%), GMV $115.6B (+32%), free cash flow $654M (18% margin), operating expenses down to 34% of revenue from ~38%.

Headcount: 8,300 (end 2023) → 8,100 (end 2024, per annual filing) → ~7,600 (end 2025). Dividing FY2025 revenue by the ~7,600 figure gives roughly **$1.5M revenue per employee**, up from about $1.1M — my calculation, from a primary revenue number and a secondary headcount number.

AI-specific claims, all **company-reported and none independently verified**:

- "Over 50% of our code is now written by AI," Finkelstein, Q1 2026 earnings call, "and the share is rising significantly." No definition of "written by AI" was given.
- 300+ products and features shipped in 2025 with flat headcount.
- ~20% productivity improvement, framed by Shopify's platform team not as more code but as "testing 10 approaches instead of 2."
- AI-driven traffic to Shopify stores up 8x and orders from AI search up ~13x year over year (Q1 2026); both roughly tripled year over year in Q2 2026.

Independently observed: RBC analyst Paul Treiber noted Shopify job postings fell 36% year over year to **71 open roles** in Q2 2026, the lowest quarterly count in over five years.

**Attribution caveat.** Nothing here isolates the memo. Shopify had Copilot at 80% of engineers in 2022, the LLM proxy and MCP infrastructure before the memo, and had already cut 14% of staff in 2022 and 20% in 2023. Revenue growth accelerated from 26% to 30% in the memo year, but no published analysis separates AI from payments penetration, international expansion, and B2B growth, all of which grew faster.

## 6. What went wrong, and what they walked back

**Shopify has not walked anything back.** As of September 2026 the mandate, the review question, and the headcount gate all still stand, and leadership has escalated the rhetoric rather than softened it. That is itself a finding — Shopify is the one case of the three where the mandate survived intact.

What did go wrong:

- **Product-level hallucination with no user control.** The February 2026 merchant report is the sharpest documented failure: Sidekick/Magic fabricated alphanumeric SKU codes, inserted keywords the merchant had explicitly banned, broke meta title and description character limits, and switched from Spanish to English unprompted. The merchant had to manually audit 80+ products. Shopify support confirmed no setting existed to prevent this. The merchant announced they were leaving the platform.
- **Cost control was reactive.** By their own platform team's account, Shopify had no visibility into per-engineer AI spend until it was already a problem, and mis-mapped tools to personas (giving Cursor to non-engineers was "the wrong UX at the wrong price").
- **Substantive critique of the review mechanism.** Analysts argued that scoring AI usage produces "performative productivity" — that when employees are judged on how often they use AI rather than how well they solve problems, prompting becomes a checkbox. The recommended alternative was to ask "Did AI make your work better?" rather than "Did you use AI?" This critique was made in the abstract about Shopify; it was *empirically confirmed* a year later at Duolingo, which ran the same policy, hit exactly this failure mode, and removed it.
- **Framing backlash.** The memo was widely read as a threat, and the fact that Lütke published it pre-emptively "because it was in the process of being leaked and (presumably) shown in bad faith" was read by critics as damage control rather than leadership.
- **No disclosed employee-side data.** Shopify has published nothing on attrition, morale, or internal dissent following the memo, and no credible reporting has surfaced any. Absence of evidence, not evidence of absence.

## 7. Relevance to Daroom

**Copy this:** The infrastructure-before-mandate sequencing. The single most transferable fact about Shopify is that the memo was the *last* step, not the first — the LLM proxy, MCP servers, and tool licences already existed and were already measured when Lütke hit send. He was telling people to use a machine that was already built. Daroom's "prove the process manually before automating it" principle is the same instinct applied one layer earlier, and Shopify validates it. Also copy the centralized proxy as a single chokepoint for cost, usage, and model routing: it is cheap to build at Daroom's size and impossible to retrofit cleanly. And copy the reframing of the productivity unit — "testing 10 approaches instead of 2" is a far better articulation of what agents buy you than "shipping faster," and it maps directly onto Daroom's Specification stage.

**Do not copy this:** The AI-usage performance review question. Shopify invented it, Duolingo copied it, and Duolingo killed it fourteen months later for the exact reason critics predicted. Daroom already has a better instrument — first-pass acceptance rate measures whether the output was good, not whether a tool was touched — and Daroom's stated anti-metrics ("number of AI tools adopted," "number of agent runs") are precisely the trap Shopify's review question sets. Also do not copy the headcount gate. At Shopify's scale it is a budgeting ritual that forces a useful conversation; at a small startup where most of the work is product and tech, it is a hiring freeze with extra steps, and it would put a five-person team in the defensive posture of proving their own necessity.

**Validates in our blueprint:** The infrastructure-first sequencing, as above. The separation of judgment from execution — "AI handles execution while humans handle judgment" is a near-restatement of Daroom's permanently human Insight → Decision transition. The cost-tiering discipline (frontier models only where they matter) is a concrete practice Daroom can adopt on day one. And the Sidekick failure is a direct, expensive validation of Daroom's healthcare constraint: Shopify shipped a probabilistic prose model into a precision-data workflow, could not offer merchants a way to turn the hallucinations off, and lost at least one merchant over it. Daroom's rule that no agent output reaches a user in phase one is the control Shopify did not have.

**Contradicts or challenges our blueprint:** Two real challenges. First, **scope**. Shopify went company-wide on day one and, judged on the outcome that actually got measured, it worked: revenue accelerated from 26% to 30% growth while headcount fell ~500. Daroom's narrow phase-one scope should be understood as a *risk* choice, not a superior one — a narrow wedge is slower to produce the cultural shift that Shopify's breadth produced, and Daroom's own diagnosis says the bottleneck concentrates at intake, which the narrow scope addresses but the cultural shift would not. Be honest that these optimize for different things. Second, **the honest verdict on whether the mandate caused any of this is: unproven.** Shopify has published no metric tying the memo to an outcome, the infrastructure predated it, and the growth drivers with the clearest causal story (payments penetration, international, B2B at 76–96% growth) are not AI. Daroom should read Shopify as evidence that a mandate does not *prevent* good outcomes at a company that already had the machine — not as evidence that a mandate produces them. Which is an argument for Daroom's evidence-gated approach, not against it.

A third, smaller challenge: Shopify's "reflexive" framing is the *opposite* of Daroom's agentic-work definition. Reflexive means unconsidered, ambient, always-on — closer to a chatbot habit than to an event-triggered, terminating, reviewable unit of work. Daroom should not adopt the word even while adopting the infrastructure.

## Sources

1. "Reflexive AI usage is now a baseline expectation at Shopify" (full memo text, published by Tobi Lütke on X, 7 April 2025) — https://x.com/tobi/status/1909231499448401946 — **primary**
2. Full memo text mirrors — https://stacker.news/items/937313 and https://mimemo.io/m/YpaMlMNA904yrdg — primary (verbatim reproduction)
3. Shopify Q4 & full-year 2025 results press release, 11 February 2026 — https://www.shopify.com/investors/press-releases/shopifys-standout-2025-the-launchpad-for-a-new-era-of-commerce-in-2026 — **primary**
4. Shopify Q4 2025 press release as filed with the SEC — https://www.sec.gov/Archives/edgar/data/1594805/000159480526000006/exhibit991pressreleaseq420.htm — **primary**
5. Shopify Q2 2026 earnings call transcript — https://longbridge.com/en/news/298059251 — primary (transcript of company statements)
6. Shopify Q1 2026 earnings call coverage, incl. Finkelstein's "over 50% of our code" and "AI is now Shopify's native language" — https://betakit.com/shopify-posts-strong-revenue-growth-but-stock-still-falls-on-slow-growth-forecast/ — secondary
7. "Shopify CEO: Prove AI can't do jobs before asking for more headcount," CNBC, 7 April 2025 (headcount figures from annual filing) — https://www.cnbc.com/2025/04/07/shopify-ceo-prove-ai-cant-do-jobs-before-asking-for-more-headcount.html — secondary
8. "Shopify shares surge on strong second quarter AI profit," Financial Post, 5 August 2026 (RBC job-postings data) — https://financialpost.com/technology/shopify-shares-surge-second-quarter-profit-ai-sales — secondary
9. "Warning: Shopify AI (Sidekick/Magic) hallucinates technical data and sabotages strategic SEO," Shopify Community, 24 February 2026 — https://community.shopify.com/t/warning-shopify-ai-sidekick-magic-hallucinates-technical-data-and-sabotages-strategic-seo/589483/6 — **primary** (first-hand merchant report + Shopify support response)
10. "My take on Shopify's AI-first engineering principles" (analysis of a Bessemer deep dive on Shopify's LLM proxy, MCP servers, $250/day alerts, ~20% productivity) — https://newsletter.port.io/p/my-take-on-shopifys-ai-first-engineering — secondary
11. "AI-native, developer-ready: Unpacking Winter '26 Edition," Shopify — https://www.shopify.com/news/winter-26-edition-dev — **primary** (also vendor marketing; treat capability claims sceptically)
12. "Shopify's AI Mandate Misses the Mark on What Matters," MetricSherpa — https://metricsherpa.com/shopifys-ai-mandate-misses-the-mark-on-what-matters/ — secondary (opinion)
13. "Inside Shopify's company-wide Gen AI push under Tobias Lütke," Tearsheet, 1 July 2025 — https://tearsheet.co/artificial-intelligence/inside-shopifys-company-wide-gen-ai-push-under-tobias-lutke/ — secondary
