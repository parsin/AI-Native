# Duolingo

*Consumer language-learning app, now expanding into chess, music and maths · researched September 2026*

## Snapshot

| | |
| --- | --- |
| Sector | Consumer edtech / mobile subscription |
| Scale | 58.7M daily active users and 12.7M paid subscribers as of Q2 2026; FY2026 revenue guided to ~$1.21B; has never conducted a layoff of full-time employees |
| AI-native posture since | All-hands email published on Duolingo's LinkedIn, 28 April 2025. AI in the content pipeline predates it — ~10% of contractors were cut in January 2024 after AI entered the translation pipeline. |
| Evidence quality | **Strong, and unusually so.** The memo was published by the company itself, fact-checked by Snopes, and the CEO has since discussed it on the record at least four times (LinkedIn, the *New York Times*, the *Silicon Valley Girl* podcast, *Fast Company*) including admitting specific mistakes. Financials are SEC-filed. The weak link is causation: nobody has isolated the backlash's effect on the business from a simultaneous, deliberate strategy change. |

## 1. What "AI-native" means to them

Von Ahn's framing is an **analogy to a platform shift**, and the memo is explicit that it is a mandate to rebuild rather than to adopt a tool:

> "I've said this in Q&As and many meetings, but I want to make it official: Duolingo is going to be AI-first… In 2012, we bet on mobile… We're making a similar call now, and this time the platform shift is AI."

> "Being AI-first means we will need to rethink much of how we work. Making minor tweaks to systems designed for humans won't get us there. In many cases, we'll need to start from scratch."

The most-quoted and most-consequential sentence is the explicit trade of quality for speed:

> "We're not going to rebuild everything overnight, and some things—like getting AI to understand our codebase—will take time. However, we can't wait until the technology is 100% perfect. We'd rather move with urgency and take occasional small hits on quality than move slowly and miss the moment."

The mission justification is real and worth taking seriously: content volume is Duolingo's binding constraint. "To teach well, we need to create a massive amount of content, and doing that manually doesn't scale… Without AI, it would take us decades to scale our content to more learners."

By 2026 the framing had narrowed into an internal rule von Ahn calls **"the golden rule of AI usage"**: "you have to use AI for the benefit of our learners… Sometimes when we use AI, we're able to save costs, but that is not the goal of our usage of AI. That is an okay thing, but it is not the primary goal."

## 2. How the workflow actually runs

**This is a cultural mandate expressed as five HR and budgeting constraints, not a workflow.** Von Ahn called them "constructive constraints," and the memo lists them verbatim:

> - "We'll gradually stop using contractors to do work that AI can handle
> - AI use will be part of what we look for in hiring
> - AI use will be part of what we evaluate in performance reviews
> - Headcount will only be given if a team cannot automate more of their work
> - Most functions will have specific initiatives to fundamentally change how they work"

Note what these are: three are personnel-policy levers, one is a budget gate, and the fifth delegates the actual redesign to each function. The memo does not specify a single work stage, artifact, or review step. The rollout was deliberately gradual — "we're not going to rebuild everything overnight."

The one genuinely operational practice that emerged is **"FrAIdays"** — a weekly block where teams experiment with getting more efficient using AI. Von Ahn also described workshops, advisory councils, and dedicated experimentation time, introduced in May 2025 as part of the response to the backlash.

Where AI actually sits in the product pipeline: content generation at scale, conversational practice (Video Call), and code. Human learning experts direct and review the content — a company spokesperson stated that "all AI content is created under the direction and guidance of our learning experts" and that output is checked against the CEFR proficiency standard.

The experimentation engine, called **The Green Machine**, is not an AI system but a product-experiment pipeline — "we test hundreds of product changes, measure their impact and double down on what works." It is the mechanism by which everything else gets validated, and it predates the AI-first memo.

## 3. Tooling and architecture

Duolingo has disclosed less named tooling than Shopify or Coinbase. What is on the record:

- **Video Call** — the flagship conversational-practice feature, explicitly described as impossible to build before LLMs. Rolled out to new Super subscribers and being extended to existing ones through 2026.
- **Explain My Answer** — built on GPT-4, moved out from behind the paywall in 2026 as part of the engagement-first strategy.
- **An AI content-generation pipeline** replacing what von Ahn called "a slow, manual content creation process."
- **Open-source models.** CFO Gillian Munson said on the Q2 2026 call that Duolingo is shifting workloads to open-source models "for features that do not require its most advanced systems," which materially improved gross margin. Von Ahn: open-source options are "maybe 3 to 6 months" behind frontier labs, "and for a lot of applications, you don't need" the frontier.
- **Regional model constraint.** In China — now Duolingo's second-largest market by DAU and expected to become the largest within a year or two — "we simply cannot use the U.S. AI models. We have to use local models. That's by law."

## 4. Human gates and guardrails

Stronger than the memo implies, and strengthened over time in response to observed failure.

- **Learning experts direct and review all published AI content**, measured against CEFR. This is the standing human gate.
- **A quality floor that overrides the speed preference.** This is the most important 2026 revision. Von Ahn: "we're trying to use AI as much as possible, but we really don't want to decrease quality. For some things, AI is quite ready to do high-quality stuff. For some things it's just not… we're not going to decrease quality just for the sake of using AI." Read against the original memo's "occasional small hits on quality," this is a reversal of the stated trade.
- **Domains explicitly held back from AI.** Art and design: "we hire a lot of artists and designers and our app is very high craft on design… We're just not seeing AI get to the level of creativity or the level of polish that our top people have by any means."
- **Decision authority stays human.** Company statement, 2026: "Our teams' work depends on human judgment, expertise, and creativity. AI tools assist with that work; they don't make decisions or replace the people building Duolingo."

Von Ahn's diagnosis of *why* the gate is needed is the single most useful sentence in this file for anyone designing agentic workflows:

> "One of the biggest problems I think with AI is that it demos really well… it can write a story, and if you see one story, you probably [saw] a really good story… But in our case, we may need to write 1,000 different stories for people to learn a language. Then you'll find that, I don't know, 20% of the things were just pure slop. Whenever we scale a lot of things with AI, we have to really be careful that slop doesn't get through."

## 5. What they measure, and reported results

Company-reported, from the SEC-filed Q2 2026 shareholder letter (primary):

| Metric | Q2 2025 | Q2 2026 |
| --- | --- | --- |
| Daily active users | 47.7M | 58.7M (+23%) |
| Paid subscribers | 10.9M | 12.7M (+17%) |
| Revenue | $252.3M | $298.5M (+18%) |
| Total bookings | $268.0M | $289.1M (+8%) |
| Gross margin | 72.4% | 72.6% |
| Net income | $44.8M | $33.2M (−26%) |
| Adjusted EBITDA margin | 31.2% | 25.9% |

The control metric Duolingo actually manages to is **Current User Retention Rate (CURR)** — the share of engaged daily users who return the next day. It hit an all-time high of **84%** in Q2 2026, up about one point year over year. Von Ahn's reasoning is compounding: "tiny changes to CURR end up implying pretty large changes in daily active users over time."

AI-attributed results, all **company-reported**:

- Gross margin came in at 72.6% against a 71.0% expectation, attributed to "our measured pace of AI-powered feature expansion (such as Video Call), as well as AI cost efficiencies."
- Full-year adjusted EBITDA margin guidance *raised* from 25% to ~26.5%, with Munson attributing the increase specifically to AI cost savings from the open-source migration.
- Full-year 2026 guidance: revenue ~$1,207M (+16.3%), bookings ~$1,285M (+10.9%), free cash flow above $375M.

Independently verified: Snopes fact-checked the AI-first memo and rated the claim "broadly true," confirming the LinkedIn post as authentic.

**Not verified by anyone:** the claim that AI-first made Duolingo more productive. There is no published productivity figure, no content-throughput number, and no before/after comparison.

## 6. What went wrong, and what they walked back

Duolingo is the most instructive of the three because the walk-backs are specific, dated, and explained by the CEO in his own words.

**The backlash (April–June 2025).** Users piled onto Duolingo's TikTok and Instagram accounts — on one video of a baby owl plushie, the top comment read "mama may I have real people running the company." The *Financial Times* collected cancellation notices: "Cancelling my account NOW," "Well, there goes my 1,098 day streak." The company put von Ahn into its own TikTok to explain the strategy.

**Walk-back 1 — May 2025, the framing.** On LinkedIn: "One of the most important things leaders can do is provide clarity. When I released my AI memo a few weeks ago, I didn't do that well." And: "To be clear: I do not see AI as replacing what our employees do (we are in fact continuing to hire at the same speed as before)."

**Walk-back 2 — August 2025, the scope.** To the *New York Times*: "This was on me. I did not give enough context. We've never laid off any full-time employees. We don't plan to." He reframed the contractor change as routine: "From the beginning, we've had contractors that we use for temporary tasks, and our contractor force has gone up and down depending on needs." Critics reasonably note this sits awkwardly against the memo's own framing of the contractor reduction as a strategic AI decision, and against the January 2024 cut of ~10% of contractors that the company itself attributed partly to AI.

**Walk-back 3 — April 2026, the actual policy.** This is the substantive one. On the *Silicon Valley Girl* podcast, von Ahn confirmed AI usage had been removed from performance reviews entirely:

> "We found that people… were kind of asking, do you just want us to use AI for AI's sake? And at the end, we backtrack, and we said, no. Look, the most important thing in your performance is that you are doing whatever your job is as well as possible. A lot of times AI can help you with that. But if it can't, I'm not going to force you to do that… It felt like rather than being held accountable for the actual outcome, we're trying to just push something that in some cases did not fit."

The other four constructive constraints remain in force. This is a targeted retraction of one instrument, not of the strategy.

**Walk-back 4 — May 2026, the quality trade.** In *Fast Company*, von Ahn retracted the "small hits on quality" posture, described the 20% slop rate at scale, and conceded AI is not at the required level for the app's art and design.

**What is contested.** Whether any of this damaged the business. Duolingo's stock fell roughly 82% from its peak by early 2026 and dropped double digits after several 2026 earnings prints. Some coverage links this to the AI backlash. Von Ahn's account, given voluntarily and against his own interest, is different and more credible: the company made a deliberate decision to slow monetization in favour of DAU growth, targeting 100M DAUs by 2028, and "we knew, when we made this decision, we talked to our finance team, everybody agreed, this is going to decrease our stock price." The operating metrics support him — DAU growth *accelerated* to 23% and retention hit an all-time high in the same period. The honest reading is that the backlash was a real reputational event with no demonstrated effect on users or revenue, and that the stock decline has a better-documented cause.

**What is not contested:** he took reputational damage he did not need to take. His own summary was that one of his "big slip-ups was being open about it," even though "every tech company is doing similar things."

## 7. Relevance to Daroom

**Copy this:** The golden rule — "you have to use AI for the benefit of our learners" — is the best single governance sentence any of these three companies produced, because it makes the *beneficiary* the test rather than the tool. Daroom's equivalent would be a rule that every agentic workflow must be justified by patient or merchant outcome, with cost savings explicitly demoted to an acceptable side effect. Von Ahn's reasoning for demoting cost is worth copying verbatim: "we're going to use AI to save $10 million… that's just not all that motivating." Also copy the **demo-versus-scale insight**. Duolingo learned that a single AI output looks excellent and 1,000 outputs contain roughly 20% slop. This is the strongest external argument for Daroom's first-pass acceptance rate metric: it measures the distribution, not the demo, and it is exactly the instrument that would have caught Duolingo's slop problem before it shipped. Finally, copy the open-source cost discipline — "for a lot of applications, you don't need" frontier models — which is a live concern for an Iranian startup with constrained access to US model providers.

**Do not copy this:** "We'd rather move with urgency and take occasional small hits on quality than move slowly and miss the moment." Duolingo could afford to be wrong about a Spanish lesson and still retracted the posture within a year. Daroom cannot be wrong about medicine. This sentence is the single clearest thing in this research that Daroom should explicitly write into its blueprint as a rejected principle. Do not copy the AI-usage performance review either; Duolingo ran the experiment Daroom was never going to run and reported the result. And do not copy the sequencing — memo first, workshops and advisory councils and experimentation time bolted on a month later under pressure. The support structures should exist before the expectation is set.

**Validates in our blueprint:** Three things, firmly. First, the anti-metrics. Daroom's decision to explicitly *not* count AI tools adopted or agent runs is validated by a named company that measured something adjacent, watched employees game it, and killed the metric with the CEO saying on the record that outcome accountability is the right frame. Second, the permanently human Insight → Decision transition. Duolingo's 2026 position — "AI tools assist with that work; they don't make decisions" — converged on the same line after a year of running the aggressive version. Third, the healthcare constraint on user-facing output. Duolingo's own quality gate (learning experts direct and review all published content, checked against CEFR) is the analogue, and it is the reason the AI-first push produced a margin story rather than a safety story.

**Contradicts or challenges our blueprint:** The real challenge is about **breadth versus depth of the mandate**. Duolingo's strategy was genuinely company-wide across content, engineering, art, hiring, and budgeting, and the business result over the following 16 months was good: DAU growth accelerated, retention hit an all-time high, and AI cost efficiencies raised the margin guidance. The backlash cost reputation, not customers. Daroom's narrow scoping is defensible on healthcare grounds, but it should not claim the backlash cases prove narrow is better — they do not. What they prove is that the *communication* of a broad mandate is where the damage happens, and that HR-policy instruments are the wrong lever.

A sharper challenge: Duolingo's "constructive constraints" were all constraints on *people*, and Daroom's blueprint is almost entirely constraints on *work* — gates, artifacts, acceptance rates, stage transitions. Duolingo's experience suggests this is the better choice, but it also exposes a gap. Duolingo's five constraints, whatever their flaws, answered the question "what changes for me on Monday?" for every employee in the company. Daroom's phase one answers that question for the tech team's intake and for the CTO, and for nobody else. If the ambition is genuinely company-wide, something has to eventually tell the rest of the company what changes — and the lesson from Duolingo is that when that something arrives, it should be a workflow with a human gate, not a line in a performance review.

## Sources

1. Luis von Ahn all-hands email, published on Duolingo's LinkedIn, 28 April 2025 — https://www.linkedin.com/posts/duolingo_below-is-an-all-hands-email-from-our-activity-7322560534824865792-l9vh — **primary**
2. "Duolingo said it would become 'AI-first' and that it plans to replace contractors," Snopes, 6 May 2025 (fact-check confirming authenticity, full memo text) — https://www.snopes.com/fact-check/duolingo-ai-first/ — secondary (verification of a primary source)
3. Luis von Ahn LinkedIn clarification, 22 May 2025 — https://www.linkedin.com/feed/update/urn:li:activity:7331386411670982658/ — **primary**
4. "Duolingo's CEO admits where he got AI wrong," *Fast Company*, 13 May 2026 (golden rule, slop at scale, art/design limits, removal of AI from performance reviews) — https://www.fastcompany.com/91541042/duolingos-ceo-admits-where-he-got-ai-wrong — **primary** (on-record CEO interview)
5. *Silicon Valley Girl* podcast with Luis von Ahn, 10 April 2026 (performance-review backtrack, stock decision) — https://marinamogilko.co/episode/GDeEATJcbJo/ — **primary** (on-record CEO interview)
6. Duolingo Q2 FY2026 shareholder letter, 5 August 2026 — https://investors.duolingo.com/static-files/3c8277ee-bc94-4f5d-9b77-0db3e46f88b8 — **primary**
7. Duolingo Q2 2026 earnings call transcript (open-source model shift, China model constraint, CURR) — https://stockanalysis.com/stocks/duol/transcripts/660304-q2-2026/ — primary (transcript of company statements)
8. "Duolingo CEO admits his controversial AI memo 'did not give enough context'," *Fortune*, 18 August 2025 (reporting the *New York Times* interview) — https://fortune.com/2025/08/18/duolingo-ceo-admits-controversial-ai-memo-did-not-give-enough-context-insists-company-never-laid-off-full-time-employees/ — secondary
9. "Duolingo CEO walks back AI-first comments," *Fortune*, 24 May 2025 (user backlash, cancellations, spokesperson statement on CEFR review) — https://fortune.com/2025/05/24/duolingo-ai-first-employees-ceo-luis-von-ahn/ — secondary
10. "Why Duolingo's Founder is Doing Damage Control After AI Announcement," *Inc.*, 9 June 2025 — https://www.inc.com/kit-eaton/why-duolingos-founder-is-doing-damage-control-after-ai-announcement/91199921 — secondary
11. "Should promotion depend on how workers use AI?", BBC, 8 September 2026 — https://www.bbc.com/news/articles/c1j1896e973o — secondary
12. "Duolingo stops evaluating workers based on how much AI they use," TechSpot, 15 April 2026 — https://www.techspot.com/news/112080-duolingo-stops-evaluating-workers-based-how-much-ai.html — secondary
