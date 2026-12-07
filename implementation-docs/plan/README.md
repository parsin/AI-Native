# Implementation plan — AI-native Daroom

*Technical guide for standing up the operating model in `docs/01`–`docs/08`. September 2026.*

This folder is the **build order**. The blueprint in `docs/` says what the company is. This folder says what to do first, what can wait, and what “done” looks like for each slice of work.

| File | Use it when |
| --- | --- |
| [00-priority.md](00-priority.md) | You need the ranked work list, dependencies, and “do this today” |
| [01-implementation-guide.md](01-implementation-guide.md) | You are implementing a phase and need steps, schemas, permissions, and exit checks |
| [ai-native-implementation-checklist.xlsx](ai-native-implementation-checklist.xlsx) | Working checklist: status dropdowns, this-week view, dashboard, calendar, stop conditions |
| [ai-native-quality-gates.xlsx](ai-native-quality-gates.xlsx) | Baseline audit, weekly metrics, first-pass log, phase exits, developer pulse |

Regenerate the workbooks after editing work items in `_generate_excel.py`:

```bash
python3 docs/plan/_generate_excel.py
```

In the checklist, change **Status** (column B). The ☑ column is a formula. **03-All-items** is the source of truth for dashboard counts. Do not start agents until **W-025** is Done.

## Governing rules (do not re-litigate while building)

1. **Workflow, not chatbot.** Event in, artifact out, terminating, reviewable ([docs/01](../01-operating-model.md)).
2. **Automate Decision → Specification first.** That is the two-week front of the three-week cycle ([docs/02](../02-current-state.md)).
3. **Prove the process with humans before an agent replaces a step.** Phase 0 has no agents ([docs/08](../08-rollout-and-evidence.md)).
4. **No agent output reaches a user in phase one.** Tickets and code behind CI + human review only.
5. **First-pass acceptance is the control metric.** ≥70% expand; 50–70% hold; <50% for two weeks stop.

## Sequence (do not skip Phase 0)

```
P0 blockers → Phase 0 foundations → Phase 1 Refiner → Phase 2 Workflow A
    → Phase 3 Sentry intake → Phase 4 auto-dispatch
```

Deferred until named evidence: feature flags / trunk-based development, automated bug fixing, PostHog-driven Validating, customer-facing agents.

## Sources

Synthesized from `docs/01`–`docs/08`, `draft-workflow/`, `skill-structure/`, `tech-stack/recommended-stack.md`, and `artifacts/`. Where later research contradicts an earlier draft (shared bot vs per-agent identity), this plan records the default and why.

Status of the blueprint: still **draft, awaiting approval**. This plan is the implementation reading of that draft, not a replacement for it.
