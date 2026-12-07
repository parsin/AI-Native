# Coinbase

*The largest US-based cryptocurrency exchange, now expanding into prediction markets, stock options and custody · researched September 2026*

## Snapshot

| | |
| --- | --- |
| Sector | Regulated financial services / crypto exchange |
| Scale | ~5,000 employees before the May 2026 restructuring; ~700 (14%) cut, leaving roughly 4,300. Publicly traded (NASDAQ: COIN). |
| AI-native posture since | Enterprise Copilot and Cursor licences with a CEO-issued onboarding mandate in mid-2025; escalated to an explicit operating-model rebuild on 5 May 2026. |
| Evidence quality | **Moderate.** The layoff memo and the SEC 8-K are primary and unambiguous. The firing story is Armstrong's own on-record account on a podcast — credible, but never independently confirmed and with no number attached. The code percentages are the weak point: self-reported, undefined, inconsistent across time, and they jumped from 40% to 95–100% in five months with no methodology disclosed. Treat every percentage in section 5 as a claim, not a measurement. |

## 1. What "AI-native" means to them

Coinbase's framing is the most radical of the three, and unlike Shopify and Duolingo it is explicitly about **org structure**, not individual skill. From Armstrong's 5 May 2026 company-wide email:

> "We are not just reducing headcount and cutting costs, we're fundamentally changing how we operate: rebuilding Coinbase as an intelligence, with humans around the edge aligning it."

> "We need to return to the speed and focus of our startup founding, with AI at our core."

The operational translation, in his own words:

> "Fewer layers, faster decisions: We are flattening our org structure to 5 layers max below CEO/COO… Leaders will own much more, with as many as 15+ direct reports."

> "AI-native pods: We'll be concentrating around AI-native talent who can manage fleets of agents to drive outsized impact. We'll also be experimenting with reduced pod sizes, including 'one person teams' with engineers, designers, and product managers all in one role."

Note the direction of the metaphor. Shopify says AI is a multiplier on people. Duolingo says AI removes bottlenecks so people can do more. Coinbase says the *company* is the intelligence and the people are the alignment layer around it. That is a categorically different claim, and Daroom should read it as such.

Armstrong has also said publicly that Coinbase will "likely have more agents than human employees at some point soon," and the company has run internal AI agents modelled on co-founder Fred Ehrsam and former CTO Balaji Srinivasan to give employees strategic feedback.

## 2. How the workflow actually runs

Coinbase is the one case where the mandate was **enforced as a hard deadline with termination as the consequence**, so the mechanism is worth stating precisely. Armstrong's account, on Stripe co-founder John Collison's *Cheeky Pint* podcast, August 2025:

Coinbase bought enterprise licences for GitHub Copilot and Cursor covering every engineer. Leadership came back with a plan to reach 50% adoption over one or two quarters. Armstrong rejected it:

> "I said, 'You're telling me — why can't every engineer just onboard by the end of the week?' So I kind of went rogue. I posted in the all-in Slack channel… 'AI's important. We need you all to learn it and at least onboard. You don't have to use it every day yet until we do some training, but at least onboard by the end of the week. And if not, I'm hosting a meeting on Saturday with everybody who hasn't done it, and I'd like to meet with you to understand why.'"

> "I jumped on this call on Saturday and there were a couple people that had not done it. Some of them had a good reason because they were just getting back from some trip or something, and some of them didn't, and they got fired."

> "Some people really didn't like it, by the way, that heavy-handed approach, but I think it did set some clarity at least that we need to lean into this and learn about it."

Two things are frequently misreported about this. First, the requirement was to *onboard* — create an account and try the tool — not to use it daily; training was to follow. Second, the number fired was small ("a couple people"); Coinbase has never disclosed a figure.

Beyond the mandate, the recurring mechanism is **monthly "AI speedruns"**: a team or individual who has found an effective use of AI presents it to the rest of the company.

The 2026 restructuring is where a workflow starts to appear, and it is structural rather than procedural: flatten to five layers, eliminate pure management roles so every leader remains an individual contributor, and reorganise into cross-functional AI-native pods with experiments in one-person teams. Senior engineers are described as managing multiple agents rather than writing code line by line.

**As with the other two, this is a mandate and an org redesign, not a defined unit of work.** Coinbase has published no equivalent of an event-trigger, artifact, or acceptance criterion.

## 3. Tooling and architecture

Named tools are thin and mostly off-the-shelf:

- **GitHub Copilot** and **Cursor**, enterprise licences for every engineer (mid-2025).
- **Agent fleets** — "AI-native talent who can manage fleets of agents"; the specific orchestration layer has not been disclosed.
- **Internal advisory agents** modelled on Fred Ehrsam and Balaji Srinivasan, deployed to give employees strategic and creative feedback.
- **Trends** — an AI-generated news feature inside the Coinbase prediction-market app that surfaces news summaries alongside live market data. This is the system that produced the July 2026 failure described in section 6.
- **AI-assisted testing and vulnerability scanning**, per head of platform Rob Witoff: "We're using AI quite a bit to test and make sure the code we've written is working the way it should, there's no vulnerabilities, we're verifying the math."
- Consumer-facing: an AI adviser, AI-powered wallets, and agents that interact autonomously with blockchain applications.

Coinbase has **not** published an engineering guideline for LLM use in production systems, has not disclosed which models it uses, and did not respond to press requests to clarify how its AI-code percentage is measured.

## 4. Human gates and guardrails

The stated guardrails are **risk-tiered by code domain**, which is the genuinely good idea in this file. Witoff, July 2026:

> There is a "wide spectrum" in how AI is used. Core cryptography "mainly relies on human input"; internal prototyping is "effectively 100% automated"; core systems sit in between.

Armstrong's version, from his September 2025 post on X announcing the 40% figure:

> "Obviously it needs to be reviewed and understood, and not all areas of the business can use AI-generated code. But we should be using it responsibly as much as we possibly can."

The claimed standing controls: mandatory human review of AI-produced code, engineers retaining responsibility for oversight and deployment, and AI used as a *defensive* tool for vulnerability scanning and math verification. Armstrong argued on the May 2026 earnings call, by analogy to self-driving cars, that AI-enhanced code review could produce safer outcomes than purely human review, while human oversight remains a checkpoint.

**The gap is enforcement and disclosure.** There is no published policy document, no disclosed definition of what "reviewed" means at 95–100% AI-written code, and no security audit tying the claims to evidence. The July 2026 incident demonstrated that at least one production path — AI-generated push notifications to millions of users of a CFTC-regulated event-contract product — had **no verification layer and no human-in-the-loop gate at all** before broadcast.

Armstrong has separately rejected calls for an AI self-regulatory body (July 2026), arguing that existing fraud, tort and UDAP law is sufficient and that AI developers face commercial incentives to be safe.

## 5. What they measure, and reported results

**The headline metric Coinbase manages to is the percentage of code written by or with AI.** The timeline, all **company-reported**:

| Date | Claim | Source type |
| --- | --- | --- |
| 3 Sep 2025 | "~40% of daily code written at Coinbase is AI-generated. I want to get it to >50% by October." | Armstrong on X — primary |
| Feb 2026 | ~40% of code written with AI | company statement via press — secondary |
| Jul 2026 | "close to 100% of our code, probably somewhere between 95% and 100%, is written by or with LLMs today" — and "effectively, 100% of our employees are using AI on a daily basis" | Witoff to Cointelegraph — primary quote, secondary outlet |

These figures do not reconcile cleanly. Armstrong's 40% in September 2025 and the company's 40% in February 2026 imply five months of no progress against a stated October 2025 target of >50%. The definition also shifted: Armstrong said "AI-generated," Witoff said "written by *or with* LLMs," which is a much broader category that includes refactoring, testing, reviewing and boilerplate on human-authored code. Coinbase declined to clarify the methodology or scope. **No part of this has been independently verified, and it should not be treated as a productivity measurement.**

Restructuring figures (primary, SEC 8-K filed 5 May 2026): reduction of approximately **700 employees, ~14% of the global workforce** as of 1 May 2026; estimated **$50–60M** in restructuring expense, substantially all severance, recognised in Q2 2026. US severance: minimum 16 weeks' base pay plus two weeks per year of service, next equity vest, and six months of COBRA.

Qualitative productivity claims from Armstrong's memo (**company-reported, unquantified**): "Over the past year, I've watched engineers use AI to ship in days what used to take a team weeks. Non-technical teams are now shipping production code and many of our workflows are being automated."

Reported projections attributed to Witoff — current output equivalent to ~1,200 developers, scaling toward 100,000 developer-equivalents by 2030 — appear only in secondary crypto-media coverage, have no disclosed derivation, and should be treated as aspirational framing rather than a number.

**What is contested:** whether the layoffs were caused by AI productivity or by the crypto market cycle. Armstrong's memo names both explicitly, and the SEC filing gives the same dual rationale. But Coinbase cut 18% in 2022 and again in 2023 for purely cyclical reasons, Q1 2026 results were pressured by lower crypto prices, lower rates and lower staking rewards, and the announcement landed two days before the Q1 earnings release. The most defensible reading is that AI is a genuine change in the operating model *and* a convenient narrative for a cyclical cost reset, and that the public record does not let anyone separate the two.

## 6. What went wrong, and what they walked back

**Coinbase has walked back nothing.** Armstrong called his own approach "heavy-handed" but has consistently defended it — "it did set some clarity" — and has escalated rather than moderated the strategy every year since. This is the one company of the three where the aggressive posture survived contact with a public failure.

**The July 2026 hallucinated World Cup result.** On 5 July 2026, Coinbase's AI-generated *Trends* feature pushed a breaking-news alert to users claiming Norway had beaten Brazil 3–2 in a World Cup knockout match, with Erling Haaland scoring twice. The match had not started; it was under a weather delay, and **Coinbase's own prediction-market page correctly showed it as delayed at the same moment**. The alert went out at approximately 10:26 a.m. ET for a match that kicked off at 4 p.m.

This matters more than a typical hallucination story because the alert sat inside a product where users hold tradable positions on the outcome, offered through Kalshi by Coinbase Financial Markets, a CFTC-registered futures commission merchant. Critics called it "dangerous and irresponsible."

Armstrong responded publicly within hours: "Taking a look with the team – thanks for reporting it." Head of consumer and business products Max Branzburg said afterwards: "We fixed the incorrect story and made some updates to avoid these types of inaccuracies in the future. It's awesome to see the power of AI-enabled 24/7 insights for trading, but obviously still need to tune it to address these types of issues." He then added: "And hey—it turns out Norway did win and Haaland did score 2 goals, so maybe the AI knew something we didn't!" — a remark widely read as unserious given the circumstances.

**Coinbase has published no postmortem.** It has not disclosed which system generated the alert, how many users received it, whether anyone traded on it, or what control was added. This is the most damaging fact in this file: a regulated financial platform shipped an unverified model output to millions of users as fact and declined to explain the failure.

Related, smaller: in March 2026 Armstrong acknowledged a targeting bug that pushed unwanted prediction-market prompts to users' lock screens during March Madness, defending the general approach as preferable to being "too paternalistic, and anti free market."

**Employee and external pushback.** Armstrong acknowledges internal dissent over the firings — "some people really didn't like it" — but Coinbase has disclosed no attrition or morale data, and no organised internal opposition has been reported. External criticism has focused on two arguments: that mandating tool adoption under threat of termination produces compliance rather than capability, and that scaling AI-written code from 40% to near-100% in five months inside regulated financial infrastructure is a risk that has not been stress-tested. Neither argument has been answered with data by Coinbase.

## 7. Relevance to Daroom

**Copy this:** The **risk-tiered spectrum for where AI is allowed**. This is the single best idea in the file and it is directly portable. Coinbase does not have one AI policy; it has three postures — prototyping is fully automated, core systems are mixed, cryptography is human-led — and the tier is chosen by blast radius, not by convenience. Daroom should write the same table for itself: internal documents and ticket drafts at one end, anything touching medicine data, pricing, or patient-facing text at the other, with the tier fixed in advance rather than argued case by case. Also copy the idea of pointing AI at *verification*, not just generation. Witoff's description of using AI to check for vulnerabilities and verify math is a use of agents that lowers risk instead of raising it, and it fits Daroom's Verification stage naturally. Finally, copy the honesty of Armstrong's caveat — "not all areas of the business can use AI-generated code" — stated publicly, in the same breath as the ambitious target.

**Do not copy this:** Everything about the enforcement mechanism. Firing people for not creating a tool account in five days is not a governance design; it is a loyalty test, and Armstrong's own defence of it — that it "set some clarity" — is an argument about signalling, not about capability. At Daroom's size this would be catastrophic and unnecessary: coding agents are already in daily use, so the adoption problem the mandate was meant to solve does not exist. Do not copy the headline metric either. "Percentage of code written by AI" is a textbook Daroom anti-metric — it counts activity, is trivially gameable, was redefined mid-stream from "AI-generated" to "by or with LLMs," and tells you nothing about whether the code was correct. Coinbase's own numbers demonstrate the failure mode: the figure went from 40% to 95–100% in five months and the company cannot say what it means. And do not copy "rebuilding Coinbase as an intelligence, with humans around the edge aligning it." That is the explicit inverse of Daroom's design, where humans own the Insight → Decision transition and agents serve the process.

**Validates in our blueprint:** Powerfully, and mostly by counterexample. The July 2026 incident is the strongest available external justification for Daroom's healthcare constraint that **no agent output reaches a user in phase one**. Coinbase built a pipeline where a model's output became a push notification to millions of users of a regulated financial product with no retrieval check against an authoritative feed and no human gate — and its own systems simultaneously held the correct information. The failure was not model quality; it was a missing gate. Daroom's single human gate in delivery, and the rule that a unit of AI work must be *reviewable*, are precisely the controls that would have prevented it. The incident also validates the anti-metrics: Coinbase optimised hard for a coverage number and shipped a product with no verification layer, which is what happens when the metric measures throughput instead of acceptance. And Coinbase's own risk-tiering validates Daroom's phase-one scoping instinct — even the most aggressive company in this set carves out a domain where humans stay in front.

**Contradicts or challenges our blueprint:** The serious challenge is **speed of organisational change**. Coinbase went from a mandate to a flattened five-layer org with one-person pods in under a year, and Armstrong's central claim is that the biggest risk is not acting. Daroom's blueprint is deliberately slow — phase 0 with no agents at all, a narrow intake wedge, a 50% acceptance floor before expanding — and promises only 3 weeks to roughly 2–2.5 weeks on cycle time. Against Coinbase's "ship in days what took a team weeks," that target looks unambitious. Daroom should be able to defend it, and the defence is real: Coinbase operates in a domain where a bad output costs money, Daroom in one where a bad output can cost health, and Coinbase has not published anything that would let an outsider verify its speed claims. But "we are being careful" is only a good answer if the carefulness is producing measured evidence, which is exactly what the acceptance-rate floor is for. Keep it, and hold to it.

A second challenge worth sitting with: Coinbase's mandate worked in the narrow sense that it produced near-universal adoption in a week where leadership had forecast two quarters. Daroom's evidence-gated approach has no equivalent forcing function. If phase one shows a 65% acceptance rate — above the floor, below the expansion threshold — there is nothing in the blueprint that says who decides to push harder versus wait, or how long the waiting is allowed to last. Coinbase's answer was a CEO in a Slack channel on a Friday. Daroom needs a better answer than that, but it does need one.

## Sources

1. "Building a leaner and faster Coinbase," Brian Armstrong, Coinbase blog, 5 May 2026 (full restructuring memo) — https://www.coinbase.com/en-gb/blog/building-a-leaner-and-faster-coinbase — **primary**
2. Coinbase Global, Inc. Form 8-K, filed 5 May 2026 (restructuring plan, ~700 employees, ~14%, $50–60M expense) — https://www.sec.gov/Archives/edgar/data/1679788/000167978826000049/coin-20260505.htm — **primary**
3. Brian Armstrong on X, 3 September 2025: "~40% of daily code written at Coinbase is AI-generated. I want to get it to >50% by October." — https://decrypt.co/338072/brian-armstrong-wants-half-of-coinbase-code-to-be-ai-written-by-october — primary quote, secondary outlet
4. *Cheeky Pint* podcast with John Collison, August 2025 (Armstrong's account of the mandate and firings) — https://www.youtube.com/watch?v=JeVny5KHj4g — **primary**
5. Transcript excerpt of the *Cheeky Pint* exchange — https://www.cio.com/article/4050185/fire-any-developer-who-doesnt-use-ai-why-coinbase-ceos-tough-message.html — secondary (verbatim transcript)
6. "Coinbase CEO explains why he fired engineers who didn't try AI immediately," TechCrunch, 22 August 2025 — https://techcrunch.com/2025/08/22/coinbase-ceo-explains-why-he-fired-engineers-who-didnt-try-ai-immediately/ — secondary
7. "Over 95% of Coinbase's code is now written with help of AI," Cointelegraph, 14 July 2026 (Witoff interview: 95–100%, risk spectrum, cryptography human-led) — https://cointelegraph.com/news/over-95-of-coinbases-code-is-now-written-with-ai — secondary (contains primary quotes)
8. "Coinbase AI draws backlash after erroneously publishing World Cup result before kickoff," CoinDesk, 6 July 2026 — https://www.coindesk.com/business/2026/07/06/coinbase-ai-draws-backlash-after-pushing-world-cup-result-before-kickoff — secondary
9. "Coinbase's AI System Hallucinated a World Cup Result Before the Match Even Started," Decrypt, 6 July 2026 — https://decrypt.co/372824/coinbase-ai-hallucinated-world-cup-result-before-match — secondary
10. "Coinbase World Cup error shows prediction markets still have a proof problem," CryptoSlate, 6 July 2026 (analysis of the missing verification gate; notes absence of a postmortem) — https://cryptoslate.com/coinbase-false-world-cup-alert-exposes-the-proof-gap-in-prediction-markets/ — secondary (analysis)
11. "Coinbase cuts headcount by 14% citing AI acceleration," CNBC, 5 May 2026 — https://www.cnbc.com/2026/05/05/coinbase-cuts-headcount-by-14percent-citing-ai-acceleration-the-shares-are-gaining.html — secondary
12. "Coinbase Cuts 14% of Staff Amid Crypto 'Down Market,' AI Adoption," Decrypt, 5 May 2026 (severance terms, internal Ehrsam/Srinivasan agents, "more agents than human employees") — https://decrypt.co/366765/coinbase-cuts-14-of-staff-amid-crypto-down-market-ai-adoption-ceo — secondary
13. "Coinbase CEO Brian Armstrong says AI will enhance software security," CryptoBriefing, 30 June 2026 (May 2026 earnings call, self-driving car analogy) — https://cryptobriefing.com/coinbase-armstrong-ai-software-security/ — secondary
14. "Coinbase CEO Rejects AI Self-Regulatory Body," GFdaily, 19 July 2026 — https://gfdaily.com/crypto/en-coinbase-ceo-rejects-ai-self-regulatory-body-as-exchange-reveals-95percent-of-code-now-ai-written-mrrwt5g8 — secondary (lower-confidence outlet; used only for the SRO position)
