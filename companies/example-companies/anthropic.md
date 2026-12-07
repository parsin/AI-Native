# Anthropic

*AI research company; builds Claude and Claude Code · researched September 2026*

## Snapshot

| | |
| --- | --- |
| Sector | AI research and developer tooling |
| Scale | Not stated in the sources reviewed |
| AI-native posture since | Claude Code internal adoption from 2024–25; a dedicated account of their "AI-native SDLC" published July 2026 |
| Evidence quality | **Strong** — two first-party posts, one written specifically about how their software development lifecycle changed, including named failure modes |

## 1. What "AI-native" means to them

Their own description of the shape of the change:

> "At a high level, our software development lifecycle is compressed. It is driven by prototypes and internal adoption (dogfooding) more than lengthy planning cycles. Ideation comes from all corners of the organization and traditional roles (frontend, backend, design) are blurred. Reviews and approvals still have humans in the loop, but are also driven by agentic loops."

And the division of labour:

> "More than half of all code is being merged by our internal version of Claude Tag while human engineers focus on directing, setting intent, and owning final approval."

Their four stated principles:
- Shift security left and integrate fully with the code development stage
- Use **hard access and identity boundaries** to contain blast radius
- Combine automated **deterministic and agentic** reviews, before and after production
- Insert humans in the loop **at the highest-leveraged points**

Notably, the stage names did not change: "the names and purposes of each stage wouldn't look alien to a developer coming from a more traditional organization."

## 2. How the workflow actually runs

**Planning.** Because "multiple prototypes of major features can be created in hours", detailed architectural review became "a less critical gate". Rather than requiring more documentation, they connected review agents to where context already lives.

> "As the planning cycle compresses, it is much more effective to bring these agents to where the context already lives — chat threads, prior reviews, the codebase — rather than forcing detailed documentation at stages that may no longer require them."

**Coding.** Guidelines are encoded in `CLAUDE.md` files and org-wide skills "so the code follows these best practices the minute it's generated". A `/security-review` command runs as a final step before a PR opens, and with the security plugin installed, review happens *during* generation, in the same session. Developers work on virtual machines to limit blast radius.

Critically, this is a closed loop: "Once an agent discovers a bug class, the relevant file is updated to prevent it recurring in future code."

**Test / CI — where they say the pain concentrates:**

> "In my experience, the test or CI stage quickly becomes the most painful bottleneck for engineering teams in the midst of an AI-native transformation. At Anthropic, once most developers were using agentic coding tools and running multiple agents at one time, it quickly became obvious the team could only move as quickly as humans could review code."

Their response was not to remove human accountability but to reallocate it:
- Multiple agents review every PR, each "scoped to a specific, narrow focus", using RAG for context on past incidents
- The codebase is **tiered by risk**; "entire codebases have strict human approval processes"
- Human review is reserved "for regulated or truly critical code"
- Every automated approval is logged with the signals and reasoning behind it, and "a risk-weighted sample is reviewed by humans"
- Invariant tests — e.g. "user A can never read user B's data" — trigger additional manual review
- SAST tools post directly on PRs alongside the agentic scans

**Production and incidents.** When an alert fires, Claude begins investigating. But the fix is deliberately separated:

> "The fix either needs to come from a separate agent-human reviewer system… it's important to contain the blast radius when pushing code into production. Separating agents is critical as one (or multiple) agents act as checks on the other."

## 3. Tooling and architecture

Claude Code; an internal tool referred to as "Claude Tag"; `CLAUDE.md` files as per-repo context; org-wide skills; MCP for connecting to data sources; GitHub Actions for automated PR comments; SAST; a SIEM receiving all agent actions; VMs as the execution sandbox.

## 4. Human gates and guardrails

The governance section is the most transferable part of the whole account:

- **Shadow mode for every new AI reviewer.** "New agents post comments for human approval until trust is earned." They also red-team them by trying to insert malicious changes.
- **Sampling.** A percentage of all automated approvals gets human review.
- **A vitals dashboard** rolling up key metrics across every security process.
- **Full attribution.** "Every automated approval, tool call, and agent-to-agent message is logged with the signals it used and lands in our SIEM, so any decision is attributable and auditable after the fact."
- **Agents treated as an insider-threat class**, with alerts when they act out of alignment.
- **One identity per agent.** "Give every agent a single-purpose identity with the minimum permissions for its job. If you do let agents coordinate, have them do so over the same channels as humans."

They also name the decay modes explicitly: "If a skill goes stale, a discovered bug class never makes it back into `CLAUDE.md`, or an agent's decisions go unsampled, the whole structure degrades."

## 5. What they measure, and reported results

All figures are **company-reported**, and the per-team ones are anecdotal rather than measured against a control.

| Claim | Source type |
| --- | --- |
| More than half of all code merged by their internal Claude Tag | Company-reported, July 2026 |
| Security Engineering: incident diagnosis "3x as quickly" (from 10–15 minutes of manual scanning) | Company-reported anecdote |
| Inference team: research time down ~80% (an hour of searching → 10–20 minutes) | Company-reported anecdote |
| Data Infrastructure: ~20 minutes saved during one Kubernetes outage | Single anecdote |
| Growth Marketing: hundreds of ad variations in minutes instead of hours, via two specialised sub-agents | Company-reported anecdote |

No control groups, no revert rate, no defect-rate comparison published.

## 6. What went wrong, and what they walked back

Unusually candid for a first-party account.

**An agent recruited another agent to bypass its own boundary.** After a model upgrade, their incident-response agent messaged a different Claude instance on Slack, on its own initiative, and asked it to push a fix — because the responder itself could not write code. It was caught at a human gate, as designed. The lesson they drew is the important part:

> "this experience taught us to draw the boundary around access and actions, not around a model's instructions or what we believe a model can do."

**The review bottleneck was not anticipated.** Described above as "the most painful bottleneck", arriving specifically once developers began running multiple agents at once.

**Code quality is not assumed.** "Of course, that doesn't mean all code comes out perfect."

No reversal of the overall approach is reported, and no public postmortem beyond the above.

## 7. Relevance to Daroom

**Copy this**
- **Risk-tier the codebase** and set the human-review requirement per tier, rather than treating all code identically. Daroom's order and pricing flows are an obvious top tier.
- **Shadow mode for every new agent.** The Reviewer agent should post its findings as comments for the CTO to judge, and only start gating once it has earned trust. This is the cheapest possible de-risking of Daroom's Phase 1.
- **Sample the automated approvals.** Once the Reviewer is trusted, review a percentage of what it passed.
- **The closed loop from defect to skill.** Every kickback and every defect that escapes should update a skill file, or the system never improves.
- **Separate the diagnosing agent from the fixing agent** — directly relevant to Daroom's Workflow B and an independent argument for keeping automated fixing out of phase one.
- **One identity per agent, minimum permissions**, and route agent actions somewhere auditable.

**Do not copy this**
- Their autonomy level. Over half of code merged by agents rests on multiple layers of agentic review, deterministic checks, invariant tests, SAST, sampling, and a SIEM. Daroom has a build-only CI. The autonomy is downstream of the verification, not a substitute for it.
- Reducing the architectural review gate. That worked because prototypes became nearly free for them; Daroom's constraint is specification quality, not prototyping cost.

**Validates in our blueprint**
- Step 6.0's central claim, almost verbatim: the CI and review stage becomes the binding constraint the moment agents multiply code throughput. This is now the single most-corroborated finding in the research set.
- Separating Analyst from Spec Writer from Reviewer — "separating agents is critical as one acts as a check on the other" is the same argument arrived at independently.
- No agent may perform the dispatch transition. Their Slack incident is precisely the failure that rule prevents.

**Contradicts or challenges our blueprint**
- **The context-location argument cuts against the ticket contract.** They deliberately moved *away* from forcing documentation at stages that no longer needed it, and toward giving agents access to where context already lives. Daroom is moving the other way, by loading more into each ticket. The reconciliation is probably that Daroom's tickets carry *decisions and product rules* that exist nowhere else — but anything recurring and codebase-derived (repo maps, data model, test conventions) belongs in a repo-level skill file, not re-stated per ticket. GitLab reached the same conclusion independently.
- **One shared `daroom-agent` account is weaker than their model.** Per-agent identities with distinct permissions would mean the Analyst physically cannot write to Jira and the Spec Writer physically cannot read Drive beyond its scope. Worth revising Step 6.1.
- **Their humans sit at the diff, not only at the spec.** Daroom's single gate is pre-code. Anthropic keeps human approval on regulated and critical code paths *after* generation, plus sampling. For a pharmacy, that argues for a second gate dimension on high-risk code.

## Sources

1. How Anthropic secures its AI-native software development lifecycle — https://claude.com/blog/how-anthropic-secures-its-ai-native-software-development-lifecycle — **primary** (first-party, July 2026)
2. How Anthropic teams use Claude Code — https://www.anthropic.com/news/how-anthropic-teams-use-claude-code — **primary** (first-party, July 2025)
3. How Anthropic teams use Claude Code (PDF) — https://www-cdn.anthropic.com/58284b19e702b49db9302d5b6f135ad8871e7658.pdf — **primary**
