# Atlassian

*Enterprise work-management vendor (Jira, Confluence, Jira Service Management, Loom, Bitbucket) now positioning Jira as the control plane for human and agent work · researched September 2026*

## Snapshot

| | |
| --- | --- |
| Sector | Enterprise SaaS — work management, ITSM, developer tooling |
| Scale | 13,813 employees at FY26 year-end (before the March 2026 cut of ~1,600); 350,000+ organizations; Q4 FY26 revenue $1.8B (+28% y/y), cloud $1.2B (+31%); ~$6.6B ARR base |
| AI-native posture since | Atlassian Intelligence late 2023 → Rovo announced May 2024, GA Oct 2024 → Rovo Studio Apr 2025 → Agents in Jira open beta Feb 2026, GA at Team '26 May 2026 → Jira Coding Agent + third-party coding agents July 2026 |
| Evidence quality | **Strong.** Product docs are unusually explicit about mechanics; shareholder letters and an SEC 8-K give dated numbers; one internal study was accepted at ICSE'26. Weakness: adoption claims are self-selected cohorts with no control group, and Atlassian says so nowhere. |

## 1. What "AI-native" means to them

Atlassian's framing is **context as the moat, workflow as the guardrail**. Cannon-Brookes on the Q4 FY26 call: *"models will keep improving, organizations will hire that intelligence by the token. Context — their internal knowledge, experience, and memory — is much harder for organizations to build and it cannot be hired."* The Teamwork Graph (200B+ objects and connections) is the asset; Rovo is the interface to it.

The second framing is anti-sprawl. The Jira agents launch post is literally titled *"From agent sprawl to seamless alignment."* The argument: agents that live outside the system of record create *"context switching, manual bridging, and accountability blind spots,"* so Jira should give agents *"first-class citizenship"* — assignable, mentionable, workflow-embedded — because *"Jira keeps track, so agents become accountable members of the team."*

On people: *"We fundamentally believe people and AI create the best outcomes. Our approach is not 'AI replaces people.' But it would be disingenuous to pretend AI doesn't change the mix of skills we need or the number of roles required in certain areas."* — the memo announcing 1,600 layoffs.

## 2. How the workflow actually runs

**Making an agent assignable at all.** An agent does not appear in the assignee picker by default. A one-time per-agent toggle is required: Rovo Studio → agent → Configuration → **Surfaces** → turn on **Work items**. The same panel controls Slack, the JSM portal, and the browser extension. This trips people up constantly in the community forums.

**Four trigger paths onto a work item:**
1. Set the agent as **assignee** (or add via the Agents button).
2. **@mention** the agent in a comment.
3. Attach the agent to a **workflow transition** — in the workflow editor, add rule → *Trigger agent action* → pick agent + optional custom prompt. It fires when *anyone* moves a work item into that status.
4. Attach the agent to a **board column** — dragging a card in triggers it.

**What the agent produces.** Output lands in the *Agents / Agent sessions* section on the work item and is **visible only to the person who triggered it**. Others can see that an agent ran, but not its output. The triggering human adjusts the output, completes anything requiring input, selects **Publish** (completes the task, still doesn't share), then optionally **Draft comment** → edit → Save to share with the team. Every invocation consumes Rovo credits.

**Code path (Jira Coding Agent, GA July 2026).** From *Agent sessions* → Start work → Jira Coding Agent, or by assigning the work item. Pick one or more repositories (a **separate session per repo**), add a prompt or a saved repo prompt, configure environment settings, optionally tick *Generate code in draft pull request*. It generates code, and — per Atlassian's own docs — *"It will always create a draft pull request on your behalf, for you and your team to review and merge... It doesn't merge pull requests."* The same action is available in automation rules, with the same terminal state: draft PR, handed back.

**Upstream (intent → ticket).** `/create-work-items` in Rovo Chat generates a set of proposed work items on an AI canvas; you edit fields inline or ask for changes ("add acceptance criteria", "split this work item"), then **Create all**. `@Jira` in a Slack thread reads the thread and files an *"agent-ready"* work item with fields pre-populated, assignable to a teammate or an agent from Slack. Jira Planner drafts a technical spec into Confluence from Jira/Confluence/codebase history. A Triage Agent recommends field updates and related-work links.

## 3. Tooling and architecture

- **Teamwork Graph** — 200B+ objects/connections; Atlassian claims agents grounded in it get *"up to 44% more accurate answers while consuming 48% fewer tokens"* (company-reported, no methodology published).
- **Rovo Studio** — an agent is instructions (system prompt) + tools/skills + knowledge sources + conversation starters. Atlassian recommends **fewer than five tools per agent**; an agent can take no action until a tool is explicitly added.
- **Identity model — two modes.** Default: the agent acts *on behalf of the invoking user* and is capped by that user's permissions ("if the user can't comment, the agent can't comment"). New: **Agent Accounts**, announced at Team '26 (May 2026), give an agent its own scoped identity that org admins manage separately — added to groups, granted only the product/project/space access it needs. Atlassian explicitly frames this as the service-account pattern enterprises already use for CI/CD. Every agent also has a user profile in the org's teams directory and can carry a "Verified by your organisation" badge.
- **Open runtimes** — Jira work items can be assigned to Claude Code, Cursor, or GitHub Copilot (Codex announced as coming); Jira Coding Agent (formerly Rovo Dev) runs in the cloud and ships in every paid plan.
- **MCP** — Atlassian's MCP server and Teamwork Graph CLI passed 1M MAU in Q4 FY26, more than doubling in a quarter, with MCP calls up over 400%.

## 4. Human gates and guardrails

- **Interactive surfaces pause; automation does not.** In chat and the issue view, consequential (mutating) tools prompt for confirmation. Inside an automation rule, that per-action confirmation is *granted in advance at rule setup*. There is no native per-action approval gate you can drop between an agent action and a write in an automation flow. Practitioners work around this with workflow-level gates (e.g. a mandatory "Reviewed by human" checklist item blocking a transition).
- **Org-wide lever:** agents in automation can be set to *Read and write* (default) or *Restrict to read only*.
- **Agent creation** can be restricted to all users (default), selected groups, or admins only — the main defence against agent sprawl.
- **Workflow approval is separate from agent triggering.** Adding an agent to a transition sets *when it runs*; a workflow approval step is what gates *who signs off*.
- **Code never merges itself.** Draft PR is the hard stop, in both the manual and automation paths.
- **Audit:** chats started, agents created/updated, connector changes, and tool invocations land in the org audit log; agent actions land in work item history alongside human activity, tied to an accountable identity.

## 5. What they measure, and reported results

**Company-reported (Q4 FY26 shareholder letter + earnings call, Aug 2026):**
- >80% of the Fortune 500 use Rovo; Rovo-assisted actions **+50% quarter-over-quarter**.
- Rovo adopters complete **20% more Jira work items** and create/edit **25% more Confluence pages** than non-adopters; their ARR grows **>2x faster**.
- MCP server + CLI **>1M MAU** (2x q/q); work items and Confluence pages created via MCP up **~4x q/q**; 98% of MCP users are also active in the Jira UI the same month.

**Company-reported (Q3 FY26, Apr 2026):** Rovo credit usage growing >20% month-over-month; Service Collection past $1B ARR (+30% y/y); AI users resolve issues **13% faster** and resolve **20% more issues**; internally, Atlassian's own support and Loom teams report **>70% AI resolution rates across 100,000+ conversations**.

**Company-reported (Q1 FY26, Oct 2025):** 3.5M MAU of AI capabilities (+50% q/q); Cannon-Brookes: *"over half of the security incidents that occur at Atlassian, the findings are coming from Rovo Dev."* By March 2026 Rovo had passed 5M MAU.

**The strongest evidence — internal, methodologically serious.** Rovo Dev Code Reviewer, evaluated over a year across **1,900+ Atlassian repositories** (work accepted at ICSE'26, with a Monash University co-author):
- **−30.8%** median PR cycle time
- **−35.6%** human-written review comments
- **38.70%** of Rovo Dev comments led directly to a code change in the next commit, vs **44.45%** for human comments — i.e. the AI reviewer is *slightly worse* than humans on actionability, and Atlassian published that.
- Baseline they were fixing: median PR-to-merge had grown past 3 days, with ~18 hours to first review comment.

**Caveat worth carrying:** an analyst on the Q4 call asked directly how Atlassian separates Rovo's causal impact from the possibility that its most engaged customers are simply the earliest adopters. Cannon-Brookes asserted durability but presented no controlled measurement. Treat every "Rovo adopters do X% more" figure as a correlation in a self-selected cohort.

## 6. What went wrong, and what they walked back

- **~1,600 layoffs (~10% of the workforce), 11 March 2026** — disclosed in an SEC 8-K, $225–236M in charges, >900 of the affected roles in R&D. CTO Rajeev Rajan stepped down the same day. The stated reason was to *"self-fund further investment in AI and enterprise sales."* In October 2025, five months earlier, Cannon-Brookes had said publicly that technology creation is *"not output-bound"* and Atlassian would employ *more* engineers in five years. Coverage was harsh, and commentators raised "AI-washing" — using AI as cover for ordinary cost cutting. Atlassian's share price had fallen from ~$221 to ~$75 over the preceding year on fears that agents make SaaS obsolete.
- **Rovo credits are the single biggest source of customer anger.** An enterprise with 15,000 users reported a pooled allowance of 31,500 credits and a single custom-agent automation test burning ~3,000 credits in one day with one person. A Bitbucket user reported **965 of 2,000 credits consumed by a single PR review** — the responsible Atlassian PM replied acknowledging that reporting "isn't always super transparent yet." In March 2026 Rovo Dev trial users were hard-blocked mid-cycle after an access/credit change; the announcement post explaining it was subsequently deleted. One customer was billed for months of Rovo Dev seats auto-added to their org-admins group; Atlassian initially refused a refund and later paid it.
- **Pricing tightening announced 1 Sept 2026, effective 3 Dec 2026.** Enterprise Jira loses unlimited automation (now a pooled 1,000 steps/user/month). The new meter counts **every step execution including failed and empty runs**, where the old one counted only successful runs. Rovo credit overage bills at $0.01/credit and is **on by default** unless an admin opts out.
- **A real permission-escalation gap that Atlassian is still closing.** When a Rovo agent runs inside an automation rule, it executes with the permissions of the *user who connected it to the rule*. If that user has broad visibility and the rule posts the agent's output into a comment, less-privileged viewers see content they could never have retrieved themselves. Community admins raised this in May 2026; Agent Accounts are Atlassian's answer, still in EAP as of the reporting. Separately, an experienced practitioner warns: *"Don't assume the agent inherits or is bounded by the invoking user's permissions in every case"* — test with a low-permission user first.
- **Public failure report.** A technical lead at 1inch published *"Why Atlassian Rovo Failed Us"* (April 2026): *"Rovo is polished in demos but struggles in production. It can't handle nuanced tickets, doesn't understand team conventions, and needs constant supervision."* They replaced it with a Cursor agent plus repo-level rules. Secondary, single-team, opinionated — but it names the failure mode precisely: shallow codebase context and generic output that misses team conventions.

## 7. Relevance to Daroom

**Copy this:** The transition-as-trigger pattern. Atlassian binds agent invocation to a workflow transition, so the status model *is* the dispatch mechanism — exactly Daroom's "Ready for CTO → TODO doubles as dispatch." Also copy the draft-PR terminal state: the coding agent is architecturally incapable of merging, which is a stronger guarantee than a policy. And copy the private-then-published output model: agent output is visible only to the person who triggered it until a human explicitly publishes it. For Daroom's phase-one rule that no agent output reaches a user, that is a ready-made mechanism, not just a rule.

**Do not copy this:** Credit-metered agent invocation as the cost model, and the "everyone can create agents by default" posture that produced agent sprawl. Also do not copy Atlassian's automation shortcut where per-action confirmation is granted once at rule-setup time. For a healthcare marketplace, pre-approving a class of writes is exactly the thing that turns one bad prompt into a systemic incident. Daroom's per-ticket CTO gate is stricter and should stay stricter.

**Validates in our blueprint:** (a) The ticket as the agent's prompt — Atlassian built the whole July 2026 release around producing *"agent-ready"* work items from Slack threads and Confluence pages, and its docs say plainly that the more specific the instructions, the better the agent performs. (b) Agents as a distinct identity with scoped permissions rather than borrowed human credentials — Agent Accounts is Atlassian converging on the same conclusion after shipping the borrowed-credentials version first. (c) Metadata driving automation — Jira's typed fields and labels are what route agent work (`{{issue.labels}}` selecting the target repo), which is precisely Daroom's metadata layer. (d) Measuring the *quality* of agent output rather than its volume — Atlassian's 38.70% vs 44.45% comment-resolution comparison is the same instinct as Daroom's first-pass acceptance rate.

**Contradicts or challenges our blueprint:** Atlassian's permission model is fundamentally *"the agent acts as the invoking user."* Daroom's single-CTO-gate design means the CTO is the invoking user for every dispatch — so under that model every coding agent run would carry CTO-level permissions into GitLab and Jira. Daroom should adopt the Agent Account pattern from day one rather than inheriting the CTO's rights. Second challenge: Atlassian has no mechanism equivalent to Daroom's "Needs Confirmation" blocking field. Rovo agents are instructed to ask, but nothing structurally *stops* a ticket from proceeding with an unresolved question — and the 1inch report suggests agents filling gaps with generic assumptions is the dominant real-world failure. Daroom's blocking field is the better design, and Atlassian's absence of one is evidence for why. Third: Atlassian's own numbers show agents are much better at analytical work (summaries, release notes, triage, review) than structural work (creating sprints, assigning versions). Daroom's Analyst and Reviewer agents sit on the good side of that line; the Spec Writer, which produces structured typed fields, sits on the harder side and should be the first place first-pass acceptance is measured.

## Sources

1. Collaborate on work items with AI agents — https://support.atlassian.com/jira-software-cloud/docs/collaborate-on-work-items-with-ai-agents/ — primary (vendor docs)
2. Rovo agent permissions and governance — https://support.atlassian.com/rovo/docs/rovo-agent-permissions-and-governance/ — primary (vendor docs)
3. Generate code from a work item in Jira — https://support.atlassian.com/jira-software-cloud/docs/generate-code-from-a-work-item-in-jira/ — primary (vendor docs)
4. Work with Jira Coding Agent in automations — https://support.atlassian.com/jira-software-cloud/docs/work-with-jira-coding-agent-in-automations/ — primary (vendor docs)
5. Create work items with Rovo — https://support.atlassian.com/jira-software-cloud/docs/create-work-items-with-rovo/ — primary (vendor docs)
6. Manage agents in your organization — https://support.atlassian.com/organization-administration/docs/manage-agents-in-your-organization/ — primary (vendor docs)
7. From agent sprawl to seamless alignment: Introducing agents in Jira (Feb 2026) — https://www.atlassian.com/blog/rovo/ai-agents-in-jira — vendor marketing
8. How we're evolving Jira for AI-native software development (Jul 2026) — https://www.atlassian.com/blog/company-news/ai-sdlc — vendor marketing
9. AI Agent Guardrails and Safety in Jira (Aug 2026) — https://www.atlassian.com/software/jira/guides/agentic-engineering/guardrails-and-safety — vendor marketing (but the clearest statement of the identity model)
10. Q4 FY26 shareholder letter — https://www.atlassian.com/blog/company-news/shareholder-letter-q4fy26 — primary (investor disclosure)
11. Q3 FY26 shareholder letter — https://www.atlassian.com/blog/company-news/shareholder-letter-q3fy26 — primary (investor disclosure)
12. Atlassian Q4 FY26 earnings call transcript — https://www.fool.com/earnings/call-transcripts/2026/08/13/atlassian-team-q4-2026-earnings-call-transcript/ — primary (transcript, secondary publisher)
13. 30.8% Faster PRs: Rovo Dev Code Reviewer at Atlassian (ICSE'26 study) — https://www.atlassian.com/blog/ai-at-work/developer-productivity-improved-with-rovo-dev — primary (company engineering, peer-reviewed venue)
14. An important update on our team (layoff memo, 11 Mar 2026) — https://www.atlassian.com/blog/company-news/atlassian-team-update-march-2026 — primary
15. SEC Form 8-K, 11 Mar 2026 (restructuring, CTO change, charges) — https://www.sec.gov/Archives/edgar/data/1650372/000165037226000021/team-20260311.htm — primary (regulatory filing)
16. 'Devastating blow': Atlassian lays off 1,600 workers ahead of AI push — https://www.theguardian.com/technology/2026/mar/12/atlassian-layoffs-software-technology-ai-push-mike-cannon-brookes-asx — secondary
17. Atlassian cuts 1,600 jobs as AI slashes labour needs (ABC News) — https://www.abc.net.au/news/2026-03-12/australian-tech-atlassian-cuts-1600-jobs-from-global-workforce/106445334 — secondary
18. Is Rovo really usable for any enterprise? (community credit-cost thread) — https://community.atlassian.com/forums/Rovo-questions/Is-rovo-really-usable-for-any-enterprise/qaq-p/3162572 — secondary (user reports)
19. Discussing governance for Rovo agents within Automation flows — https://community.atlassian.com/forums/Atlassian-AI-Rovo-discussions/Discussing-governance-for-Rovo-agents-within-Automation-flows/td-p/3239485 — secondary (practitioner discussion; source for the escalation scenario and Agent Accounts EAP)
20. Rovo Agents in Jira: Building a Sprint & Release Manager — https://community.atlassian.com/forums/App-Central-articles/Rovo-Agents-and-Automation-in-Jira-Building-a-Sprint-amp-Release/ba-p/3275155 — secondary (practitioner; source for the "no native approval gate" gap)
21. Rovo Dev insanely high credit usage for Code review in Bitbucket — https://community.atlassian.com/forums/Bitbucket-questions/Rovo-Dev-insanely-high-credit-usage-for-quot-Code-review-in/qaq-p/3180413 — secondary (user report + Atlassian PM reply)
22. Why Atlassian Rovo Failed Us (and What We Built Instead) — https://dev.to/mitkotschimev/why-atlassian-rovo-failed-us-and-what-we-built-instead-4anh — secondary (single-team opinion)
23. Atlassian's new usage-based pricing lands Dec 3 — https://dev.to/julianros/atlassians-new-usage-based-pricing-lands-dec-3-what-it-actually-costs-a-small-team-running-jira-3g9e — secondary (pricing analysis)
24. Atlassian to start charging customers for excess AI usage (AFR) — https://www.afr.com/technology/atlassian-to-start-charging-customers-for-excess-ai-usage-20260902-p60tpi — secondary
25. Work is the new collective term for items tracked in Jira — https://community.developer.atlassian.com/t/work-is-the-new-collective-term-for-items-tracked-in-jira/88552 — primary (developer announcement)
