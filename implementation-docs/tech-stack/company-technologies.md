# Named technologies from the researched companies

*Only tools that appear in our company files, or in a first-party 2026 post cited below. Vendor slogans and unverified "AI percentage" claims are omitted.*

Two groups, matching the research folders. A third group of 2026 corroborating stacks is at the end — they were not in the original 17, but they publish the same layers.

---

## Incumbents — [example-companies](../example-companies/00-findings.md)

### Anthropic

| Layer | Named technology |
| --- | --- |
| Coding | Claude Code; internal "Claude Tag" (merges more than half of internal code, company-reported) |
| Context | `CLAUDE.md` per repo; org-wide skills |
| Tools | MCP to data sources |
| CI / review | GitHub Actions for automated PR comments; SAST on the PR; multiple narrow review agents with RAG over past incidents |
| Runtime | VMs as the execution sandbox |
| Security | SIEM receiving every agent action, tool call, and agent-to-agent message; one identity per agent; shadow mode for new reviewers |
| Chat | Agents that need to coordinate do so on the same channels as humans (their incident-response agent messaged another Claude on Slack — caught at a human gate) |

### Cursor (Anysphere)

| Layer | Named technology |
| --- | --- |
| Coding | Cursor editor + Cursor Cloud Agents |
| Runtime | Linux cloud VMs from a Cursor Dockerfile; `anydev` CLI; supervisor for long builds |
| Tools | Cursor Cloud MCP (environment introspection); ~150 skills in the monorepo, pruned |
| Review | Bugbot; risk-scored routing of human review |
| Eval | Arize / Phoenix |
| Dispatch | Slack channels as triggers for some workflows |
| Hygiene | Cloud Doctor — inspects other agents' traces, fixes skills and the environment |
| Source | Single large monorepo |

Cursor's own sentence that should govern infra decisions: *"the development environment is a product in its own right, only one whose users are agents."*

### Atlassian

| Layer | Named technology |
| --- | --- |
| Work | Jira work items; Confluence; Compass; Bitbucket (Rovo MCP added Bitbucket Cloud in 2026) |
| Agents | Rovo Studio (instructions + tools + knowledge); Jira Coding Agent; assignment to Claude Code, Cursor, GitHub Copilot (Codex announced) |
| Identity | Agent Accounts (Team '26, May 2026) — scoped identity, not inherited from the creator; default mode is still "act as the invoking user" |
| Graph | Teamwork Graph as the grounding layer |
| Tools | Official Atlassian MCP + Teamwork Graph CLI (claimed 1M MAU in Q4 FY26, company-reported) |
| Policy | Fewer than five tools per agent; mutating tools confirm in interactive surfaces; automation rules grant write in advance |

### Linear

| Layer | Named technology |
| --- | --- |
| Work | Linear issues, projects, cycles; official Linear MCP |
| Agents | Linear Agent on a custom harness + durable workflow engine; Coding Sessions in a managed sandbox running Claude Code or Codex |
| Identity | Issues **assigned** only to humans, **delegated** only to agents — accountability in the data model |
| Intake | Triage Intelligence; auto-dedup of bug reports; automations that start a coding session on a `Bug` label |
| Source | Drafts a PR, puts the diff on the issue, merge from inside Linear |

### Sentry

| Layer | Named technology |
| --- | --- |
| Observability | Sentry (errors, traces, profiles, session replay, structured logs) |
| Agent | Seer — separate AI/ML microservice; Claude via **Google Vertex AI** (chosen so data stays in GCP, no new subprocessor) |
| Code gen | Claude Managed Agents (they did not build their own sandbox) |
| Handoff | Can pass root cause + plan to Claude Agent, Cursor Cloud Agent, or GitHub Copilot Cloud Agent |
| Tools | Sentry MCP, including a tool to trigger root-cause analysis |
| Dispatch | Slack channel for every new Seer PR; hourly Claude routine to assign reviewers by commit history; daily Claude routine sampling ~800 Seer conversations and filing **Linear** tickets |
| Source | GitHub or GitLab (cloud) |

Sentry dogfoods Linear for internal tickets even though the product is Sentry. That is worth noticing: the tracker and the observability tool do not have to come from the same vendor.

### Shopify

| Layer | Named technology |
| --- | --- |
| Coding tools (allowed to proliferate) | GitHub Copilot, Cursor, Claude Code, OpenAI Codex, Gemini experiments |
| Choke point | Internal **LLM proxy** — every request, cost, usage, model routing |
| Agent platform | **Aquifer** (session + harness + sandbox + gateway + event log); **River** is one Slack-native profile on top of it |
| Repo | Monorepo "World"; Nix for dev, CI, and production images; merge queues; `AGENTS.md` and skills in the repo |
| Chat | Slack (`@river`, public channels only — no DMs); older internal `chat.shopify.io` |
| Knowledge | Internal wiki, GSD (internal PM tool), data warehouse, MCP servers; later open-sourced a Dev MCP Server |
| Other | Tangle (ML experimentation); Sidekick / Shopify Magic (merchant-facing) |
| Lesson they named | "At Shopify, we always have one tool for one job — except for with AI," because the ecosystem is still moving |

### Duolingo

| Layer | Named technology |
| --- | --- |
| Product AI | Video Call; Explain My Answer (GPT-4 at launch) |
| Models | Frontier for hard features; **open-source models** for the rest (CFO, Q2 2026 — margin); **local models in China by law** |
| Content | AI content-generation pipeline, gated by learning experts against CEFR |

Thin on internal eng tools. The portable fact is model-tiering by job, including a legal-regional constraint.

### Coinbase

| Layer | Named technology |
| --- | --- |
| Coding | GitHub Copilot and Cursor, enterprise licences for every engineer (mid-2025) |
| Other | Internal advisory agents; AI-assisted testing and vulnerability scanning; consumer "Trends" news feature |
| Governance | Risk-tiered spectrum: prototyping fully automated → core systems mixed → cryptography human-led |

They have not published an LLM guideline, model list, or measurement methodology. Treat the stack as "off-the-shelf copilots plus a risk policy," not as a platform to copy.

### Klarna

| Layer | Named technology |
| --- | --- |
| Support | Customer-service assistant on OpenAI models (retrieval / confidence unpublished) |
| Eng | AI copilots; CEO personally evangelises **Cursor** |
| Core | Classical ML for fraud, AML, underwriting — not LLMs |
| Consolidation | Replacing Salesforce / Workday and ~1,200 smaller tools with a consolidated data platform |

The caution is measurement, not vendors: blended CSAT hid the high-stakes tail.

### Intercom

| Layer | Named technology |
| --- | --- |
| Product | Fin AI Engine (input refinement → grounded generation → output validation) |
| Models | **Fin Apex 1.0** (Mar 2026) as the English answering model, displacing GPT and Sonnet; seven-model CX suite including a dedicated **escalation-routing** model (ModernBERT) |
| Operator | 50+ tools, 10 skills; every change is a reviewable diff; Fin CLI so Claude Code or Cursor can drive Fin config |
| Safety | Groundedness check against the customer's own knowledge; OWASP LLM Top 10 mapping |

### GitLab

| Layer | Named technology |
| --- | --- |
| Source + CI | GitLab (self-hosted in their own shop; Duo flows) |
| Context | `~/.claude/CLAUDE.md` (global, ~20 lines), `AGENTS.md` at repo and module; `.gitlab/duo/mr-review-instructions.yaml`; `.gitlab/duo/agent-config.yml` read **only from default branch** |
| Skills | Markdown in the repo — they contrast this with MCP on cost ("a skill is two lines… an MCP tool definition can consume ~30k input tokens") |
| CI gates | Layer boundaries, forbidden patterns, contract tests, secrets, dependency scanning, **test-count guard** (fail if tests disappear without a label) |
| Labels | `devex-ai-assistance::1`–`::5` on every MR |
| Runtime | Privileged runners as sandbox |

This is the closest published match to Daroom's source-control product.

### Zapier

| Layer | Named technology |
| --- | --- |
| Automation | Zapier on Zapier (internal brief generators, PRDs, People-team workflows) |
| Knowledge | "Company brain" (~Mar 2026): strategy, values, ICPs, OKRs, connected to **Slack / Granola / Jira / CRM**, with permission and PII scanning |
| Models | Claude Enterprise (Anthropic-side case study; treat adoption % as vendor marketing) |
| Eval | AutomationBench (47 tools, all-pass, no LLM-as-judge) |
| Policy | After buying "technology from all the labs," they **consolidated** and sunset tools that did not integrate |

---

## Born AI-native — [newly-emerges-companies](../newly-emerges-companies/00-findings.md)

### Cognition (Devin)

| Layer | Named technology |
| --- | --- |
| Agent | Devin (web, Slack, Linear, Jira, CLI, REST API) |
| Runtime | Sandboxed cloud VM; YAML environment **blueprints** and snapshots |
| Review | Devin Review + autofix against CI / lint / security bots until green |
| Evidence | Source-grounded test plan, annotated screenshots, chaptered video; computer use |
| Observability | **Datadog MCP**; Sentry also named as a trigger; Vercel logs; read-replica database |
| Knowledge | Knowledge notes, repo Skills, Ask Devin wiki |
| Data | DANA agent over Redshift / PostgreSQL / Snowflake / BigQuery via MCP; Metabase links |
| Other MCP | Notion, Airtable, Linear, Neon, Asana, Jam |
| Models | Own SWE models plus OpenAI and Anthropic (harness is model-agnostic) |

Closest published match to Daroom's pipeline. Their trigger list is the shopping list for Workflow B: Sentry crash → investigate; Linear `Bug` label → `!triage-bug` playbook; failed deploy → logs.

### Sierra

| Layer | Named technology |
| --- | --- |
| Runtime | Agent OS + Agent SDK (declarative skills, deterministic API orchestration) |
| Observability | Experience Manager; Agent Studio for natural-language monitors |
| Safety | Supervisors / second-layer models, especially healthcare and finance; immutable releases (model + knowledge + prompts as one snapshot); rollback |
| Org | Agent engineer + PM per customer deployment |

Sierra is customer-facing. Daroom should not copy the surface in phase one. Copy the **compiled guardrail** idea: pharmacy rules as deterministic checks, not prompt text.

### Harvey

| Layer | Named technology |
| --- | --- |
| Product | Assistant, Vault, Workflow Builder |
| Eval | BigLaw Bench; BigLaw Bench Arena (tens of thousands of lawyer preference votes / month); Legal Agent Benchmark (open-sourced May 2026, **all-pass** grading) |
| Models | Router across frontier models; **scrapped a proprietary legal LLM** when frontier reasoning models beat it on their own bench |
| Staff | Applied Legal Researchers as a department |
| Hard problem | Ethical walls / permissioning across firm and client |

The analogue to pharmacy: high-stakes knowledge work, citations, all-pass tests, no outcome-pricing until accuracy is locked.

### Lovable

| Layer | Named technology |
| --- | --- |
| Product | Prompt → full-stack app |
| Generation | Anthropic Claude |
| Backend of generated apps | Supabase, GitHub, custom domains |
| Ancestor | GPT Engineer (open source) |

Anti-stack on purpose. Viable because a miss is a broken generated app, not a patient. Do not import this as "how AI-natives work."

### Perplexity

| Layer | Named technology |
| --- | --- |
| Work | **Linear** (self-contained tasks, single DRI) |
| Chat | **Slack** (optional review; brainstorm channel; no default implementation review) |
| Knowledge | Perplexity itself as the first consultant; internal "who's who" doc |
| Models | Started GPT-3.5 + Bing; then open-source (Mistral, Llama); 2026 multi-model router; Microsoft partnership; Computer orchestrates many models |
| Adjacent | Labs, Comet browser, Computer (Feb 2026) |
| Audio | ElevenLabs in the Discover Daily podcast example |

Portable habits: ask the corpus before a human; self-contained tasks. Not portable: almost no implementation review.

---

## Corroborating 2026 stacks (not in the original 17)

These were not part of the company-study folders. They independently rediscover the same layers, which is why they are here.

### Cloudflare — [internal AI engineering stack](https://blog.cloudflare.com/internal-ai-engineering-stack/)

Cloudflare Access (auth) → **AI Gateway** (every LLM call: keys, cost, retention) → Workers AI + frontier models. **MCP Server Portal**: 13 production MCP servers, 182+ tools, single OAuth (Backstage, GitLab, Jira, Sentry, Elasticsearch, Prometheus, Google Workspace, Release Manager). Backstage as service catalog. `AGENTS.md` generated from Backstage + repo analysis. GitLab CI component runs multi-agent MR review. Next: background agents in Sandbox containers.

This is the enterprise version of what Daroom can do with four MCP servers and a small gateway.

### Stripe — secondary write-up of "Minions" (treat numbers as unverified)

Slack emoji → agent on a disposable **Devbox** (AWS EC2, pre-warmed Bazel). **Blueprints** mix deterministic nodes (lint, push, CI) with agentic nodes. **Toolshed** MCP with 400+ tools, dynamically subset to ~15 per task. Cursor-format rule files synced across Minions, Cursor, and Claude Code. 3-tier CI, max two agent retry rounds. Claimed 1,300 agent PRs/week — **not independently verified**.

### Mintlify — [a16z Build interview](https://a16zbuild.substack.com/p/how-mintlify-uses-ai-to-build-ai)

Plain (helpdesk) → Slack → Replicas (files Linear tickets) → Linear Agent assigns **Claude Code** on bugs → PR → **Cursor Bugbot + Greptile** review → human merge. Knowledge agent over Notion + Drive + meetings + Slack + email + codebase. Orchestration: Slack + **Temporal**. Design prototypes: Lovable / Replit. Coding: Claude + Cursor.

A ~20k-company-docs startup running the same pipeline Daroom is designing, with Linear instead of Jira.

### Vercel — [Cursor case study](https://cursor.com/blog/vercel)

Cursor local + Cloud Agents, often kicked off from Slack. Agents test against real AWS (DynamoDB, Kinesis). PMs use Cursor with warehouse CLIs and MCPs. Company-reported power-user metrics (throughput / cycle time) — vendor co-published, treat as directional.

### Uber — [software factory write-up](https://newsletter.port.io/p/how-uber-built-a-software-factory)

Context graph (40M entries: design docs, Jira, incidents, apps, data lake). Skills registry (2,500, linted). **MCP gateway** (1,000+ tools, lazy discovery, >40% token cut). **LLM gateway** (100M+ requests/day, PII strip, spend attribution). Assistant "Cortana" on Slack / CLI / web. Self-healing CI. In-house; not a stack Daroom should rebuild.

### Notion

100+ agent tools, then progressive disclosure after tool-bloat degraded quality. Hybrid: native tools for Slack/Mail/Calendar, MCP for long-tail (Linear, GitHub). Memory = Notion pages (humans and agents edit the same objects). Workers = hosted sandbox. Official hosted MCP at `mcp.notion.com/mcp`.

---

## Recurrence table

How often a *category* shows up as the system of record. Counts are of companies in the 17, not of every tool they mention.

| Category | Typical choice among the 17 | Daroom today |
| --- | --- | --- |
| Issue tracking | Linear if born 2022+; Jira if incumbent or already on Atlassian | Jira — stay |
| Chat / agent dispatch | Slack | Rocket.Chat — stay, add MCP |
| Source control | GitHub | GitLab — stay (GitLab's own playbook is written for this) |
| CI | GitHub Actions or GitLab CI | GitLab CI — make it the verifier |
| Errors / traces | Sentry or Datadog | Sentry — stay, add Seer + MCP |
| Coding agent | Cursor and/or Claude Code; Devin where async tickets dominate | In use, unnamed — pick a runtime, allow a second |
| Model access | Direct lab APIs, or an internal proxy (Shopify, Cloudflare, Uber) | Gap — add a gateway |
| Repo context | `AGENTS.md` / `CLAUDE.md` + skills | Gap — add in git |
| Knowledge | Notion or Google Workspace + repo | Google Docs — stay |
| Design | Figma (Daroom already; rarely named in these eng-centric write-ups) | Figma — stay, add MCP |
| Eval | Sparse. Cursor: Arize. Harvey: own benches. Sierra: conversation tests | Gap — Langfuse + golden tickets |
| Feature flags | Almost never discussed as the *AI* stack; Uber treats flag cleanup as an agent skill | None yet — phase two |
| Product analytics | Rarely named; PostHog is the 2026 startup default with MCP | Named in the operating model, not yet load-bearing |

---

## Sources beyond the company files

- https://shopify.engineering/under-the-river
- https://blog.cloudflare.com/internal-ai-engineering-stack/
- https://cognition.com/blog/how-cognition-uses-devin-to-build-devin
- https://a16zbuild.substack.com/p/how-mintlify-uses-ai-to-build-ai
- https://cursor.com/blog/vercel
- https://www.rocket.chat/blog/rocket-chat-8-8-introduces-native-mcp-server-for-ai-agents
- https://posthog.com/blog/best-mcp-servers-for-startups
