# Step 4 — Agent Roster and Skills Architecture

*The minimum set of agents, and how capability is stored so it compounds.*

Status: **draft, awaiting approval**

---

## 4.1 Principle: fewest agents that each own a distinct decision

Every additional agent adds a handoff, a failure mode, and a token bill. An agent
earns its existence only by owning a decision no other agent should make. Your
whiteboard lists five; I think four are justified and one should be folded in.

The test applied below: *what does this agent decide, and what happens if we
merge it into its neighbour?*

## 4.2 The roster

### 1. Analyst — source → structured intent

**Reads:** Google Docs, Figma frames, Jira epics and their PDF/DOCX attachments,
Sentry issues.
**Produces:** a structured intent object — domain, actor, surface, the change
being requested, the business reason, provenance links, and an explicit list of
what could not be determined.
**Does not:** write ticket prose, choose FE/BE, or touch Jira.

Why it is separate from the writer: "understand the source" and "format a ticket"
have entirely different failure modes. Merged, you get well-formatted tickets
that confidently misread the source — the worst possible output, because
formatting quality masks comprehension failure at exactly the moment the CTO is
scanning for formatting. Separation also localizes provenance: the analyst is the
only component that touches source material, so `منبع` accuracy has one owner.

This agent's most valuable output is the **list of things it could not
determine**, which becomes `نیاز به تأیید`. An analyst that never reports
uncertainty is broken, and that is a measurable property.

### 2. Spec Writer — structured intent → DART ticket

**Reads:** the intent object, plus the ticket contract, DART conventions, and
domain-scoped context.
**Produces:** one or two Jira issues (FE, BE, or a linked pair) in a pre-review
status, with all layers and metadata populated.
**Does not:** decide business priority, set sprint, or mark anything Ready.

This is the whiteboard's "Jira task Agent" and it is where the existing
`jira-task-description` skill lives — templates, Persian conventions, FE/BE split
rules, naming, and label assignment.

### 3. Reviewer — ticket → pass or kickback

**Reads:** the drafted ticket and the source it claims to come from.
**Produces:** a pass, or a kickback to the Spec Writer with specific defects.

Two jobs. The mechanical one is the Definition of Ready checklist from Step 3,
where seven of eight items are machine-checkable. The judgment one is adversarial:
is each acceptance criterion *actually* pass/fail rather than a wish? Is
`خارج از محدوده` real or filler? Does the `منبع` link resolve, and does it
actually support the claim?

The second job is why this is an agent and not a script. It is also the highest-
leverage agent in the roster, because it is what protects the CTO's two minutes.

### 4. Refiner — existing ticket → contract-compliant ticket

**Reads:** a Jira ticket that already exists.
**Produces:** an upgraded version meeting the contract, with a diff for review.

Your whiteboard lists this and I initially wanted to fold it into the
Reviewer/Writer loop. I changed my mind, because it serves a distinct and
immediately useful case: **you already have a backlog of tickets written before
the contract existed.** Upgrading them is a different job from authoring new ones
— the product intent is already decided, so the work is purely structural
completion.

This turns out to matter for sequencing, and I will argue in Step 7 that the
Refiner should ship *first*. Its input already exists, its output is directly
comparable to the original, it needs no new trigger, it cannot create spurious
tickets, and it will expose the contract's real gaps within days.

### 5. Coding agent — ticket → merge request

Already in production. Not being redesigned here. Its gap is the whiteboard's
"Code Base Dependent Skills", addressed in 4.4.

### Folded in: no separate "Product Refiner" in the drafting loop

Refinement *during* drafting is the Reviewer → Writer loop, not a third party.
Adding an agent there would create a three-way handoff with no distinct decision
owner, which is how agent meshes become unauditable.

## 4.3 The three things people call "skills," kept separate

Conflating these is the most common architectural mistake in agent systems, and
it is worth being pedantic because each has a different lifecycle and a different
owner.

| Kind | What it is | Examples at Daroom | Changes when |
| --- | --- | --- | --- |
| **Context** | Documents loaded into a run | Brand guide, product strategy framework, DART domain map, repo map, data model reference | The business changes |
| **Skills** | Procedures the agent follows | Ticket templates, naming conventions, FE/BE split rules, Definition of Ready, MR conventions | The process changes |
| **Tools** | Actions the agent can take | Jira MCP, Drive MCP, Figma MCP, GitLab API, Sentry webhook, Exa search | The stack changes |

Context is retrieved, skills are versioned, tools are permissioned. Keeping them
separate means a change to the brand guide does not require touching a skill
file, and granting Jira write access is an explicit decision rather than a side
effect.

## 4.4 The skills that need to exist

Grouped by which agent owns them.

**Spec Writer**
- `dart-ticket-contract` — the layered template and section rules from Step 3.
  This is `jira-task-description` upgraded: event-driven, no interactive
  question, writes via MCP, plus the five new sections.
- `dart-naming` — title conventions, Persian phrasing, FE/BE suffixes.
- `dart-split` — when work becomes one ticket versus a linked pair, and how to
  keep siblings self-contained.

**Reviewer**
- `dart-definition-of-ready` — the checklist, mechanically applied.
- `dart-acceptance-criteria` — how to tell a checkable criterion from a wish.
  This is the hardest skill to write and the most valuable.

**Analyst**
- `dart-domain-routing` — mapping source material to one of the eight domains.
- `dart-uncertainty` — what counts as an unresolvable ambiguity versus a
  reasonable inference. This skill is what makes `نیاز به تأیید` trustworthy;
  too aggressive and every ticket blocks, too lax and the safety property is
  theatre.

**Coding agent** — the whiteboard's "Code Base Dependent Skills"
- `daroom-backend-map` / `daroom-frontend-map` — services, modules, entry points,
  where things live.
- `daroom-data-model` — core entities and the fields that recur in tickets.
  Your own bug example (`proccessable_until_date` on `order_group`) is evidence
  that this knowledge is already load-bearing and currently lives in heads.
- `daroom-branch-mr` — branch naming, MR description format, release-pair rules.
- `daroom-test-conventions` — what a test looks like here, so `انتظار تست` is
  satisfiable.

## 4.5 The skills are currently one person's property

`jira-task-description` lives in `~/.cursor/skills/`. That is a personal
directory. It means Daroom's most valuable AI asset is not company
infrastructure — it is not versioned, not reviewable, not shared, and not
recoverable if that laptop dies.

This is a small fix with disproportionate impact: **move skills into a git
repository and load them from there.** Once they are in git, a change to how
tickets get written becomes a merge request that someone reviews, which is the
only way a skill improves rather than drifts. It also means every agent —
Hermes-hosted or Cursor-local — reads the same version.

I would treat this as the first commit of phase one, before any agent work.

## 4.6 Context scoping beats token optimization

Your whiteboard lists a "Local Token optimizer". The instinct is right — loading
the brand guide plus the strategy framework plus the domain map plus the data
model into every run is expensive and, worse, degrades output, because the
relevant product rule gets buried among thousands of irrelevant tokens.

But compression is the wrong lever. Compressing context loses precision on
exactly the things that must stay exact: field names, product rules, acceptance
thresholds. **Selective retrieval scoped by domain is strictly better** — the
`domain:*` label already tells us which slice of the domain map, which pillar of
the strategy framework, and which part of the data model is relevant. Same cost
saving, no fidelity loss.

Concretely: the brand guide's tone and Trust rules load always, because they
apply to every output. Domain maps, data model slices, and strategy pillars load
by label.

## 4.7 Where agents run

Two different runtimes, for a structural reason.

**Ticket-pipeline agents** (Analyst, Spec Writer, Reviewer, Refiner) must respond
to webhooks and run without a human present, so they need a server-side runtime.
This is what Hermes/OpenClaw is for, and it is the correct place for them.

**The coding agent** needs a checkout, a dependency tree, and the ability to run
tests, so it runs where the code is — a developer environment or CI.

The boundary between them is the `ready-for-agent` label from Step 3, which is
clean: the server-side pipeline ends by labelling a ticket, and the code-side
agent begins by picking up labelled tickets. Neither needs to know the other
exists.

## 4.8 Review load: the number that decides whether this works

At 20–30 tickets per week and a two-minute target, CTO review is 40–60 minutes
per week. That is comfortable, and the writing time it replaces is far larger.

The risk is not the volume, it is the failure mode. If first-pass acceptance is
low and each rejected ticket costs ten minutes of rewriting, 30 tickets a week
becomes several hours and the CTO becomes the bottleneck — a worse position than
today, because the work has moved without shrinking.

So **first-pass acceptance rate is the control variable for the whole program**,
and the Reviewer agent exists specifically to keep it high. Step 7 should define
a floor below which we stop expanding and fix the contract instead.

## 4.9 Open questions for Step 5

1. Is Hermes/OpenClaw already deployed somewhere it can receive webhooks, or is
   that still to be set up?
2. Should the Refiner operate on the existing backlog in bulk, or only on tickets
   opened from now on?
3. For Workflow A, what triggers the Analyst — a new Google Doc in a folder, a
   Jira epic with a label, or a human pointing at a document?
