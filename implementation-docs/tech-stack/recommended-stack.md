# Recommended stack — layer by layer

*Keep / deepen / add / skip, with the match to Daroom and to the companies already researched. September 2026.*

A tool is recommended only if it is a system of record, a choke point, or an evidence producer. See [00-findings.md](00-findings.md) for the rule.

---

## 1. Product infrastructure — keep PaaS

**Keep.** PaaS for the running product is the right size. The researched companies that moved off PaaS did it for fleet-scale reasons (Shopify Nix + merge queue, Stripe Devboxes, Uber's factory), not because agents cannot deploy to PaaS.

**Deepen, do not replace:**

- One command that boots the stack the way a new engineer (or an agent) actually runs it. Cursor had to build `anydev` after skills documenting "the right flags" failed. GitLab's phrase: fix the environment, not the prompt.
- The cloud coding-agent VM must resemble this environment. Cognition's YAML blueprints / snapshots are the published pattern. If the agent runs Ubuntu and humans run a PaaS buildpack, you will debug "works in Seer/Cursor, fails in prod" forever.
- Logs and deploy events must be reachable by MCP or a webhook, because Cognition's event-triggered loop includes "deploy failed → analyse logs."

**Skip:** Kubernetes-for-its-own-sake, rebuilding Shopify Aquifer, a second cloud "for AI."

**Later:** feature flags (PostHog flags or Unleash). The ticket contract already reserved `flag:<name>` and correctly postponed flags to phase two ([docs/03](../docs/03-ticket-contract.md)).

---

## 2. Work objects — keep Jira, GitLab, Figma, Google Docs

### Jira — keep

Born-AI-native companies prefer Linear because the data model is small and agents write GraphQL cleanly. That is a green-field argument. Daroom is not green-field: DART issue types, Persian ticket contract, CTO gate, FE/BE sibling pairs, and the whole Specification engine are Jira-shaped.

What to take from Linear/Atlassian without moving:

| Copy | From | Into Jira |
| --- | --- | --- |
| Humans assigned, agents delegated | Linear | Do not put the agent in `assignee`. Use a label + a service account per agent, or Atlassian Agent Accounts if you are on Cloud |
| Official MCP | Atlassian Rovo MCP (Cloud) or `sooperset/mcp-atlassian` (if Data Center) | This is the critical path already named in Step 2 |
| Coding-agent assignment | Jira → Claude Code / Cursor / Copilot | Optional. A webhook on `ready-for-agent` is enough at Daroom size |
| Fewer than five tools per agent | Atlassian Rovo Studio | Spec Writer gets Jira write; Analyst does not |

**Do not** buy Jira Product Discovery, Compass, or Confluence just to "be on the graph." Confluence only if Google Docs is actually failing as the Insight store.

### GitLab — keep (already the Implementation SoR)

GitLab's own AI playbook is the document to implement, not a new SCM:

- `AGENTS.md` at repo root, short, with real commands and an Off Limits section
- Skills as markdown in git
- CI as enforcement (including a test-count guard)
- Agent config only from the default branch
- Two-reviewer rule later, on order/payment/prescription paths; CI-only on the rest (finding 2 in the incumbent synthesis)

GitLab's official MCP belongs in the same hub as Jira and Sentry.

### Figma — keep

Specification is co-owned by Jira and Figma ([docs/02](../docs/02-current-state.md)). Add the official Figma MCP so the Analyst can read frames instead of waiting for a screenshot in the epic. Do not generate production UI from a second design tool.

### Google Docs / Drive — keep

Insight and Learning already live here. Zapier's "company brain" is Drive + chat + Jira + CRM with permissions, not a new wiki. Add Google Drive MCP (read-only for agents). Skip Notion unless you are willing to migrate the corpus; two knowledge bases is how agents cite the wrong one.

---

## 3. Chat — keep Rocket.Chat, make it dispatchable

Slack is where `@Devin`, `@river`, Cursor Cloud, and Mintlify's ticket router live. That is why Slack looks inevitable in every blog post.

Rocket.Chat is still the correct default for Daroom:

- It is already the team surface.
- Data residency and self-hosting are why companies like this pick it, and a pharmacy should not casually move incident and product talk to a US chat SaaS.
- Version 8.8 (2 Sep 2026) added a **native MCP server** in AI Center: per-user tokens, small default tool set, alpha on Enterprise + AI bundle. Their own demo chained Rocket.Chat + Jira in one incident thread.

**Do this:**

1. Turn MCP on (or, if you are not on 8.8 Enterprise yet, a bot that can post to one `#agent-runs` channel and read mentions). The blueprint already says a Rocket.Chat channel is enough for run visibility ([docs/05](../docs/05-workflows.md)).
2. Use chat as **dispatch and notification**, never as the system of record. Tickets stay in Jira; diffs stay in GitLab. Shopify mines public River threads to improve skills — that only works if the agent is *not* in DMs. Same rule here: agent channels are public.
3. Add Slack later iff a specific vendor's cloud agent cannot start from a webhook / Jira / GitLab event. That is a socket, not a migration.

Mattermost is the other self-hosted option with a first-party MCP (Jan 2026). Switching chat tools to get MCP is not worth it if Rocket.Chat 8.8 is reachable.

---

## 4. Observability — keep Sentry, add PostHog, skip Datadog for now

**Sentry is the best-matched tool you already own.** The Sentry company file is the template for Workflow B: eligibility (≥10 events, last 14 days, fixability score), configured stopping point, org-level kill switch, drafted PR as the ceiling, MCP for other agents.

Deepen:

- Sentry MCP in the coding agent and in the Analyst
- Environment tags that distinguish frontend / backend (open question in Step 5)
- Seer for *diagnosis*, with stop-after-plan until CI actually tests. Do not enable auto-PR until verification exists. Sentry themselves say start conservative.
- Handoff to *your* coding agent (Cursor / Claude / Devin) rather than letting Seer patch in a vacuum — Sentry's own guest post admits Seer cannot boot a dev server or press the button five steps into a flow

**PostHog** is already named as a Signal system of record and is the 2026 default for startups that want one MCP for product analytics, session replay, feature flags, surveys, and (increasingly) LLM traces. It complements Sentry: Sentry sees crashes; PostHog sees "did anyone use the thing." Do not also buy Amplitude or Mixpanel.

**Datadog** is what Cognition wired into Devin for log/metrics investigation. Adopt it only when you have an infra question Sentry cannot answer (host metrics, k8s, third-party SLOs). Two observability vendors before you have test coverage is the wrong order.

---

## 5. Coding agents — pick a runtime, allow a second IDE

Shopify's rule, and it is the only one that survived contact with 2025–26: **standardize the gateway, not the IDE.** Engineers will use Cursor, Claude Code, Copilot, or Codex. Forcing one is a tax that does not compound.

What *does* need a single choice: the **async runtime** that picks up a Jira ticket.

| Runtime | Best when | Watch-outs |
| --- | --- | --- |
| **Cursor Cloud Agents** | Team already in Cursor; need computer-use demos on the PR; Slack/GitHub dispatch | Environment must be packaged (their own lesson) |
| **Claude Code** (local + GitHub Actions / remote) | Strong `CLAUDE.md` / skills culture; Anthropic-shaped review | Needs a VM/sandbox policy of your own |
| **Devin** | Ticket-shaped async work, Sentry/Linear/Jira triggers, evidence pack on the PR | Cost; Cognition-shaped. Closest published match to Daroom's pipeline |
| **Seer → external agent** | Workflow B only | Diagnosis yes, merge never |

Recommendation: **Cursor or Claude Code as the human IDE (both allowed), one cloud runtime for `ready-for-agent`.** If the coding agent is already Cursor, Cursor Cloud is the least new surface. If the pain is "ticket arrives, nobody is at a keyboard," Devin's automation story is the one written for you.

Always:

- `AGENTS.md` / `CLAUDE.md` in every repo
- Skills in git, pruned (Cursor: ~150 was too many; useful skills have trigger, inputs, artifact, success signal, owner)
- Agent cannot merge
- Corrections flow back into the skill or an eval case (Bugbot's "second life")

---

## 6. Model control — add an LLM gateway

This is the highest-leverage *new* purchase, and Shopify / Cloudflare / Uber all built it before the flashy agent.

**Job of the gateway:** one place for API keys, per-person and per-agent spend, model routing (frontier vs cheap vs regional), logging, and a later PII/policy check. Clients (Cursor, Claude Code, internal scripts) point at the gateway, not at Anthropic/OpenAI/Google directly.

Buyable versions of that idea:

| Tool | Use when |
| --- | --- |
| **LiteLLM** (open source proxy) | Smallest team, self-host, OpenAI-compatible |
| **Portkey** | You want routing + fallbacks + budgets in one control plane, can self-host Gateway 2.0 |
| **Cloud vendor Vertex / Bedrock** | Data-residency is the constraint (Sentry's reason for Vertex) |

Skip Helicone as a long-term bet — acquired by Mintlify Mar 2026 and reported in maintenance mode.

Pharmacy-specific: treat the gateway as the place a prescription-adjacent prompt can be blocked. Do not wait for "the model to be careful."

---

## 7. MCP hub — few official servers, lazy discovery

Anthropic's published cost: a typical set of five MCP servers (GitHub, Slack, Sentry, Grafana, Splunk) injects ~55,000 tokens of tool definitions before the task begins. Stripe subsets to ~15 tools/task. Atlassian says fewer than five tools per agent. Notion degraded when they exposed 100.

Daroom's first hub:

| Server | Mode | Agent |
| --- | --- | --- |
| Jira (Atlassian official or `mcp-atlassian`) | Analyst read; Spec Writer write | 1, 2, 4 |
| Sentry official | Read + trigger RCA | Analyst, coding agent |
| GitLab official | Read MR + pipelines; write only for the coding agent | Coding agent |
| Google Drive | Read-only | Analyst |
| Figma official | Read-only | Analyst |
| Rocket.Chat 8.8 | Post to `#agent-runs`; read mentions | All, notifications |

Do not install GitHub, Slack, Notion, Datadog, Salesforce "in case." Progressive disclosure (Cloudflare Code Mode, Stripe Tool Search, Uber lazy discovery) is the 2026 fix when the list grows.

Auth: per-user OAuth where the agent acts as a human; **per-agent service accounts** where it acts in automation (Anthropic, Atlassian Agent Accounts). No shared `daroom-agent` that can do everything.

---

## 8. Eval and traces — add Langfuse + a golden bench

Cursor uses Arize/Phoenix. Harvey staffs a research function and open-sourced an all-pass legal bench. Sierra evaluates the monitors that evaluate the agents. Intercom has a dedicated escalation model. Everyone else publishes a vanity accuracy number (Sentry 94.5% — no methodology).

Daroom needs two cheap objects:

1. **Trace store** of every Spec Writer / Reviewer / coding-agent run: prompt, tools, ticket key, pass/fail. **Langfuse** (MIT, self-host on Postgres + ClickHouse, acquired by ClickHouse Jan 2026, still the default OSS pick) or **Arize Phoenix** if you want OTel-native evals. Self-host if traces can contain customer or prescription context.
2. **Golden ticket bench** of ~50 items (good / bad / unsourced / adversarial), scored **all-pass**, weekly. Harvey would call a single CTO approve/reject an anecdote. This is how first-pass acceptance becomes a claw-back-capable metric.

Skip LangSmith unless you standardise on LangChain. Skip building Sierra Experience Manager.

---

## 9. Identity, secrets, analytics — small and strict

| Need | Recommendation |
| --- | --- |
| Agent identity | One account per agent, minimum scopes. CTO-only on Ready for CTO → TODO |
| Secrets | Existing store (1Password / Doppler / GitLab CI vars). Redact secrets in tool results the way Cursor does — agents must not be able to *read* a secret even if they try |
| Product analytics | PostHog, one MCP |
| Error analytics | Sentry, already |
| SIEM | Not at this size. GitLab audit + Jira history + gateway logs are enough until an agent is allowed near production credentials |
| Feature flags | Phase two; PostHog or Unleash |
| Helpdesk | Out of phase one (no agent output to users). When it comes: Intercom/Sierra architecture, not Klarna's blended CSAT |

---

## Target picture (phase one)

```
                    ┌─ Google Drive MCP ─┐
 Signal             │  Figma MCP         │
 Sentry ──┐         │                    ▼
 PostHog ─┤         │              Analyst agent
          │         │                    │
          ▼         │                    ▼
     Rocket.Chat ◄──┼──────────── Spec Writer ──► Jira (DART)
     (notify/MCP)   │                    │
                    │                    ▼
                    │              Reviewer (shadow)
                    │                    │
                    │              CTO gate (human)
                    │                    ▼
                    │              Coding agent runtime
                    │              (Cursor Cloud / Devin / Claude)
                    │                    │
                    └── GitLab MR + CI tests + Sentry on the release

 Every LLM call ──► Gateway (cost, route, log) ──► Langfuse traces
 Skills + AGENTS.md live in GitLab, not in chat
```

What is *not* in the picture: Linear, Slack-as-replacement, Datadog, Notion, a new PaaS, an internal agent platform.

---

## Buy vs wait vs never

| Buy / turn on now | Wait for a named pain | Never (at this size / phase) |
| --- | --- | --- |
| Official MCPs for Jira, Sentry, GitLab, Drive, Figma | Seer auto-PR | Replacing Jira with Linear |
| Rocket.Chat MCP or a notify bot | Slack as a second chat for one vendor | Replacing Rocket.Chat "because Devin demos in Slack" |
| `AGENTS.md` + skills in git + a boot CLI | Feature flags | Building Aquifer / River / Uber's graph |
| LLM gateway (LiteLLM or Portkey) | Datadog | A second analytics product |
| One cloud coding runtime | Confluence | Shared super-agent identity |
| Langfuse + 50 golden tickets | Unleash / PostHog flags | Publishing an "accuracy %" |
| CI test stage on every MR | PostHog if not already sending events | Customer-facing agents |

---

## Sources

- Existing research: `example-companies/*`, `newly-emerges-companies/*`, `docs/01`, `docs/02`, `docs/03`, `docs/05`, `docs/06`
- https://shopify.engineering/under-the-river
- https://blog.cloudflare.com/internal-ai-engineering-stack/
- https://cognition.com/blog/how-cognition-uses-devin-to-build-devin
- https://www.rocket.chat/blog/rocket-chat-8-8-introduces-native-mcp-server-for-ai-agents
- https://posthog.com/blog/best-mcp-servers-for-startups
- https://therouter.ai/blog/llm-api-observability-monitoring-tools-comparison-2026/
- https://ctaio.dev/en/labs/agentic-orchestration/compare/langsmith-vs-helicone-vs-phoenix-vs-langfuse/
- https://a16zbuild.substack.com/p/how-mintlify-uses-ai-to-build-ai
