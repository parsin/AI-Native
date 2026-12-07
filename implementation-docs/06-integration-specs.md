# Step 6 — Integration Specs

*Jira, GitLab, Sentry, CI, and the coding agent — concretely.*

Status: **draft, awaiting approval**

---

## 6.0 The finding that outranks everything else in this step

CI currently runs a build with few or no tests. In the current world that is a
normal startup trade-off. In the world this blueprint builds, it is the binding
constraint.

The logic is short. Coding agents increase the rate at which code is produced.
Human review does not scale at the same rate. If automated tests are absent, human
review is the *only* verification, so the effect of the program is **faster
production of less-verified changes to a pharmacy's order and pricing flow.**
That is a worse outcome than doing nothing, and it would arrive looking like
success — more tickets closed, shorter cycle time, and a slowly rising defect rate
that nobody attributes to the agents for months.

The Verification stage in Step 1 is not currently staffed by a machine, and every
other part of this design assumes it is.

### The pragmatic resolution: let the ticket contract grow the test suite

Demanding a test-coverage project first would stall the program, and nobody funds
retroactive coverage work. The alternative is better:

1. **CI runs tests on every merge request**, starting now, even when there are
   almost none to run. The pipeline stage has to exist before it can be filled.
2. **`انتظار تست` is mandatory on every ticket** — already in the Step 3 contract.
3. **The coding agent writes those tests as part of the same merge request.**

Coverage then accretes as a side effect of normal work, concentrated exactly where
work is happening, which is also where risk is. No separate initiative, no
retroactive effort, and the `انتظار تست` field stops being paperwork and becomes
the mechanism that makes agent-produced code safe to accept.

This is the strongest argument for the ticket contract that this document
contains, and it should be the first thing built after the skills move into git.

## 6.1 Jira

### Workflow states

Your existing flow is TODO → In Progress → Review → Ready to Release → Done. It
does not need changing — it needs **three states added in front of it**, because
the specification pipeline happens before a ticket is workable today.

```
[ Draft ] ──► [ Spec Review ] ──► [ Ready for CTO ] ──► TODO ──► In Progress
    │                │                    │                          │
    │                └─ kickback ─────────┘                          ▼
    │                                                             Review
    └────► [ Blocked: Needs Confirmation ] ◄──── (any pre-TODO state)   │
                                                                       ▼
                                                            Ready to Release
                                                                       │
                                                                       ▼
                                                                     Done
```

Two things make this fit rather than fight your process.

**TODO already means what the gate needs it to mean.** It means approved and ready
to be worked on. So the CTO's gate transition is simply *Ready for CTO → TODO* —
no invented state, no new concept, and the semantics of your existing board are
unchanged. Everything the agents do happens in three states that developers never
look at.

**`Ready to Release` is where the release-pair check belongs.** It already exists,
and it is exactly the point where a cross-repo pair must be verified: neither half
deploys until both siblings have reached it.

### The one thing that must be locked down

**Only the CTO may transition Ready for CTO → TODO.** Enforce it in the workflow
permissions, not by convention. That transition is simultaneously the human gate
and the dispatch to the coding agent, which makes it the single most
security-relevant permission in the design. If an agent can perform it, the entire
review model is decorative.

### Custom fields

| Field | Type | Used by |
| --- | --- | --- |
| Repo | Single-select (`daroom-backend`, `daroom-front-*`) | Coding agent targeting; implies FE/BE |
| Source | URL | Provenance; CTO spot-checks |
| Release Pair | Text (shared key) | Ready-to-Release gate |
| Needs Confirmation | Checkbox | Blocks the gate as a field query, not prose parsing |
| Sentry Fingerprint | Text | Deduplication (see 6.3) |
| Story Points (`customfield_10110`) | Number | Sprint commitment on DART; developers / CTO only — see [draft-workflow/05-story-points.md](../draft-workflow/05-story-points.md) |
| Original story points (`customfield_10103`) | Number | AI size guess on DART; agents may write; not used for board velocity |

### Labels

`domain:*` (the eight DART domains), `src:product` / `src:sentry` /
`src:research`, `agent-drafted`, and `ready-for-agent`.

`ready-for-agent` is worth distinguishing from the TODO transition itself. TODO
means *approved*; `ready-for-agent` means *a coding agent should pick this up
rather than a human*. Not every approved ticket should go to an agent, and
conflating the two removes the CTO's ability to say "yes, but I want a person on
this one."

### Access: a service account, not a personal token

Agents authenticate as a dedicated bot account — `daroom-agent` — never as a
person. Three reasons, all of which matter later: the audit trail stays truthful,
agent-created tickets are filterable for the first-pass acceptance metric, and
access is revocable without disrupting anyone's work.

Its permissions: create and edit issues, add comments, set fields and labels,
transition within pre-TODO states. Explicitly **not** the transition to TODO.

### Blocker

The Jira MCP connection is still erroring on my side. Everything in 6.1 is
designed rather than verified, and it needs reconciling against the live DART
configuration before implementation.

## 6.2 GitLab

### Branch and MR conventions

Derived mechanically from the ticket, so the coding agent needs no judgment:

- Branch: `<type>/DART-<key>-<short-slug>` where type is `feat` or `fix`.
- MR title: the Jira ticket title.
- MR description: auto-populated with the ticket link, `خلاصه`, `معیار پذیرش` as
  a checklist, `خارج از محدوده`, and the Release Pair key if set.

Putting `معیار پذیرش` in the MR as a checklist is a small thing with real effect —
the reviewer checks the same criteria the ticket promised, so the acceptance
criteria stop being write-only.

### The release-pair check

A CI job on the release pipeline that, when Release Pair is set, queries Jira for
the sibling and fails if the sibling is not yet in `Ready to Release`. That is the
whole mechanism. It converts a coordination problem currently held in someone's
memory into a pipeline failure with a clear message.

### Branching: hold the current model in phase one

Feature branching stays. Trunk-based development with flags is the better
end-state and should be revisited once flag infrastructure exists, but introducing
both new infrastructure and a new branching model alongside a new ticket pipeline
is too much simultaneous change for a startup.

What to do instead, cheaply: keep branch lifetime short by keeping tickets small —
which the contract's `خارج از محدوده` section already pushes toward — and let the
release-pair check absorb the cross-repo coordination that currently causes the
pain. Revisit after phase one with real conflict data rather than intuition.

## 6.3 Sentry

### Configuration is a prerequisite, not a step

Coverage is currently inconsistent across frontend and backend. Workflow B's
entire noise filter depends on tags being trustworthy, so this has to be fixed
first or the filter will fail in the worst way — by letting noise through and
producing exactly the ticket spam that destroys confidence.

Required before Workflow B ships:

- **`environment` set reliably everywhere.** The production filter is the single
  most important rule in the noise control design and it is a tag query.
- **`release` set on every deploy in both repos.** Without it, regression
  detection is impossible and the ticket cannot name the version that broke.
- **Source maps uploaded for the frontends.** Otherwise a frontend stack trace
  cannot name a file, and `نقاط تماس فنی` — Workflow B's main advantage over
  Workflow A — is lost.
- **Existing noise triaged and ignored once**, so the first run does not open
  dozens of tickets about known problems.

This is unglamorous work with a hard dependency on it. It is also a reason to
sequence Workflow B second.

### Deduplication without a database

Store the Sentry fingerprint in the Jira custom field. Deduplication is then a
Jira search — "does an open DART ticket carry this fingerprint?" — and no separate
state store is needed. Fewer moving parts, and the mapping is visible to humans in
the ticket itself.

### Intake

Poll from a cursor in phase one, matching Step 5. Sentry webhooks after Hermes is
deployed.

## 6.4 The coding agent

Three changes, in order of value.

**1. Read the whole contract, not just the summary.** The agent must treat
`خارج از محدوده` as a hard boundary and `انتظار تست` as required output. This is
prompt and skill work, not infrastructure.

**2. Load the codebase skills from Step 4.** `daroom-backend-map`,
`daroom-frontend-map`, `daroom-data-model`, `daroom-branch-mr`,
`daroom-test-conventions`. The Repo field selects which map loads. This is the
whiteboard's "Code Base Dependent Skills", and the data-model skill is the highest
value of them — your own bug example depends on knowing that
`proccessable_until_date` lives on `order_group`, and that knowledge currently
lives in people's heads.

**3. Pick up tickets by query rather than by link.** Poll for
`ready-for-agent` in TODO. This is the last human trigger in the chain, and
removing it is what completes the transition described in Step 1. It should be
done last, after ticket quality is trusted — dispatching automatically from
unreliable specifications multiplies the problem instead of the throughput.

The whiteboard's "CLI compatibility" item lands here too: whatever runtime picks up
tickets must be invocable headlessly, with no interactive prompts. Same constraint
as removing the interactive question from the ticket skill, one layer down.

## 6.5 Permissions summary

| Actor | Jira | GitLab | Sentry | Drive |
| --- | --- | --- | --- | --- |
| Analyst | Read | — | Read | Read |
| Spec Writer | Create/edit, pre-TODO transitions | — | — | — |
| Reviewer | Read, comment, pre-TODO transitions | — | — | Read |
| Refiner | Edit existing | — | — | Read |
| CTO | Full, **sole owner of → TODO** | Full | Full | Full |
| Coding agent | Read, comment, transition TODO → In Progress | Branch, MR | — | — |

No agent writes to Drive. Insight artifacts are human-authored in phase one; that
can be revisited once the ticket pipeline is trusted.

## 6.6 Build order implied by this step

1. Skills into git (Step 4.5)
2. CI runs tests on merge requests (6.0)
3. Jira fields, labels, three new states, gate permission (6.1)
4. Refiner on new tickets — proves the contract with no new triggers
5. Analyst + Spec Writer + Reviewer for Workflow A
6. Sentry configuration hardening (6.3)
7. Workflow B
8. Coding agent picks up by query (6.4, item 3)

Step 7 turns this into phases with evidence gates between them.
