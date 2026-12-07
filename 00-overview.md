# Cognition / Devin — artifacts and pipelines

*Standalone research on how Devin’s work objects and pipelines actually run. September 2026.*

No mapping to other companies. Sources are official docs (`docs.devin.ai`) and Cognition engineering blogs.

| File | Contents |
| --- | --- |
| [devin-artifacts.md](devin-artifacts.md) | Named artifacts: what they are, who writes them, where they live, what they become |
| [devin-pipelines.md](devin-pipelines.md) | How those artifacts move: session lifecycle, automations, Auto-Triage, write→review→verify, parallel orchestration |

## One-paragraph summary

Devin’s unit of work is a **session** on a fresh copy of a **snapshot** (a VM image built from a YAML **blueprint**). The session is started by a human, an **automation** (Slack / GitHub / Linear / Jira / schedule / webhook), or another Devin. Recurring procedure lives in a **playbook** (`!macro`); durable org context lives in **Knowledge** notes and repo **Skills**. The session produces a **plan**, then a **pull request** (or a **stacked PR** series), then **Devin Review** findings that can **autofix** until CI is green, then a **test plan + annotated recording** as proof. Auto-Triage uses a long-running parent session plus a **scratchpad** and child sessions. Feedback from sessions is supposed to flow back into playbooks and Knowledge.

## Primary sources

- https://docs.devin.ai — product docs (playbooks, knowledge, automations, blueprints, stacked PRs, auto-triage)
- https://cognition.com/blog/how-cognition-uses-devin-to-build-devin
- https://cognition.com/blog/closing-the-agent-loop-devin-autofixes-review-comments
- https://cognition.com/blog/testing-development
- https://cognition.com/blog/auto-triage
