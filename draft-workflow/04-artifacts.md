# Artifacts

*Named objects with a type, a home, a writer, and a next consumer. Draft.*

An artifact is durable and typed. A Rocket.Chat message is not an artifact. Cognition's product is a graph of these objects; Daroom needs the same graph at startup size, not Devin's VM layer.

Related diagram: [artifact-flow](diagrams/artifact-flow.png). Devin research: [artifacts/devin-artifacts.md](../artifacts/devin-artifacts.md), [artifacts/devin-pipelines.md](../artifacts/devin-pipelines.md).

---

## Mapping from Devin → Daroom

| Devin object | Daroom object | Home |
| --- | --- | --- |
| Blueprint + Snapshot | `AGENTS.md` + `scripts/dev` boot CLI (+ later, a cloud-agent environment that matches PaaS) | Product repo |
| Knowledge | Brand guide, strategy, domain slices; retrieved by `domain:*`, not dumped | Drive + Decision Record |
| Playbook | Skill folder (`SKILL.md`) + Jira labels that select it (`needs-breakdown`, `src:sentry`) | `daroom-skills` or product repo |
| Skill | Same, [Agent Skills](https://agentskills.io/specification) layout | git |
| `AGENTS.md` | `AGENTS.md` | Product repo root |
| Session | One agent run (Analyst / Writer / Reviewer / coding agent) | Langfuse trace + Jira comment |
| Session prompt | Generated from the ticket + codebase search, not a five-word chat | Ticket Layer 2 |
| Plan | Ticket Layer 1 (human-facing) and the coding agent's implementation plan | Jira / MR |
| Pull request | GitLab MR + evidence pack | GitLab |
| Devin Review + autofix | Reviewer agent (tickets) + CI / linters (code). Mechanical loop before the human | Jira comments, CI |
| Test report / video | Evidence pack: test output, commands, criteria checked | MR description or artifact |
| Automation | Intake adapter (poll now, webhook later) + `ready-for-agent` | Hermes / OpenClaw |
| Auto-Triage + scratchpad | Workflow B eligibility + fingerprint field + `#agent-runs` | Sentry + Jira |
| Session Insights | Kickback → skill or golden ticket | `daroom-skills` MR |
| Service user / ACU | Per-agent service accounts + LLM gateway spend | Jira / GitLab / gateway |

What compounds (improves the next run): skills, `AGENTS.md`, golden tickets, Decision Records, Reviewer rules. What does not: the chat transcript.

---

## Environment layer

These exist before any ticket.

| Artifact | What | Who writes | Next consumer |
| --- | --- | --- | --- |
| **Boot CLI** | One command to install, run, test, lint | Engineers; agents may propose PRs | Humans and coding agents |
| **`AGENTS.md`** | Off Limits, commands, MR rules. < 200 lines | Engineers | Every coding-agent session |
| **CI test stage** | Runs on every MR, including when the suite is tiny | Engineers | Verification |
| **Test-count guard** | Fails if tests disappear without an escape label | Engineers | Coding agent (cannot delete the suite quietly) |
| **LLM gateway** | Keys, spend, routing, logs | CTO / platform | Every model call |
| **Per-agent accounts** | Analyst, Spec Writer, Reviewer, Refiner, coding agent | CTO | Audit, scopes |
| **Drive parent folder** | Daroom Product, inherited sharing | CPO | Analyst read |

Skip, for now: Cognition snapshots / YAML blueprints as a product. When a cloud coding agent exists, its VM must resemble the PaaS environment. Until then, `scripts/dev` is the blueprint.

---

## Instruction layer

| Artifact | What | Who writes | Next consumer |
| --- | --- | --- | --- |
| **Skill** | Folder with `SKILL.md` | Named `metadata.owner`, via MR | The agent that owns that decision |
| **Playbook binding** | Label or transition that selects the skill (`needs-breakdown` → Analyst; `src:sentry` → bug template; `ready-for-agent` → coding agent) | Workflow config | Intake adapter |
| **Context slice** | Brand always; domain map / data model / strategy pillar by `domain:*` | CPO / CTO as docs change | Analyst, Spec Writer |
| **Guardrail script** | Deterministic check (pharmacy rule, unsourced section, empty non-goals) | Engineers | Reviewer, CI |

Playbook structure worth stealing from Cognition, inside `SKILL.md`: Outcome · Procedure · Specifications (postconditions) · Advice · Forbidden actions · Required from user.

---

## Work layer (one unit)

| Artifact | What | Who writes | Next consumer |
| --- | --- | --- | --- |
| **Signal** | Sentry issue, PostHog event, survey row, support note | Systems | Eligibility gate |
| **Insight doc** | Living Google Doc | Human (phase one) | DPROD Research Doc field |
| **DPROD item** | Product work object | Human capture; agent may suggest dupes | Triage / Decision |
| **Decision Record** | Frozen summary at Commitment: what, why, links as they stood | CPO + CTO | Spec Writer, later disagreements |
| **Success Criteria** | Text written *before* go/no-go | CPO + CTO | Validating, nothing else |
| **Intent object** | Domain, actor, surface, change, reason, provenance, unknowns | Analyst | Spec Writer |
| **DART ticket** | Layered contract, Draft until Ready | Spec Writer / Refiner | Reviewer, then CTO, then coding agent |
| **Needs Confirmation** | Checkbox + prose questions the agent could not resolve | Analyst / Reviewer | Human; blocks Ready |
| **Agent run / trace** | Prompt, tools, ticket key, model version, skill tag, pass/fail | Runtime → Langfuse | Eval, cost, claw-back |

Linear's frozen-snapshot rule: agents read the Decision Record and the ticket as of dispatch, not a Drive doc someone edited on Thursday.

---

## Delivery layer (what humans review)

| Artifact | What | Who writes | Next consumer |
| --- | --- | --- | --- |
| **Branch** | `<type>/DART-<key>-<slug>` | Coding agent | MR |
| **Merge request** | Title = ticket title; body = checklist + non-goals + pair key | Coding agent | Human / CI |
| **Evidence pack** | Commands, test output, criteria checked, skill snapshot | Coding agent | Human reviewer |
| **Release Pair** | Shared key across FE/BE siblings | Spec Writer | Ready-to-Release pipeline |
| **AI-assistance label** | 1–5 on the MR | Author | CTO varies review depth |
| **Pipeline result** | Tests, test-count guard, pair check | GitLab CI | Merge decision |

The coding agent stops at a drafted MR. Merge is human. Deploy of a pair waits for both siblings.

---

## Feedback layer (the compounding loop)

| Artifact | What | Who writes | Next consumer |
| --- | --- | --- | --- |
| **Kickback comment** | Specific defects from Reviewer or CTO | Reviewer / CTO | Spec Writer (this run) **and** a skill/eval MR |
| **Golden ticket** | Fixture in `evals/golden-tickets/` | Humans, from real failures | Weekly Spec Writer score |
| **Skill patch** | Rule that prevents the bug class from recurring | Human or agent-proposed PR | Next runs |
| **Validation report** | Compared only to frozen Success Criteria | Human (PostHog later) | DPROD iterate / Done |
| **Weekly quality sample** | Successful *and* failed runs; verdict vs reasoning | CTO or designee | Shadow-mode graduation |

Cursor: a correction "has a second life beyond the current pull request." If it does not, first-pass acceptance cannot rise.

---

## Identity and accounting

| Artifact | Rule |
| --- | --- |
| **Assignee** | Always a human. Never the agent. |
| **Delegate / label** | How the agent is attached (`agent-drafted`, `ready-for-agent`) |
| **Per-agent account** | Analyst read-only on Jira and Drive; Spec Writer write pre-TODO; Reviewer comment + pre-TODO; coding agent branch + MR, no merge |
| **Gateway log** | Cost next to quality on the same trace (Intercom's finance lesson) |
| **Model + skill pin** | Stored on the run; rollback is a tag |

---

## Artifact flow

```mermaid
graph LR
  Ctx[Context on Drive] --> Ticket[DART ticket]
  Rec[Decision Record] --> Ticket
  Skill[Skills in git] --> Ticket
  Ticket --> Run[Agent run plus trace]
  Run --> MR[MR plus evidence]
  MR --> Eval[Golden bench]
  Kick[CTO kickback] --> Skill
  Eval --> Skill
```

---

## Minimum set to create in Phase 0

Do not wait for the agent mesh to invent these. They are empty-but-named objects so Phase 1 has somewhere to write.

**Jira (DART):** states Draft / Spec Review / Ready for CTO; fields Repo, Source, Release Pair, Needs Confirmation, Sentry Fingerprint, **Story Points** (developer sprint commitment), **Original story points** (AI guess — see [05-story-points.md](05-story-points.md)); labels `domain:*`, `src:*`, `agent-drafted`, `ready-for-agent`; permission lock on → TODO.

**Jira (DPROD):** statuses in [02-team-workflow.md](02-team-workflow.md); resolutions including `Invalidated by research`; typed URL/text fields; `needs-breakdown` on Commitment.

**Git:** `daroom-skills` with `dart-ticket-contract`; `AGENTS.md` + test stage in each product repo; `evals/golden-tickets/` with the first 20 fixtures (even if scoring is still manual).

**Drive:** one parent folder, agent read access, Decision Record template.

**Chat:** `#agent-runs` dead-letter and run visibility.

**Observability:** Langfuse (or Phoenix) project; gateway in front of model keys.

That list is the artifact standard. Workflows in [02-team-workflow.md](02-team-workflow.md) are how those objects move. Repos in [03-repo-structure.md](03-repo-structure.md) are where the compounding ones live.
