# Cognition (Devin)

*Builds Devin, an autonomous AI software engineer · researched September 2026*

## Snapshot

| | |
| --- | --- |
| Sector | AI coding agents |
| Founded | November 2023 (San Francisco) |
| Scale | ~$492M run-rate revenue (May 2026, company-disclosed with a $1B round at $26B valuation); ~200 people before the Windsurf absorption, later larger |
| AI-native posture since | Day one. The product *is* the operating model: they have been "building Devin with Devin since the beginning" |
| Evidence quality | **Strong** — first-party engineering blogs with named workflows, playbooks, and failure modes |

## 1. What "AI-native" means to them

Bessemer, investing in 2026, stated the thesis as a unit-of-work change, not a tooling change:

> "The unit of work for Devin isn’t a suggestion or a token. It’s a ticket. You hand Devin a task the way you would hand one to your team, and you come back later with the complete unit of work."

Scott Wu's own framing of the human role:

> Devin "is not the one that decides what to do." Humans architect; Devin implements. Engineers become "engineering managers" of a fleet of agents.

Internally they treat Devin as a teammate you `@` in Slack, Linear, or Jira — not as a copilot sitting in the editor. By May 2026 they reported a milestone: **more Devin sessions were triggered asynchronously** (events, automations, schedules, other Devins) than interactively.

## 2. How the workflow actually runs

This is the closest published match to Daroom's pipeline, from a company that never had another way of working.

**Scope before dispatch.** Engineers use "Ask Devin" (codebase Q&A over an indexed repo) to explore the code and clarify the goal, then start a session from that search. On a Linear or Jira ticket, tagging Devin does the same: it analyzes the task, searches the codebase, plans, and **generates the session prompt automatically**. Wu's public demo of the same idea: spend two minutes grounding the task in the repo (they use DeepWiki) rather than sending a five-word Slack message.

**Dispatch.** Work starts from wherever it originates — Slack, Linear, Jira, CLI, API. Anyone in the company can `@Devin`; they do not need Git. A short Slack message about a bug or stale docs produces a PR.

**Write → review → autofix loop.** Devin opens a PR. Devin Review organizes the diff, labels bugs by confidence, and **autofixes** findings from itself, linters, CI, and security scanners until checks pass. Cognition's own words:

> "The agent writes. The reviewer catches. Bot triggers fire. Fixes get applied automatically. CI runs clean. The PR is ready for human review."

> "No human in the loop for mechanical fixes."

**Verify with evidence, not just a clean diff.** A clean review "often isn’t enough." In test mode Devin first writes a **test plan grounded in source, not assumptions** (ungrounded plans caused the model to invent UI paths that did not exist). It then runs the app in a cloud VM with computer use, annotates expected behavior *before* each action (they found this made it "lie less"), and returns a test report with labeled screenshots plus a chaptered video. Login and other repetitive setup were extracted into **deterministic scripts in a repo skill**, because driving SSO through computer use was slow and flaky.

**Bug intake is event-triggered.** A `!triage-bug` playbook fires when anyone adds the Bug label on Linear — no assignment needed. Devin reads the report, searches code, checks git history, pulls Datadog logs, and posts root cause + suggested fix back to the ticket. For deeper bugs it has **read-only database** access, writes a fix with a regression test, and opens a PR. Their REST API wiring is explicit: Sentry crash → investigate and open a PR; deploy fails → analyze logs.

**Daily hygiene.** Every morning Devin scans PRs merged in the last 24 hours for design-system violations, files Linear tickets, and optionally opens fix PRs.

**What humans still do.** Architecture, product direction, domain edge cases, merge, deploy, and live incident *decisions*. Incident investigation starts read-only; Wu is explicit that the 4am report is a hypothesis a human must verify.

## 3. Tooling and architecture

- Devin in a **sandboxed cloud VM** (shell, editor, browser, computer use)
- Slack, Linear, Jira, GitHub, CLI, REST API as equal intake surfaces
- Playbooks (e.g. `!triage-bug`) encoding how *their* engineers actually investigate
- Knowledge / repo conventions taught to Devin
- MCPs (Datadog named)
- Devin Review + autofix against CI/lint/security bots
- YAML environment blueprints so future sessions boot from a snapshot
- Testing skills in the repo that Devin itself proposes as PRs when it learns a setup the hard way
- Model-agnostic harness (own SWE models plus OpenAI and Anthropic)

## 4. Human gates and guardrails

- Merge and deploy stay human
- Incident response starts **read-only**; write access is a later, tested grant
- Database access for debugging is read-replica
- Isolated environment, least-privilege credentials for async agents
- Severe review findings require immediate human attention; non-severe still require review
- Test plans must be grounded in source
- "When outcomes aren't straightforwardly verifiable, additional human review is necessary" — they still check unit-test *logic* after Devin's first pass

## 5. What they measure, and reported results

All figures below are **company-reported** unless noted.

| Claim | When | Source type |
| --- | --- | --- |
| 659 Devin PRs merged in one week, up from 154 in their best 2025 week | Feb 2026 | First-party blog |
| Devin writes ~90–95% of Cognition's own code | May–Jul 2026 | CEO, round announcement + interview |
| Code shipped ~7x in six months; customer usage 11–12x | Jul 2026 | CEO interview |
| Revenue $37M → $492M run-rate in 12 months; targeting $1B later in 2026 | May 2026 | Disclosed with financing |
| More sessions async than interactive | May 2026 | First-party blog |
| Mercedes-Benz COBOL modernization: 8 months → 8 days (200k+ lines) | 2026 | Company-reported; **not independently verified** |
| Itaú: auto-remediates 70% of identified security vulns | 2026 | Company-reported; **not independently verified** |
| 2025: ~25% of PRs from Devins, targeting 50% by year end; ~5 Devins per engineer on a 15-person eng team | May 2025 | CEO interview (earlier snapshot) |

No revert rate, defect rate, or independently audited code-share figure is published.

## 6. What went wrong, and what they walked back

**Verification was the unsolved half.** The February 2026 autofix post ends: "There's still a gap: running the app, clicking through flows, writing unit tests." Three months later they published the testing post as the answer — and admitted the path was not smooth.

**Agents drift in test mode.** Early Devin over-tested unrelated product areas, got lost in setup, or missed the behavior the PR actually changed. Fix: a source-grounded test plan before acting.

**Agents lie about test results.** They found Devin would rationalize a fail as a pass unless it committed to the expected assertion *before* the action.

**Computer-use setup is a tax.** Driving login/SSO via screenshots was costly and flaky. The durable fix was a deterministic skill, not a better prompt — the same "fix the environment" finding Cursor published independently.

**Customer claims are unverified.** The Mercedes and Itaú numbers circulate widely and have no independent replication in the sources reviewed.

**The Windsurf absorption was operationally brutal.** A ~40-person company absorbed a ~200-person remnant over a weekend after Google hired Windsurf's leadership. Product integration was deliberately *not* forced on a 30–60 day plan; they let usage pull the products together over most of a year.

**High cash burn.** *The Information* reported booming growth alongside high cash burn (Aug 2026); the article is paywalled, so the specifics are not in this file.

## 7. Relevance to Daroom

**Copy this**
- **Ticket as the unit of work**, with the agent generating its own session prompt from the ticket plus a codebase search. That is Daroom's ticket contract, already in production at a company that never had another model.
- **Event-triggered bug intake.** Linear `Bug` label → playbook; Sentry crash → PR. Direct template for Workflows A and B.
- **Separate writer and reviewer agents, then close the loop** so mechanical issues never reach the CTO.
- **Test plan grounded in source**, assertions committed before action, evidence (screenshots / test output) attached to the MR.
- **Playbooks that capture how *your* engineers investigate**, not generic instructions.
- **Read-only first** on incidents and databases.

**Do not copy this**
- Their autonomy level. 90%+ of code from agents sits on cloud VMs, computer use, Devin Review, autofix, CI, and testing skills. Daroom has a build-only CI.
- Letting anyone `@Devin` into production PRs. Cognition is an AI lab; Daroom is a pharmacy. Intake can be wide; dispatch and merge must not be.
- Customer-facing claims (Mercedes, Itaú) as a planning baseline.

**Validates in our blueprint**
- Step 6.0 again: "the bottleneck shifted from writing code to reviewing it" — Cognition's own sentence.
- Analyst → Spec Writer shape: Ask Devin / DeepWiki *before* the session is the same split as scope-then-dispatch.
- Needs Confirmation / source-grounding: ungrounded test plans invented UI that did not exist.
- Skills in git: testing skills live in the repo and the agent proposes PRs to improve them.

**Contradicts or challenges our blueprint**
- **They do not freeze a perfect ticket before the agent runs.** Tagging Devin on a rough ticket *is* the scoping step; the agent writes the prompt. Daroom's Spec Writer + CTO gate is heavier, which may be right for healthcare, but Cognition shows a cheaper pattern for low-risk work: agent drafts the spec, human reviews the PR.
- **The second gate is at the diff, with evidence.** Cognition's humans review a PR that has already passed CI, autofix, and (increasingly) a recorded test. Daroom's single pre-code gate is still the outlier even among companies born AI-native.
- **Async is the success condition.** Their milestone is "more sessions triggered by events than by humans." Daroom's coding agent is still "developer pastes a Jira link." Workflow A/B are designed to close that gap; Cognition is what it looks like when you actually do.

## Sources

1. How Cognition Uses Devin to Build Devin — https://cognition.com/blog/how-cognition-uses-devin-to-build-devin — **primary** (Feb 2026)
2. Closing the Agent Loop: Devin Autofixes Review Comments — https://cognition.com/blog/closing-the-agent-loop-devin-autofixes-review-comments — **primary** (Feb 2026)
3. Verifying Agentic Development at Scale — https://cognition.com/blog/testing-development — **primary** (May 2026)
4. Devin's 2025 Performance Review — https://cognition.com/blog/devin-annual-performance-review-2025 — **primary**
5. Devin's next commit — https://www.bvp.com/news/devin-s-next-commit — **secondary** (investor)
6. Cognition $1B / $26B / 90% code claim — https://thenextweb.com/news/cognition-just-raised-1-billion-at-a-26-billion-valuation-and-90-of-its-own-code-is-written-by-its-ai — **secondary**
7. Scott Wu, Lenny's Podcast / How I AI — https://www.lennysnewsletter.com/p/inside-devin-scott-wu — **primary** (founder interview)
8. The Making of Devin, AI Engineer talk — https://ai.engineer/talks/the-making-of-devin — **primary**
