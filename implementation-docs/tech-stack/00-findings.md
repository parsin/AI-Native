# Tech stack for an AI-native company

*What to run the company on, mapped to Daroom's current tools and to the 17 companies already researched. September 2026.*

This folder answers a different question from [example-companies](../example-companies/00-findings.md) and [newly-emerges-companies](../newly-emerges-companies/00-findings.md). Those files asked how work *moves*. This one asks which **systems of record** that work should live in, and which of Daroom's four current tools already match.

| File | Contents |
| --- | --- |
| [company-technologies.md](company-technologies.md) | Named tools from every researched company, plus a few 2026 corroborating stacks |
| [recommended-stack.md](recommended-stack.md) | Layer-by-layer catalogue: keep, deepen, add, skip — with why |

Daroom today: **Sentry, Jira, PaaS for infra, Rocket.Chat.** The operating model already also treats GitLab, Figma, Google Docs, and PostHog as systems of record ([docs/01](../docs/01-operating-model.md)). Those are in scope here even though they were not in the four-tool list.

---

## The short answer

Do not replace the four tools. Deepen three of them so agents can *read and write them*, and add five missing layers that every AI-native company in the research set eventually built: a **coding-agent runtime**, an **LLM gateway**, **repo context files**, **CI as the real verifier**, and **eval / agent traces**.

The companies that look "tool-light" (Lovable, early Perplexity) chose a tiny blast radius. Daroom is a pharmacy. Copy Cognition / Sierra / Harvey's *shape* — structured artifacts, event triggers, evidence on the returning work — not Lovable's anti-stack.

---

## Verdict on the four tools you already run

| Tool | Verdict | Why |
| --- | --- | --- |
| **Sentry** | **Keep and deepen.** Best match in the whole set. | It is already Workflow B's intake. Sentry's own company is the cleanest published example of event-triggered agent work: eligibility gate → root cause → drafted PR, never a merge. Official MCP exists. Do not swap it for Datadog unless you later need infra metrics Sentry cannot see. |
| **Jira** | **Keep.** Do not migrate to Linear. | Linear is what born-AI-native companies pick on a green field (Perplexity, Cognition internally, Linear itself). Daroom already has DART workflows, Persian ticket contracts, custom fields, and a CTO gate in Jira. Atlassian now ships an official MCP, Agent Accounts, and assignment to Cursor / Claude Code / Copilot. The cost of a tracker migration would land exactly on the bottleneck this program exists to fix. |
| **PaaS (product infra)** | **Keep for the product. Add an agent sandbox beside it.** | Nobody in the research set failed because they were on PaaS instead of Kubernetes. They failed when agents could not *boot the product and prove the change*. Cursor built `anydev` + cloud VMs; Cognition uses YAML blueprints and snapshots; Shopify rebuilt around Nix. The missing piece is a reproducible environment the agent can run, not a new orchestrator. |
| **Rocket.Chat** | **Keep for humans. Turn on the agent surface. Do not migrate to Slack unless dispatch is actually blocked.** | Slack is the default `@agent` surface at Shopify (River), Cognition (Devin), Cursor, Mintlify, Vercel. That is ecosystem gravity, not a quality argument. Rocket.Chat 8.8 (2 Sep 2026) shipped a **native MCP server** (alpha, Enterprise + AI bundle, per-user tokens). That is the correct next step given you already live here. Add Slack later only if a vendor's cloud agent cannot dispatch any other way. |

The pattern underneath all four: **keep the system of record, make it agent-addressable.** Shopify's lesson, quoted in their own engineering post, is "standardize infrastructure, not tools." At Daroom size that means one gateway and a small set of MCP servers in front of tools you already pay for, not a new suite.

---

## What "the stack" actually is

AI-native companies do not converge on a brand list. They converge on **seven layers**. The product names change; the layers do not.

```
7  Eval and traces     Langfuse / Arize Phoenix / golden benches
6  Agent runtime       Cursor Cloud / Claude Code / Devin  +  sandbox VM
5  Context             AGENTS.md, skills in git, MCP servers (few, official)
4  Model control       LLM gateway (cost, routing, identity, PII)
3  Verification        CI with tests, Sentry in prod, evidence on the PR
2  Work objects        Jira (or Linear), GitLab MRs, Figma, chat threads
1  Product infra       PaaS / cloud  +  later: feature flags
```

Layers 1–2 you already have. Layer 3 is specified in the blueprint and is currently the binding constraint (CI runs a build with few tests — [docs/06](../docs/06-integration-specs.md)). Layers 4–7 are the actual gaps.

A second, cheaper observation from Cloudflare, Stripe, Uber, and Shopify independently: **put a choke point in front of models and tools on day one.** Direct API keys in every laptop cannot later grow cost attribution, PII stripping, or per-agent identity. Shopify, Cloudflare, and Uber all say they could not have retrofitted the proxy.

---

## What the researched companies actually run

Full tables live in [company-technologies.md](company-technologies.md). The recurring *named* tools, not the slogans:

| Layer | Recurs across the set | Outliers / internal builds |
| --- | --- | --- |
| Work tracker | Linear (born-AI-native), Jira (incumbents + Cognition also supports it) | Shopify GSD (internal), Atlassian is the tracker |
| Chat / dispatch | Slack almost everywhere (`@Devin`, `@river`, Cursor cloud from a thread) | Shopify also has `chat.shopify.io` |
| Source + CI | GitHub (most), GitLab (GitLab itself, Cloudflare, Daroom) | Shopify monorepo "World" + Nix + merge queue |
| Coding agents | Cursor, Claude Code, Copilot, Codex — often several at once | Devin (Cognition), River/Aquifer (Shopify), Claude Tag (Anthropic), Seer (Sentry) |
| Observability | Sentry **or** Datadog; sometimes both | Cognition: Datadog MCP + read-replica DB; Sentry: Seer + own MCP |
| Knowledge | Notion, Google Workspace, repo files (`AGENTS.md` / `CLAUDE.md`) | Zapier "company brain"; Shopify skills in the monorepo |
| Models | Anthropic Claude, OpenAI, Google Vertex; multi-model routers | Intercom Fin Apex (in-house); Harvey scrapped a proprietary LLM |
| Eval | Arize/Phoenix (Cursor), BigLaw Bench (Harvey), conversation tests (Sierra) | Almost nobody else publishes a real bench |
| Agent identity | Linear `delegate` vs `assignee`; Atlassian Agent Accounts; Anthropic one identity per agent | Daroom currently plans a shared `daroom-agent` — the research says not to |

Two absences are as informative as the presences:

- **Nobody treats the chat tool as the system of record.** Slack/Rocket.Chat is the *dispatch and notification* surface. The ticket, the MR, and the eval dataset are what persist.
- **Nobody publishes a revert rate.** Tool choice will not tell you whether the program worked. Instrument revert rate and first-pass acceptance regardless of vendor.

---

## What to add at Daroom, in order

This is sequenced so each step makes the next one cheap. It is not a shopping list to buy in one quarter.

1. **Make the four existing tools agent-addressable.** Official Atlassian MCP (Jira), Sentry MCP, GitLab MCP, Rocket.Chat MCP (8.8 alpha) or a thin webhook until MCP is stable. Per-user tokens, not a shared bot. This unblocks both Workflow A and B.
2. **Repo context, not more prompts.** `AGENTS.md` / `CLAUDE.md` at repo root with actual commands; skills in git; a tiny CLI that starts the stack the way Cursor's `anydev` does. GitLab: "fix the environment, not the prompt."
3. **CI that runs tests on every MR**, even when almost none exist, plus `انتظار تست` filled by the coding agent. This is already the load-bearing finding in Step 6. No new vendor required.
4. **One LLM gateway** in front of whatever coding tools people already use (Cursor, Claude Code, or both). LiteLLM or Portkey are the buyable versions of Shopify's proxy. Cost alerts, model routing, request logging. Pharmacy constraint: do not send prescription or patient content through a vendor you have not reviewed.
5. **Cloud agent runtime that can boot the product.** Cursor Cloud Agents, Claude Code remote, or Devin — pick one to start, allow a second later. The runtime must hit the same PaaS-shaped environment humans use, or verification is theatre.
6. **Eval store.** Langfuse (MIT, self-hostable) for traces + a 50-ticket golden bench scored all-pass, Harvey-style. Cursor uses Arize/Phoenix; either is fine. This is how first-pass acceptance rate becomes a real number instead of a CTO mood.
7. **PostHog** as the product-signal sibling of Sentry, which the operating model already names. Official MCP. Do not also buy Amplitude.
8. **Feature flags** only in phase two (already decided in the ticket contract). PostHog flags or Unleash before LaunchDarkly, at this size.
9. **Per-agent identities** in Jira and GitLab, copied from Linear/Atlassian/Anthropic. Analyst cannot write tickets; Spec Writer cannot transition Ready for CTO → TODO.

Skip unless a specific pain appears: Linear, Slack (as a replacement), Datadog, Notion (as a replacement for Google Docs), a new PaaS, an internal "River." Building Shopify's Aquifer at Daroom headcount is how the program dies of platform.

---

## The selection rule

A tool belongs in this stack only if it is one of:

1. **A system of record for a pipeline stage** (Sentry, Jira, GitLab, Figma, Google Docs, CI, later PostHog).
2. **The choke point in front of models or tools** (gateway, MCP portal, agent identity).
3. **The thing that produces evidence** (tests, traces, evals, session replay).

Chatbots, "AI suites," and overlapping analytics products fail the test. Zapier said this out loud after a year of buying everything: consolidate to a few platforms, track ROI, sunset the rest.

---

## Sources for this overview

Company-level sources are in the existing research files. Additional 2026 sources used here:

- Shopify, "Under the River" — https://shopify.engineering/under-the-river
- Bessemer on Shopify's LLM proxy — https://www.bvp.com/atlas/inside-shopifys-ai-first-engineering-playbook
- Cloudflare internal AI engineering stack — https://blog.cloudflare.com/internal-ai-engineering-stack/
- Cognition, "How Cognition uses Devin to build Devin" — https://cognition.com/blog/how-cognition-uses-devin-to-build-devin
- Rocket.Chat 8.8 native MCP server (2 Sep 2026) — https://www.rocket.chat/blog/rocket-chat-8-8-introduces-native-mcp-server-for-ai-agents
- PostHog, "Best MCP servers for startups" — https://posthog.com/blog/best-mcp-servers-for-startups
- LLM observability comparison (Langfuse / Phoenix / Portkey, 2026) — https://therouter.ai/blog/llm-api-observability-monitoring-tools-comparison-2026/
- Mintlify internal agent stack (Linear + Claude Code + Slack + Temporal) — https://a16zbuild.substack.com/p/how-mintlify-uses-ai-to-build-ai
