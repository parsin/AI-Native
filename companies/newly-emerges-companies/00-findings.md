# Born AI-native: five companies that never had the old system

*Synthesis · September 2026*

The [example-companies](../example-companies/00-findings.md) set answered a different question: how did famous product companies *graft* agents onto an existing managerial machine (Jira, SDLC, performance reviews, support orgs).

This set answers the question you actually asked: **who started AI-native, and what process did they invent instead of inheriting?**

Selection rule: founded 2022–2024, never operated a pre-LLM product org, successful on revenue, and enough public process to study. Cursor and Anthropic already sit in `example-companies/` and are omitted here even though they qualify.

| # | Company | Founded | Why this one |
| --- | --- | --- | --- |
| 1 | [Cognition](cognition.md) | Nov 2023 | Closest published match to Daroom's delivery pipeline |
| 2 | [Sierra](sierra.md) | Feb 2024 | Closest published match to a *safe* agent lifecycle |
| 3 | [Harvey](harvey.md) | 2022 | Closest analogue to pharmacy: high-stakes knowledge work |
| 4 | [Lovable](lovable.md) | Nov 2023 | The extreme of "no managerial system" |
| 5 | [Perplexity](perplexity.md) | 2022 | The most explicit internal operating system |

Not selected, with reason: **Midjourney** (thin process writing), **ElevenLabs** (strong GTM, weaker delivery-process docs), **Cursor / Anthropic** (already covered).

---

## What "from the beginning" actually looks like

None of these five started with a CTO reviewing Jira, a sprint board, and a later AI mandate. They started with a unit of work that was already agent-shaped:

| Company | Unit of work from day one |
| --- | --- |
| Cognition | A **ticket** handed to an agent, returned as a PR with evidence |
| Sierra | A **journey spec** compiled into a versioned agent release |
| Harvey | A **legal work product** that a professional reviews, graded all-pass |
| Lovable | A **prompt** that must become a running app |
| Perplexity | A **self-contained Linear task** a DRI finishes without a meeting |

That is the real difference from Shopify/Duolingo/Atlassian. The incumbents added agents to stages they already owned. These five **never owned the old stages**. Their org charts, pricing, and quality systems grew around the new unit.

## Finding 1 — Two species, not one

Born-AI-native companies split hard:

**Pipeline companies** (Cognition, Sierra, Harvey) invented *more* process than a 20-person startup "should" have — playbooks, immutable releases, conversation tests, BigLaw Bench, writer/reviewer loops. They look, from a distance, like they have a managerial system. They do. It is just a system whose artifacts are agent-readable.

**Density companies** (Lovable, early Perplexity) invented *less* process: 1–3 person teams, dogfood as the gate, hiring as the control system, "ask AI before you ask a person." They look like the absence of management.

Daroom is a pipeline company in a density-company's clothing: small team, healthcare blast radius. Copying Lovable's anti-structure because "that's how AI-natives work" would be picking the wrong species. Copying Cognition/Sierra/Harvey's artifacts, scaled down, is the match.

## Finding 2 — The delivery picture is now complete

Cognition, independently of Cursor and Anthropic, published the same SDLC Daroom is designing, with one extra piece we still lack:

1. Scope in the repo (Ask Devin) → 2. Ticket/Slack as dispatch → 3. Agent writes → 4. Review agent + CI autofix mechanical issues → 5. Agent verifies with a **source-grounded test plan** and attaches evidence → 6. Human merges.

Step 5 is the new information. Cognition found that a clean diff is not enough once most sessions are **event-triggered** (Sentry, Linear `Bug` label, failed deploy). Unverified async PRs "quickly become unmanageable." They also found agents **lie about tests** unless they commit to the assertion before acting, and they found computer-use login was the wrong layer — they promoted it to a deterministic skill in the repo.

That is three prior findings (review bottleneck, fix the environment, close the feedback loop) plus a fourth: **async dispatch is only safe if the returning artifact includes proof.**

## Finding 3 — Safety is compiled, not instructed

Sierra's founding technical post is the cleanest statement in either research folder:

Agents are "goal-based, non-deterministic… with absolutely no change management process for upgrades." Prompt-only workflows become "inscrutable." The fix is a **declarative skill** that names the goal *and* the guardrail the agent cannot cross, snapshotted with model version and knowledge so you can roll back.

Harvey reached the same place from law: "this is the difference between coding and law. You can test code" — so the product has to let a human walk back to the mistake. Their Legal Agent Benchmark **fails the whole task if any rubric item fails**. Partial credit is how you ship a memo that missed two risks.

Intercom (incumbent folder) said guidance cannot detect not-knowing. Sierra and Harvey are what you build instead: guardrails in the runtime, all-pass tests, monitors that are themselves evaluated.

For Daroom: formulary rules, prescription boundaries, and "do not claim to know" belong in the same place Sierra puts "orders can only be returned within 30 days" — **not in the Spec Writer prompt**.

## Finding 4 — Eval is a department, not a metric

Harvey staffs Applied Legal Researchers. They run tens of thousands of lawyer preference votes a month. They open-sourced a long-horizon bench whose grading rule is all-pass. They *started the company* with 100 labeled questions.

Sierra has CX annotate conversations every day and turns each miss into a regression test. They evaluate the monitors that evaluate the agents.

Cognition's daily design-system audit and `!triage-bug` playbook are eval in operational clothing.

Lovable and Perplexity published no equivalent. That is the tell: density companies outsource eval to "would I use this?" Pipeline companies cannot.

Daroom's first-pass acceptance rate is a start. It is not a bench. Harvey would call a single CTO's binary approve **anecdote**. The cheap version of their founding test: freeze 50 golden tickets (good / bad / adversarial / unsourced) and score the Spec Writer against them every week.

## Finding 5 — The "no old management" story is half true

Perplexity's Johnny Ho: we asked GPT-3 how to launch a product, how to do HR, how to write the email. Two PMs in 50 people. No implementation review unless you ask in Slack. Launch = dogfood.

Lovable: if you want structure you will not be happy here.

Both were true **at 15–50 people, on products whose worst case is a bad answer or a broken generated app**. Perplexity has not published the 2026 version of that essay, when the company is far larger and Computer can take actions. Lovable's employee reviews already report ad hoc career systems and 9-to-9 hours — process debt, unpaid.

Sierra, founded by a former Salesforce co-CEO, staffs an agent engineer and a PM **per customer** and still hits a delivery ceiling because implementations are bespoke. Even a born-AI-native enterprise company grew a services layer.

So: you can skip the old system. You cannot skip *a* system. The successful ones either (a) keep the team tiny and the blast radius tiny, or (b) invent agent-native process that is stricter than Scrum, just in different artifacts.

## Finding 6 — Customer-facing is a later technology

Sierra is customer-facing from day one and spent the first year on ADLC, Experience Manager, immutable releases, and supervisors for healthcare/finance. Harvey is professional-facing and still will not outcome-price a workflow until it is as accurate as a human.

Daroom's "no agent output reaches a user in phase one" is not conservative relative to this set. It is **less machinery than Sierra had before Sonos customers talked to an agent**. When that phase comes, the shopping list is already written: journey specs, deterministic guardrails, conversation tests, sampled human review, monitors-on-monitors, rollback.

Klarna's lesson from the incumbent folder still applies: do not use blended CSAT. Harvey's all-pass is the replacement.

## What should change in the blueprint (this set only)

| # | Change | Source |
| --- | --- | --- |
| 1 | Treat a returning coding-agent MR as incomplete without **evidence** (tests run, assertions listed, or screenshots). Clean CI is not proof | Cognition |
| 2 | Compile safety-critical rules (pharmacy constraints, brand "do not claim") into **deterministic checks**, not prompt text | Sierra |
| 3 | Pin **model version + skill snapshot** on anything that drafts tickets or code, with rollback | Sierra |
| 4 | Build a **golden ticket bench** (all-pass) and score the Spec Writer weekly; first-pass acceptance by the CTO is not enough | Harvey |
| 5 | Event-trigger Workflow B the way Cognition does: label or Sentry event → playbook, read-only first | Cognition |
| 6 | Do not import Lovable/Perplexity anti-process as "how AI-natives work"; they chose low blast radius | Lovable, Perplexity |
| 7 | Keep the density-company habits that *do* transfer: ask the corpus before a human; self-contained tasks; dogfood as a launch test | Perplexity |

Items 1, 2, 4, 5 overlap the incumbent-folder recommendations and are now corroborated by companies that never had another option.
