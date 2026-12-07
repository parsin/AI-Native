# Team workflow

*What people do, in which system, with which gate. Draft.*

Related diagrams: [operating-map](diagrams/operating-map.png), [spec-pipeline](diagrams/spec-pipeline.png), [product-delivery](diagrams/product-delivery.png).

Earlier long form: [docs/01](../docs/01-operating-model.md), [docs/05](../docs/05-workflows.md), [docs/07](../docs/07-product-workflow.md).

---

## 1. The spine

Work moves through seven stages. Agents transform between stages. Systems of record own stages.

```mermaid
graph LR
  A[Signal] --> B[Insight]
  B --> C{Decision}
  C -->|park or drop| Z[Off path]
  C -->|commit| D[Specification]
  D --> E{CTO gate}
  E -->|needs confirm| F[Blocked]
  E -->|approve| G[Implementation]
  G --> H[Verification]
  H --> I[Learning]
  I --> A
```

| Stage | System of record | Agent role in phase one |
| --- | --- | --- |
| Signal | Sentry, PostHog, surveys, support | Eligibility filter only (Workflow B) |
| Insight | Google Docs | Analyst summarizes; does not decide |
| Decision | DPROD in Jira | Never. Permanently human |
| Specification | DART ticket + Figma | Analyst → Spec Writer → Reviewer |
| Implementation | GitLab | Coding agent, after `ready-for-agent` |
| Verification | CI, evidence pack, Sentry | Agent attaches proof; high-risk diff is human |
| Learning | Drive + DPROD Validating | Agent compares report to frozen Success Criteria |

**Insight → Decision stays human.** That is the line Duolingo, Harvey, and Perplexity all converged on independently.

---

## 2. Two projects

| Project | Owns | Cadence | Primary humans |
| --- | --- | --- | --- |
| **DPROD** | Signal → Insight → Decision, and Learning | Weeks | CPO, joint with CTO at Commitment |
| **DART** | Specification → Implementation → Verification | Days / sprint | CTO, developers |

Link type: DART `implements` DPROD; DPROD `is implemented by` DART. Not parent/child across projects.

Handoff: Commitment on a DPROD item adds `needs-breakdown`. That is Workflow A.

Status is *where*. Resolution is *how it ended*. Blocked is a **flag**, not a status.

---

## 3. Product path (DPROD)

```mermaid
graph TD
  Inbox --> Triage
  Triage -->|fast path| Committed
  Triage --> Discovery
  Triage --> Parked
  Triage --> Dropped
  Discovery --> Ready[Ready for Decision]
  Ready --> Committed
  Committed --> Delivery[In Delivery]
  Delivery --> Validating
  Validating -->|iterate| Committed
  Validating --> Done
  Parked --> Triage
```

| Status | Question | Exit requires |
| --- | --- | --- |
| Inbox | Captured, not yet judged | Someone picks it up |
| Triage | Is this Daroom's problem? | Brand Decision Filter |
| Discovery | Is the need real? | Evidence, or an honest "we do not know" |
| Ready for Decision | Should we build it now? | Success Criteria written **before** the verdict |
| Committed | On the roadmap | Decision Record frozen; DART tickets generated |
| In Delivery | Being built | All DART children released |
| Validating | Did it do what we said? | Compare to the recorded Success Criteria only |
| Done | It worked | — |
| Parked | Good idea, wrong time | Re-enters at Triage |
| Dropped | Terminal | Resolution says why |

**Fast path:** Triage → Committed when the change has no new user-facing behaviour and fits in one sprint. Without this path people route around the board.

**`Invalidated by research` is a win.** Count it separately from `Rejected`. Discovery that always concludes "yes, build it" is theatre.

**Validating → Committed** is the Learning loop. It is the only transition that makes the pipeline a loop rather than a line.

Month-one reduction: fold Shaping into Discovery. Add Shaping when you can point at items that were validated but not yet specified.

### Typed document fields on DPROD

Jira is an index. Drive holds living documents. Attachments hold frozen artifacts.

| Field | Populated at | Read by |
| --- | --- | --- |
| Research Doc (URL) | Discovery | Analyst |
| Design (Figma URL) | Shaping / Discovery | Analyst, Spec Writer |
| Success Criteria (text) | Ready for Decision | Validation |
| Decision Record (text or URL) | Committed | Specification pipeline |
| Validation Report (URL) | Validating | Iterate decision |
| Reference Material (attachments) | Any | Analyst, frozen only |

The Decision Record is the frozen snapshot Linear would call provenance. Agents read **it**, not a Drive doc that kept changing after Commitment.

One **Daroom Product** parent folder in Drive, shared once with agent accounts. Documents owned by personal Gmail accounts are a continuity bug independent of AI.

---

## 4. Delivery path (DART)

Existing board stays: TODO → In Progress → Review → Ready to Release → Done.

Three states in front, because specification happens before a ticket is workable today:

```
Draft → Spec Review → Ready for CTO → TODO → In Progress → Review → Ready to Release → Done
                              │
                              └── Blocked: Needs Confirmation (flag + field, any pre-TODO state)
```

Developers never look at the three pre-TODO states. TODO still means "approved, ready to work."

**Only the CTO transitions Ready for CTO → TODO.** Enforced in workflow permissions.

`ready-for-agent` is a **label**, not the same as TODO. TODO means approved. The label means a coding agent should pick it up. The CTO can say "yes, but a person on this one."

`Needs Confirmation` is a checkbox mirroring whether `نیاز به تأیید` is empty. The Ready check is a field query, not prose parsing.

---

## 5. Specification pipeline (both workflows share this)

```mermaid
graph LR
  SrcA[Product knowledge] --> Intake
  SrcB[Sentry issue] --> Intake
  Intake --> Analyst
  Analyst --> Writer[Spec Writer]
  Writer --> Reviewer
  Reviewer -->|kickback| Writer
  Reviewer -->|pass| CTO[CTO gate]
  CTO -->|ready-for-agent| Agent[Coding agent]
  Agent --> MR[MR plus evidence]
```

| Agent | Reads | Produces | Must not |
| --- | --- | --- | --- |
| Analyst | Docs, Figma, epic, Sentry | Intent object + unknowns | Write tickets, set priority |
| Spec Writer | Intent + contract | DART issues in Draft | Mark Ready, set sprint |
| Reviewer | Draft + claimed source | Pass or kickback | Gate until shadow mode is earned |
| Refiner | Existing human ticket | Contract-compliant edit + diff | Create new tickets |
| Coding agent | Ready ticket | Branch, MR, evidence pack | Merge, invent product rules |

Reviewer → Writer is capped at **two** iterations. Then the remaining defect goes to `نیاز به تأیید` and a human is pulled in.

Kickbacks and CTO rejections become a Reviewer rule or a golden-ticket case. Retry-only loops do not raise first-pass acceptance.

### Workflow A — epic → tickets

Trigger: DPROD Committed (or a DART epic) gets `needs-breakdown`. Manual "point the Analyst at this doc" is an escape hatch, same pipeline.

The CTO reviews a **set**. The valuable catch is a wrong decomposition: two tickets that should be one, or one that hides three days of unscoped work.

### Workflow B — Sentry → bug ticket

Phase one automates detection, dedup, evidence, and a well-formed bug ticket. It does **not** automate the fix. Sentry says what broke. `رفتار درست` is a product question. Guessing it in an order or pricing flow is the highest-risk artifact this design can produce.

**Fire only on:** first-seen in production, or crossing a frequency / affected-user threshold, or a regression.

**Never fire on:** non-production, already-linked fingerprints, ignored issues, known client-side noise.

Dedup on Sentry fingerprint stored in a DART custom field. If an open ticket already has it, comment the new count. Do not open a second ticket.

Severity is proposed from evidence. Priority is the CTO's.

---

## 6. Ticket contract (the prompt)

The ticket is the coding agent's context window. Layer it so the CTO can finish in about two minutes.

| Layer | Content | Reader |
| --- | --- | --- |
| 1 Decision | خلاصه, اولویت بیزنس, معیار پذیرش | CTO, read fully |
| 2 Execution | کارهای لازم, خارج از محدوده, نقاط تماس فنی, انتظار تست, نکات فنی, منبع | Agent, complete |
| 3 Metadata | Repo, Source, Release Pair, Needs Confirmation, labels | Automation |

**Definition of Ready** (machine-checkable except quality of Layer 1):

1. Layer 1 complete; each acceptance criterion is pass/fail.
2. `خارج از محدوده` present and non-trivial.
3. `نقاط تماس فنی` names a repo and a surface.
4. `انتظار تست` present.
5. `منبع` links to something real and reachable.
6. `نیاز به تأیید` empty.
7. Labels: domain, src, plus release-pair if a sibling exists.
8. Figma link if design is involved.

The engine must never: invent product rules, set business priority, decide sprint placement, set **Story Points** (developer commitment), or mark its own ticket Ready. It **may** set **Original story points** as an AI size guess.

Sprint sizing on DART uses **Story Points** for commitment and **Original story points** for the AI guess — not time-based Original Estimate. See [05-story-points.md](05-story-points.md).

Full template: [docs/03](../docs/03-ticket-contract.md).

---

## 7. Implementation and verification

Branch from the ticket: `<type>/DART-<key>-<short-slug>`. MR title is the Jira title. MR body carries the ticket link, خلاصه, معیار پذیرش as a checklist, خارج از محدوده, Release Pair, and the **evidence pack**.

**Evidence pack (required):** commands run, test output or an explicit "no tests existed, added N", which acceptance criteria were checked, model version + skill snapshot. Cognition: unverified async MRs quickly become unmanageable.

**Release-pair check:** if Release Pair is set, neither half deploys until the sibling is in Ready to Release.

**Risk-tiered review:**

| Path | Review |
| --- | --- |
| Tier 1 (copy, admin UI, telemetry) | CI + author |
| Tier 2 (order, payment, allocation, pricing, prescription data) | Human on the diff |
| AI-assistance label on the MR (1–5) | Author applies; varies depth honestly |

Feature branching stays in phase one. Trunk-based + flags waits for real conflict data and flag infrastructure. Keep branches short via `خارج از محدوده`.

CI runs tests on every MR **now**, even when almost none exist. `انتظار تست` is how the suite accretes. Add a **test-count guard**: fail if the suite shrinks without an escape label.

---

## 8. Roles on a Monday

| Person | This week |
| --- | --- |
| **CPO** | Clears Inbox / Triage with the Brand Decision Filter. Owns Discovery honesty. Joint Decision gate. Does not write DART tickets. |
| **CTO** | Reviews Ready for CTO sets (~2 min/ticket). Sole dispatch to TODO. Reviews Tier 2 diffs. Names the expand/hold call. |
| **Developer** | Starts from a contract-complete ticket. Reviews MRs against معیار پذیرش + evidence. Does not reconstruct intent from a Drive pile. Once Phase 4 ships, does not paste ticket links into chat to start an agent. |
| **Everyone** | Ask Drive/Jira/past tickets before interrupting a person. Third repeat of a manual path → candidate workflow or a written "why not." Corrections on an MR become a skill or eval case, not only a fix on that branch. |

Rocket.Chat is dispatch and notification (`#agent-runs`). It is not the system of record. Agent channels are public. Tickets stay in Jira; diffs stay in GitLab.

---

## 9. Guardrails that are mechanisms

| Rule | Mechanism |
| --- | --- |
| If we do not know, we do not claim | `نیاز به تأیید` non-empty blocks Ready |
| Claims must be defensible | `منبع` required; unreadable link is a hard stop |
| Brand Decision Filter | CPO Triage checklist |
| Roadmap Decision Rule | Joint Decision gate |
| No medical guidance from agents | Phase one produces no user-facing output |
| Agents never set priority, sprint, or Story Points; AI may write Original story points | Tool scopes; Spec Writer cannot write commitment field |
| Only CTO dispatches | Workflow permission on → TODO |
| Reviewer loop cannot run away | Cap of two, then human |
| No Drive writes from agents | Permission |
| Guardrails for pharmacy rules | Deterministic checks, not prompt text |

---

## 10. Intake mechanics

Phase one: **poll** Jira for `needs-breakdown` and Sentry for new issues. Webhooks after the worker is a server.

Queue properties: idempotent (epic + intent hash, or Sentry fingerprint), dead-letter to `#agent-runs`, incomplete specs stay in Draft so the CTO cannot approve a half-written ticket.

---

## 11. What success looks like

Baseline today: about **three weeks** idea to ship (two of research and design, one of development).

Realistic after Workflow A is trusted: **three weeks to about two / two and a half**. Agents compress Decision → Specification. They do not compress research judgment or Figma. The development week barely moves because coding agents already run.

If developers do not experience incoming tickets as better, the metrics will not save the program. Ask them in Phase 1.

Stop expanding if: first-pass < 50% for two weeks; any implemented ticket contains an invented product rule; spam/duplicate Sentry tickets after dedup has shipped; cycle time not improved a month after Phase 2; CTO review time per ticket exceeds baseline.
