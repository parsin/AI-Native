# Step 3 — The Ticket Contract

*What makes a DART ticket reviewable by a person and executable by an agent.*

Status: **revised 28 Sep 2026** — dual-layer contract, after developer review of the Persian-only ticket.

The operational template lives in `~/.cursor/skills/jira-task-description/` (`SKILL.md` plus `references/examples.md`). This document is the rule that skill implements.

---

## 3.1 The ticket is the prompt

A developer sends the coding agent a Jira ticket link and the agent reads it via MCP. That single fact changes what a Jira ticket is at Daroom.

The ticket is the agent's context window — the input from which production code gets generated. Every gap becomes a guess, and every guess becomes code that passes review because it looks intentional.

Developer review of the previous contract was direct:

- The Persian body was hard to read.
- Implementation conditions were ambiguous.
- English is the better language for the agent.
- A human reviewer still needs a Persian conclusion.

Short Persian prose is right for the reviewer. It is the wrong body for the agent. The fix is two layers in one description, not one language stretched to serve both.

## 3.2 What each reader looks for

| Human reviewer | Coding agent |
| --- | --- |
| What is changing, for whom, and where? | What is the pass/fail outcome? |
| Why does this matter now? | What is explicitly out of scope? |
| How do I know it is done? | Which repo, surface, data, and API do I touch? |
| What is not in this ticket? | Which rules are must / must-not? |
| What is still undecided? | Which source supports each product claim? |
| Can I approve, reject, or send it back? | What test proves this, and what must I not guess? |

A reviewer should finish the Persian block in about two minutes. An agent should be able to implement from the English block without asking a colleague. If the English block is silent, the agent does not get to invent the answer.

## 3.3 Three layers

| Layer | Language | Content | Reader | Length |
| --- | --- | --- | --- | --- |
| **H — Human review** | Persian | چه چیزی، چرا الان، معیار پذیرش، خارج از محدوده، نکته برای ریویو، وضعیت تصمیم | CTO / reviewer, read fully | ~8–12 lines |
| **A — Agent spec** | English | Summary through Needs confirmation | Coding agent, read fully | As long as the work requires |
| **M — Metadata** | Fields and labels | Repo, Source, Release Pair, Needs Confirmation, domain, src | Automation | Not prose |

Emit H, then A. The agent may read H as color. It must implement from A. The reviewer may ignore A unless a claim looks wrong.

Write A first. H is a compression of A, not a second specification. Persian acceptance criteria must not add or drop scope relative to the English ones.

## 3.4 Template — Feature / Task

```markdown
h2. جمع‌بندی برای ریویو

* چه چیزی: [یک جمله — نقش، سطح، تغییر]
* چرا الان: [یک جمله]
* معیار پذیرش:
** [چک قابل قبول/رد]
* خارج از محدوده: [کارهایی که این تسک انجام نمی‌دهد]
* نکته برای ریویو: [ریسک یا شرط باز؛ اگر نیست حذف شود]
* وضعیت تصمیم: آماده تأیید | نیاز به پاسخ

----

h2. Agent spec

h3. Summary
h3. Business priority
h3. Acceptance criteria
h3. In scope
h3. Out of scope
h3. Technical touchpoints
* Repo:
* Surface:
* Data model:
* API contract:
* Permissions:
* Related ticket:
h3. Constraints
* Must:
* Must not:
h3. Test expectation
h3. Sources
h3. Needs confirmation
```

`Needs confirmation` is always present. The only ready value is a single bullet: `None`.

## 3.5 Template — Bug

The human block is the same shape: what is broken, who it hits, how we will know it is fixed, what we will not change, and whether product has confirmed the intended behavior.

Agent spec uses **Current behavior**, **Expected behavior**, and **Steps to reproduce** instead of **In scope**, then continues with Acceptance criteria, Out of scope, and the rest of the feature sections.

**Expected behavior** contains only rules product has confirmed. An unconfirmed rule is a **Needs confirmation** item. Order, allocation, pricing, and prescription behavior are not implied from the current bug.

## 3.6 Why each agent section exists

Each section prevents one failure. None of them is there for completeness.

**Out of scope.** An unsupervised agent expands into adjacent code. Naming the excluded work is the cheapest guardrail. The Persian line is the same boundary, shortened for the reviewer.

**Technical touchpoints.** The wrong repo wastes a cycle. Repo and surface are mandatory. Data model and API contract are mandatory lines too: write `None — no schema change` or `None — no API change` when that is true, so silence is not an invitation to add a table or an endpoint.

**Constraints.** This is the answer to ambiguous implementation conditions. `If needed`, «در صورت نیاز», and «طبق دیزاین» are not conditions. A condition is a **Must** or **Must not**, or it is a question under **Needs confirmation**.

**Test expectation.** If the ticket does not say what proof looks like, the agent ships code without it and verification collapses into opinion.

**Sources.** A product claim should point at a doc, a Figma frame, a Jira attachment, or a Sentry issue. The reviewer can spot-check the reasoning instead of reconstructing it.

**Needs confirmation.** Unknown product rules go here. If this section is anything other than `None`, the ticket is not Ready, and the Persian **وضعیت تصمیم** is `نیاز به پاسخ`. Uncertainty stays visible. It is not resolved by a plausible guess.

## 3.7 Heading map

Older notes in this repo use the Persian-only headings. This is the map:

| Previous heading | Human layer | Agent layer |
| --- | --- | --- |
| خلاصه | چه چیزی | Summary |
| اولویت بیزنس | چرا الان | Business priority |
| معیار پذیرش | معیار پذیرش | Acceptance criteria |
| کارهای لازم | — | In scope |
| خارج از محدوده | خارج از محدوده | Out of scope |
| نقاط تماس فنی | — | Technical touchpoints |
| انتظار تست | — | Test expectation |
| نکات فنی | نکته برای ریویو, when it is a risk | Constraints, plus Sources for links |
| منبع | — | Sources |
| نیاز به تأیید | وضعیت تصمیم = نیاز به پاسخ | Needs confirmation |
| وضعیت فعلی / رفتار درست / نحوه بازتولید | covered in چه چیزی and معیار پذیرش | Current behavior / Expected behavior / Steps to reproduce |

Machine checks and MR templates should look for the Agent spec headings in the description, and for the metadata fields below. Do not parse the Persian block for workflow gates.

## 3.8 Layer M — metadata

Prose does not trigger automation. These are Jira fields or labels.

| Label / field | Values | Purpose |
| --- | --- | --- |
| `domain:*` | DART domains | Routing and context selection |
| `src:product` / `src:sentry` / `src:research` | — | Which intake path produced the ticket |
| `agent-drafted` | — | Makes first-pass acceptance measurable |
| `release-pair:<key>` | Shared key across siblings | Cross-repo release coupling |
| `flag:<name>` | Feature flag name | Reserved. Not required in phase one |
| **`ready-for-agent`** | — | Dispatch trigger. See below |

Prefer typed custom fields for anything a webhook must query:

| Custom field | Mirrors |
| --- | --- |
| **Repo** (single-select) | `Technical touchpoints → Repo`. Implies frontend vs backend, so a separate side label is unnecessary |
| **Source** (URL) | `Sources` |
| **Release Pair** (text) | Sibling coupling |
| **Needs Confirmation** (checkbox) | Checked when `Needs confirmation` is not `None` |

`ready-for-agent` stays a label. Adding it is the CTO's approval. That action is the dispatch event: a Jira webhook fires and the coding agent picks the ticket up. One click is both the gate and the handoff.

The writer skill must not set this label.

## 3.9 Frontend / backend split

A change that needs both repos is two tickets. Each human block and each agent spec is self-contained. **Related ticket** names the sibling. **Release Pair** (field and `release-pair:<key>` label) records that they ship together.

Phase one keeps feature branches. A pipeline check should refuse to release one half of a pair while the other is unmerged. Feature flags are phase two: `flag:<name>` stays reserved so tickets written now remain valid later. Trunk-based delivery is not a phase-one requirement.

## 3.10 Definition of Ready

A ticket is Ready when all of the following hold:

1. The Persian review is present: چه چیزی، چرا الان، at least one معیار پذیرش، خارج از محدوده، and وضعیت تصمیم.
2. Each English acceptance criterion is individually pass/fail, and the Persian criteria do not disagree with it.
3. **Out of scope** names real excluded work, or states why the boundary is already the whole change.
4. **Technical touchpoints** names a repo and a surface. Data model and API contract are filled or explicitly `None`.
5. **Constraints** has at least one Must or Must not, or states that the acceptance criteria are the only rule.
6. **Test expectation** names a concrete test or check.
7. **Sources** links to something real, or the missing source is the only open item — in which case the ticket is not Ready.
8. **Needs confirmation** is `None`, **وضعیت تصمیم** is `آماده تأیید`, and the Needs Confirmation checkbox is unchecked.
9. Labels/fields are set: domain, src, Repo, and Release Pair when a sibling exists.
10. If the change has UI, a Figma link is present and reachable.

Items 3–9 are machine-checkable. Quality of the criteria is not. A reviewer agent can pre-check the mechanical items. The human's two minutes go to the Persian block: is this the right thing to build, and is the business priority real.

**Needs confirmation** non-empty always blocks Ready, even if every other section looks finished.

## 3.11 What the engine must never do

- Invent product rules. Unknowns go to **Needs confirmation**.
- Set business priority. That decision stays human. If the source does not state it, ask.
- Hide an ambiguous condition inside **In scope** or **Expected behavior**.
- Decide sprint placement or set **Story Points** (developer commitment). Writing **Original story points** as an AI guess is allowed — see [draft-workflow/05-story-points.md](../draft-workflow/05-story-points.md).
- Mark its own ticket Ready or add `ready-for-agent`.

## 3.12 Review load

About **6 tickets per week** reach the CTO.

At two minutes each, review is about **12 minutes per week**. Volume is not the bottleneck, and the two-minute target is realistic at this rate.

A ticket that comes back for a rewrite costs more than two minutes. Six a week still does not make the CTO the bottleneck unless most tickets bounce. That is why **Needs confirmation** and the mechanical Definition of Ready stay in front of the human gate.

## 3.13 Open questions

1. Are feature flags available in the codebase today, or is that new infrastructure? (Contract assumes new; `flag:` stays reserved.)
2. Which of Repo, Source, Release Pair, and Needs Confirmation already exist as DART custom fields?
