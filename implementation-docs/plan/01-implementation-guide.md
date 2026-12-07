# Technical implementation guide

*How to build each phase. Pair with the ranked list in [00-priority.md](00-priority.md).*

This is a how-to, not a restatement of the operating model. For *why* a step exists, follow the links to `docs/`.

---

## 0. What you are building

A **Ticket Specification Engine** with two intake adapters, sitting in front of the coding agents you already use.

```text
Signal (Sentry / docs / DPROD)
        │
        ▼
  intake (poll)  →  Analyst  →  intent JSON  →  Spec Writer  →  DART Draft
                                                              →  Reviewer
                                                              →  Ready for CTO
        human gate: only CTO does Ready for CTO → TODO
        optional label: ready-for-agent
        │
        ▼
  coding agent  →  GitLab MR + evidence  →  CI tests  →  human merge
```

Unit of work: a **DART ticket a coding agent can execute without a meeting**. Product work lives in **DPROD** and answers “should we build this?” Mixing those cadences on one board corrupts sprint numbers ([docs/07](../07-product-workflow.md)).

Target picture for phase one: keep Jira, GitLab, Figma, Drive, Sentry, Rocket.Chat, PaaS. Add skills-in-git, CI tests, per-agent accounts, a small MCP hub, an LLM gateway, Langfuse, one cloud coding runtime. Do not migrate the tracker or the chat tool ([tech-stack/recommended-stack.md](../../tech-stack/recommended-stack.md)).

---

## 1. Decisions already made (plan defaults)

Use these unless the CTO explicitly reverses them. Later research overrides earlier drafts where they clash.

| Topic | Default | Source |
| --- | --- | --- |
| Tracker | Keep Jira. Do not move to Linear. | tech-stack |
| Chat | Keep Rocket.Chat as dispatch/notify. `#agent-runs` is public. Not a system of record. | tech-stack, draft-workflow |
| Agent identity | **One Jira/GitLab account per agent.** Assignee is always a human. Do not ship a shared `daroom-agent` that can do everything. | draft-workflow / tech-stack (overrides docs/04’s single bot) |
| Ticket-pipeline runtime | Hermes / OpenClaw. Local + poll first; server + webhook later. | docs/04, docs/05 |
| Coding runtime | One async runner for `ready-for-agent`. Cursor Cloud if the team already lives in Cursor. Human IDEs may stay mixed. | tech-stack |
| Skills layout | `.agents/skills/` in git. Process skills → `daroom-skills`. Codebase skills → product repos. | skill-structure |
| Phase-one trigger | **Poll**, not webhook. | docs/05 |
| Branching | Keep feature branches. Flags are phase two. | docs/03, docs/06 |
| DPROD vs Jira Product Discovery | Normal Jira project. Failure paths are states and resolutions. | docs/07 |
| Reviewer in production | Shadow until Phase 1 floor holds. Mechanical DoR script from day one. | draft-workflow, Anthropic pattern |

Open questions that still need a live answer (do not guess):

1. Exact DART statuses and who can transition today (blocked on W-001).
2. Repo list: every `daroom-front-*` name for the Repo field.
3. Hermes: already deployed somewhere that can receive jobs, or green-field?
4. Sentry: are `environment` / `release` tags reliable on frontend and backend?
5. GitLab CI: what does the MR pipeline actually run today besides build?

---

## 2. Phase 0 — Foundations (no agents)

Exit: a person runs one item DPROD → DART (or DART-only if DPROD slips) and the CTO approves the ticket in about two minutes.

### 2.1 Restore Jira (W-001, W-003)

**Symptom on 20 Sep 2026:** Atlassian MCP connected, `jira_get_all_projects` returned `[]`. Treat Jira as unusable for implementation until a project list appears.

Do this:

1. Confirm which Jira you have (Cloud vs Data Center). Cloud → official Atlassian MCP / Rovo MCP. Data Center → `sooperset/mcp-atlassian`.
2. Create an Atlassian app / API token owned by the **company**, not a personal account that leaves with a laptop.
3. Grant the *human operator* token permission to browse DART so the inventory is possible. Agent tokens come in W-021 and must be narrower.
4. Inventory and write down:

   - Project key, issue types in real use
   - Statuses and transitions (especially anything that already means “ready to develop”)
   - Existing labels (do not collide with `domain:*` / `src:*`)
   - Custom fields already present
   - Sprint scheme and who manages it
   - Permission scheme: who can transition to the current “ready” state

5. Reconcile with the designed flow. The blueprint *adds three states in front of TODO*. If live DART does not have TODO, map “Ready for CTO → {the status that today means approved}” and keep that mapping in one paragraph next to the workflow.

Do not design more fields until this reconcilation exists. Labels invented in the abstract will drift.

### 2.2 Skills repository (W-010, W-011, W-024)

Create a new git repo. This research repo (`ai-native-daroom`) is a staging ground only. Coding agents in `daroom-frontend` will not see it.

```text
daroom-skills/
├── README.md
├── LICENSE
├── .cursor-plugin/
│   └── marketplace.json
├── evals/
│   └── golden-tickets/
│       ├── README.md
│       ├── good/
│       ├── bad/
│       ├── unsourced/
│       └── adversarial/
└── .agents/skills/
    └── dart-ticket-contract/
        ├── SKILL.md
        ├── scripts/
        │   └── validate.py          # can land with W-033; empty dir is not allowed — add when the script exists
        ├── references/
        │   ├── feature.md
        │   ├── bug.md
        │   ├── split.md
        │   └── examples.md
        └── assets/
            └── jira-wiki-skeleton.md
```

Authoring rules ([skill-structure/03-structure.md](../../skill-structure/03-structure.md)):

- Folder kebab-case; `name:` matches folder; file is exactly `SKILL.md`.
- `description` is third person, what + when + trigger phrases, no `<` `>`.
- Body < 500 lines. Links one level deep.
- `metadata.owner` set (`spec-writer` for this skill).
- No `README.md` inside the skill folder.
- CI: `skills-ref validate` on every MR.
- Worker clones a **tag**, not floating `main`.

**Content move from the laptop skill:**

| Current `jira-task-description` | New home |
| --- | --- |
| Ask-first + output rules | `SKILL.md` (event-triggered path must **not** ask فرانت/بک/هر دو) |
| Feature template | `references/feature.md` — **add** the five new sections from [docs/03](../03-ticket-contract.md) |
| Bug template | `references/bug.md` — same new sections; `رفتار درست` may stay in `نیاز به تأیید` |
| FE/BE split | `references/split.md` |
| Worked examples | `references/examples.md` (keep the three existing pairs; add a fourth that uses the new sections) |
| Domain table + recurring priorities | **Not this skill.** That is context for `dart-domain-routing`. Link it. |

Layered ticket the writer must emit (Jira wiki markup):

```markdown
h3. خلاصه
h3. اولویت بیزنس
h3. معیار پذیرش
h3. کارهای لازم
h3. خارج از محدوده
h3. نقاط تماس فنی
h3. انتظار تست
h3. نکات فنی
h3. منبع
h3. نیاز به تأیید
```

Engine must never: invent product rules, set business priority, place the sprint, or mark Ready.

After merge: replace the laptop skill with a stub that points here. Install the repo as a Cursor plugin so humans and the future worker load the same tree.

Golden bench (W-024): start with 20 fixtures, not 50. All-pass scoring. An unsourced ticket fails even if the prose is pretty. A CTO kickback that names a new failure mode becomes a new fixture **in the same MR** as the skill fix.

### 2.3 Product repos: AGENTS.md, boot CLI, CI (W-012–W-015)

In **each** of `daroom-backend` and `daroom-front-*`:

1. Add `AGENTS.md` at repo root. Copy the skeleton from [draft-workflow/03-repo-structure.md](../../draft-workflow/03-repo-structure.md). Real commands only. Off Limits must include: do not merge, do not invent product rules, do not write migrations unless the ticket says so, do not release one half of a Release Pair.

2. Add `scripts/dev` (names can match existing Makefile targets). One command to install/run, one to test, one to lint. If the current flags are a footgun, fix the script; do not document the footgun in a skill.

3. GitLab CI: a `test` job on merge requests.

   Minimum policy:

   - Job exists even if it runs 3 tests.
   - Red means do not merge.
   - Later (W-013): count tests (or coverage files) and fail if the count drops without label `allow-test-shrink`.
   - Later (W-082): release pipeline queries Jira when Release Pair is set.

4. Do **not** put `dart-ticket-contract` in these repos. Spec Writer does not check out the frontend.

`انتظار تست` on the ticket is how the suite grows. The coding agent must add those tests in the **same** MR. That is the mechanism that makes later auto-dispatch safe ([docs/06](../06-integration-specs.md)).

### 2.4 DART workflow, fields, labels (W-016–W-019)

Designed flow (reconcile against W-003):

```text
Draft → Spec Review → Ready for CTO → TODO → In Progress → Review → Ready to Release → Done
  │           │
  │           └── kickback to Draft / Spec Review
  └── Blocked: Needs Confirmation   (checkbox + flag, any pre-TODO state)
```

| Field | Type | Used by |
| --- | --- | --- |
| Repo | Single-select: `daroom-backend`, each real frontend repo name | Coding agent targeting; implies FE/BE. Makes `side:fe`/`side:be` unnecessary. |
| Source | URL | Provenance; CTO spot-check |
| Release Pair | Text, shared key | Ready-to-Release gate |
| Needs Confirmation | Checkbox | Blocks Ready for CTO → TODO as a **field query** |
| Sentry Fingerprint | Text | Workflow B dedup (can add empty now) |

Labels (filters, not validation): `domain:storefront` `domain:order` `domain:vendor` `domain:admin` `domain:physician` `domain:logistics` `domain:finance` `domain:infra` (map names to the Persian domain map in the old skill), `src:product` `src:sentry` `src:research`, `agent-drafted`, `ready-for-agent`, `needs-breakdown`.

**TODO vs `ready-for-agent`:** TODO = approved. The label = a coding agent should pick it up. The CTO must be able to approve a ticket for a human.

**Permission lock:** only the CTO’s group can execute Ready for CTO → TODO. This is the security-relevant transition in the whole design. Test it with a Spec Writer token.

Definition of Ready (machine-checkable except quality of Layer 1) — encode in Jira validators where possible, and in `validate.py`:

1. Layer 1 complete; each معیار پذیرش is pass/fail.
2. `خارج از محدوده` present and non-trivial.
3. `نقاط تماس فنی` names Repo field + a surface.
4. `انتظار تست` present.
5. `منبع` / Source field is a reachable URL.
6. `نیاز به تأیید` empty **and** Needs Confirmation unchecked.
7. Labels: domain, src; Release Pair if a sibling exists.
8. Figma URL if design is involved.

Items 2–8 belong in the validator/script. Item 1’s *quality* is the Reviewer agent (Phase 2) and the CTO.

### 2.5 Per-agent accounts (W-021)

Do not create one bot that is also the Analyst and also the Writer. Tool-scope is how “Analyst cannot write tickets” is real.

| Account | Jira | GitLab | Drive | Sentry |
| --- | --- | --- | --- | --- |
| `daroom-analyst` | Read | — | Read | Read |
| `daroom-spec-writer` | Create/edit, comment, transitions **inside pre-TODO only** | — | — | — |
| `daroom-reviewer` | Read, comment, pre-TODO transitions (kickback) | — | Read | — |
| `daroom-refiner` | Edit existing, comment. No create if you can avoid it; if Jira cannot separate create, restrict by convention + Reviewer | — | Read | — |
| `daroom-coder` | Read, comment, TODO → In Progress | Branch + MR, **no merge**, no protected-branch push | — | — |
| CTO (human) | Full, **sole owner of → TODO** | Full | Full | Full |

No agent writes to Drive in phase one. No agent is `assignee`.

### 2.6 DPROD (W-020, W-022)

New project, linked to DART, not more issue types on the delivery board.

Month-one statuses:

```text
Inbox → Triage → Discovery → Ready for Decision → Committed → In Delivery → Validating → Done
                 ↘ Parked    ↘ Dropped
Triage → Committed   (fast path: no new user-facing behaviour, fits one sprint)
Validating → Committed   (Learning loop)
```

Gates:

| Gate | Transition | Owner |
| --- | --- | --- |
| Triage | Inbox → Discovery / Committed / Parked / Dropped | CPO (Brand Decision Filter §25) |
| Decision | Ready for Decision → Committed | CPO + CTO (Roadmap Decision Rule) |
| Specification | Ready for CTO → TODO in DART | CTO |

Resolutions on Dropped/Done as in [docs/07](../07-product-workflow.md). Count `Invalidated by research` separately from `Rejected`.

Typed fields: Research Doc (URL), Design (Figma URL), Success Criteria (text, **required to leave Ready for Decision**), Decision Record (text or URL, written at Commitment), Validation Report (URL), Reference Material (attachments for frozen PDFs only).

Link type: DART `implements` DPROD; DPROD `is implemented by` DART. Not parent/child across projects.

Roll-up (can be a Jira automation, humans must not maintain two boards by hand):

- First DART child leaves TODO → DPROD In Delivery
- All children Done → Validating
- Any child reverted → Validating + flag

Commitment adds label `needs-breakdown`. That is Workflow A’s trigger.

Drive: living docs stay where they are. Jira stores links. One parent folder so agent permission is inherited. Personal-Gmail ownership is a continuity bug; new product docs go in the parent folder.

### 2.7 Manual dry-run (W-025)

Script for the first item (human-only):

1. CPO captures in DPROD Inbox.
2. Triage with Brand Decision Filter. Fast path or Discovery.
3. Write Success Criteria **before** go/no-go.
4. Joint Decision. Write Decision Record. Label `needs-breakdown`.
5. A human (not an agent) writes DART tickets using `dart-ticket-contract`.
6. CTO reviews Layer 1 only (~2 min). If Ready, transition to TODO. Optionally add `ready-for-agent` (do **not** auto-dispatch yet).
7. Developer implements as today. MR carries معیار پذیرش as a checklist. CI runs tests.

If step 6 takes rewriting, fix the contract and the human template before Phase 1. You would only have automated a broken process.

---

## 3. Phase 1 — Refiner

Exit: ≥70% first-pass on 20 consecutive tickets; review time not above baseline.

### 3.1 Why this agent is first

Input already exists. Output is a diff against a human original. It cannot spam the board with new issues. Contract gaps show up in days ([docs/04](../04-agents-and-skills.md)).

### 3.2 Worker shape (Hermes local)

```text
cron/poll (5 min)
  → Jira JQL: project = DART AND status = TODO AND updated >= -14d
     AND labels != agent-drafted   (or: created by a human)
  → enqueue ticket key (idempotent)
  → Refiner: read issue + Source URL
  → run scripts/validate.py on proposed body
  → comment: proposed description + unified diff
  → Langfuse trace
  on failure ×3 → #agent-runs
```

Slash-only for “refine the whole backlog” (`disable-model-invocation: true` on any bulk skill). Day-to-day Refiner is the poller, not a person pasting tickets.

Do not bulk-rewrite history in week one. Operate on **newly created** tickets plus a small sample of the backlog. A thousand noisy diffs will burn the CTO’s two minutes.

### 3.3 Skills allowed in this phase

1. `dart-ticket-contract` (already shipping)
2. `dart-definition-of-ready`
3. `dart-acceptance-criteria`

Do not open `dart-naming` / `dart-split` as separate folders until the first skill has an owner and passing examples. Extra skills compete for attention.

### 3.4 `validate.py` (W-033)

Deterministic checks, not another prompt:

- All required `h3.` headings present
- `خارج از محدوده` has at least one bullet that is not “ندارد” / “—”
- Repo + Surface lines present (or custom fields set)
- `انتظار تست` non-empty
- `منبع` contains `http`
- If `نیاز به تأیید` has a real question, Needs Confirmation must be checked and Ready is forbidden
- Wiki markup, not Markdown headings

Reviewer/Refiner **run** the script. The LLM only fills prose.

### 3.5 Measurement

“Material edit” = change to **scope, acceptance criteria, or technical touchpoints**. Typos and title polish do not count.

Claw back a “pass” if the ticket is reopened, amended mid-implementation, or produces a defect.

Log model version + skill tag on every run so a bad week is revertible.

---

## 4. Phase 2 — Workflow A (epic → tickets)

Exit: ≥70% first-pass for three weeks **and** Decision → Specification time down vs baseline.

### 4.1 Intent object (Analyst output)

This is the contract between Analyst and Spec Writer. Spec Writer formats; it does not re-interpret the source. Store the JSON as a Jira comment on the parent (or an attachment) so kickbacks are auditable.

```json
{
  "parent": "DPROD-123",
  "intents": [
    {
      "id": "DPROD-123-i1",
      "domain": "admin",
      "actor": "ادمین",
      "surface": "پنل ادمین / لیست ویزیت",
      "issue_type": "feature",
      "change": "ادمین بتواند روی ویزیت چند تگ بگذارد و فیلتر کند",
      "business_reason": "پیگیری ویزیت قابل دسته‌بندی شود",
      "repo_guess": ["daroom-front-admin", "daroom-backend"],
      "data_model": [],
      "api_contract": null,
      "design_url": "https://figma.com/...",
      "provenance": [
        "https://docs.google.com/document/d/...",
        "DPROD-123 Decision Record"
      ],
      "unresolved": [
        "آیا تگ‌ها از پیش تعریف شده‌اند یا آزاد؟"
      ],
      "non_goals_hint": []
    }
  ]
}
```

Analyst rules:

- Unreadable Drive/Figma link → hard stop, populate `unresolved`. Never proceed on general knowledge.
- Exa / web search only when a competitor, standard, or regulation is actually required.
- An Analyst that never emits `unresolved` is broken. Track that rate.
- Does not choose business priority. May copy the parent’s stated reason.

### 4.2 Spec Writer

For each intent:

1. Load `dart-ticket-contract` + domain-scoped context.
2. If `repo_guess` has both sides, emit a **linked pair** with the same Release Pair key, each self-contained ([references/split.md](../../skill-structure/04-example.md)).
3. Create issues in **Draft**, link `implements` parent, labels `agent-drafted` + `src:product` + `domain:*`.
4. Set Repo, Source, Needs Confirmation from `unresolved`.
5. Leave sprint and rank untouched.

If Writer dies mid-pair: both siblings stay Draft (or the second is not created). Never leave one sibling in Ready for CTO.

### 4.3 Reviewer

Two jobs:

1. Run `validate.py` + DoR checklist.
2. Adversarial: is each criterion actually pass/fail? Is خارج از محدوده filler? Does منبع support the claim?

Kickback: comment with specific defects, transition back to Draft/Spec Review, Writer retries. **After two loops**, remaining defects go to `نیاز به تأیید`, checkbox on, human pulled in. Uncapped loops are how the token bill runs away.

Pass: transition to Ready for CTO. **Never** to TODO.

CTO reviews a **set**. The valuable catch is a wrong decomposition (two tickets that should be one, or one that hides three days of work). That judgment is part of the gate, not assumed.

### 4.4 Intake and queue (W-053, W-054)

Phase-one mechanism: poll.

```text
JQL: labels = needs-breakdown AND status = Committed AND project = DPROD
```

Fallback if DPROD is late: same label on a DART epic.

Queue must be:

- **Idempotent.** Key = `parentKey + hash(intent set)` (Workflow A) or Sentry fingerprint (Workflow B).
- **Dead-lettered** to `#agent-runs` after three failures.
- **Non-reviewable on partial write.** Draft only until Writer finishes.

Manual escape hatch: a human posts a Drive URL into a known Jira comment pattern or a Hermes command. Same pipeline after enqueue.

Polling interval: 5 minutes is fine at 20–30 tickets/week.

### 4.5 Context scoping (W-055)

Always load: brand Trust / “if we do not know we do not claim” / medical boundary (no agent authors medical guidance).

By `domain:*`: that domain’s map slice, the matching strategy pillar, the matching data-model slice.

Do not compress the brand guide into a vague summary. Selective retrieval keeps field names exact.

### 4.6 Feedback loop

A CTO or Reviewer kickback has a second life:

1. Fix this ticket.
2. Open a `daroom-skills` MR: either a rule in `SKILL.md` / `references/` or a new golden fixture.

Retry-only loops do not raise first-pass acceptance.

---

## 5. Phase 3 — Sentry → bug ticket

Exit: zero duplicates over two weeks; no ticket the CTO calls spam.

### 5.1 Configuration is the work (W-070)

Do this before the adapter exists:

| Check | Why |
| --- | --- |
| `environment` set on frontend and backend | Production filter is a tag query. Wrong tags = spam. |
| `release` on every deploy, both repos | Regression detection and “which version broke.” |
| Source maps uploaded for frontends | Otherwise `نقاط تماس فنی` cannot name a file — Workflow B’s only real advantage. |
| Existing noise ignored once | First run must not open dozens of known issues. |

If this slips, Phase 3 waits. Shipping the adapter against bad tags produces the failure the program cannot recover from: people ignore agent tickets.

### 5.2 Eligibility (fire only on)

- First seen in **production**, or
- Crosses a frequency / affected-user threshold (set numbers after looking at two weeks of traffic; a reasonable starting bar is the Sentry company pattern: enough events to be real, recent, not a singleton), or
- Regression: previously resolved, now back.

Never fire on: non-production, issues already linked to an open DART ticket, ignored issues, known client-side noise (network failures, extensions, cancelled requests).

### 5.3 Dedup

Store fingerprint in **Sentry Fingerprint**. Dedup is a Jira search: open DART issue with that field. If found, comment the new occurrence count. No second ticket. No extra database.

### 5.4 What the ticket may not invent

`وضعیت فعلی` can be written from the trace. `رفتار درست` is a product question. Prefer blocking on `نیاز به تأیید` over guessing intended behaviour in order, allocation, pricing, or prescription flows.

Severity is **proposed** from evidence (order-flow break → highest, using the recurring priorities already in the old skill). Priority stays with the CTO.

Phase one automates detection, dedup, evidence, touchpoints. It does **not** open a fix MR.

---

## 6. Phase 4 — Auto-dispatch

**Entry criterion:** Phases 1–3 held their floors. This is not an exit you optimize toward early.

### 6.1 Coding agent behaviour

Poll:

```text
project = DART AND status = TODO AND labels = ready-for-agent
  AND "Needs Confirmation" = EMPTY
```

Then:

1. Read the **whole** ticket. `خارج از محدوده` is a hard boundary. `انتظار تست` is required output.
2. Load codebase skills selected by the Repo field (`daroom-backend-map` vs `daroom-frontend-map`).
3. Branch: `feat/DART-123-short-slug` or `fix/DART-123-short-slug`.
4. MR title = Jira title. Description: ticket link, خلاصه, معیار پذیرش checklist, خارج از محدوده, Release Pair, **evidence pack**.
5. Transition TODO → In Progress as `daroom-coder`.
6. Stop at drafted MR. **Do not merge.**

Headless: no interactive “which repo?” questions. Repo is a field.

### 6.2 Evidence pack (required on every agent MR)

- Commands run
- Test output, or explicit “no tests existed, added N”
- Which acceptance criteria were checked
- Model version + skill tag (same pin as Langfuse)

Cognition’s finding, reused: unverified async MRs become unmanageable.

### 6.3 Release pair (W-082)

On the **release** pipeline (Ready to Release), if Release Pair is set:

1. Jira search other issues with that key.
2. Fail if any sibling is not in Ready to Release (or Done).
3. Error message names the sibling key.

This is the cheap substitute for trunk-based + flags.

### 6.4 Risk tiers (W-083)

| Tier | Surface | Merge |
| --- | --- | --- |
| 0 | Tickets, research summaries | N/A (already gated) |
| 1 | Copy, admin UI, telemetry | CI + author |
| 2 | Order, payment, allocation, pricing, prescription data | Human on the diff |
| 3 | Patient-facing copy, medical guidance, CRM to users | **Not in phase one** |

Enforce tier 2 with CODEOWNERS / required reviewers on the paths that own those domains, not with a paragraph in `AGENTS.md` alone.

### 6.5 Environment

When the cloud agent exists, its VM must resemble the PaaS environment humans run. Until then, `scripts/dev` is the blueprint. Do not invent Cognition snapshots in phase one.

---

## 7. Stack install order (inside the phases)

These are purchases/turn-ons, not extra product scope. Nest them in P0–P3; do not run as a parallel “tooling program.”

| Order | Layer | Phase | Default |
| --- | --- | --- | --- |
| 1 | MCP: Jira, Drive, Figma, Sentry, GitLab | P0–P1 | Official servers. Per-agent OAuth/tokens. |
| 2 | Skills in git + `AGENTS.md` + boot CLI | P0 | `daroom-skills` + product repos |
| 3 | CI test stage | P0 | Existing GitLab |
| 4 | LLM gateway | P0/P1 | LiteLLM (smallest) or Portkey |
| 5 | Langfuse + golden tickets | P0/P1 | Self-host if traces can contain customer context |
| 6 | Hermes worker | P1 | Local poll |
| 7 | Rocket.Chat MCP or notify bot | P1 | `#agent-runs` |
| 8 | Cloud coding runtime | P4 | One. Cursor Cloud default if already on Cursor |
| 9 | PostHog MCP | after P2 | Signal sibling of Sentry; not Validating automation |
| 10 | Feature flags | D-01 | PostHog flags or Unleash |

Rocket.Chat 8.8 native MCP is acceptable if you are on that version; otherwise a bot that can post to `#agent-runs` is enough.

---

## 8. Roles on a working week

| Role | Does | Does not |
| --- | --- | --- |
| **CPO** | Inbox/Triage, Discovery honesty, joint Decision, Success Criteria, Decision Record, Drive parent folder | Write DART tickets |
| **CTO** | Ready for CTO → TODO, sprint placement, Tier 2 diffs, expand/hold call, baseline + acceptance numbers | Sit in the Writer loop as a formatter |
| **Developer** | Review implementation against معیار پذیرش + evidence; maintain `AGENTS.md` and maps | Reconstruct intent from a Drive pile; paste Jira links into chat after Phase 4 |
| **Platform** | MCP, Hermes, gateway, Langfuse, agent accounts, `#agent-runs` | Bypass the CTO gate “to test” |

---

## 9. Guardrails that must be mechanisms

If it is only a sentence in a skill, it will fail on a busy Tuesday.

| Rule | Mechanism |
| --- | --- |
| If we do not know, we do not claim | Needs Confirmation checkbox blocks → TODO |
| Claims are defensible | Source URL required; unreadable link hard-stops Analyst |
| Brand Decision Filter | CPO Triage checklist, recorded |
| Roadmap Decision Rule | Joint Decision, Decision Record frozen |
| No medical guidance from agents | Phase-one scope: no user-facing output |
| Agents never set priority or sprint | Spec Writer token cannot |
| Only CTO dispatches | Workflow permission |
| Reviewer loop cannot run away | Cap of two, then human |
| No Drive writes | Permission |
| Pharmacy rules on order/pricing | `validate.py` + CODEOWNERS, not prompt text |
| Audit trail | Per-agent accounts; assignee stays human |

---

## 10. What success looks like

Baseline today: about **three weeks** idea to ship (two of research/design, one of development).

After Workflow A is trusted: about **two to two and a half weeks**. Agents compress Decision → Specification. They do not compress research judgment or Figma. The development week barely moves.

Durable gains that matter more than the clock:

- Specification quality stops varying by author (rework down).
- Test suite grows on every ticket.
- Learning loop exists (Validating vs frozen Success Criteria).
- Capability accumulates in git (skills, golden tickets, maps) rather than in one laptop.

Report cycle time. Use first-pass acceptance and rework rate to say whether the cycle-time change is real.

---

## 11. Suggested calendar

Durations from [docs/08](../08-rollout-and-evidence.md). Slide the calendar, not the order.

| Week | Focus | Must exit |
| --- | --- | --- |
| 0 | W-001, W-010, W-004 in parallel | Jira readable; skills repo exists; baseline numbers exist |
| 1–2 | Rest of Phase 0 | W-025 dry-run passes |
| 3 | Phase 1 Refiner | 20 tickets scored |
| 4 | Hold or expand | W-043 ≥70% or fix contract |
| 5–7 | Phase 2 Workflow A (+ W-070 Sentry tags in parallel) | W-058 |
| 8–9 | Phase 3 adapter | W-074 zero dupes |
| 10+ | Phase 4 only if floors held | W-081 |

If week 4 is 65% — above the floor, below expansion — the CTO decides within two weeks: fix the contract, or hold. Write the date and the number down. Waiting without an owner is how Phase 1 never ends.

---

## 12. File map for implementers

| You are changing | Live in |
| --- | --- |
| Ticket prose rules, DoR, Analyst uncertainty | `daroom-skills/.agents/skills/` |
| Golden tickets | `daroom-skills/evals/` |
| Backend map, data model, test conventions | `daroom-backend/.agents/skills/` |
| Frontend map | each `daroom-front-*/.agents/skills/` |
| Boot/test commands, Off Limits | `AGENTS.md` in that product repo |
| Brand, strategy, living research | Drive parent folder; linked from DPROD |
| Frozen “what we decided” | DPROD Decision Record |
| Work in progress | DART / DPROD / GitLab MR |
| Run failures | `#agent-runs` |
| Traces / cost | Langfuse + gateway |

Operating-model prose stays in `docs/01`–`docs/08`. Team-facing narrative stays in `draft-workflow/`. This folder stays the sequenced build.
