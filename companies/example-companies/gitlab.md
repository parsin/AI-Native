# GitLab

*All-remote DevSecOps platform vendor whose company handbook, engineering docs, and merge requests are public by default · researched September 2026*

## Snapshot

| | |
| --- | --- |
| Sector | DevSecOps / developer tooling SaaS (publicly listed; investor relations at ir.gitlab.com) |
| Scale | ~3,266 practitioners surveyed for its own annual report (not headcount); no verified 2026 employee or revenue figure found in this pass. Its Orbit project alone lists "contributions from 75+ GitLab team members" |
| AI-native posture since | GitLab Duo AI features from 2023; agentic practice codified publicly during 2025–2026 (AI Operating Principles Jan 2026, AI in DevEx Mar 2026, AI-Assisted Development Playbook Mar 2026) |
| Evidence quality | **Strong.** GitLab's handbook, engineering docs, issues, and merge requests are public, so we can read the actual internal rules and the actual failures. Two caveats: several handbook links point to internal-only pages, and all survey numbers are vendor-commissioned (Harris Poll, paid for by GitLab, marketing a product GitLab sells) |

## 1. What "AI-native" means to them

GitLab's public position is that the value of AI in software development is not code generation but *governed* code generation. Its June 2026 AI Accountability Report defines "AI accountability" as being able to answer three questions about any line of AI-generated code: where did it come from, what was it meant to do, and who is responsible for it in production.

Internally, the framing is a **harness**, not an assistant. The AI-Assisted Development Playbook describes three components — context (`AGENTS.md` + Skills), constraints (CI gates), and garbage collection (automated cleanup) — arranged as a loop, and five core principles that read as an argument against prompt-centric thinking:

1. Failing test before every feature. "Never give an agent a task without a failing test. The test defines 'done' for the agent."
2. Fix the environment, not the prompt. "Environment fixes persist across sessions; prompts don't."
3. Constraints are multipliers. "One CI gate catches more bugs than a thousand lines of prompt instructions."
4. Repo is the single source of truth. "Not in Slack, not in a Google Doc."
5. Ask the agent to challenge you. Agents are agreeable by default; instruct them to find flaws.

The playbook also publishes a five-level autonomy ladder (Baseline → Pair → Conductor → Orchestrator → Harness) with an explicit gate: "Skipping to level 4 or 5 without the right infrastructure produces unreliable output and amplifies technical debt."

## 2. How the workflow actually runs

The documented loop is: fetch issue → collaborate on plan → write tech spec → agent implements → automated verification (CI + tests) → adversarial review → open MR → garbage collection.

Concretely, on GitLab.com:

- **Issue → MR is a first-class trigger.** The Developer Flow creates a draft MR from an issue when a service account is assigned to the issue or "Implement work item" is clicked. Trigger events are `Mention` and `Assign`.
- **Review feedback is also a trigger.** You mention the Duo Developer service account on a review thread and it addresses the feedback, or splits out-of-scope changes into a separate MR, or resolves merge conflicts.
- **CI failures are a trigger.** The Fix CI/CD Pipeline Flow reads pipeline logs, MR changes, and repo contents; it posts inline suggestions on the source branch when the fix is in-diff, and opens a *new* MR when the fix reaches outside the diff.
- **Every flow run is a session with a CI job.** Flows triggered from the UI run in GitLab CI/CD on runners tagged `gitlab--duo`, and their traces are retrievable as JSONL. Sessions are listed under AI → Sessions.
- **AI review runs before human review, not instead of it.** The DevEx team's documented sequence: trigger Duo's review summary, fix the mechanical issues it flags, then assign human reviewers with the summary as context.

On branching, GitLab's published guidance is deliberately conservative. Its branching-strategies doc opens with "for many teams, the simplest approach is sensible and effective" — branch off `main`, merge back to `main` — and closes the section with "Don't implement a strategy that is more complex than your product needs." The GitLab Flow document targets branch *lifetime* rather than branch *model*: "If you need to keep a feature branch open for more than a day, there are a few strategies to keep it up-to-date... You could also use feature toggles to hide incomplete features so you can still merge back into `main` every day." Its migration guidance lists "you use branches because your product does not support feature flags" as a workflow to revisit. Internally, GitLab's own feature-flag handbook is blunt about why flags exist: "Feature flags are the shim that gets us to Continuous Delivery with our monorepo and without having to deploy the entire codebase on every change." I found **no** published GitLab position that AI-increased throughput specifically requires abandoning feature branching.

## 3. Tooling and architecture

- **Context files.** Three layers: global (`~/.claude/CLAUDE.md`, ~20 lines), project (`AGENTS.md` at repo root), module (`AGENTS.md` in subdirectories, "use sparingly"). Advice: keep files under ~200 lines, include actual commands not tool names, and maintain an "Off Limits" section (migrations, CI config).
- **Skills in the repo.** Small markdown files with name, description, instructions — versioned and reviewed like code. The playbook contrasts them with MCP on cost: "A skill is two lines (name + description) and loads instantly. An MCP tool definition (like `glab`) can consume ~30k input tokens."
- **Codified review rules.** `.gitlab/duo/mr-review-instructions.yaml` defines project-specific review criteria, scoped by `fileFilters`. Explicit guidance not to duplicate what linters catch: "If RuboCop, or Danger can catch it deterministically, let them — it's cheaper, faster."
- **CI as the enforcement surface.** Published examples of what to gate: layer boundaries (structural test), forbidden patterns (custom cop), API schemas (contract tests), secrets and dependency scanning, and a **test-count guard** — a CI job that fails if the test count drops without an explicit label, because deleting tests to make them pass is "a known failure mode."
- **Agent execution config.** `.gitlab/duo/agent-config.yml`, read **only from the default branch** ("files committed to other branches are ignored, even when a flow runs from those branches"), controls setup scripts, caching, ID tokens, and image. Sandboxing via privileged runners.
- **Provenance in the repo.** GitLab's docs treat `.ai/` instruction files as a separately reviewed surface with named DRIs in CODEOWNERS, and warn: "There is no gradual rollout and no feature flag. A regression in an instruction file degrades every contributor's agent output immediately."

## 4. Human gates and guardrails

- **AI Engineering group rule: two reviewers.** "Every MR gets two reviewers from the relevant specialty. No single-review merges unless it's an S1-level situation." Plus: "Never merge code you don't fully understand or can't defend" and "Test code you review locally at all times."
- **Coverage is a hard gate for that group.** "Coverage jobs must pass for FE and BE changes. No exceptions."
- **No time pressure on reviewers.** "Time pressure is never a justification for lowering review quality." If a deadline can't hold, escalate instead.
- **AI-assistance disclosure labels.** The DevEx team requires a `devex-ai-assistance::1`–`::5` scoped label on every MR before merge (1 = no AI, 5 = fully AI-driven). Stated purpose includes calibrating review depth: "it helps the team calibrate expectations around review depth for heavily AI-assisted MRs."
- **Auto-generated MRs are never auto-merged.** The weekly AI-principles distillation sync opens MRs automatically and "a human must verify that the distilled changes faithfully reflect the source-doc updates before merging."
- **Risk-tiered rigour.** Infrastructure Platforms' AI principles: infra config, observability, anything with SLAs or on-call implications gets "the same rigorous review regardless of how they were produced. Plausible is not the same as correct." Low-stakes internal tooling explicitly does not.
- **Approvals by authorship are still a gap.** A customer-driven issue (#578758, Oct 2025) requests conditional approval rules that require *extra* approvals when an MR contains commits authored by an AI service account. As of this research it is a feature request, not a shipped capability.

## 5. What they measure, and reported results

**Global DevSecOps Report, 9th annual (Nov 2025, Harris Poll, n=3,266) — company-reported, vendor-commissioned:**
- Teams lose **7 hours per team member per week** to inefficient processes.
- **97%** are using or planning to use AI in the SDLC; only **37%** would trust AI with daily tasks without human review.
- **73%** have experienced problems with code created by "vibe coding."
- **82%** deploy to production at least weekly; **60%** use >5 dev tools, **49%** use >5 AI tools.
- **76%** believe easier coding means *more* engineers, not fewer. **70%** say AI makes compliance management harder.
- GitLab's own blog states AI-generated code "now accounts for 34% of all development work" per this report.

**AI Accountability Report (June 2026, Harris Poll, n=1,528) — company-reported, vendor-commissioned:**
- **85%** agree AI has shifted the bottleneck from writing code to reviewing and validating it.
- **80%** say their org adopted AI tools faster than it developed policies to govern them.
- **43%** cannot reliably distinguish AI-generated from human-written code in their own codebase.
- **82%** say AI-generated code risks a form of technical debt they are not prepared to manage; **73%** are concerned about maintainability.
- **87%** are confident they could determine within 24 hours whether AI code contributed to a production incident — yet **34%** of organizations that had an incident could not actually make that determination.

**Internal engineering result — company-reported via the public handbook, supporting detail internal-only:**
- Orbit / Knowledge Graph: "135K-line Rust codebase, 95% AI-generated, 4 engineers, 259 MRs, 2 weeks. Worked because CI, `AGENTS.md`, and architecture docs were in place from day one." The public repo separately shows Orbit later drew contributions from 75+ team members, so the 4-engineer figure describes an early phase, not the project's life.

**Product claims — vendor marketing, not independently verified:**
- GitLab's CPO states that in internal testing with Orbit's context graph, agents ran "up to 11x faster, require 4.5x fewer tokens, and have 45x fewer hallucinations."
- A July 2025 C-suite survey (n=2,786 executives) reports **$28,249 saved per developer annually** — self-reported executive estimates, extrapolated to a "$750B+" global figure. Treat as marketing.

**One published operational number worth noting:** GitLab's Code Review Guidelines set a `Review-response` SLO of **under 2 business days** for MRs from team members, with a requirement to tell the author within 36 hours if you can't meet it.

## 6. What went wrong, and what they walked back

Unusually, GitLab documents its own course corrections in public.

**They walked back a volume-first phase.** The AI Engineering group's Operating Principles page (Jan 2026) contains a section titled "Shift from Speed to Stability" whose text is a direct admission: *"The early phase prioritized shipping volume. From now on, the priority is robustness, clarity, and correctness. 'Less is more' applies."* The same page reinstates two mandatory reviewers, no-exceptions coverage jobs, and a rule against pressuring reviewers — i.e. it re-tightens gates that a speed-first phase had loosened.

**Their agent-authored documentation pipeline shipped real defects.** GitLab's AI principles distiller auto-generates rule files from source docs. Public merge requests !240472 and !240886 enumerate observed failure classes from the first production runs: over-distillation (pulling in far more than what changed), duplicated rules across sections, "ungrounded / non-actionable tooling claims," noisy stylistic-rewrite diffs, and — described as the *dominant* defect — **dropping still-valid rules** because they were absent from a truncated diff. Two sync MRs were closed outright "in favor of a clean re-distillation." The fix was a constraint, not a better prompt: a rule forbidding diff-based removals, plus "when unsure, keep the item." They also opened issue #604659 specifically to track distillation content loss "so the failure rate is measurable rather than anecdotal," and #611145 for a distiller defect found in a single weekly run.

**They discovered agent-generated diffs need a *different* review posture.** Their docs conclude that because these diffs are machine-generated from prose, Duo's findings on them are "unusually high-signal. Treat them as a review queue to work through, not as noise to dismiss" — and require every finding to be classified into content defect / content gap / distiller defect / judgment call before anyone acts on it.

**Not found:** no public evidence that GitLab restricted or banned AI-generated community contributions, deprecated a major Duo agentic capability, or published a post-incident report attributing a production incident to AI-generated code. Searched for AI-contribution policy restrictions, Duo deprecations, and AI-attributed incidents.

## 7. Relevance to Daroom

**Copy this:**
- **The five core principles, verbatim, into your repo's `AGENTS.md`.** Especially "fix the environment, not the prompt" and "constraints are multipliers." They are free and they resolve arguments.
- **The test-count guard.** A CI job that fails when test count drops without an explicit escape label. This is the cheapest possible defence against the exact failure mode your plan creates: an agent that must produce tests, and can make them pass by deleting them.
- **`AGENTS.md` with an "Off Limits" section**, including migrations and CI config — and Daroom's cross-repo release-pair rules. Under 200 lines. In git, per repo. This is the immediate destination for the skills currently sitting in one engineer's home directory.
- **An AI-assistance label on every MR (1–5).** One scoped label, applied by the author. It costs nothing, and it gives the CTO the only honest basis for varying review depth. It is also the provenance signal Daroom's ticket-to-MR chain otherwise lacks at the diff level.
- **`.gitlab/duo/mr-review-instructions.yaml` — or its equivalent as a Hermes/OpenClaw review skill** — with GitLab's discipline: codify only what needs judgement, never what a linter can catch deterministically, and scope every rule with file filters or it becomes noise.
- **A `Review-response` SLO.** GitLab uses under 2 business days. Pick a number and write it down, because agent throughput will make review latency the visible bottleneck.

**Do not copy this:**
- **The two-reviewer rule.** GitLab's AI Engineering group requires two same-discipline approvals per MR. At Daroom's size that is not a gate, it is a stop.
- **Duo Agent Platform's execution architecture** (service accounts, composite identity, `gitlab--duo`-tagged runners, sandboxed privileged executors, push-rule exemptions). It's the right shape at GitLab's scale and enormous overhead at yours. Keep Hermes/OpenClaw and borrow only the pattern: agent runs are CI jobs with retrievable traces.
- **The maturity grid as a process artifact.** Score yourselves once on the four dimensions, act on the gaps, and don't turn it into a recurring ritual.
- **Their survey numbers as evidence of anything.** Both major reports are Harris Poll studies commissioned by a company selling the remedy. Useful as a description of the industry's stated anxiety; useless as proof.

**Validates in our blueprint:**
- **Testing is the binding constraint — GitLab says so twice.** "Failing test before every feature" is principle #1. And 85% of respondents to their 2026 report agree AI shifted the bottleneck from writing code to reviewing and validating it. Your reading of your own CI gap is correct and well-supported.
- **Coverage should accrete with normal work.** GitLab's Level-2 rung is exactly this: agents write characterization tests around existing behaviour, humans review and commit them, and CI then makes refactors safe. That is your plan, stated by someone who has run it.
- **Deferring the trunk-based decision is defensible.** GitLab's own advice is "don't implement a strategy that is more complex than your product needs," and it ships GitLab.com itself on feature branches plus merge requests. Nothing published ties AI throughput to a required branch-model change.
- **Anti-metrics are right.** GitLab's report itself makes tool count a *problem* indicator (60% use >5 dev tools, 49% >5 AI tools, 7 hours/week lost). Counting AI tools is counting the disease.
- **Skills belong in git.** GitLab treats `.ai/` files as a reviewed surface with named owners, precisely because "every agent session is affected. There is no gradual rollout and no feature flag."

**Contradicts or challenges our blueprint:**
- **Your single gate sits before the code exists; GitLab's sits after.** The CTO approving a ticket is an approval of *intent*. GitLab's entire published practice concentrates gating on the diff — two reviewers, mandatory coverage, AI review pre-pass, and a live customer request (#578758) to require *more* approvals for AI-authored commits, not fewer. This is the sharpest challenge in this file: as long as CI has no tests, Daroom's ticket gate is the *only* gate, and it is gating the wrong artifact. Adding tests isn't a phase-two nicety; it is what makes a single gate coherent at all.
- **GitLab would sequence you differently.** Its autonomy ladder says reach maturity Level 2 across CI, context, testing depth, and review practice *before* going past the lowest autonomy level, and warns that skipping ahead "amplifies technical debt." On Testing Depth ("No meaningful coverage") and CI ("CI exists, no custom rules") Daroom is at Level 0–1. Your blueprint dispatches agents now and grows coverage alongside. That is a real disagreement, and the honest mitigation is to make the test-count guard and a required-tests check land in the *same* week as the first agent dispatch, not later.
- **"Fix the environment, not the prompt" cuts against a ticket-as-prompt design.** Daroom loads non-goals, data-model touchpoints, and expected tests into the Jira ticket. GitLab's position is that anything durable belongs in the repo or CI, because prompts don't persist across sessions. Keep the ticket for what is genuinely per-task (intent, scope, non-goals) and move everything recurring — conventions, expected test patterns, off-limits paths — into `AGENTS.md` and CI gates. Otherwise every ticket re-litigates the same rules and drifts.
- **Branch *lifetime* is the metric, not branch *model*.** GitLab's guidance is that a feature branch open more than a day needs a mitigation, and lists feature toggles as one. So the deferred decision is defensible, but the trigger you plan to revisit on — "real merge-conflict data" — is the wrong instrument. Instrument branch age at merge instead: it is available today from the GitLab API, it moves first when agents increase throughput, and it will tell you when flags stop being optional.
- **Provenance is a known, unsolved industry problem — plan for it now.** 43% of their respondents cannot distinguish AI from human code in their own repo, and 34% of those who had an incident could not determine whether AI code contributed. Daroom's ticket → branch → MR derivation is a genuine head start. Don't waste it: add the assistance label and a `Co-Authored-By`-style trailer from day one, while the volume is small enough for a backfill to be trivial.

## Sources

1. AI-Assisted Development Playbook | The GitLab Handbook — https://handbook.gitlab.com/handbook/engineering/workflow/ai-assisted-development/ — primary (company handbook)
2. Operating Principles (AI Engineering groups) | The GitLab Handbook — https://handbook.gitlab.com/handbook/engineering/ai/operating-principles/ — primary (company handbook)
3. AI in Developer Experience | The GitLab Handbook — https://handbook.gitlab.com/handbook/engineering/infrastructure-platforms/developer-experience/ai/ — primary (company handbook)
4. AI Usage Principles (Infrastructure Platforms) | The GitLab Handbook — https://handbook.gitlab.com/handbook/engineering/infrastructure-platforms/ai_usage_principles/ — primary (company handbook)
5. Code Review Guidelines | The GitLab Handbook — https://handbook.gitlab.com/handbook/engineering/workflow/code-review/ — primary (company handbook)
6. Feature flags in development of GitLab | The GitLab Handbook — https://handbook.gitlab.com/handbook/product-development/how-we-work/product-development-flow/feature-flag-lifecycle/ — primary (company handbook)
7. Branching strategies | GitLab Docs — https://docs.gitlab.com/user/project/repository/branches/strategies/ — primary (official docs)
8. GitLab flow (doc/topics/gitlab_flow.md, in-repo source) — https://gitlab.com/gitlab-org/gitlab/-/blob/master/doc/topics/gitlab_flow.md — primary (official docs)
9. Developer Flow | GitLab Docs — https://docs.gitlab.com/user/duo_agent_platform/flows/foundational_flows/developer/ — primary (official docs)
10. Code Review Flow | GitLab Docs — https://docs.gitlab.com/user/duo_agent_platform/flows/foundational_flows/code_review/ — primary (official docs)
11. Fix CI/CD Pipeline Flow | GitLab Docs — https://docs.gitlab.com/user/duo_agent_platform/flows/foundational_flows/fix_pipeline/ — primary (official docs)
12. Configure flow execution | GitLab Docs — https://docs.gitlab.com/user/duo_agent_platform/flows/execution/ — primary (official docs)
13. Reviewing GitLab AI instruction files | GitLab Docs — https://docs.gitlab.com/development/ai_instruction_files_review/ — primary (official docs)
14. Harden distillation reconcile and dedup rules (!240886) — https://gitlab.com/gitlab-org/gitlab/-/merge_requests/240886 — primary (public merge request; documented failure classes)
15. Tighten principle distillation for fidelity and reviewability (!240472) — https://gitlab.com/gitlab-org/gitlab/-/merge_requests/240472 — primary (public merge request)
16. Require additional approvals for MRs with AI-authored commits (#578758) — https://gitlab.com/gitlab-org/gitlab/-/issues/578758 — primary (public issue; feature request, not shipped)
17. GitLab Survey Reveals the "AI Paradox" (9th Global DevSecOps Report, Harris Poll, n=3,266) — https://ir.gitlab.com/news/news-details/2025/GitLab-Survey-Reveals-the-AI-Paradox-Faster-Coding-Creates-New-Bottlenecks-Requiring-Platform-Solutions/default.aspx — vendor-commissioned survey / marketing
18. GitLab Research Reveals Organizations Are Generating AI Code Faster Than They Can Control It (AI Accountability Report, Harris Poll, n=1,528) — https://about.gitlab.com/press/releases/2026-06-23-gitlab-research-reveals-organizations-are-generating-ai-code-faster-than-they-can-control-it/ — vendor-commissioned survey / marketing
19. Developers are now validating code they didn't write — The New Stack — https://thenewstack.io/gitlab-ai-code-governance/ — secondary (interview with GitLab CPO; contains unverified product claims)
20. GitLab C-Suite Survey: $750B+ in Value (n=2,786 executives) — https://about.gitlab.com/press/releases/2025-07-29-gitlab-c-suite-survey/ — vendor marketing (self-reported executive estimates)
21. Orbit / GitLab Knowledge Graph — README and AGENTS.md — https://github.com/gitlabhq/orbit-knowledge-graph — primary (source repository)
