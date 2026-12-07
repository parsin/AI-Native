# Zapier

*No-code automation platform that connects thousands of SaaS apps, and the most publicly documented example of an AI-fluency-as-hiring-bar model · researched September 2026*

## Snapshot

| | |
| --- | --- |
| Sector | Workflow automation / integration SaaS (private, all-remote) |
| Scale | ~800 employees and "several hundred million in ARR" (CEO Wade Foster, Madrona interview, Mar 2026); ~$5B valuation raised on just over $1M of funding (secondary reports); platform-side scale is 3.7M companies and 2B+ monthly tasks (Zapier's own AutomationBench page) |
| AI-native posture since | March 2023 — a company-wide "Code Red" the week GPT-4 launched, followed by a week-long full-company hackathon |
| Evidence quality | **Moderate.** The people-and-enablement side is genuinely well documented: Zapier open-sourced both versions of its AI Fluency Rubric and its CEO and Chief People & AI Transformation Officer have given detailed, unusually candid interviews. But almost every outcome number is a self-reported survey figure with no published methodology, engineering internals are described only in podcast anecdotes, and Zapier sells AI automation — so its adoption claims double as product marketing. Nothing here is independently verified |

## 1. What "AI-native" means to them

Zapier draws a hard line between **adoption** and **transformation**, and treats confusing the two as the main reason AI programmes stall. Brandon Sammut (Chief People & AI Transformation Officer): adoption is "growing fluency and use cases for individual productivity gains… more grassroots, more at the individual level" and yields 20–40% marginal improvements. Transformation targets "not so much in the marginals of 20, 30, 40%, about 3x, 5x, 10x" and requires "more sophisticated builds, more change management, and also just more time and energy" — including redesigning the staffing model and the job descriptions.

The second defining idea is **fluency as a durable skill rather than tool proficiency**. Sammut: "we stopped optimizing for specific models and tools, and started optimizing for our team's overall AI fluency… Models come and go. Fluency compounds." Tracy St.Dic (Global Head of Talent) reduces the hiring question to "how do people learn hard things fast?"

The third is **the closed loop**. Foster distinguishes open-loop automation (generating lists, drafts, summaries a human must then act on) from closed-loop automation that "assigns tasks, tracks them, executes them, and circles back with results." His stated recommendation is to build daily *recap* workflows that attempt the action items, not daily *brief* summaries that enumerate them.

The fourth, and most relevant to Daroom, is **agent-for-discovery, deterministic-for-production**: prototype a workflow with a probabilistic agent to find the right shape, then compile the working parts into deterministic automations — Zaps or code — "that are cheaper, faster, and don't hallucinate."

## 2. How the workflow actually runs

**The enablement engine is hackathons, not training.** Zapier stopped all work for a week in March 2023. Design details that reportedly made it work: participants submitted in advance a frustration or opportunity from their own daily work; people were grouped in twos and threes around emergent themes; each group was paired with a **power user**, sometimes borrowed from another department; groups built for "scarcely 90 minutes" and then demoed. Repeated every four to six months since. Foster: "If you do only one thing, run regular hackathons."

**Learning is embedded in existing rituals rather than run as a programme.** Sammut is explicit that this replaced a curriculum: "We don't have a formal AI curriculum at Zapier. Instead, we integrate AI learning and experimentation into as many of Zapier's existing practices as possible — hack weeks became AI hack weeks, onboarding became an AI fluency onramp, peer-to-peer Q&A channels with assigned AI power users became the support layer."

**The fluency rubric runs at four points in hiring.** Application (including a submitted artifact — a workflow they built, sometimes with screenshots or video), initial screen (human or AI interviewer), a live role-specific skills test, and the executive interview. The redesign deliberately observes iteration in real time: "A rough result with strong reasoning and real iteration is a better signal than a polished one with no visible process behind it."

**Ownership is named, not committee-based.** One accountable executive (Sammut), plus cross-functional "AI Transformation Pods" embedded in core parts of the org, each staffed with four defined roles: AI Transformation Manager, AI Fluency Champion, AI Builder, AI Innovation Lead. Each high-impact workflow gets both a **business owner** (accountable for the outcome) and a **technical owner** (accountable for the system, prompts, and data).

**The "rule of three."** If a team does something manually three times, they automate it the fourth time — or they defend why it cannot or should not be automated. Stated purpose: make automation expected rather than aspirational.

**Engineering specifically.** Foster describes the sequence Daroom is about to walk into: "we're generating a lot of code right now, which is great, but now the bottleneck is code review. And so we have to go reinvent our entire code review process so that an agent is actually doing all the code review… And that requires you to rebuild the entire system from the ground up. And it's not just one engineer that can show up and generate more code. It's like your whole engineering org has to say, we're going to go do this a little bit differently."

## 3. Tooling and architecture

- **Deliberate tool promiscuity, then consolidation.** Early strategy was to "buy technology from all the labs" and cross-pollinate learnings. That reversed: "consolidating into a small number of core platforms is essential, rather than accumulating ten-plus point solutions. We now track usage, reliability, and ROI for each tool and actively sunset those that do not integrate."
- **"Zapier on Zapier."** Internal work automated on their own platform: brief generators, PRD drafts, internal reporting. The People team built onboarding, feedback-coaching, goal-setting, and pulse-survey-analysis tools "without writing a line of code."
- **A "company brain," launched ~March 2026.** A shared repository of context (strategy, values, ICPs, team charters, OKRs), connections to Slack/Granola/Jira/CRM, and a governance layer defining permissions and audit. Stated purpose: move from individual AI acceleration, "where each person develops their own workflow and the knowledge dies with them," to company-wide acceleration where any skill one person builds is immediately available to everyone. Foster's own framing is that remote-first companies are advantaged here because they already write decisions down.
- **Granular permissions as the governance primitive.** Foster's stated concern: a broad instruction like "never send emails" "might be followed 999 times and violated on the thousandth." So the agent is granted read-Gmail and draft-email permissions while being *technically* prevented from sending — "probabilistic AI behaviour constrained by deterministic permission structures." The shared context layer is also scanned automatically for PII additions, which are rejected or flagged for review.
- **A personal "how to work with me" document** that trains his agent to be direct and non-sycophantic. Reported test: asked to rebuild Zapier's pricing based on one customer complaint, the agent refused for insufficient evidence.
- **AutomationBench**, Zapier's own open benchmark: 47 tools across six business functions, end-state deterministic grading with no partial credit and no LLM-as-judge, public task set plus a harder held-out private set used for the official leaderboard.

## 4. Human gates and guardrails

- **"With AI, you can delegate the work, but not the accountability."** This is the load-bearing sentence. Accountability was added in 2026 as the explicit fourth component of the fluency rubric, defined as: define what "good" looks like before starting, evaluate outputs critically, catch what's wrong before it ships, own the outcomes.
- **The 90% rule.** Design workflows that get 90% of the way and insert the human at the last mile. Their renewal agent pulls usage trends, Gong transcripts, and Zendesk tickets and produces upsell recommendations — Foster calls the output "prompts for humans" — but the decision and the customer contact stay human.
- **Guardrails were published before capability, on purpose.** Sammut: "Publish your guardrails early. Without clear boundaries, people will constrain themselves further than necessary. This limits creativity. The first thing we did after our Code Red was to develop AI use guidelines. This unlocked more experimentation, not less." Legal and Security shipped these within days of the memo, alongside enterprise LLM licences for 100% of the company.
- **The "Rude FAQ," and honest answers on job security.** When writing a major internal communication, the team deliberately drafts the harshest questions employees might ask and answers them head-on. Asked whether recruiters will exist in two years, Sammut's actual answer was "I don't know" — his position being that false certainty erodes the trust the whole transformation depends on.
- **Managers are gated too.** From the 2026 rubric: "A manager who is personally fluent but whose team is still doing things the old way doesn't meet our bar."

## 5. What they measure, and reported results

**Adoption — company-reported, from internal engagement surveys; no methodology published:**
- Pre-hackathon: ~10–11% of employees using AI with any regularity. **After one week: over 50%.** Foster: "That was easily the singular most important thing that lurched the company ahead."
- Late 2023 (six months post-Code-Red): **63%**. End of 2024: **77%**. Late 2025 through Jan 2026: **97%** weekly.
- The March 2026 hiring post claims "**100% adoption**." Note the inconsistency with 97% — the two figures are published weeks apart with no reconciliation, which is a reason to treat all of them as directional.
- Only ~**40%** of the company welcomed the original Code Red; for the other 60% "it felt too soon and pretty alarmist."

**Support team redesign — the clearest transformation claim; company-reported via interview, not a published study:**
- Public commitment: cut average handle time in half over 12 months while holding or improving CSAT. The internal tool ("Sidekick," a ticket summarizer) reportedly "slashed average handle time in half."
- Unexpected second-order result: employee engagement scores rose "20 or 30 points on a scale of 100" during the re-engineering.
- Staffing model and role cards were rewritten, not just the process.
- Distribution matters: on the ~80-person support team, only **two to five** people needed to reach "transformative"; the rest needed to be adoptive enough to execute the redesign.

**Agents and hiring — company-reported and vendor marketing:**
- "More agents than employees" against ~800 employees. An Anthropic-side case study claims **800+ internal AI agents**, **89% adoption** of Claude Enterprise ("the highest adoption rate in company history"), and **10x YoY** growth in usage — vendor marketing, treat with caution.
- "Transformative" is rare in candidates: St.Dic, "less than 5%, for sure."
- Onboarding reportedly reduced to roughly **two weeks** versus an industry norm of 30–90 days (self-reported in an interview with the lead of Zapier's AI Agents transformation).
- Hiring is slowing rather than headcount falling: "We're not hiring as quickly because we're getting more leverage from the team we have." Separately, Foster: "we are doubling down and hiring even more people because we want to boost our productivity by using AI." These two statements are in tension and neither is quantified.

**Engineering — company-reported anecdote only, no measurement method published:**
- After redesigning code review so that agents handle the bulk of it, "time-to-ship dropped from days to minutes." **This is the single most important number in this file for Daroom and it is also the least substantiated one** — a CEO sentence in a VC fireside chat, with no definition of time-to-ship, no baseline, and no sample.

**AutomationBench — primary, Zapier-published, and the most credible number here because the grading is deterministic:**
- Earlier in 2026 the best model scored **18.1%** on the private task set. The leaderboard read during this research (v1.0.6) shows the top model at **41.4%**, with a public-set best of ~50%. Foster's operating conclusion holds either way: even the leader fails most end-to-end business workflows, so hybrid deterministic-plus-agent designs beat turning a model loose.

**One honest internal experiment:** Zapier tested a "WadeBot" trained on the CEO's past communications against real messages. **41% of employees couldn't tell the difference** — and messages *believed* to be AI-generated were rated less helpful even when they weren't.

## 6. What went wrong, and what they walked back

Zapier's leadership is unusually forthcoming here, which is most of this section's value.

**They ran their first-ever layoff, nine months after Code Red.** Not for cash-flow reasons. Sammut: "we were just off kilter in terms of the talent we had in the organization relative to the talent that we believed we needed moving forward." Separately reported: during the messy exploration phase, "some people chose to leave; others were asked to leave when it became clear they preferred the old way of working."

**The layoff damaged the exact culture the strategy depended on.** Sammut: after the 2023 restructuring, engagement metrics around *feeling safe to experiment* dropped and **took nine months to recover**. His conclusion: "You have to be really thoughtful about the knock-on effect of big changes or big events in the company that can impair some of the cultural ingredients for AI transformation." This is the most useful admission in either of these two files — the fastest way to kill an AI transformation is a change that makes experimentation feel unsafe.

**They over-engineered, and reversed.** Sammut: "my team and the company reflexively believed that the most valuable AI use cases would be technically sophisticated. This led to over-engineering. In reality, some of our highest-impact work has been fairly straightforward… If I could go back, I would tell myself to start with the simplest build that solves a real human pain point. Don't confuse technical complexity with business value."

**They abandoned the formal-curriculum model outright.** "For years, the standard playbook in People/L&D has been to identify a skill gap, design a training program, deliver it, measure completion. AI broke that model for us. The technology shifts so fast that by the time we could write a traditional curriculum, it would already be outdated."

**Tool sprawl bit them.** "AI vendor overload is real… Another lesson we learned the hard way is that consolidating into a small number of core platforms is essential." They now sunset tools that don't integrate.

**Duplicate work everywhere in the early phase.** "Everyone was experimenting, but people were building the same things in parallel without realizing it. A lot of energy was going into reinventing wheels that already existed two Slack channels over." The company brain and the pods are the response.

**Accountability eroded.** Their own words: "There has been an erosion of accountability because of the convenience AI creates. When AI generates outputs quickly and easily, leaders may ship things without genuine human review. The quality bar can drop for speed if leaders are not careful." Accountability became the fourth rubric dimension because of this.

**The hard part is slower than they expected.** "We picked the low-hanging fruit fast. The harder, higher-value work — redesigning workflows from first principles and getting AI-powered tools to talk to each other in strategic orchestration — is slower and messier than I anticipated." Also: pace-of-change fatigue across 800 people, and "some AI-powered workflows needed multiple iterations before producing outputs we were genuinely happy with." Products failed too: Zapier's own blog names its early OpenAI plugin and AI Actions as things that "didn't take off," framing the tolerance for that as deliberate.

## 7. Relevance to Daroom

**Copy this:**
- **"Delegate the work, not the accountability."** One sentence, and it is exactly the principle Daroom's single-gate design needs stated out loud. The CTO approving a ticket is delegating work; the accountability for what merges does not transfer to the agent.
- **The rule of three.** Manual three times → automate on the fourth, or write down why not. This is the cheapest possible generator for Daroom's agentic-workflow backlog, it requires no infrastructure, and it produces exactly the shape the blueprint already wants: event-triggered, artifact-producing, terminating.
- **Business owner + technical owner per workflow.** At Daroom's size these may be the same two or three people, but naming them stops agent workflows from becoming orphans the moment their author is busy.
- **"Slope over snapshot" in hiring.** Ask what someone was doing with AI six months ago, what they tried and abandoned, how their approach changed. Free, and a better predictor than a tool list. Given Daroom's size, this is probably the *only* part of the rubric worth adopting.
- **Publish guardrails before capability.** Zapier's finding that explicit boundaries *increase* experimentation is directly relevant to a company whose values are Trust, Caring, and Clarity — and to a healthcare-adjacent business where the temptation is to say nothing and hope people are careful.
- **The 90% rule and "prompts for humans."** Design the agent to produce a decision-ready artifact, not a decision. This is already implicit in Daroom's "artifact-producing, reviewable" definition; Zapier gives it a name and a stopping rule.
- **Agent-for-discovery, deterministic-for-production.** When an agent workflow proves itself, demote it to a script or a CI job. Daroom's blueprint doesn't currently have this step, and it is how you keep token cost and non-determinism from growing with every success.
- **The "Rude FAQ."** Adopt it for the AI rollout announcement itself. Cheap, and it will surface the "is this replacing me" question in a place you can answer it.

**Do not copy this:**
- **The full 4×4 rubric as a formal instrument.** Four levels across mindset, strategy, building, and accountability, scored at four hiring touchpoints, is calibrated for a company hiring continuously across 800 people. At Daroom's size it is pure overhead — and Zapier's own transformation lead says the rubric "mattered far less for Zapier's existing team than it did for hiring."
- **The AI Transformation Pods and their four named roles.** That is org design for hundreds of people. Daroom's equivalent is one accountable person, which it already has in the CTO.
- **A dedicated AI transformation executive.** Correct at 800 people, absurd at Daroom's size, and the blueprint already assigns the role implicitly.
- **Company-wide adoption percentage as a headline metric.** Zapier's own 97%-then-100% inconsistency shows what that number is worth. Daroom's first-pass acceptance rate is a strictly better control metric — keep it.
- **The layoff as a transformation lever.** Zapier did it and paid for it with nine months of degraded psychological safety. For a small team where every engineer is load-bearing, the same move would be terminal.

**Validates in our blueprint:**
- **Anti-metrics are right, from the person best placed to inflate them.** Foster runs a company with more agents than employees and, per one interviewer, was "remarkably uninterested in the count." Zapier's own guidance: "Establish a baseline… document what [the metric] looks like without it." That is Daroom's position exactly.
- **Agentic, not chatbot.** Zapier's open-loop / closed-loop distinction is the same claim in different words, and their AutomationBench result gives it teeth: the best model completes well under half of end-to-end business workflows, which is why bounded, terminating, verifiable workflows beat conversational agents.
- **Review is the next bottleneck, and it arrives fast.** Foster's account of engineering is Daroom's near future, stated by someone who already lived it: code generation got cheap, review became the constraint, and the fix required rebuilding the whole review system — not one engineer working differently.
- **Simple builds first.** Zapier's biggest stated regret is over-engineering. Daroom's phase-one instinct — move skills into git, add a release-pair field and a pipeline check, don't build flag infrastructure yet — is the right instinct, and Zapier paid to learn it.
- **Guardrails and provenance up front.** Zapier's accountability erosion happened *because* output got cheap and review got optional. Daroom's provenance links and explicit non-goals in the ticket are the countermeasure, and they should be non-negotiable from the first agent run.

**Contradicts or challenges our blueprint:**
- **Zapier says the binding constraint is cultural, not mechanical.** Sammut: "AI transformation is a people challenge, not a technical one… If your culture doesn't support experimentation — if people don't feel safe trying, failing, and sharing — no amount of AI tooling will get you where you want to go." Daroom's blueprint is almost entirely mechanism: tickets, conventions, CI checks, gates. That may be correct for a team this small, but nothing in the blueprint currently addresses whether engineers feel safe having an agent's work rejected in public. Add one thing: a norm that a rejected agent MR is a data point about the harness, never about the engineer who dispatched it.
- **Their fluency model implies a fluency *distribution*, and Daroom hasn't chosen one.** Only two to five people on an 80-person team needed to be "transformative"; the rest needed to be adoptive. Daroom's blueprint concentrates all agentic capability in the CTO plus one engineer's skills directory. That is fine as a start and a single point of failure as a steady state. The useful question the blueprint doesn't ask: which one non-CTO person needs to be able to write and modify skills by the end of phase one?
- **Fluency without workflow authority is theatre — and this is the sharpest challenge here.** From the commentary on Sammut's own post: fluency "compounds toward individual capability, not organizational output, unless the workflow redesign mandate travels with the training," and the test is whether each person has "a named workflow they're authorized to change, a metric that would tell them if the change worked, and a path to escalate." Daroom's single-gate design routes every dispatch through the CTO. Ask the question directly: who other than the CTO is authorized to change the ticket template, the branch conventions, or a CI gate? If the answer is nobody, the enablement model has no room to operate.
- **Zapier's engineering fix is the one thing Daroom is deferring.** They solved the review bottleneck by having agents do the bulk of code review. Daroom's plan has an agent writing code and tests, and a human doing all the reviewing — the exact configuration Zapier found unsustainable once generation got cheap. This doesn't mean building an AI reviewer in phase one; it means the required-tests CI gate is not merely a quality measure, it is the *substitute* for review automation you don't have yet. If tests slip, review becomes the constraint with nothing absorbing it.
- **"Erosion of accountability" is the specific failure mode a single gate invites.** Their words: leaders "may ship things without genuine human review. The quality bar can drop for speed." A single CTO gate that also functions as dispatch is efficient and it is also one busy person away from becoming a rubber stamp. Worth instrumenting: track how often a ticket is approved with no edits to non-goals or expected tests. If that number climbs, the gate has stopped gating.
- **Their measured baseline discipline is stricter than Daroom's plan.** Zapier's published guidance is to document the metric *before* the workflow exists. Daroom's control metric — first-pass acceptance rate of agent-drafted tickets — has no pre-agent baseline by construction, because there were no agent-drafted tickets before. Define what an acceptable rate looks like *now*, in writing, before the first run produces a number that anchors expectations by accident.

## Sources

1. How Zapier rolled out AI org-wide: Our playbook to driving 97% adoption (Wade Foster) — https://zapier.com/blog/how-zapier-rolled-out-ai/ — primary (company blog; also marketing)
2. One year later: Raising the AI fluency bar for every Zapier hire — https://zapier.com/blog/raising-ai-fluency-bar-in-hiring/ — primary (company blog; V2 rubric)
3. How to measure your AI fluency—and move to the next level — https://zapier.com/blog/ai-fluency/ — primary (company blog; level definitions and signals)
4. 6 mistakes teams make when scaling AI — https://zapier.com/blog/common-ai-scaling-mistakes/ — primary (company blog; ends in product marketing)
5. AutomationBench: AI Agent Benchmarks — https://zapier.com/benchmarks — primary (company-published benchmark, deterministic grading)
6. Introducing AutomationBench — https://zapier.com/blog/introducing-automationbench/ — primary (company blog; methodology)
7. zapier/AutomationBench (public task set) — https://github.com/zapier/AutomationBench — primary (source repository)
8. Zapier's Chief People Officer on What Separates AI Adoption From Real AI Transformation (Brandon Sammut) — https://www.leadwithai.co/article/sammut-zapier-ai-transformation — secondary (interview; source for the layoff and the nine-month engagement recovery)
9. Zapier's Chief Says the Real AI Advantage is Culture, Not Technical Sophistication (Brandon Sammut) — https://peoplemanagingpeople.com/career/brandon-sammut/ — secondary (interview; source for over-engineering, vendor overload, accountability erosion, no formal curriculum, rule of three)
10. Zapier's AI Transformation Strategy: Code Red to More Agents Than People (Wade Foster) — https://www.madrona.com/zapier-has-more-ai-agents-than-employees-heres-how-that-happened/ — secondary (VC fireside transcript; source for the code-review bottleneck and "days to minutes")
11. Hiring for AI Fluency: Tracy St.Dic on Zapier's Rubric (full transcript) — https://matchr.io/podcast/hiring-for-ai-fluency-tracy-st-dic-zapier — secondary (long-form interview; four components, four touchpoints, level definitions)
12. Inside Zapier's Golden Paths and Context Layer — https://www.leadwithai.co/article/sammut-stdic-zapier-golden-paths-context-layer — secondary (session writeup; "<5% reach transformative", "slope over snapshot")
13. Your Next Coworker Is a Twin: How Zapier Thinks About AI Transformation (Running Remote 2026) — https://runningremote.com/session/zapier-ai-transformation-company-brain-wade-foster-rr2026/ — secondary (conference writeup; company brain, open/closed loop, granular permissions)
14. More Agents Than Employees: How Zapier Disrupted Itself Before AI Could — https://hatchworks.com/talking-ai/more-agents-than-employees/ — secondary (podcast episode notes; AutomationBench 18.1%)
15. Wade Foster, LinkedIn — V1 AI fluency levels — https://www.linkedin.com/posts/wadefoster_how-do-we-measure-ai-fluency-at-zapier-activity-7336442774650556416-nKND — primary (executive statement)
16. Brandon Sammut, LinkedIn — V2 rubric and the accountability dimension — https://www.linkedin.com/posts/brandon-sammut-8147b76_zapier-uses-an-ai-fluency-rubric-to-evaluate-activity-7444745336029421568-jgsb — primary (executive statement)
17. Brandon Sammut, LinkedIn — the WadeBot experiment (41% could not tell) — https://www.linkedin.com/posts/brandon-sammut-8147b76_zapier-has-been-experimenting-with-ai-for-activity-7318309011487870976-G235 — primary (executive statement)
18. Brandon Sammut, LinkedIn — "fluency compounds," plus the critical comments on workflow authority — https://www.linkedin.com/posts/brandon-sammut-8147b76_the-most-durable-investment-in-ai-is-your-activity-7429944044123992064-DwoU — primary (executive statement) / secondary (comment thread)
19. Zapier's AI Transformation Journey — Launching Before Consensus (CodeSignal, from Sammut's Transform 2025 session) — https://codesignal.com/learn/courses/zapiers-ai-transformation-journey-brandon-sammut-1/lessons/launching-before-consensus — secondary (course summary; 40% welcomed Code Red, hackathon design details)
20. Capable Is the New Unacceptable: Zapier's AI Fluency Rubric — https://loganlincoln.com/blog/zapier-ai-fluency-rubric-capable-is-baseline — secondary (independent analysis; useful critique of tier calibration)
21. How Zapier Achieves 89% AI Adoption with Claude Enterprise — https://theapplied.co/use-cases/how-zapier-achieves-89-percent-ai-adoption-with-claude-enterprise — vendor marketing (Anthropic-side case study; 800+ agents, 89%, 10x)
22. Brandon Sammut on Citizen Developers, AI, and the Future of Talent — https://engagedly.com/podcast/brandon-sammut-citizen-developers-ai-future-of-talent-transform/ — secondary (podcast summary; the four-option Build/Buy/Borrow/Bot backfill framework)
