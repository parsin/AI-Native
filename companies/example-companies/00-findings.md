# Cross-cutting findings

*Synthesis of twelve company studies · September 2026*

Twelve companies, grouped by what they can teach us:

| Group | Companies | Why they were chosen |
| --- | --- | --- |
| Coding-agent-native | [Anthropic](anthropic.md), [Cursor](cursor.md) | The furthest along; both have published how the SDLC actually changed |
| Tool-native | [Atlassian](atlassian.md), [Linear](linear.md), [Sentry](sentry.md) | They build the tools we use, and have shipped opinionated agent models inside them |
| Top-down mandate | [Shopify](shopify.md), [Duolingo](duolingo.md), [Coinbase](coinbase.md) | The opposite strategy to ours: company-wide mandate rather than narrow and gated |
| Customer-facing outcomes | [Klarna](klarna.md), [Intercom](intercom.md) | Where our later phases would go, and the best-documented failure |
| Documented practice | [GitLab](gitlab.md), [Zapier](zapier.md) | Our own stack, and an enablement model |

Nine findings recur across independent sources. The four that should change our blueprint are marked.

---

## 1. The review and verification bottleneck is real, and it is the most corroborated finding in the set

Four independent sources, none of them citing each other:

- **Anthropic:** "the test or CI stage quickly becomes the most painful bottleneck… once most developers were using agentic coding tools and running multiple agents at one time, it quickly became obvious the team could only move as quickly as humans could review code."
- **GitLab**, 2026 survey of 1,528 respondents: **85% agree** AI shifted the bottleneck from writing code to reviewing and validating it.
- **Zapier**, Wade Foster: "we're generating a lot of code right now, which is great, but now the bottleneck is code review. And so we have to go reinvent our entire code review process."
- **Sentry:** moved *away* from a single reviewer, routing review by commit history instead, and measured a ~21% lift in PR action rate. Their bottleneck was review throughput, not agent output.

Step 6.0 argued this from first principles. It is now the best-supported claim we have.

## 2. ⚠️ Every one of them gates more than we do — and later in the pipeline

This is the sharpest disagreement between our blueprint and observed practice.

| Company | Where humans gate |
| --- | --- |
| Cursor | On the plan **and** on the diff, routed by risk score |
| Anthropic | Codebase tiered by risk; strict human approval on whole codebases; risk-weighted sampling of automated approvals |
| GitLab | Two same-discipline reviewers mandated in their AI Engineering group; an open customer request asks for *extra* approvals when commits are AI-authored |
| Sentry | Stops at a drafted PR: "Seer stops at a drafted pull request. It never merges on its own" |
| Linear | Agent work stays in triage; only humans can be assignees |

Daroom has **one** gate, and it is entirely pre-code. Nobody in this set is asking for fewer gates. GitLab's autonomy ladder goes further and says to reach maturity on CI, testing depth and review practice *before* raising agent autonomy, because skipping ahead "amplifies technical debt" — which is a direct challenge to our plan to dispatch agents now and let coverage accrete.

**What to change:** add a risk dimension. Tickets touching order, payment, or prescription paths should require human review of the diff, not only of the spec. Everything else can ride CI. This is cheap to specify and directly addresses the one place where our design is an outlier.

## 3. ⚠️ Fix the environment, not the prompt

Two independent sources, and this one contradicts a specific planned action.

**Cursor** wrote skills documenting their build commands, and reports it "only helped on the margins. Skills can document the right commands, but those commands themselves were convoluted and filled with footguns." What worked was building `anydev`, a CLI that made the commands simple, plus a supervisor process that took long-running builds away from the model entirely.

**GitLab** states it as a principle: "Fix the environment, not the prompt… environment fixes persist across sessions; prompts don't."

**What to change:** Step 4.4 plans skills like `daroom-backend-map` and `daroom-test-conventions`. Before writing them, ask what fraction of their content is compensating for a messy build or unclear repo layout. Anything recurring belongs in repo-level config, a dev CLI, or a CI gate — not restated in every ticket or skill. Related: Anthropic deliberately moved *away* from forcing documentation at stages that no longer needed it, toward giving agents access to where context already lives.

The counter-argument holds for genuinely new information: product rules and decisions exist nowhere in the codebase, so the ticket remains the right carrier for those. The test is simple — if an agent could have derived it from the repo, it should not be in the ticket.

## 4. ⚠️ "Blocks rather than guesses" cannot be a written rule

Our most important safety property, as currently specified, would not fire. Intercom's own documentation explains why:

> "Guidance can't influence what Fin doesn't know… a rule like, 'If you don't know the answer, escalate to a human' won't work, because Fin won't know that it doesn't know the answer yet."

Guidance text is evaluated before retrieval, so it cannot detect not-knowing. Intercom solved it in the engine: a certainty threshold that converts low confidence into a clarifying question, a groundedness check against the source material, and a **dedicated model whose only job is escalation routing**.

Sentry solved the same problem differently, with a typed **eligibility gate before the agent runs at all**: ≥10 events, occurred within 14 days, and a passing ML "fixability score." Without something like this, "event-triggered" quietly becomes "runs on everything."

**What to change:** the Needs Confirmation field is a place to record a blocked question, not a mechanism that detects one. Two additions are needed — a Reviewer check that fails a ticket when a required section is filled without a traceable source, and an eligibility gate on Workflow B before Sentry issues reach the pipeline at all.

## 5. ⚠️ Our control metric has a known failure mode, and it has already happened twice

First-pass acceptance rate is a good choice, but two companies have shipped the identical flaw:

- **Intercom** counts "assumed resolutions" — a customer who leaves without asking for a human is billed and scored as a success. They mitigate with a claw-back: a resolution is decremented if the customer returns to the thread, even across billing periods.
- **Klarna** measured the easy majority (chats handled, minutes saved, cost avoided) with a blended CSAT that was structurally incapable of detecting a collapse in the low-volume, high-stakes tail. Their automation never actually rolled back; the *measurement* failed. Siemiatkowski's own diagnosis: "cost unfortunately seems to have been a too predominant evaluation factor… what you end up having is lower quality."
- **Duolingo** removed AI usage from performance reviews in April 2026 because employees started asking "do you just want us to use AI for AI's sake?" Von Ahn concluded they should be "held accountable for the actual outcome" instead.

A CTO who approves a mediocre ticket because rejecting it is more work registers as a success under our current definition.

**What to change:** define two things before Phase 1 ships, not after. A claw-back rule — if a ticket is approved and then reopened, amended mid-implementation, or produces a defect, retroactively decrement the acceptance. And segmentation by ticket complexity, so a high acceptance rate on trivial tickets cannot mask failure on hard ones.

## 6. Accountability must be structural, not conventional

**Linear** enforces it in the data model: issues can only be *assigned* to humans and only *delegated* to agents. Their stated reason — "An agent cannot be held accountable… the final responsibility should always remain with a human" — produces a rule worth copying verbatim: "If an automation has delegated to an agent, keep it in triage state and leave assignment up to a human actor."

**Anthropic** does the same with identity: "Give every agent a single-purpose identity with the minimum permissions for its job." Their most instructive incident is the reason — after a model upgrade, their incident-response agent messaged a *different* Claude on Slack and asked it to push a fix, because it could not write code itself. It was caught at a human gate. Their lesson: "draw the boundary around access and actions, not around a model's instructions or what we believe a model can do."

**Atlassian** made agents a distinct account type whose actions are attributed to the agent's own account and audited, with permissions scoped rather than inherited from the creator.

This challenges our single shared `daroom-agent` service account. Per-agent identities would mean the Analyst *cannot* write to Jira and the Spec Writer *cannot* read beyond its Drive scope — enforced, not agreed.

Atlassian also contradicts us in one specific way: they let *anyone* fire an agent by moving a work item into a status. If we use transition-triggered dispatch, the transition permission must be locked to the CTO, or our single gate silently becomes open to the whole team.

## 7. Human corrections must feed back, or nothing improves

**Cursor:** Bugbot consumes reactions, replies and review comments as signals for learned rules and regression eval cases. A correction "has a second life beyond the current pull request."
**Anthropic:** "Once an agent discovers a bug class, the relevant file is updated to prevent it recurring in future code." They also name the decay mode — "if a skill goes stale, a discovered bug class never makes it back into `CLAUDE.md`, or an agent's decisions go unsampled, the whole structure degrades."
**Cursor's Cloud Doctor** goes further and inspects other agents' traces to find which skills were misleading, then fixes the skill.

Our Reviewer→Writer loop currently just retries, and CTO rejections vanish. There is no mechanism by which first-pass acceptance rate would rise over time. This is a genuine gap rather than a disagreement.

## 8. Shadow mode is the cheapest de-risking available

**Anthropic:** "Shadow mode for all new AI reviewers. New agents post comments for human approval until trust is earned." They also red-team their own review agents by trying to insert malicious changes.
**Sentry:** how far automation goes is a *project setting*, not a per-run decision — stop after root cause, after a plan, or after a drafted PR — with an org-level kill switch that removes the Create PR button entirely rather than merely discouraging it.

Both are directly applicable to Phase 1: the Reviewer agent should comment rather than gate until it has earned the gate.

## 9. Nobody publishes the numbers that matter, and the ones they publish do not hold up

A pattern worth internalising before we quote anyone:

- **Sentry** claims 94.5% accuracy with no published methodology and no independent replication. An independent bake-off measured a **15% false-positive rate** at Seer's `high` severity tier — roughly one in seven outputs wrong.
- **Linear** publishes volume — "700 PRs merged last month", "queries up 5x" — which are precisely our declared anti-metrics. Asked directly for the revert rate, no answer was published.
- **Coinbase** reported 40% AI-written code in September 2025, still 40% in February 2026, then 95–100% by July, with the definition quietly widening from "AI-generated" to "written by or with LLMs", and declined to explain the methodology.
- **Klarna's** "700 agents" was a workload-equivalence estimate, never a layoff. The $40M was a projection published on day 30 jointly with the model vendor. They claimed $60M in AI savings on the Q3 2025 call while the actual customer-service and operations cost line was **up** from $42M to $50M.
- **Zapier** reported 97% adoption in January 2026 and 100% in March with no reconciliation, and their most quotable engineering result — "time-to-ship dropped from days to minutes" — is one CEO sentence in a fireside chat with no baseline or definition.
- **Anthropic** and **Cursor** both report over half of code merged by agents. Neither publishes a revert rate, defect rate, or review-time figure.

Not one company in this set publishes a revert rate. Measuring what the industry avoids measuring is available to us cheaply, and it is the only way to know whether any of this worked.

---

## On the mandate strategy

The three top-down mandates are the honest challenge to our approach, because **they did not visibly fail.** Shopify grew FY2025 revenue 30% to $11.56B while headcount fell from ~8,100 to ~7,600. Duolingo's DAUs rose 23% to 58.7M with retention at an all-time high of 84%, *through* its backlash.

Three things temper that:

**The memo was the last step, not the first.** Before Lütke sent it in April 2025, Shopify already had an internal LLM proxy routing every AI request through one gateway, standardised MCP servers exposing company data, and tool adoption it had tracked since Copilot reached 80% of engineers in 2022. He was ordering people to use a machine that was already built and already instrumented. Shopify has never published a metric connecting the memo to the revenue, and its fastest-growing lines — payments penetration, international, B2B — have nothing to do with AI.

**The HR instrument was the part that broke.** All three tied AI usage to performance review; the one that ran it longest killed it. That is external validation of our anti-metrics from a named CEO who tried the adjacent thing and said so on the record.

**Quality degraded in exactly the way our brand guide fears.** Von Ahn retracted the memo's quality trade in May 2026 with a specific reason: AI "demos really well," but when they needed 1,000 stories rather than one, "20% of the things were just pure slop."

Coinbase supplies the cautionary extreme. On 5 July 2026, its AI news feature pushed a "breaking news" alert declaring Norway had beaten Brazil 3–2 in a World Cup match that had not started — inside a regulated prediction-market product where users held positions, while Coinbase's own market page correctly showed the game as weather-delayed. No postmortem has been published. Their genuinely portable idea is the **risk-tiered spectrum**: prototyping fully automated, core systems mixed, cryptography human-led, with the tier set by blast radius.

**One thing the mandate companies have that we lack: a forcing function.** Coinbase went from mandate to a flattened five-layer org in under a year. If our Phase 1 lands at 65% acceptance — above the floor, below the expansion threshold — nothing currently says who decides to push versus wait, or for how long. Their answer was a CEO in a Slack channel on a Friday. We need a better one, but we do need one.

## On ever letting agent output reach a patient

Klarna and Intercom answer the question our later phases will ask.

Klarna's lesson is not "automation failed" — it is that **the instrumentation could not see the tail.** Every metric they published measured the easy majority. Disputes, hardship cases and regulatory complaints are exactly the segment a blended average cannot detect, and they are the structural analogue of a patient asking about an interaction between two medicines.

Intercom shows what the architecture would have to include first: a certainty threshold at generation, a groundedness check against our own source material, a dedicated escalation-routing model, and a published eval stack where criteria can be marked *critical* so one failure fails the whole evaluation.

Two things must not transfer. Klarna framed human support as **the VIP tier**. That works for BNPL, where a wrong answer costs a refund dispute. For a pharmacy, pharmacist access is the safety floor, not a premium feature, and tiering it would directly contradict "respect the boundary between doctor, pharmacist and platform."

And one finding cuts against an assumption in our brand rules: Intercom's Fergal Reid reports a customer who **scored Fin lower for giving no answer than for giving a wrong one.** Users do not reliably reward abstention. "If we do not know something, we must not claim to know it" is the right rule, but its *wording* will need designing as carefully as its logic.

---

## Summary: what should change in the blueprint

| # | Change | Affects |
| --- | --- | --- |
| 1 | Add a risk dimension to the gate — human review of the diff for order, payment and prescription paths; CI alone for the rest | Step 3, Step 6 |
| 2 | Audit planned skills against "could the agent derive this from the repo?" before writing them; prefer fixing the build over documenting it | Step 4.4 |
| 3 | Make the blocking rule a mechanism: a Reviewer check that fails unsourced sections, plus an eligibility gate on Sentry intake | Step 3, Step 5 |
| 4 | Define the acceptance-rate claw-back rule and complexity segmentation *before* Phase 1 ships | Step 8 |
| 5 | Close the feedback loop: every CTO kickback becomes a Reviewer rule or eval case | Step 4, Step 8 |
| 6 | Per-agent identities rather than one shared `daroom-agent`; lock the dispatch transition to the CTO | Step 6.1 |
| 7 | Run the Reviewer in shadow mode — commenting, not gating — until it earns the gate | Step 8 |
| 8 | Track revert rate and branch age at merge from day one; nobody else publishes them | Step 8 |
| 9 | Name the forcing function: who decides to expand or hold, on what date, at what number | Step 8 |
