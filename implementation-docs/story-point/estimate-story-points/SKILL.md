---
name: estimate-story-points
description: >-
  Estimate Daroom frontend and backend story points from a task description
  using the calibrated Fibonacci scales (1, 2, 3, 5, 8, 13). Use when the user
  asks to estimate, score, or size a task, ticket, feature, or Jira description
  in story points, SP, فرانت, بک, front-end, or back-end.
---

# Estimate Story Points

Score a task description as **frontend SP** and **backend SP**. Use only Fibonacci: **1, 2, 3, 5, 8, 13**. Do not invent 4, 6, or 10.

Read [reference.md](reference.md) before scoring. That file is the scale. Do not fall back to generic agile sizing.

## When to use

- User pastes a task, ticket, or feature description and asks for story points
- User asks how many SP a front or back change is
- User asks to size several items in a list

## Steps

1. Read the description. Identify actor, surface, and what actually changes.
2. Split scope into **frontend** and **backend**. Score each track on its own scale. Do not average them into one number.
3. If a track has no work, set it to **0** and say "out of scope". Do not invent the other track.
4. Answer the gate question for each track that has work (see reference).
5. Pick the **lowest band that fully covers** the work. If the description sits between two bands, **round up** one Fibonacci step.
6. If one ticket mixes a small CRUD piece with money/status logic or a new flow, say so and recommend a split. Still give one SP per track for the description as written.
7. Reply in the language of the request.
8. If writing to a DART Jira issue: set **Original story points** (`customfield_10103`) to the track that owns that ticket (frontend SP for FE tickets, backend SP for BE). Never write **Story Points** (`customfield_10110`) — that field is developer/CTO sprint commitment only. See [draft-workflow/05-story-points.md](../../../draft-workflow/05-story-points.md).

## Hard rules

- Frontend unit: **one place / one page / one flow**.
- Backend unit: **field → CRUD → combine APIs → money or status logic → new flow**.
- Money calculation or order-status side effects: backend floor **8**.
- New decision path (who gets the order, a new engine): backend **13**.
- Same UI field in two panels: frontend at least **2**, usually **3**.
- New page: frontend **5**. Broad multi-page redesign: frontend **8**.
- Do not score backend **13** only because the domain sounds large. Ask: new flow, or API over existing data?
- Do not use file count, hours, or "it sounds big" as the score. Hours are derived after SP.

## Output

Use this shape. One block per task when several are given.

```markdown
## <short title>

**Scope:** frontend | backend | both

| Track | SP | Gate | Why |
| --- | ---: | --- | --- |
| Frontend | 5 | one page | … |
| Backend | 8 | money/status logic | … |

**Total:** F5 + B8
**Person-hours (typical):** FE 16h + BE 32h = 48h

**Assumptions:** …
**Split:** none | recommend splitting because …
```

Person-hour map (typical, mid-level, after SP is locked):

| SP | Hours |
| ---: | ---: |
| 1 | 2 |
| 2 | 4 |
| 3 | 8 |
| 5 | 16 |
| 8 | 32 |
| 13 | 52 |

`0` SP → 0 hours. Sum FE and BE hours. Do not multiply raw SP by a flat rate.

## Jira fields (DART)

| Field | ID | This skill |
| --- | --- | --- |
| Original story points | `customfield_10103` | **Write** the AI guess here |
| Story Points | `customfield_10110` | **Do not write** — humans only |

## If the description is too thin

Score with the closest band, list assumptions, and name the one fact that would change the SP. Do not refuse a number.
