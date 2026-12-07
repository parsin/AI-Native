# Linear

*Product-development and issue-tracking platform that has rebuilt itself as "the shared product system that turns context into execution" for humans and agents · researched September 2026*

## Snapshot

| | |
| --- | --- |
| Sector | B2B SaaS — product development, issue tracking, now agent orchestration |
| Scale | $100M+ ARR (passed early 2026); 40,000+ paying companies; 177% net revenue retention; $2.5B valuation via a $99M employee tender (Aug 2026); profitable. Headcount is roughly 120 (company said "120 people" in a May 2026 podcast; third-party trackers show ~118, which conflicts with Linear's own Aug 2026 note about 30+ open roles — treat headcount as approximate) |
| AI-native posture since | Deliberately late. Linear for Agents launched 20 May 2025; Agent Interaction Guidelines + SDK 30 July 2025; "Issue tracking is dead" + Linear Agent 24 March 2026; Code Intelligence ~May 2026; Coding Sessions 2026 |
| Evidence quality | **Strong for design, moderate for outcomes.** Their developer docs and two engineering essays describe the agent model in unusual mechanical detail. But every adoption number comes from a marketing page, a CEO LinkedIn post, or an investor blog — none audited, none with a denominator you can check. |

## 1. What "AI-native" means to them

Linear's position is unusual because it starts from a refusal. Saarinen: *"We weren't the first of trying to implement AI in their product and adding this chatbots... we felt that this doesn't quite make sense or this current state of things doesn't quite work... We definitely kind of paused a little bit."* What they built first were **workflow helpers, not a chat box** — auto-deduplication of bug reports, and Triage Intelligence to route incoming issues to the right team.

The doctrinal statement is the **Agent Interaction Guidelines (AIG)**, six principles published July 2025:
1. *An agent should always disclose that it's an agent* — "it can never be mistaken for a person."
2. *An agent should inhabit the platform natively* — use the same UI patterns and actions a human would.
3. *An agent should provide instant feedback* — "silence leads to uncertainty."
4. *An agent should be clear and transparent about its internal state* — thinking / waiting / executing / finished, with reasoning, tool calls and decision logic open to inspection.
5. *An agent should respect requests to disengage* — step back immediately, re-engage only on a clear signal.
6. ***An agent cannot be held accountable*** — *"There should be a clear delegation model between humans and agents. An agent can carry out tasks, but the final responsibility should always remain with a human."*

The provocation came later. *"Issue tracking is dead"* (24 March 2026): issue tracking *"was built for a handoff model"*; *"complexity started to look like sophistication"*; *"Overhead kept growing, and the process became the work."* And the line that matters most for anyone designing agent workflows: *"Agents are not mind readers. They become useful through context."*

## 2. How the workflow actually runs

**Delegation, not assignment — the load-bearing decision.** Linear considered modelling human/agent work as sub-issues and rejected it: sub-issues are intentionally independent, each with its own status and owner, and they wanted tighter control over the responsibility loop. Instead: **issues can only be *assigned* to humans, and only *delegated* to agents.** Assigning an issue to an agent sets the `delegate` field; the human assignee stays the accountable owner. The delegated issue still appears in the human's *My Issues*. You can filter, build custom views, and slice Insights by `Delegate`.

The stated reason is operational, not philosophical: *"Before delegation, you'd sometimes see an agent with dozens of issues assigned, but no clear sense of who was behind them. If you disagreed with what the agent was doing, it wasn't obvious who to talk to."*

**The run lifecycle.**
1. A user delegates an issue or @mentions the agent → Linear automatically creates an **Agent Session** and fires a `created` `AgentSessionEvent` webhook.
2. The webhook carries `promptContext` — a pre-formatted string of issue details, comments, and **guidance** (instructions configured at workspace, parent-team, or team level: preferred repositories, task constraints, commit/PR referencing conventions, review process). Team guidance overrides workspace guidance.
3. The agent must emit a `thought` activity **within 10 seconds** to acknowledge.
4. If the issue isn't already in a `started`/`completed`/`canceled` status type, the agent moves it to the first `started` status (lowest `position` in the team's workflow states).
5. The agent emits typed **Agent Activities** as it works: `thought`, `action` (tool call, with parameters and result), `elicitation` (asking the user something), `response` (done), `error`. It may also publish an **Agent Plan** — a session-level checklist it revises as it goes. Session state (working / waiting for input / errored / complete) is derived automatically from these activities; the agent never sets state manually.
6. On completion Linear auto-creates a comment in the thread.

Two details reveal how seriously they take reproducibility: an agent **cannot** generate a `prompt`-type activity — only a human can — and Linear warns developers not to read from comments, because *"Comments may not be reliable to read from, as they are editable and may have changed since your agent's last run. Instead, rely on Agent Activities as these are frozen-in-time snapshots of user input."*

**Coding sessions.** Delegating to `@linear` starts a secure managed sandbox running Claude Code or Codex, which prepares the repo and installs dependencies from lockfiles. Linear drafts a PR, puts the diff on the issue, and you merge from inside Linear. Triage automations can start a coding session automatically on arrival, filtered by label/creator/property. Linear's own internal setup: every time Triage Intelligence classifies a new triage issue as a bug, an automation investigates and drafts a PR if warranted.

**The single most transferable guardrail in their docs:** *"If an automation has delegated to an agent, keep it in triage state and leave assignment up to a human actor to action."* Machine-initiated work does not get to promote itself out of triage.

## 3. Tooling and architecture

- **Agents are `app` actor-mode users.** Installation creates a dedicated user inside the workspace with its own identity, token, and permissions. Scopes are requested by the developer; **team access is decided by the admin installing it**, and can be changed later. Two scopes are opt-in and gate visibility: `app:assignable` (can be delegated issues, can join projects) and `app:mentionable`.
- **Agents cannot sign in to the app, access admin functionality, or manage users.** Hard capability ceiling, not a policy.
- **Linear Agent runs on a fully custom stack** — a provider-agnostic AI client, an agent loop built on a durable workflow engine, and a bespoke harness. They rejected off-the-shelf harness libraries because those bake in a fixed run→tools→respond flow and they needed mid-run orchestration: loading skills and immediately using their tools without blowing the provider's prefix cache, and suspending a parent agent's turn mid-tool-call while a sub-agent runs.
- **System skills as the unit of composition.** Each bundles metadata + a fragment of the system prompt + a set of tools, progressively disclosed. Before each run Linear *infers* which skills are relevant from the prompt and invocation context (an agent invoked from a project page gets the `projects` skill preloaded); more load on demand. This is separate from user-authored skills.
- **They deliberately declined to give the agent power.** They considered exposing the Linear SDK, a coding environment, a CLI, or the GraphQL API: *"Exposing these low-level primitives would arguably enable more sophisticated behavior, but it would also increase the surface area for mistakes... we trade some breadth for predictability. The agent may occasionally refuse tasks it cannot safely complete, but its ability to make mistakes is much more limited."*
- **Constraints live in tool design, not prompt text:** *"We shape each tool so its parameters are easy to understand, and make invalid actions impractical to take."*
- `issueRepositorySuggestions` returns LLM-ranked repository matches for an issue, using issue content, session, guidance, and internal signals like linked issues and recent PRs.

## 4. Human gates and guardrails

- **Accountability is structural.** The `delegate`/`assignee` split means there is always a named human on the hook, enforced by the data model rather than by convention.
- **Contextual mid-run approval.** This is the most sophisticated gate of the three companies here. From their engineering write-up: *"the agent can delete something it created during the current conversation without asking, while still requiring confirmation before deleting an existing issue. Similarly, it can post to most comment threads without approval, but should pause before posting to one synced with a public repository."* They built the custom harness precisely because off-the-shelf libraries decide approval from tool name and parameters alone, which was too coarse.
- **Hard boundaries in the system prompt:** no opinions on politics, religion, personal relationships; and *"It also shouldn't take actions that substantially expand the scope of a user's request without requesting confirmation."*
- **`elicitation` is a first-class activity type** — asking the user a question is a modelled state, not a comment, and it visibly parks the session in "waiting for input."
- **Code changes stop at a PR** that a human reviews and merges.
- **Known gap:** The Register noted at the March 2026 launch that neither the announcement posts nor the agent documentation addressed agent permissions or prompt-injection risk, and that the agent is on by default (disableable in settings). No public Linear response to that specific point was found.

## 5. What they measure, and reported results

All of the following are **company-reported and unaudited**.

- *Issue tracking is dead* (linear.app/next, 24 Mar 2026): coding agents installed in **>75% of Linear's enterprise workspaces**; volume of work completed by agents **grew 5x in three months**; agents authored **nearly 25% of new issues**. Saarinen quoted the workspace figure as 77% in a same-week interview.
- Accel, announcing the Aug 2026 tender: *"more than half of issues in Linear now authored by AI"* and Linear has *"grown 25x since our first meeting, profitably."* This is an investor writing about their own portfolio company — treat as vendor-adjacent marketing.
- Saarinen, LinkedIn, 12 June 2026: *"Internally at Linear, the agent created and merged 700 PRs last month. Often fixing bugs automatically from triage."* A commenter immediately asked for the revert rate — how many of those PRs were reopened or re-touched within a week. **No answer was published.** That absent number is the whole ballgame for anyone copying this.
- Saarinen, LinkedIn, 15 May 2026: internal Code Intelligence queries ran 1,055 (Feb) → 2,681 (Mar) → 4,267 (Apr) → on track for ~5,200 (May). A usage metric, not an outcome metric — and notably it is exactly the kind of "number of agent runs" figure Daroom has designated an anti-metric.
- Business results (company post + Business Insider, Aug 2026): $100M+ ARR, 40,000+ paying customers, 177% NRR, $2.5B valuation.

Linear's internal *quality* practices are separate from its AI metrics and worth noting: a weekly "Quality Wednesday" ritual, a "feature roast" process before anything ships, feature-flagged internal-first rollout of every new feature, and a deliberate decision to push PM thinking onto engineers and designers rather than hire PMs — *"we can't spec quality... we have to make people take the ownership."*

## 6. What went wrong, and what they walked back

No public reversal of the agent model was found — Linear has consistently pushed further in. What exists is sustained external criticism and one well-documented churn case.

- **Hacker News reaction to "Issue tracking is dead" was substantially hostile.** Representative: *"I want it to stay far away from my issue tracker. To me that's a sacred space that can't be polluted by LLM noise."* Another: *"So another wrapper around Claude/OpenAI but with issue tracking integrated."* And the sharpest: *"Look, Linear, I like you. I currently use you... If you keep going down this track, you will enshittify your product and make those of us who just want a goddamn issue tracker, to start looking elsewhere."* A Linear representative replied in-thread that Linear *"is actually growing faster than it has in years"* and that ignoring the shift to agentic workflows *"would be the real mistake."*
- **A documented churn, with a genuinely useful technical postmortem.** A team publicly wrote up leaving Linear for GitHub Issues (Aug 2026). Their argument against PM SaaS is strategic: *"the context a PM tool holds is secondhand: statuses, priorities, conversations about the work. The ground truth is the code."* But they first tried replacing the tracker with markdown specs plus an agent, and that failed in a way every agentic-workflow designer should read: *"When an agent reads the board, everything in the file arrives with the same standing. There is no field marking one paragraph current and another historical... In a tracker, being current is a property. In a document, being current is a claim the reader has to evaluate."* Their manual "last updated" stamps decayed because updating content and updating the stamp are two actions, and the agent dropped the second.
- **The upstream gap, named by a critic.** A May 2026 analysis argued Linear is half right: it made *execution* of already-decided work fast but left the deciding untouched. *"When AI agents execute well-decided work, you ship faster. When AI agents execute badly-decided work, you ship the wrong thing faster."* The critic's point: *"The artifact is still a description of the work, not a description of the decision behind the work. The ticket says 'build SSO.' It doesn't say which evidence convinced you to build SSO this quarter, what outcomes prove it worked, which constraints rule out the obvious shortcuts."*
- **Pricing drift.** Skills and Automations require Business ($16/user/month) or Enterprise. Coding sessions draw down workspace AI credits, and Linear signalled at launch that automations and code features would move to usage-based pricing "beyond a certain threshold."
- **Not found, despite searching:** any published agent revert/rollback rate, any incident report of an agent causing damage, any feature Linear has withdrawn, or any statement walking back the AIG. Searched Linear's changelog, blog, /now essays, developer docs, Hacker News, Reddit (r/Linear, r/ProductManagement, r/startups), and press coverage.

## 7. Relevance to Daroom

**Copy this:** The delegate/assignee split, essentially verbatim. Daroom's ticket contract already assumes a named human owner; make "agent" a *field alongside* the assignee rather than a value *in* it, so no ticket can ever have an agent as its accountable party. Copy `elicitation` as a modelled activity type — it is the same concept as Daroom's "Needs Confirmation" field but expressed at the run level, and having both (a run-level question state and a ticket-level blocking field) gives you the blocking guarantee *and* a visible reason. Copy the automation rule: **"If an automation has delegated to an agent, keep it in triage state and leave assignment up to a human actor."** For Daroom that reads as: an agent-created DPROD item may never leave Inbox/Triage on its own. Copy the frozen-snapshot principle — Daroom's agents should read from an immutable provenance record, not from the ticket description, which humans edit. And copy contextual approval: the risk of an action depends on whether the agent created the thing it's touching.

**Do not copy this:** The metrics posture. "700 PRs merged" and "Code Intelligence queries up 5x" are exactly the volume metrics Daroom has already ruled out as anti-metrics, and Linear's silence on the revert rate when asked directly shows why. Also do not copy the "agent on by default" rollout. Linear's customers are AI-forward startups with high error tolerance; Daroom is a pharmacy marketplace with a phase-one rule that no agent output reaches a user. Opt-in per workflow, always.

**Validates in our blueprint:** (a) *Agentic workflows, not chatbots* — Linear paused specifically because chat interfaces "don't quite work," and shipped bounded workflows (dedup, triage routing) first. Independent convergence on Daroom's core decision. (b) *Agents transform between stages; systems of record own stages* — Linear's session lifecycle is exactly this: the agent emits activities, and **Linear** derives and owns the state. The agent cannot set its own session state. (c) *Event-triggered, artifact-producing, terminating, reviewable* — the Agent Session is literally all four: created by a webhook event, producing a diff/PR/response, with a terminal state, and fully inspectable. (d) *Tickets as prompts* — `promptContext` and workspace/team **guidance** are Linear's version of Daroom's execution layer (target repo, constraints, conventions), and Linear's coding-session docs say directly that *"The more clearly an issue defines the desired outcome, scope, and constraints, the less time Linear spends exploring the codebase or inferring requirements."* (e) *Design constraints into tools, not prompts* — Linear's refusal to hand the agent raw API access is the strongest available argument for keeping Daroom's agents on narrow, typed operations.

**Contradicts or challenges our blueprint:** The serious challenge is the churn postmortem's thesis: *"There is no moat in a layer your customers can derive."* If Daroom's coding agents work primarily from the repo, an argument exists that the Jira ticket becomes a derived projection rather than a source of truth — and that maintaining it by hand is waste. Daroom's counter is strong and should be stated explicitly in the blueprint rather than assumed: the Ticket Contract carries *decisions and product rules that do not exist in the code*, plus provenance and the CTO's approval, and in a regulated pharmacy context that record is the point. The same postmortem also supplies the best defence of Daroom's design — typed fields whose currency the *system* guarantees beat prose whose currency the agent must infer — which is precisely why Daroom's metadata layer should be typed custom fields and not free text in the description. Second challenge: Linear's model has no equivalent to Daroom's single-gatekeeper rule. Any team member can delegate to an agent. Daroom's CTO-only transition is far tighter, which is right for a small healthcare team, but it makes the CTO the throughput ceiling — and Daroom's baseline is already 3 weeks idea→ship. Worth deciding in advance what happens when the gate is the bottleneck. Third: Linear's coding agents get a real sandbox that installs dependencies and runs the project. Daroom's CI currently runs a build with few tests. Linear's whole verification story rests on an environment Daroom does not yet have; without it, the CTO gate is doing work that automated verification should be doing.

## Sources

1. Agent Interaction Guidelines (AIG) — https://linear.app/developers/aig — primary (vendor docs)
2. Building agents (developer guide) — https://linear.app/developers/agents — primary (vendor docs)
3. Agent interaction: sessions and activities — https://linear.app/developers/agent-interaction — primary (vendor docs)
4. Interaction Best Practices — https://linear.app/developers/agent-best-practices — primary (vendor docs)
5. AI Agents (product docs) — https://linear.app/docs/agents-in-linear — primary (vendor docs)
6. Assign and delegate issues — https://linear.app/docs/assigning-issues — primary (vendor docs)
7. Coding sessions — https://linear.app/docs/coding-sessions — primary (vendor docs)
8. Our approach to building the Agent Interaction SDK (Aug 2025) — https://linear.app/now/our-approach-to-building-the-agent-interaction-sdk — primary (company engineering essay)
9. How we built Linear Agent (Aug 2026) — https://linear.app/now/how-we-built-linear-agent — primary (company engineering essay)
10. Issue tracking is dead (24 Mar 2026) — https://linear.app/next — vendor marketing (source of the 75% / 5x / 25% figures)
11. Linear for Agents changelog (20 May 2025) — https://linear.app/changelog/2025-05-20-linear-for-agents — primary (changelog)
12. Agent Interaction Guidelines and SDK changelog (30 Jul 2025) — https://linear.app/changelog/2025-07-30-agent-interaction-guidelines-and-sdk — primary (changelog)
13. Sharing Linear's growth with the people building it (Aug 2026) — https://linear.app/now/sharing-growth-with-the-people-building-linear — primary (company; ARR, customers, NRR, valuation)
14. Linear CEO Karri Saarinen: "Our customer base is quite powerful" (May 2025) — https://www.thestack.technology/linear-ceo-karri-saarinen-our-customer-base-is-quite-powerful/ — secondary (interview; the "we paused" quotes)
15. Building for Quality in a World of AI Slop with Karri Saarinen (May 2026) — https://foundersinarms.substack.com/p/building-for-quality-in-a-world-of — secondary (interview transcript)
16. Linear adopts agentic AI as CEO declares issue tracking dead (The Register, Mar 2026) — https://www.theregister.com/software/2026/03/26/linear-adopts-agentic-ai-as-ceo-declares-issue-tracking-dead/5227428 — secondary (source of the permissions/prompt-injection gap and pricing detail)
17. Hacker News discussion: "Issue Tracking Is Dead" — https://news.ycombinator.com/item?id=47507253 — secondary (user reaction; includes a Linear staff reply)
18. We stopped paying for Linear (Aug 2026) — https://xiaofeidu.com/posts/linear-to-github-issues/ — secondary (churn postmortem; the markdown-vs-tracker analysis)
19. Linear Says Issue Tracking Is Dead. They're Right About Half of It. (May 2026) — https://pathmode.io/blog/linear-issue-tracking-half-right — secondary (critique of the missing upstream decision layer)
20. Internally at Linear, the agent created and merged 700 PRs last month (Saarinen, LinkedIn, Jun 2026) — https://www.linkedin.com/posts/karrisaarinen_teaching-an-agent-to-auto-fix-bugs-activity-7471301891931426816-EFQj — primary (CEO statement, unaudited)
21. Code Intelligence internal query volumes (Saarinen, LinkedIn, May 2026) — https://www.linkedin.com/posts/karrisaarinen_code-intelligence-for-linear-agent-linear-activity-7460903284090777600-k4UA — primary (CEO statement, unaudited)
22. Deepening Our Investment in Linear (Accel) — https://www.accel.com/news/our-investment-in-linear-the-digital-connectivity-between-engineers-and-agents — vendor marketing (investor in the company)
23. Linear doubles valuation to $2.5 billion (Business Insider, Aug 2026) — https://www.businessinsider.com/saas-is-dead-startup-linear-just-doubled-its-valuation-2026-8 — secondary
24. Linear CEO declares 'issue tracking is dead' (TBPN Digest, Mar 2026) — https://www.tbpndigest.com/story/2026-03-26/linear-ceo-karri-saarinen-declares-issue-tracking-is-dead-and-reveals-linears-ai-era-pivot — secondary (interview summary; the 77% figure and the "single human touchpoint" framing)
