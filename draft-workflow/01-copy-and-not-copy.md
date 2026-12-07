# Copy this / Do not copy this

*Summarized from twelve incumbent studies and five born-AI-native studies. September 2026.*

Company files keep the long argument and the sources. This page is the portable list for Daroom. Items are clustered by decision, not by logo.

Sources: [example-companies/00-findings.md](../example-companies/00-findings.md), [newly-emerges-companies/00-findings.md](../newly-emerges-companies/00-findings.md), and each company file's **Copy this** / **Do not copy this** section.

---

## Copy this

### 1. Accountability is a field, not a speech

- **Humans assigned, agents delegated.** An agent cannot be the accountable party. (Linear)
- **"Delegate the work, not the accountability."** CTO approval dispatches work. Merge accountability stays human. (Zapier)
- **One identity per agent, minimum permissions.** Actions are auditable. The Analyst physically cannot write tickets. (Anthropic, Atlassian)
- **Agent-created items stay in triage** until a human assigns them. (Linear)
- **Business owner + technical owner** on every workflow, even if those are the same two people. (Zapier)

### 2. Status is the dispatch mechanism

- **A workflow transition starts the agent.** Ready for CTO → TODO is the gate and the dispatch. (Atlassian)
- **Coding agent cannot merge.** Draft MR is a terminal state for the agent. Policy is weaker than architecture. (Atlassian, Sentry, Cognition)
- **Private then published.** Agent output is not user-visible until a human publishes it. Phase-one rule, already a product pattern. (Atlassian)

### 3. Risk is a table, written in advance

- **Three postures, chosen by blast radius:** internal drafts automated; core systems mixed; medicine / pricing / patient-facing human-led. Do not re-argue per ticket. (Coinbase, Anthropic)
- **Point agents at verification, not only generation.** Check diffs, check math, check provenance. (Coinbase)
- **State out loud that some areas cannot use AI-generated code.** (Coinbase)
- **Risk-route review attention.** High-risk diffs get a human. Low-risk diffs ride CI. (Cursor, Anthropic)

### 4. Filter before the agent runs

- **Eligibility gate:** typed, checkable conditions (frequency, recency, not already ticketed, production only). Without it, "event-triggered" means "runs on everything." (Sentry)
- **Configured stopping point** per project: stop after diagnosis, after a plan, or after a drafted MR. Conservative default. Moving up is a deliberate act. (Sentry)
- **Org-level kill switch** that removes the button, not just the permission. (Sentry)
- **Read-only first** on incidents and databases. Separate diagnose from fix. (Cognition, Anthropic)

### 5. Returning work includes proof

- **Ticket is the unit of work.** The agent searches the codebase and writes its own session prompt from the ticket. (Cognition)
- **Source-grounded test plan.** Assertions committed before the action. Evidence (test output, screenshots) attached to the MR. Clean CI is not proof. (Cognition, Cursor)
- **Writer and reviewer are different agents.** Mechanical issues never reach the CTO. (Cognition, Anthropic)

### 6. Safety is compiled, not instructed

- **Declarative guardrails** for formulary rules, prescription boundaries, and "if we do not know, we do not claim." Those belong in code or a validator, not in a prompt. (Sierra, Intercom)
- **All-pass grading.** Right on UI and wrong on a dosing rule is a fail, not 90%. Missing non-goals, missing tests, or unsourced claims fail the ticket. (Harvey)
- **Bypass the LLM when the words must be exact.** Brand-guide and medical-boundary language is copied, not generated. (Sierra)
- **Immutable snapshot:** agent + prompts + model version + knowledge, with rollback. (Sierra)
- **"Blocks rather than guesses" is a mechanism.** Guidance text cannot detect not-knowing. Needs Confirmation is a field check plus a Reviewer that fails unsourced sections. (Intercom)

### 7. Fix the environment, then write the skill

- **"Fix the environment, not the prompt."** Recurring footguns belong in a boot CLI and CI, not restated in every ticket. (GitLab, Cursor)
- **Skills in git**, under the [Agent Skills](https://agentskills.io/specification) folder layout. Trigger, inputs, expected artifact, success signal, owner. Prune. (Cursor, GitLab, Anthropic)
- **`AGENTS.md` with an Off Limits section**, under 200 lines, per product repo. (GitLab)
- **Test-count guard** in CI: fail if tests disappear without an escape label. (GitLab)
- **Infrastructure before mandate.** LLM gateway, MCP, licences, measured usage — then any expectation. (Shopify)
- **Standardize the gateway, not the IDE.** (Shopify, recommended stack)

### 8. Eval is a loop, not a number

- **Golden ticket bench before the Spec Writer gates anything.** Good / bad / adversarial / unsourced. Score weekly, all-pass. (Harvey, Intercom)
- **Every production miss becomes a regression test.** Every CTO kickback becomes a Reviewer rule or eval case. (Sierra, Cursor, Anthropic)
- **Shadow mode for new agents.** Reviewer comments; it does not gate until it has earned the gate. Then sample what it passed. (Anthropic)
- **QA owned by the domain expert.** CPO/pharmacist on product truth; CTO on technical tickets. (Sierra)
- **Segment the control metric by complexity.** Average acceptance across trivial Sentry tickets and hard product tickets will lie. (Klarna, Intercom)
- **Claw-back:** if an approved ticket is reopened, amended mid-implementation, or produces a defect, decrement acceptance. (Intercom)

### 9. How the team behaves

- **Golden rule:** every agentic workflow is justified by patient or merchant outcome. Cost savings are a side effect. (Duolingo)
- **Rule of three:** manual three times → automate on the fourth, or write down why not. (Zapier)
- **Ask the corpus before a person.** Drive / Jira / past tickets first. (Perplexity)
- **Self-contained tasks.** If a developer still needs a Rocket.Chat thread to start, the ticket failed. (Perplexity, Lovable)
- **Dogfood the contract.** If the coding agent cannot execute the ticket, the contract is wrong. (Lovable)
- **Publish guardrails before capability.** Explicit boundaries increase experimentation. (Zapier)
- **90% rule:** the agent produces a decision-ready artifact, not a decision. (Zapier)
- **Agent-for-discovery, deterministic-for-production.** When a workflow is stable, demote it to a script or CI job. (Zapier)
- **Always a reachable human, stated in the product**, when anything ever faces a patient. Pharmacist is the safety floor, not a VIP tier. (Klarna)
- **Domain experts write the steps; models are chained on top.** Product rules do not exist on the internet. (Harvey)
- **Appetite is a third gate.** Repeatable and possible is not enough; the owner has to be willing. (Harvey)

---

## Do not copy this

### 1. Mandates, HR instruments, loyalty tests

- Firing people who do not create a tool account in five days. (Coinbase)
- AI-usage as a performance-review question. Shopify invented it; Duolingo killed it. (Shopify, Duolingo)
- Headcount gates that force people to prove they are necessary. Wrong size. (Shopify)
- Memo first, support structures bolted on a month later. (Duolingo)
- Company-wide adoption % as a headline. (Zapier, Coinbase)

### 2. Vanity metrics and public theatre

- **"Percentage of code written by AI."** Gameable, redefined mid-stream, silent on correctness. (Coinbase)
- **Unverified accuracy headlines** ("94.5%") without an eval set. (Sentry)
- **Volume:** "700 PRs merged", "queries up 5x", "700 agents." (Linear, Klarna)
- **Publishing headcount-savings or agent-equivalence externally.** Makes the correction twice as expensive. (Klarna)
- **Blended CSAT / assumed resolution.** The tail is where pharmacy risk lives. (Klarna, Intercom)
- **Counting blocked tickets as productive output.** A block is a correct outcome. (Intercom)

### 3. Autonomy without verification

- Agent merge, auto-opened PRs, or Seer-style auto-fix on a build-only CI. (Sentry, Cognition, Anthropic, Cursor)
- Letting anyone `@agent` into production MRs. Intake can be wide; dispatch and merge must not. (Cognition)
- Reducing architectural review because prototypes got cheap. Daroom's constraint is specification quality. (Anthropic)
- Cloud VM fleets, computer-use recordings, 150-skill catalogues. Downstream of a scale we do not have. (Cursor)

### 4. Customer-facing agents, too early

- Putting an agent in front of patients in phase one. Sierra built ADLC, immutable releases, and monitors first. (Sierra, Harvey)
- "The professional reviews it later" as a reason to talk to patients. Law firms have a review pyramid. Patients do not. (Harvey)
- Treating pharmacist access as a VIP tier. It is the safety floor. (Klarna)
- Outcome-pricing medical or pharmacy tasks. (Harvey)
- Building a proprietary medical LLM as the moat. Harvey already watched that lose. (Harvey)

### 5. Process that does not fit a five-person healthcare team

- Two same-discipline reviewers on every MR. At this size it is a stop. Use risk-tiered review instead. (GitLab)
- Credit-metered agent invocation and "everyone can create agents by default." (Atlassian)
- Pre-approving a class of writes at rule-setup time. Per-ticket CTO gate stays. (Atlassian)
- AI Transformation Pods, 4×4 hiring rubrics, a dedicated AI executive. (Zapier)
- Forward-deployed agent-engineer per workflow. (Sierra)
- **Lovable / early Perplexity anti-process** as "how AI-natives work." They chose low blast radius. Daroom did not. (Lovable, Perplexity)
- No implementation review by default. (Perplexity)
- Daily ungoverned deploys of agent output. (Lovable)

### 6. One rejected principle, written down so it cannot sneak back

> "We'd rather move with urgency and take occasional small hits on quality than move slowly and miss the moment."

Duolingo could be wrong about a Spanish lesson. Daroom cannot be wrong about medicine. Duolingo retracted the posture within a year. **This sentence is rejected.** (Duolingo)

Also rejected: "rebuilding the company as an intelligence, with humans around the edge aligning it." Humans own Insight → Decision. Agents serve the process. (Coinbase)

---

## Company index

| Company | Copy in one line | Do not copy in one line |
| --- | --- | --- |
| Anthropic | Risk tiers, shadow mode, closed loop, per-agent identity | Their autonomy (it sits on verification Daroom does not have) |
| Cursor | Evidence on the MR, kickbacks become evals, prune skills | Cloud VM / computer-use stack |
| Atlassian | Transition-as-trigger, agent cannot merge, private-then-publish | Credit metering, everyone-creates-agents, pre-approved writes |
| Linear | Assignee vs delegate, elicitation, frozen snapshot | Volume metrics, agent-on-by-default |
| Sentry | Eligibility gate, stopping point, kill switch, sample quality | Accuracy headline, auto-PR on thin CI |
| Shopify | Infrastructure before mandate, LLM gateway, "try 10 approaches" | Performance-review AI question, headcount gate |
| Duolingo | Beneficiary as the test, demo vs 1,000-item slop, cost discipline | Quality-for-speed, AI usage in reviews, memo-first sequencing |
| Coinbase | Risk-tiered spectrum, AI for verification | Firing for non-adoption, % AI-written code, humans-at-the-edge |
| Klarna | Human reachable and said so, ratio metrics, consolidate data | Public "700 agents", blended quality, cost as the dominant eval |
| Intercom | Proposal-diff gate, all-pass evals, critical criteria, DRI | Assumed resolution, scoring the handoff, forced migration claims |
| GitLab | AGENTS.md, test-count guard, Off Limits, review SLO | Two-reviewer rule, Duo execution architecture |
| Zapier | Delegate ≠ accountability, rule of three, 90% rule, demote to scripts | 4×4 rubric, transformation pods, adoption %, layoff-as-lever |
| Cognition | Ticket unit, event intake, evidence pack, writer ≠ reviewer | 90%+ agent code, anyone-@Devin into prod PRs |
| Sierra | Compiled guardrails, immutable releases, miss → regression test | Patient-facing in phase one, outcome-pricing, one engineer per journey |
| Harvey | Domain experts write steps, all-pass, eval before scale, appetite gate | Outcome pricing, agents talking to patients, proprietary medical LLM |
| Lovable | Spec is scarce, dogfood, slope-over-snapshot hiring | Anti-structure, ungoverned deploys, ARR/employee as success |
| Perplexity | Ask corpus first, self-contained tasks, dogfood as launch gate | No default implementation review, LLM-as-HR, skip DPROD/DART |

---

## What this changes in the earlier blueprint

Already listed in the two findings files. The items that must land in this draft, not stay as research notes:

1. Human review of the **diff** on order / payment / prescription paths.
2. Returning MR is incomplete without **evidence**.
3. **Per-agent identities**; lock dispatch to the CTO.
4. **Golden ticket bench**, all-pass, weekly.
5. **Claw-back and complexity segmentation** on first-pass acceptance, before Phase 1.
6. **Kickback → skill or eval case.**
7. Reviewer in **shadow mode** until it earns the gate.
8. **Eligibility gate** on Sentry; configured stop; kill switch.
9. Safety-critical rules as **deterministic checks**.
10. Pin **model version + skill snapshot** on ticket and code drafts.
11. Named **forcing function** (CTO, two weeks, written number).
12. Track **revert rate** and **branch age at merge** from day one.
