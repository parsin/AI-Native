# Klarna

*Global digital bank, BNPL lender and payments network · researched September 2026*

## Snapshot

| | |
| --- | --- |
| Sector | Fintech / digital banking / payments |
| Scale | ~118M active consumers, 966k merchants, 26 countries (31 Dec 2025). FY2025 revenue $3.5B (+25%), GMV $127.9B, adjusted operating profit $65M. Headcount fell 5,527 → 3,422 FTEs between end-2022 and end-2024 per the IPO prospectus; CEO said "around 3,000" by mid-2025. NYSE: KLAR since Sept 2025. |
| AI-native posture since | OpenAI partnership announced early 2023 (first fintech with a ChatGPT plugin). Non-engineering hiring freeze from ~Dec 2023. AI customer-service assistant launched globally Jan 2024. |
| Evidence quality | **Moderate, and asymmetric.** The financial frame is strong: SEC-filed annual reports, an F-1 prospectus, and earnings-call transcripts. The *AI performance* frame is weak: every famous number — 700, 853, $40M, $60M, "on par with human agents" — is company-reported and unaudited, with no published methodology, sample size, or breakdown by conversation type. The reversal is unusually well evidenced because it comes from the CEO speaking against his own company's interest. The *size* of the quality problem has never been quantified by anyone. |

## 1. What "AI-native" means to them

Klarna's version is **operating leverage as the primary objective**: use AI to grow revenue while headcount shrinks through attrition, and treat that ratio as the headline metric. Revenue per employee is the number Siemiatkowski returns to in almost every appearance — ~$344,000 in 2022 to ~$1,240,000 in FY2025 per the annual report, and "nearly $1.4 million" by Q1 2026.

The posture had three distinctive commitments:

1. **Automate the front line, not just assist it.** The customer-service assistant was designed to resolve end-to-end — refunds, returns, disputes, payment schedules — not to draft replies for humans.
2. **Collapse the internal software estate to feed the models.** Klarna dropped Salesforce and Workday and, per Siemiatkowski at SXSW London, stopped using roughly 1,200 small software services, explicitly so that data would sit in one place where AI could reach it: "We realize that the only way forward is going to be to consolidate [data]."
3. **Share the savings with staff, not just shareholders.** On the Q3 2025 call he reported compensation per employee rising from $126k to $203k while headcount fell ~47%, framing it as alignment: "It's not just like more work, it's also more compensation."

The rhetorical high-water mark was December 2024, when he told Bloomberg: *"I am of the opinion that AI can already do all of the jobs that we, as humans, do."* By February 2026 he described the cost of that sentence plainly — "I had to pay a lot for saying that."

## 2. How the workflow actually runs

**Customer service** is a two-tier funnel. The AI assistant is the default front door across 23+ markets and 35+ languages; humans sit behind it. Per Klarna's FY2025 annual report, the assistant "handled 80% of customer service chats in the year ended 31 December 2025." Siemiatkowski told CMSWire in May 2025 it was handling ~1.3 million errands per month.

The human tier was **rebuilt, not retained**. Before 2024 it was largely outsourced BPO agents. The 2025 pilot replaced part of that with directly contracted freelancers on an Uber-style model — choose your own schedule, work from anywhere in Sweden, from 400 SEK (~$41) — recruited from students, rural workers, and Klarna's own customers. Klarna told *Silicon Republic* in June 2025 that six freelancers had been hired, potentially scaling to ~100.

**Internally**, adoption was pushed broadly rather than designed narrowly. Klarna's own May 2024 release claimed 87% of employees used generative AI daily (Communications 93%, Marketing 88%, Legal 86%), driven partly by *Kiki*, an internal assistant launched June 2023 that had answered 250,000+ employee questions at ~2,000/day. The IPO filing put gen-AI usage at 96% of employees as of August 2024. Lawyers draft first-pass contracts in ChatGPT Enterprise.

There is no published evidence that any of this is structured as event-triggered, artifact-producing agentic workflow. It reads as broad assistant adoption plus one deeply automated production surface.

## 3. Tooling and architecture

- **Customer-service assistant**: built with OpenAI models; Klarna has never published its retrieval architecture, confidence thresholds, or escalation logic. This is a significant documentation gap relative to Intercom.
- **Classical ML in the regulated core**: the 20-F risk factors list real-time fraud detection, AML and sanctions screening, product personalisation, and real-time underwriting as ML-driven. Siemiatkowski has said short loan durations let Klarna re-underwrite more than half its balance sheet within ~60 days of changing a model.
- **AI copilots in engineering**: the FY2025 annual report credits "the use of AI copilots to create and review code" as a source of internal efficiency. Siemiatkowski personally evangelises Cursor.
- **Consolidated data platform** replacing Salesforce/Workday and ~1,200 smaller tools.
- **Novelty/marketing surfaces**: an AI avatar of the CEO presented quarterly results in May 2025, and an interactive avatar was placed on a customer hotline.

## 4. Human gates and guardrails

**This is the weakest part of the Klarna record, and the weakness is the story.**

For the 2024 deployment there is no public evidence of a confidence threshold, an abstention rule, a segmented risk policy, or an escalation design. What Klarna published was throughput. Its own 20-F concedes the exposure: "we use generative AI... including our customer service chatbot, which could expose us to additional risks."

Guardrails appeared *after* the correction, and mostly as promises rather than published mechanisms:

- **An always-available human path.** Siemiatkowski, May 2025: *"From a brand perspective, a company perspective, I just think it's so critical that you are clear to your customer that there will be always a human if you want."* Klarna's spokesperson: "We'll always offer a clear path to a live agent."
- **Human support repositioned as the premium tier.** At SXSW London (4 June 2025): *"We think offering human customer service is always going to be a VIP thing"* — his analogy was hand-stitched versus machine-made clothing. Repeated at Goldman Sachs in September 2026: AI is "the cost efficient, fast customer service," humans are "the VIP experience with higher quality."
- **An "always human" internal initiative**, announced by the CEO on X on 30 May 2025, reallocating employee time to "the more difficult and complex challenges, errands, complaints and topics."

What is still absent from the public record: how Klarna detects a confidently wrong answer, what the assistant is forbidden to decide, and what happens at the handoff seam. **No public evidence found** for any of these.

## 5. What they measure, and reported results

Every figure below is **company-reported and unaudited** unless marked otherwise. Klarna has never published a segmented quality metric.

| Claim | Value | Source & date | Status |
| --- | --- | --- | --- |
| Conversations, month 1 | 2.3M = two-thirds of all service chats | Klarna press release, 27 Feb 2024 | Company-reported |
| Workload equivalence | "equivalent work of 700 full-time agents" | Same | Company-reported estimate; **not** a headcount action |
| Satisfaction | "on par with human agents in regard to customer satisfaction score" | Same | Company-reported; **no score, sample size, or segment breakdown ever published** |
| Repeat inquiries | −25% | Same | Company-reported |
| Resolution time | <2 min vs 11 min (later restated as 12 min) | Same / Sept 2024 | Company-reported |
| Profit impact | "estimated to drive a $40 million USD profit improvement in 2024" | Same | **A projection**, published on day ~30, jointly with the model vendor |
| Workload equivalence | 853 FTE-equivalent, $60M saving | Q3 2025 earnings call, 18 Nov 2025 | Company-reported |
| Share of chats | 80% of service chats, no drop in consumer satisfaction | **FY2025 annual report (SEC-filed)** | Company-reported inside an audited filing — the strongest version of this claim |
| Customer-service savings | ~$59M in 2025 | FY2025 annual report | Company-reported |
| Revenue per employee | $344k (2022) → $1,240k (FY2025) → ~$1.4M (Q1 2026) | Annual report; Q1 2026 results | Derived from audited financials — **the most reliable number in the file** |
| Headcount | 5,527 / 4,352 / 3,422 FTE at end 2022 / 2023 / 2024 | **IPO F-1 prospectus** | Regulatory filing — reliable |

**Three precision points that most retellings get wrong:**

1. **"700 agents" was a workload-equivalence calculation, not a layoff.** Klarna's own wording is "doing the equivalent work of." The company told Fortune in February 2024 that AI "did not directly explain the falling headcount last year." The reduction came from a hiring freeze and attrition; Siemiatkowski repeatedly states there were no major layoffs, and that the recruitment rate was simply held below a 15–20% natural attrition rate. Much of the displaced labour was third-party BPO agents, never Klarna employees.
2. **A separate 2022 event supplied the coincidence.** Klarna laid off roughly 700 people in May 2022 during its down round. Two years earlier, unrelated, same number. "Klarna replaced 700 workers with AI" was born from that collision and has been repeated ever since.
3. **Cost savings and cost lines point in opposite directions.** Klarna claimed $60M in AI savings on the Q3 2025 call. In the same quarter, per *CX Dive*'s read of the results, customer service and operations cost $50M, **up** from $42M a year earlier. Savings of this kind are avoided-cost estimates against a counterfactual, not reductions in a reported line item.

**Independently verified:** essentially nothing about the AI performance. The revenue, profit, headcount and revenue-per-employee figures sit inside audited filings. The 700, 853, $40M, $60M and "on par" figures have never been externally audited. Analyst commentary exists — Forrester's Kate Leggett said Klarna "overpivoted to cost containment without thinking about the longer-term impact of customer experience," and colleague Christina McAllister attributed the failure to "underestimating the complexity of their customer service operations" combined with "overzealous pursuit of cost reduction" — but that is interpretation, not measurement.

## 6. What went wrong, and what they walked back

**The timeline, precisely.**

- **~Dec 2023** — Non-engineering hiring freeze. Siemiatkowski: "except for engineering, we're taking the approach to say, 'Let's not recruit now, let's see how this plays out.'"
- **27 Feb 2024** — The press release. OpenAI publishes it as a customer story titled "Klarna's AI assistant does the work of 700 full-time agents." Global coverage within 48 hours.
- **Aug 2024** — FT reports Klarna aims to halve its workforce via AI-driven gains.
- **Dec 2024** — Klarna reveals it hired no one for a year. Siemiatkowski tells Bloomberg AI "can already do all of the jobs that we, as humans, do."
- **8 May 2025 — the reversal.** Siemiatkowski tells Bloomberg his cost-cutting in customer service "has gone too far," and announces a recruitment drive. The quote that did the damage: *"As cost unfortunately seems to have been a too predominant evaluation factor when organizing this, what you end up having is lower quality."* And: *"Really investing in the quality of the human support is the way of the future for us."*
- **May–June 2025 — the walk-back of the walk-back.** Klarna's spokesperson tells Fortune "we're very much still AI-first" and "This pilot isn't a reversal of our AI strategy." Klarna further clarifies to *Silicon Republic* that the CEO's "lower quality" remark referred to **outsourced human agents**, not the AI: "Some customers get an amazing agent, some a less engaged agent, prompting repeated contacts and higher costs." On 20 May, Siemiatkowski tells CMSWire the pullback reports are false and the AI's workload is still growing — while conceding: *"You could definitely place me in the Elon Musk box of saying everything's gonna happen in three months, when it probably will take three years."*
- **4 June 2025** — SXSW London. "Two things can be true at the same time." Human service becomes the VIP tier.
- **~Sept 2025** — Post-IPO, to Reuters: *"We probably over indexed a little bit on that, and then in the last six months we have been trying to course correct."* Dozens of roles reopened.
- **18 Nov 2025** — First earnings call as a public company: 853 FTE-equivalent, $60M saved. The AI number went **up** during the period the press called a reversal.
- **10 Feb 2026** — Charter's Leading with AI Summit: ~850 FTE-equivalent, ~50% workforce reduction via attrition, and an admitted rethink: *"We actually are rethinking this. We're going to use AI to [assist] humans and also support the simplest [tasks], but we think it's going to be like the future to offer human support — it's going to be like the VIP treatment."*

**What actually broke.** Not the model, and not the automation. The assistant was never switched off, scaled back, or demoted; its reported equivalence rose from 700 to ~853 across the reversal. Three things broke:

1. **Scope.** A system that was genuinely good at the high-volume, low-ambiguity centre of the distribution was pointed at the whole distribution, including disputes, financial-hardship cases, and regulatory complaints — where the cost of a plausible-but-wrong answer is highest and the volume is lowest.
2. **Measurement.** Every metric Klarna published measured the easy majority: chats handled, minutes saved, repeat-contact rate, cost avoided. A blended "on par with human agents" CSAT with no segment breakdown is *structurally incapable* of detecting a collapse in the tail. Klarna did not measure and get it wrong; it chose a measurement that could not have surfaced the problem.
3. **Sequencing of the claim.** The savings story was published in month two; the quality story surfaced in month fifteen. Because the headcount decision and the AI announcement shared a news cycle, re-hiring could only be read as failure. Klarna's own denial that satisfaction dropped now sits alongside its CEO's admission that quality did — and there is no public figure to adjudicate between them.

That last point cuts both ways and is worth stating honestly: **the "quality collapsed" narrative rests almost entirely on the CEO's own admission.** Klarna's FY2025 filing asserts no drop in consumer satisfaction. Many articles claim CSAT fell and complaints rose; very few cite a published figure, because none exists. An executive describing a problem against his own interest is meaningful evidence — probably the most credible kind available here — but its magnitude is unmeasured.

## 7. Relevance to Daroom

**Copy this:**
- **The "always a human, and say so" commitment, but as a product promise, not a fallback.** Siemiatkowski's formulation is the right one for a pharmacy: be *clear to the customer* that a human is reachable. For Daroom this maps to the pharmacist, and it should be stated in the interface, not buried in an escape hatch.
- **Revenue-per-employee style control metrics over activity counts.** Klarna's discipline of reporting one ratio that couples output to input is exactly the shape of Daroom's first-pass acceptance rate. Klarna's anti-pattern is the same as Daroom's: counting tools and runs.
- **Reinvesting savings into the remaining humans.** Compensation per employee rose from $126k to $203k while headcount fell 47%. If Daroom's agentic intake makes the tech team more productive, sharing that gain is what keeps the people who write the guidance and approve the tickets engaged in doing it well.
- **Consolidating the data estate before scaling agents.** Dropping ~1,200 tools so data sits in one queryable place is a real prerequisite, and it is unglamorous groundwork Daroom can do now.

**Do not copy this:**
- **Publishing an agent-equivalence or headcount-savings number externally.** "700 agents" created a public definition of success that made the correction twice as expensive — once operationally, once reputationally. Daroom should keep efficiency figures internal.
- **Announcing the automation and the staffing decision in the same breath.** This is what made re-hiring legible as failure rather than as good measurement.
- **A blended quality metric.** A single average CSAT or acceptance rate across all work types will read healthy while the hardest and most consequential cases rot. For Daroom the equivalent trap is a first-pass acceptance rate averaged across trivial Sentry-derived tickets and genuinely ambiguous product-knowledge tickets. **Segment the control metric by ticket complexity before phase one goes live, not after.**
- **Treating cost as the dominant evaluation factor.** Siemiatkowski's own post-mortem is the whole lesson: optimise for cheapness and quality quietly leaves.

**Validates in our blueprint:**
- **Phase one's "no agent output reaches a user" rule.** Klarna is the strongest available argument for it. Its failure was not in the model; it was in exposing an under-instrumented agent to the full distribution of customer situations. Daroom is choosing to build the measurement and escalation machinery on internal artefacts where a bad output costs a CTO five minutes, not a patient's trust.
- **"Blocks rather than guesses."** Klarna's tail failure is precisely the absence of this rule. A system with no abstention behaviour produces a plausible answer to a hardship case because plausible answers are what it produces.
- **The CTO approval gate doubling as dispatch.** Klarna had no equivalent gate on the customer-facing path, and the gap between "the bot answered" and "the answer was right" went unmonitored for fifteen months.
- **Anti-metrics.** Klarna's public metric set was almost entirely activity and throughput. It looked better every quarter right up to the Bloomberg interview.

**Contradicts or challenges our blueprint:**
- **Klarna's numbers argue the automation was worth it.** 80% of chats, ~$59M saved, revenue per employee up 4x — and the assistant's reported equivalence rose *through* the reversal. If Daroom reads Klarna as "don't let agents near customers," it will over-correct. The correct reading is narrower: automate the routine tier aggressively, instrument the tail explicitly, and keep the human door open and visible.
- **The "VIP human" framing is a genuine strategic option, and a dangerous one for a pharmacy.** Klarna can sell human contact as a premium tier because the downside of a wrong BNPL answer is a refund dispute. Daroom cannot: **for a medicine question, pharmacist access is not a premium feature, it is the safety floor.** Any tiering of human access at Daroom would conflict directly with "respect the boundary between doctor, pharmacist and platform." This is where Klarna's model must not transfer.
- **Broad assistant adoption vs. designed workflows.** Klarna's internal story is "96% of staff use gen AI," which is an adoption statistic, not a workflow. Daroom has deliberately chosen the harder, narrower path — event-triggered, artifact-producing, terminating, reviewable. Klarna's results show adoption-style AI can move a P&L; it does not show it produces reviewable work. Daroom should not be tempted by the easier metric.

**On the customer-facing question specifically.** Klarna's experience says Daroom should not let agent output reach a patient until four things exist that Klarna lacked in 2024: (1) a **segmented** quality metric with a pre-committed floor and a written rollback trigger, measured per interaction type, not blended; (2) an **abstention path** — the agent's most common output on medical ambiguity must be "a pharmacist will answer this," which is the customer-facing form of Daroom's blocking rule; (3) **real-time detection of the handoff seam** — escalation rate and repeat-contact rate tracked weekly per cohort, because CSAT arrives 60–90 days late and by then retention damage is priced in; and (4) a **staffed human tier that was never thinned on the strength of the automation's first month.** Klarna published in month two and discovered in month fifteen. For a pharmacy, the fifteen-month version of that mistake is not a Bloomberg interview.

## Sources

1. Klarna AI assistant handles two-thirds of customer service chats in its first month — https://www.klarna.com/international/press/klarna-ai-assistant-handles-two-thirds-of-customer-service-chats-in-its-first-month/ — **primary (company press release)**
2. Klarna's AI assistant does the work of 700 full-time agents — https://openai.com/index/klarna/ — **vendor marketing (OpenAI customer story)**
3. Klarna Group plc Annual Report 2025 (SEC filing) — https://www.sec.gov/Archives/edgar/data/2003292/000162828026038366/annualreport2025.htm — **primary (regulatory filing)**
4. Klarna Group Q3 2025 earnings call transcript (first call as a public company, 18 Nov 2025) — https://exa.ai/library/markets/stocks/H1W/earnings/FY2025/Q3/transcript — **primary (earnings call)**
5. Klarna Group plc Publishes Full Year 2025 Results — https://investors.klarna.com/News--Events/news/news-details/2026/Klarna-Group-plc-Publishes-Full-Year-2025-Results/default.aspx — **primary (investor relations)**
6. Klarna Delivers Strong Start to 2026 With $1Bn Revenue and $68M Adj. Operating Profit (Q1 2026) — https://investors.klarna.com/News--Events/news/news-details/2026/Klarna-Delivers-Strong-Start-to-2026-With-1Bn-Revenue-and-68M-Adj--Operating-Profit/default.aspx — **primary (investor relations)**
7. Klarna Q2 2026 earnings release (SEC) — https://www.sec.gov/Archives/edgar/data/2003292/000162828026057573/q22026earningsrelease.htm — **primary (regulatory filing)**
8. Klarna Group, Goldman Sachs Communacopia + Technology Conference 2026 transcript (9 Sept 2026) — https://stockanalysis.com/stocks/klar/transcripts/738016-goldman-sachs-communacopia-technology-conference-2026/ — **primary (conference transcript)**
9. 90% of Klarna staff are using AI daily — game changer for productivity — https://www.klarna.com/international/press/90-of-klarna-staff-are-using-ai-daily-game-changer-for-productivity/ — **primary (company press release)**
10. Klarna Slows AI-Driven Job Cuts With Call for Real People (Bloomberg, 8 May 2025) — https://www.bloomberg.com/news/articles/2025-05-08/klarna-turns-from-ai-to-real-person-customer-service — **secondary (journalism; contains the primary CEO quotes)**
11. Klarna CEO says company will use humans to offer VIP customer service (TechCrunch, SXSW London, 4 June 2025) — https://techcrunch.com/2025/06/04/klarna-ceo-says-company-will-use-humans-to-offer-vip-customer-service/ — **secondary (journalism)**
12. Klarna CEO: We're Giving AI More Customer Service Work, Not Less (CMSWire interview, 20 May 2025) — https://www.cmswire.com/contact-center/klarna-ceo-were-giving-ai-more-customer-service-work-not-less/ — **secondary (interview)**
13. Did Klarna's AI reliance affect customer service quality? (Silicon Republic, 4 June 2025 — Klarna spokesperson clarification + Forrester analysis) — https://www.siliconrepublic.com/machines/klarna-ai-hiring-humans-forrester — **secondary (journalism)**
14. Klarna says its AI agent is doing the work of 853 employees (CX Dive, 20 Nov 2025 — includes the rising customer-service cost line) — https://www.customerexperiencedive.com/news/klarna-says-ai-agent-work-853-employees/805987/ — **secondary (trade journalism)**
15. What Klarna Learned from its Ambitious AI Rollout (TIME/Charter, Leading with AI Summit, Feb 2026) — https://time.com/partner-content/charter/7378651/what-klarna-learned-from-its-ambitious-ai-rollout/ — **secondary (journalism of a primary appearance)**
16. Klarna whittled workforce via AI ahead of IPO (Payments Dive, 16 Mar 2025 — reports the F-1 headcount disclosures) — https://www.paymentsdive.com/news/klarna-buy-now-pay-later-bnpl-payments-workforce-ipo/742627/ — **secondary (reporting on a primary filing)**
17. Klarna froze hiring because of AI. Now it says its chatbot does the work of 700 full-time staff (Fortune, 28 Feb 2024) — https://fortune.com/europe/2024/02/28/klarna-ai-altered-hiring-chatbot-700-full-time-staff-openai/ — **secondary (journalism)**
18. As Klarna flips from AI-first to hiring people again (Fortune, 9 May 2025) — https://fortune.com/2025/05/09/klarna-ai-humans-return-on-investment/ — **secondary (journalism)**
19. Klarna 20-F annual report AI risk factors — https://companiesmarketcap.com/klarna/sec-reports-20f/0002003292-26-000007/ — **primary (regulatory filing)**
