# Cursor (Anysphere)

*Builds the Cursor AI code editor and its cloud coding agents · researched September 2026*

## Snapshot

| | |
| --- | --- |
| Sector | Developer tooling |
| Scale | Not stated in the sources reviewed; single large monorepo |
| AI-native posture since | Cloud agents authored ~10% of merged PRs in December; a majority by July 2026 |
| Evidence quality | **Strong** — first-party engineering blog plus a detailed third-party writeup of an internal talk by a Cursor engineer |

## 1. What "AI-native" means to them

Their framing is unusual and, for Daroom, the most useful sentence in the entire research set:

> "the development environment is a product in its own right, only one whose users are agents."

Their lifecycle compressed into four connected phases: **an agent prepares a plan → a human reviews the approach → the agent implements the change and returns a demo → the team ships while running a continuous retrospective on the system.**

Engineering effort shifted away from writing code and toward "the harness around the models: context, tools, policies, evaluations, and the plumbing that turns failures into better future behavior." Their internal diagram put the frontier models in a commodity "baseline intelligence layer", with their own engineering sitting above it.

## 2. How the workflow actually runs

1. **Plan.** An agent prepares an approach before implementing.
2. **Human reviews the approach** — a gate on intent, before code exists.
3. **Agent implements** in a cloud VM preconfigured with real developer tooling, so it can boot the product and exercise the change.
4. **Agent returns evidence.** With computer use and a `recordScreen` tool, it navigates the interface it just modified, records the result, and attaches a video, screenshot, or test run to the PR. "A diff describes the implementation, while a demo exposes the behavior that users will encounter."
5. **Automated checks.** CI and clean-code checks establish a baseline; security-specific agents add another evidence source.
6. **Risk scoring routes human attention.** "A low-risk change with complete evidence can follow an automated path, while a high-risk change can summon the appropriate owner."
7. **Bugbot reviews the PR**, and human corrections feed back — see section 4.
8. **Continuous retrospective on the system itself**, via Cloud Doctor.

The reported effect on trust: "For many tasks, engineers could now confidently merge and deploy cloud agent code without ever checking out the branch locally."

## 3. Tooling and architecture

- **Cloud VMs** on Linux from a Cursor-defined Dockerfile, since most developers work locally on Macs — they had to make setup scripts OS-agnostic first.
- **`anydev`** — a custom CLI that agents use to start all services and run utility scripts, with multiple `--help` menus and a supervisor process that monitors and restarts long-running builds, "removing that responsibility from the model entirely."
- **Cursor Cloud MCP** — lets agents introspect their own environment for setup failures, egress policy, and changed secrets. They chose MCP specifically because it gave "dynamically discoverable tools with interfaces we could change without rebuilding the agent loop."
- **Cloud Doctor** — an automation that periodically checks for environment failures, distinguishes transient from salient errors, does root-cause analysis, and opens PRs. It also **inspects other agents' traces** to find which skills were misleading and which workflows are systematically slow, then fixes the skill or the environment.
- **~150 skills** in the monorepo, deliberately pruned.
- **Bugbot** for PR review; **Arize / Phoenix** for evals; Slack channels as triggers for some workflows.

## 4. Human gates and guardrails

**The plan gate.** A human reviews the approach before implementation. This is structurally the same decision as Daroom's CTO ticket gate, arrived at independently.

**Risk-based routing of the diff.** Human attention is allocated by risk score rather than spent uniformly.

**Humans retain policy, escalation, and deployment approval** even where the investigative loop is automatic.

**Corrections become permanent.** Bugbot consumes reactions, replies, and review comments as signals. When a human says "this is something you missed", the correction is incorporated into future reviews and becomes a regression case. The comment "has a second life beyond the current pull request."

**Secrets are contained structurally**, not by instruction: network egress restrictions, scoped and proxied git remote access, secret scanning in commits and commit messages, and secret redaction in tool results "which prevents the agent from reading secret values even if it tries."

**Skill hygiene as a gate.** A useful skill has "a clear trigger, required inputs, expected artifact, success signal, and owner." Skills are pruned because "every additional instruction competes for context and attention." Mature skills graduate into automations that run on an event.

## 5. What they measure, and reported results

| Claim | Source type |
| --- | --- |
| Cloud agents authored ~1 in 10 PRs merged to the Cursor monorepo in December; "more than half" by July 2026 | **Company-reported**, first-party blog |
| ~150 skills in the monorepo | Company-reported, via talk |
| "Once agents took on more of the review surface, Cursor began finding dramatically more vulnerabilities" | Company-reported, **no number given** — and they note the count "can look alarming on a slide" while reflecting an expanded detection surface |

No revert rate, defect rate, or review-time figures published. Their readiness self-test is three questions: can agents access the same tools and data a developer would; can they find skills documenting how developers actually work; can they test and verify core workflows.

## 6. What went wrong, and what they walked back

This is the most valuable section, because the first-party blog is written as a sequence of things that did not work.

**A working VM was not enough.** "Even after we had our dev setup working on Ubuntu VMs, agents were still bad at running our code. This wasn't surprising, because our devex was messy and involved learning and remembering numerous build commands, build flags, and utility scripts."

**Writing skills did not fix it** — and this is the finding Daroom should sit with:

> "We wrote skills for how to build and run many parts of the system, but this only helped on the margins. Skills can document the right commands, but those commands themselves were convoluted and filled with footguns."

The fix was building `anydev` to make the commands themselves simple. "Skills helped document how to use it, but the bigger change was that agents no longer had to juggle niche multi-step build commands, dodge hidden footguns, or babysit long-running processes."

**Agents take bad routes.** "Agents sometimes take long or contrived routes to verify their changes. They may use the wrong skill, hit avoidable issues in the VM, or follow workflows that take longer than they should."

**More instructions made things worse**, hence the pruning discipline.

**Video evidence is bounded.** "Video evidence still covers an exercised path, so tests and static checks carry the wider state space" — an honest limit on demos as proof.

## 7. Relevance to Daroom

**Copy this**
- **Attach evidence to the merge request.** Daroom has no computer-use agents and does not need them, but the coding agent can attach test output and a summary of which acceptance criteria it verified. This makes the human reviewer's job checking evidence rather than reconstructing behaviour, and it is nearly free.
- **Make CTO kickbacks improve the system.** This is a real gap in Daroom's blueprint: the Reviewer→Writer loop currently just retries, and the CTO's rejections vanish. Every kickback should become a rule or an eval case for the Reviewer agent. Without this, first-pass acceptance rate has no mechanism to rise.
- **The skill specification.** Require every Daroom skill to declare a trigger, required inputs, expected artifact, success signal, and owner — and prune on that basis. Better than accumulating skill files.
- **Risk-based routing of review attention**, matching Anthropic's tiering.
- **Structural secret containment** if agents ever touch environments with credentials.

**Do not copy this**
- Cloud VMs, computer use, recorded demos, Cloud Doctor, ~150 skills. All of it is downstream of a scale Daroom does not have, and each piece is significant infrastructure.
- Their autonomy level, for the same reason as Anthropic: it rests on a verification architecture Daroom has not built.

**Validates in our blueprint**
- **The plan gate.** Cursor gates the approach before implementation; Daroom gates the ticket before dispatch. Two independent designs converged on the same place, which is meaningful support for Step 3's core bet.
- **Skills belong in the repository.** Their 150 skills live in the monorepo, and Cloud Doctor edits them. Daroom's Step 4.5 action — moving skills out of a personal directory into git — is the same move.
- **Explicit target repo.** Their agents needed the repo made legible; Sentry independently found agents guessing repository names. Daroom's mandatory Repo field is well supported.

**Contradicts or challenges our blueprint**
- **The biggest challenge in the whole research set: fixing the environment beats documenting it.** Daroom's Step 4.4 plans skills like `daroom-backend-map` and `daroom-test-conventions` to teach agents the codebase. Cursor tried exactly that and reports it "only helped on the margins" because the underlying commands were the problem. GitLab reached the identical conclusion — "fix the environment, not the prompt… environment fixes persist across sessions; prompts don't." Two independent sources agreeing means Daroom should ask, before writing those skills, whether a single well-documented dev CLI and a cleaner build path would deliver more than the skill files would.
- **More context is not monotonically better.** Cursor prunes skills because instructions compete for attention. Daroom's Step 3 adds five sections to every ticket and Step 4.6 argues for domain-scoped retrieval. The scoping instinct is right, but the ticket expansion should be watched for the same effect — if first-pass acceptance falls as the template grows, the template is the cause.
- **They gate the diff as well as the plan.** Risk-scored routing means high-risk changes still summon a human reviewer after the code exists. Combined with Anthropic's risk tiering and GitLab's two-reviewer mandate on AI-authored code, Daroom's single pre-code gate looks like the outlier.

## Sources

1. How we set up our cloud agent environment — https://cursor.com/blog/cloud-agent-environment — **primary** (first-party engineering blog, July 2026)
2. Inside Cursor's agent factory: how it verifies AI-written code — https://arize.com/blog/inside-cursors-agent-factory-how-it-verifies-ai-written-code/ — **secondary** (third-party writeup of a talk by a Cursor engineer; vendor blog of an eval tooling company, so treat framing with care while the quoted specifics are attributable)
