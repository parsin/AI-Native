# Sentry

*Application monitoring and error-tracking platform whose AI agent, Seer, turns production telemetry into root-cause analyses and draft pull requests · researched September 2026*

## Snapshot

| | |
| --- | --- |
| Sector | Developer tooling — error monitoring, tracing, performance, session replay |
| Scale | ~450–456 employees (third-party trackers, mid-2026); 200,000+ software teams (CEO Milin Desai, July 2026); crossed $100M ARR in 2023 and 100,000 customers; $217M raised, $3B valuation (Series E, 2022). Current revenue is not publicly disclosed — third-party estimates vary widely and should not be relied on |
| AI-native posture since | AI Autofix closed beta 2024 → traces added to Autofix Apr 2025 → **Seer GA 17 June 2025** → AI Code Review announced Sept 2025, launched Jan 2026 → Seer Agent open beta Apr 2026 → AI grouping v2 from Apr 2026 |
| Evidence quality | **Strong on mechanics, weak on the headline accuracy claim.** Sentry's docs specify trigger thresholds, stopping points and kill switches precisely, and their engineering blog publishes their own failure modes with numbers. But the widely-repeated "94.5% accuracy" has no published methodology and no independent replication. |

## 1. What "AI-native" means to them

Sentry's claim is narrow and technical: **generic coding agents can't debug because they can't see production.** The GA post cites a Microsoft study and an external evaluation finding that *"Agents excel at localizing, but fail to root cause, resulting in partial or flawed solutions,"* then argues Seer is different because it has the telemetry. Crucially, it doesn't stuff that telemetry into a prompt: *"It is able to access this context in an agentic fashion — this means we're not just copy-pasting a bunch of Sentry context, we're exposing it to Seer as a resource just like code search."* CEO Milin Desai's framing at RAISE 2026: *"Your agent can't fix what it can't see."*

The second framing is the **"self-healing workflow"** — detect → diagnose → fix → verify, with the human moved to the end. But Sentry is explicit that automation is not headcount reduction: *"Automation is all about creating less manual work for your engineers, not reducing the number you have."*

Third, and most useful for anyone designing a review gate, Sentry's own cookbook says: *"Treat a Seer-authored PR exactly like a human one: same review, same test run. The point is to skip the diagnosis toil, not the code review."*

## 2. How the workflow actually runs

**Prerequisites.** Connect GitHub or GitLab (cloud only), select repositories, then map projects → repositories in Seer settings. Code mappings must resolve stack frames to real files; their cookbook warns that without this *"Seer can't read the relevant code and its diagnosis degrades to guesswork."*

**Three fixed steps, always in this order:**
1. **Root Cause Analysis** — Seer reasons over stack traces, breadcrumbs, distributed traces and spans, structured logs (beta), profiles, session replays, commits, connected repos, and Sentry's own docs. It streams its reasoning live, with annotations linking back to exact lines of code and telemetry.
2. **Solution Identification** — a fix plan, shown the same way.
3. **Code Generation** — a diff preview, potentially spanning multiple repositories for cross-service bugs. From here the human chooses: draft a PR, check out locally (Seer creates a branch), or hand off to an external coding agent.

**When it runs automatically.** All three conditions must hold: the issue has **≥10 events** ("to ensure it's worth investigating"), it occurred **within the last 14 days**, and it clears a **fixability score** from an ML model that estimates how straightforward the issue is to resolve.

**How far it runs is a project setting, not a per-run decision.** Three stopping points:
- *Stop after Root Cause* — explains, writes no code.
- *Stop after Plan* — proposes a fix, opens no PR.
- *Stop after PR Drafted* — opens a PR ready for review.

Sentry states the ceiling unambiguously: *"Even at its most autonomous, Seer stops at a drafted pull request. It never merges on its own."* Your setting caps automation regardless of how confident the model is.

**Handoff to a coding agent.** At step 3 only, Seer can pass its root cause and solution plan as a structured prompt to Claude Agent, Cursor Cloud Agent, or GitHub Copilot Cloud Agent, which implement in your own environment. The reason this exists is an honest admission of Seer's limits — from a Sentry-published guest post: *"Seer is a fantastic investigator, but it doesn't have a full-blown environment to apply & verify the fix. It can't spin up a dev server, can't poke at a database, can't press the button that triggers the bug 5 steps into the flow."* The external agent closes that loop: run tests, exercise the flow, then open the PR. Seer also parses your Cursor/Claude Code rules files so its output follows your conventions.

**What Sentry runs on itself.** Seer autofix is enabled across core Sentry, the docs, the MCP server and the CLI, with permission to root cause, plan, and open PRs automatically. A Slack channel receives every new Seer PR. Then an **hourly Claude routine**: pull PRs opened and unactioned in the last four hours → ask the Seer agent who is best suited to review, based on commit history in the code the root-cause analysis flagged → verify the PR is still open (skip silently if merged or closed) → assign it. Separately, a **daily Claude routine** reads ~800 overnight Seer conversations through the Sentry MCP server, pulls aggregate tool-error stats, samples both successful and failed conversations to judge *whether the agent's verdict matches its own reasoning*, then files Linear tickets only for findings not already tracked.

## 3. Tooling and architecture

- **Seer is a separate AI/ML microservice**, not a feature bolted into the monolith. It also serves the grouping-embedding path on the hot ingestion route.
- **Models:** Claude, served through **Google Vertex AI** — chosen partly so data stays in Google Cloud and Sentry avoids adding a new subprocessor.
- **Code generation runs on Claude Managed Agents.** Sentry chose this to avoid building sandboxing, lifecycle management and an agent runtime themselves; *"A single engineer integrated Managed Agents and shipped the initial version in weeks."*
- **Trace handling is the interesting engineering.** A trace can be thousands of spans. Sentry condenses it into a system-overview tree of nested and connected transactions (using transaction boundaries as service boundaries), then gives Seer tools to plug in a connected error ID or a transaction ID to expand detail on demand. This is what lets it root-cause a frontend `500` in the backend service and open PRs in **two repositories at once**.
- **Context compression for the conversational agent.** Replacing raw page dumps with structured semantic context cut page context from 85–93% of the system prompt to 50–80%; on issue detail pages, ~2,100 tokens → ~300. Measured across 14,000+ runs, tool calls per conversation and LLM-judged satisfaction stayed on par.
- **Noise control is ML, and it's layered.** Fingerprinting first (stack-trace-based, with in-app frame filtering); when fingerprinting produces a new hash, a transformer embedding of the message and in-app frames is compared against existing embeddings for that project, and merged if within threshold. It only ever *merges* new issues — *"it will never split up issues that were grouped by fingerprint."* Eligibility is gated by usable stack trace, supported platform, rate limits, stacktrace size limits, and a circuit breaker that trips if error rates spike.
- **Pricing:** $40 per active contributor per month for unlimited use ("active contributor" = anyone with 2+ PRs to a Seer-enabled repo). This replaced the June 2025 model of $20/month plus credits ($1 per fix run, $0.003 per scan).
- **Sentry MCP server** exposes all of this to external agents, including a tool to trigger root-cause analysis from a chat session.

## 4. Human gates and guardrails

- **The terminal state is a drafted PR. Always.** Nothing merges.
- **The gate is a configuration, not a habit.** Choosing "Stop after Root Cause" or "Stop after Plan" makes the more autonomous behaviour structurally unavailable, not merely discouraged.
- **Org-level kill switch.** Disabling *Enable Code Generation* in Seer Advanced Settings removes the Create PR button from the flow entirely and prevents anyone from enabling PR creation by default. Sentry will not push code to your codebase. It does not affect chat sessions that emit snippets, or workflows using your own coding agent.
- **Repository scoping** is manual: which repos Seer may touch, and a default-branch override per repo.
- **Sentry's own recommended rollout is conservative:** *"Start with a conservative automation stopping point (Stop after Solution) while you build trust in Seer's diagnoses, then move to Stop after PR Drafted once the fixes look consistently good."*
- **They name the anti-pattern themselves:** *"Expecting a merge-ready PR on every issue. Some root causes are environmental or architectural, and Seer will say so, and that diagnosis is still the useful output."* And: *"Enabling full automation on a noisy project before tuning it. Without a fixability bar and event thresholds, you'll generate PRs for issues that aren't worth fixing."*
- **A failure mode no vendor doc names, flagged by an independent reviewer:** a fix that makes the error stop without addressing why it occurred. *"Wrapping a failing call in a try/catch removes the alert and preserves the bug, and a PR that does this looks superficially like a fix."* This is the single highest-value thing to check when reviewing agent-authored patches.

## 5. What they measure, and reported results

**The headline claim — company-reported, unverified.** At GA (June 2025): Seer had *"Analyzed 38,000+ issues, identified root causes with 94.5% accuracy, saved devs over 2 years of collective time."* The CEO repeated "over 94% accuracy" in the AI Code Review press release. **No methodology, no definition of "accuracy," no evaluation set, and no independent replication has been published.** Treat this as a marketing figure. Sentry's own code-review blog is notably more careful about its internal evals: *"while these metrics provide a useful directional signal, we recognize their limitations and avoid over-indexing on them."*

**Scale — vendor marketing, co-published with Anthropic (April 2026):** 1,000,000+ root cause analyses processed annually; 600,000+ pull request reviews per month. Both parties have a commercial interest.

**Sentry's own workflow results — company-reported, and explicitly labelled preliminary.** Rolled out mid-July 2026, reported early August:
- ~**21% increase** in the action rate on Seer PRs
- ~**13% increase** in the 48-hour response rate on open PRs
- ~**12.5% increase** in close-without-merge PRs

They investigated the third figure rather than hiding it and concluded the closures were duplicate fixes or cases where the reviewer chose a more comprehensive fix. They also caveat: *"we only rolled this workflow out in mid-July, so we'll need to revisit it in a few months."*

**Noise reduction — the best-evidenced numbers Sentry publishes.**
- AI grouping v1 (Feb 2025): ~**40% reduction in new issues created**, sub-100ms end-to-end latency, with a conservative similarity threshold producing a near-zero false-positive grouping rate in internal testing.
- AI grouping v2 (rolled out from 22 Apr 2026, written up June 2026): AI grouping now prevents **70% of all new issues** from being created, up from 50% before v2. Overgrouping (incorrect merges) fell from **8% to 4%**. Inference is 6x faster; truncating embeddings from 768 to 64 dimensions cost 2% accuracy while cutting p50 HNSW lookups 4x and pgvector storage 12x.
- ML Priority Alerts (2024): ~35% average reduction in alert volume.

**Semi-independent evaluation.** A three-and-a-half-week bake-off of four AI code reviewers across 146 merged PRs and 679 findings. The data engineer discloses working at Sentry; the dataset and ingester are open-sourced. Findings: Seer was fastest to first finding (3.7 min mean, 6.8 min P95); its `critical` tier was 6/6 with zero false positives, but the sample is six; its `high` tier had the **highest false-positive rate in the dataset at 15%**; it posts no applyable diffs, only prose. The team's stated lean was a competitor, Greptile. Also flagged: Seer's GitHub check-run sometimes reports `success` while findings are live, which the authors called *"the worst version of this bug."*

**Customer case study (vendor marketing):** Honra reported 75% faster reviews and $15,000 of engineering hours saved in one week.

## 6. What went wrong, and what they walked back

Sentry is unusually forthcoming here — most of the following comes from Sentry's own engineering blog.

- **Seer took itself down, in the EU, for most of a day (21 Feb 2026).** Roughly 80–90% of requests to Seer's Issue Summary API failed, generating 40,000+ error events: ~42,000 from failed summaries, ~1,600 from spam detection, ~850 from autofix. A region-blocklisting cascade during a GCP incident was the mechanism. Seer's own analysis correctly sized the blast radius in seconds — **but the fix required human knowledge the agent didn't have.** Sentry's write-up says engineers, *"applying knowledge of provisioned throughput architecture, recognized that the PT region shouldn't have been blocklisted."* The agent found the facts; a human knew which fact mattered.
- **Their noise-reduction AI created a different kind of noise, at scale, for two years.** The v1 grouping model's aggregate overgrouping rate was 8%, *"but the kicker is that the v1 model has a tendency to overgroup errors from certain platforms... we found projects whose v1 overgrouping rates ranged from 30% to 60%. It's not uncommon to find issues in these projects that are bloated with errors representing many distinct root causes."* Merging two unrelated failures into one issue destroys exactly the signal the product exists to provide. v2 was trained on hundreds of thousands of labelled stack-trace pairs and calibrated *"to err on the side of separation when a decision is ambiguous."*
- **Their own agent hallucinates.** The daily triage routine found ~21% of sampled Seer conversations (83 of 400) hit at least one tool error, largely the agent guessing repository names one after another — *"The agent had no idea which repo it was looking for."* Two conversations showed 30–56 second hangs ending in an opaque internal error. The fix was to stop making it guess and pass the repo name in. This is a direct argument for explicit target-repo fields in the work item rather than agent inference.
- **The 94.5% figure has never been substantiated.** Searching for methodology, an evaluation harness, a benchmark, or third-party verification returned nothing. It is repeated widely — including by Sentry's CEO in a press release — on the strength of a single blog sentence.
- **Repricing.** Seer moved from $20/month plus metered credits (June 2025) to $40 per active contributor per month (Jan 2026). Arguably simpler and friendlier to heavy users, but it is a doubling of the entry price within seven months.
- **Structural constraints Sentry acknowledges or that reviewers established:** Seer is only useful if Sentry is already your error platform, otherwise adopting it is an instrumentation migration; analysis quality is capped by instrumentation quality; and Seer cannot resolve bugs where the correct behaviour is a product decision — *"If the error reveals that a business rule was implemented wrong, the correct change is a product decision, and no amount of telemetry contains it."*

## 7. Relevance to Daroom

**Copy this:** The **eligibility gate before the agent ever runs** — ≥10 events, seen in the last 14 days, and a fixability score. Daroom's Signal → Insight boundary needs exactly this: a typed, checkable set of conditions that determine whether a signal is even worth an agent run. Without it, "event-triggered" degrades into "runs on everything." Copy the **configured stopping point**: make the depth of automation a per-project setting rather than a per-run judgement, so the conservative setting is the default and moving to a more autonomous one is a deliberate, visible act. Copy the **org-level kill switch** that removes the button, not just the permission. Copy Sentry's **daily agent-quality routine** — sampling both successful and failed runs and judging whether the verdict matches the reasoning — as the mechanism for measuring Daroom's first-pass acceptance rate; Sentry's insight that *"a conversation can complete without a single tool error and still reach the wrong conclusion"* is exactly why counting successful runs is worthless. And copy the **provenance annotations**: every claim in a root-cause analysis links to the exact line of code or telemetry that supports it, which is what makes review fast.

**Do not copy this:** The unverified accuracy headline. Daroom should never publish an internal "our agents are X% accurate" number without a stated evaluation set and method — Sentry's 94.5% is a cautionary example of a figure that outran its evidence and is now quoted back at them by reviewers. Also do not copy Seer's tolerance for auto-opening PRs on a codebase with thin verification. Sentry can afford it because their CI is mature and their bugs are mostly crash-shaped. Daroom's CI runs a build with few tests, which means an auto-opened PR arrives with essentially no independent verification behind it.

**Validates in our blueprint:** (a) *Event-triggered, artifact-producing, terminating, reviewable* — Seer is the cleanest published example of all four: error event triggers, root-cause document and diff are the artifacts, the drafted PR is the terminus, and the streamed reasoning with telemetry links is the review surface. (b) *A single human gate that doubles as dispatch* — Seer's "Code It Up" button and the handoff-to-coding-agent option are the same pattern as Daroom's "Ready for CTO → TODO." (c) *Agents never invent product rules* — Sentry hits this limit hard and names it: telemetry cannot tell you what the business rule should be. That is direct external support for Daroom's "Needs Confirmation" blocking field. (d) *Deduplication as the first AI workflow, before generation* — Sentry's grouping work, like Linear's, suggests noise reduction is where agentic ML pays off earliest and most reliably; Daroom's Signal stage should probably start there. (e) *Stages owned by the system of record* — Seer's stopping points and issue statuses live in Sentry, not in the agent.

**Contradicts or challenges our blueprint:** The verification gap is the real challenge. Sentry discovered that an agent without an execution environment can diagnose but cannot confirm, and their answer was to hand off to an agent that *can* run tests, spin up a dev server, and exercise the flow. Daroom's blueprint places Verification after Implementation as a stage, but with a build-only CI the Verification stage has almost nothing to verify with. Sentry's experience says the verification environment is not a nice-to-have downstream of the agent workflow — it is what makes the agent workflow safe. Second: Daroom's plan is that the CTO is the single gate. Sentry found the opposite bottleneck — PRs piling up unreviewed — and their fix was an agent that *routes review to the person with the most commit history in the affected code*, which is a deliberate move away from a single reviewer. For Daroom's team size the single gate is defensible today, but Sentry's data (a 21% lift in action rate purely from better routing) suggests the constraint to watch is review throughput, not agent output quality. Third, and most directly relevant to the healthcare constraint: Sentry's 12.5% rise in close-without-merge and the independent finding of a 15% false-positive rate at the `high` severity tier both say the same thing — roughly one in seven to one in eight agent outputs is wrong in a way a human must catch. Daroom's phase-one rule that no agent output reaches a user is therefore not conservatism; it is calibrated to the observed error rate of the best-instrumented system in this space.

## Sources

1. Autofix (product docs) — https://docs.sentry.io/product/ai-in-sentry/seer/autofix/ — primary (vendor docs; trigger thresholds, stopping points, kill switch)
2. Build a self-healing workflow with Seer (cookbook) — https://sentry.io/cookbook/self-healing-workflow-seer/ — primary (vendor docs; "never merges on its own", pitfalls, rollout advice)
3. Event grouping (product docs) — https://docs.sentry.io/concepts/data-management/event-grouping/ — primary (vendor docs)
4. Grouping (internal engineering docs) — https://develop.sentry.dev/backend/application-domains/grouping.md — primary (vendor engineering docs; eligibility, circuit breaker)
5. Seer, Sentry's AI Debugger, is Generally Available (Jun 2025) — https://blog.sentry.io/seer-sentrys-ai-debugger-is-generally-available/ — vendor marketing (source of the unverified 94.5% claim)
6. Sentry's AI debugger now references traces for troubleshooting distributed systems (Apr 2025) — https://blog.sentry.io/sentry-ai-debugger-autofix-superpower-traces/ — primary (company engineering)
7. How we built an automated debugging workflow at Sentry (Aug 2026) — https://blog.sentry.io/automated-debugging-workflow-sentry/ — primary (company engineering; internal results and caveats)
8. Automated agent triage with Agent Tracing and Claude Routines (Aug 2026) — https://blog.sentry.io/claude-routines-agent-triage/ — primary (company engineering; the repo-hallucination finding)
9. Using a transformer-based text embeddings model to reduce Sentry alerts by 40% (Feb 2025) — https://blog.sentry.io/how-sentry-decreased-issue-noise-with-ai/ — primary (company engineering)
10. Better, faster, less wrong: Enhancing issue grouping (Jun 2026) — https://blog.sentry.io/enhancing-issue-grouping/ — primary (company engineering; the 8%→4% overgrouping disclosure)
11. Seer fixes Seer: How Seer pointed us toward a bug and helped fix an outage (Mar 2026) — https://blog.sentry.io/seer-fixes-seer-debugging-agent/ — primary (company incident write-up)
12. Building a Code Review System That Uses Prod Data to Predict Bugs (Dec 2025) — https://blog.sentry.io/building-a-code-review-system-that-uses-prod-data-to-predict-bugs/ — primary (company engineering; eval methodology and its limits)
13. Introducing Seer Agent (Apr 2026) — https://blog.sentry.io/introducing-seer-agent/ — vendor marketing
14. Your agent should understand what you see (Jul 2026) — https://blog.sentry.io/seer-agent-page-context/ — primary (company engineering; token/context measurements)
15. From 57 bugs to 1, thanks to Seer (Jul 2026, guest post) — https://blog.sentry.io/57-bugs-to-1/ — vendor-hosted guest post (source of the "Seer has no environment" admission and the Cursor handoff walkthrough)
16. Seer Autofix product page — https://sentry.io/product/seer/autofix/ — vendor marketing
17. AI Code Review product page — https://sentry.io/product/seer/ai-code-review/ — vendor marketing (pricing)
18. Sentry Announces AI Code Review (press release, Sept 2025) — https://sentry.io/about/press-releases/sentry-announces-ai-code-review/ — vendor marketing (CEO repeating the 94% claim)
19. How Sentry Built End-to-End Bug Fixing with Claude Managed Agents (Apr 2026) — https://theapplied.co/use-cases/sentry-end-to-end-bug-fixing — vendor marketing (Anthropic case study; the 1M analyses / 600k PR reviews figures)
20. Best AI Code Reviewer in 2026? 4 reviewers, 146 PRs, 679 findings (May 2026) — https://dev.to/_vjk/best-ai-code-reviewer-in-2026-we-ran-4-in-parallel-for-3-weeks-146-prs-679-findings-1c0f — semi-independent (author discloses working at Sentry; dataset open-sourced)
21. Sentry Seer Review: AI Debugging Inside Your Errors — https://ainexfinder.com/ai-tools/sentry-seer — secondary (independent review; the "silences a symptom" failure mode)
22. How Honra Cut Their Review Time by 75% with Seer AI Code Review — https://sentry.io/customers/honra/ — vendor marketing
23. Your Agent Can't Fix What It Can't See — Milin Desai, RAISE Summit 2026 — https://newsfilter.io/interviews/your-agent-can-t-fix-what-it-can-t-see-milin-desai-sentry-raise-summit-2026-04cdff70-90ef-51ec-b02f-b927a46b5b3d — secondary (interview summary; the 200,000 teams figure)
24. Sentry Series E press release (2022) — https://sentry.io/about/press-releases/sentry-raises-90-million-in-series-e-funding-to-expand-and-drive-adoption-of-developer-first-application-monitoring/ — primary (funding, valuation)
25. Lessons from Sentry — Milin Desai, First Round Review podcast — https://review.firstround.com/podcast/lessons-from-sentry/ — primary (interview; $100M ARR and 100k customer milestones)
