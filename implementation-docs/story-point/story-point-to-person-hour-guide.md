# Story Point → Person-Hour Mapping Guide

Use this when you need **person/hour** (and therefore **cost**) from story point estimates.  
Story points stay the planning unit; hours are a **derived conversion** for budgeting, not a replacement for the SP scale.

Related docs:

- Frontend (suggested): [`suggested-front-end-story-point-definition.md`](./suggested-front-end-story-point-definition.md)
- Backend (suggested): [`suggested-back-end-story-point-definition.md`](./suggested-back-end-story-point-definition.md)

---

## 1. Principles

1. **Estimate in story points first** using the suggested FE/BE definitions, then convert to hours.
2. **Hours are for cost and capacity**, not for redefining “what is a 5.”
3. **One person-hour** = one engineer working one focused hour on that ticket (implementation + self-check + typical PR fixes).
4. Conversion assumes a **mid-level engineer familiar with the Daroom stack** (mono-core / rx / oms-panel). Junior or first-time domain work needs a multiplier (see §5).
5. Do **not** treat Fibonacci as linear wall-clock (`13 ≠ 13 × 1 SP hours`). Use the table below.

---

## 2. What is included in person-hours

| Included | Not included (add separately if needed) |
| --- | --- |
| Design-in-code / reading existing modules | Product discovery / unclear requirements workshops |
| Implementation | Waiting on BE/FE counterpart or external vendors |
| Local/self testing | Full QA cycle by a dedicated QA (unless same person) |
| Opening MR + addressing normal review comments | Large rewrites after wrong requirements |
| Small docs / changelog if part of the ticket | Release/ops only work |
| Liquibase / i18n / types that belong to the feature | Cross-team coordination storms (use contingency) |

**Rule of thumb:** person-hours ≈ “time until a mergeable MR that matches the ticket,” not “calendar days on the board.”

---

## 3. Default mapping table (recommended)

Baseline: **1 SP ≈ 2 focused person-hours** for a mid-level engineer, then stepped for Fibonacci complexity (not pure multiply).

| Story points | Typical person-hours (mid) | Planning range | Rough calendar (1 eng, focus) |
| ---: | ---: | --- | --- |
| **1** | **2 h** | 1–3 h | &lt; half day |
| **2** | **4 h** | 3–6 h | half day |
| **3** | **8 h** | 6–12 h | ~1 day |
| **5** | **16 h** | 12–24 h | ~2 days |
| **8** | **32 h** | 24–40 h | ~4 days |
| **13** | **52 h** | 40–64 h | ~6.5–8 days |

### How to read the columns

- **Typical:** use for **budget / cost** when you need a single number.
- **Planning range:** use for **commitment risk**; cost high end when uncertainty is high or definition was “original” (pre-calibration) SP.
- If a ticket sits between bands after calibration debate, **round SP up**, then convert.

### Quick formula (budget)

```text
ticket_hours = map(story_points)          # from “Typical” column
feature_hours = sum(ticket_hours)
feature_cost  = feature_hours × hourly_rate
```

Optional contingency on the feature (not per ticket):

```text
budget_hours = feature_hours × contingency
```

| Situation | Contingency |
| --- | ---: |
| Clear tickets, calibrated SP, known modules | 1.15 |
| Normal product delivery | **1.25** (default) |
| New domain / many 8–13s / heavy FE↔BE coupling | 1.40–1.50 |

---

## 4. Frontend vs backend

Same SP → hour table for both tracks **if** you estimate with the **suggested** definitions. Complexity is already encoded in the SP.

Adjust only when the *person* or *context* differs, not because “backend hours are different by default”:

| Factor | Multiplier on hours |
| --- | ---: |
| Mid-level, known module | **1.0** (default) |
| Junior / first month on repo | 1.3–1.5 |
| Senior owning unfamiliar financial/routing domain | 0.85–1.0 (often still 1.0 for cost; don’t under-budget) |
| Spike / research required before coding | Add a separate 1–3 SP spike ticket, don’t hide it inside the feature |

**Split tickets:** if a feature needs FE + BE, estimate **each track’s SP**, convert each to hours, then sum. Do not double-count shared waiting time in both (put wait in contingency or a blocker buffer).

```text
feature_hours = hours(FE_SP) + hours(BE_SP)
```

---

## 5. Worked examples

### Example A — small FE fix

- Ticket: show a badge on order detail (suggested **2 SP**)
- Hours: **4 h** typical
- At 50 USD/h → **200 USD** (before contingency)
- With 1.25 contingency → **250 USD**

### Example B — FE + BE wallet payment

- BE wallet pay + status: **8 SP** → **32 h**
- FE wallet modal on status change: **5 SP** → **16 h**
- Combined: **48 h** × 1.25 = **60 h** budget

### Example C — new backend flow

- Routing engine: **13 SP** → **52 h** typical (range 40–64)
- Prefer **high end or 1.4 contingency** until the first similar flow ships

### Example D — project roll-up

| Track | Σ calibrated SP | Hours (typical map) |
| --- | ---: | ---: |
| Frontend | 75 | map each ticket, don’t do `75 × 2` blindly* |
| Backend | 133 | same |

\*Convert **ticket by ticket** (or by SP histogram), because the hour curve is not linear:

```text
hours ≈ count(1)×2 + count(2)×4 + count(3)×8 + count(5)×16 + count(8)×32 + count(13)×52
```

---

## 6. Mapping from an SP histogram (fast cost)

If you only have counts per SP:

| SP | Count | Hours each | Subtotal |
| ---: | ---: | ---: | ---: |
| 1 | n₁ | 2 | 2n₁ |
| 2 | n₂ | 4 | 4n₂ |
| 3 | n₃ | 8 | 8n₃ |
| 5 | n₅ | 16 | 16n₅ |
| 8 | n₈ | 32 | 32n₈ |
| 13 | n₁₃ | 52 | 52n₁₃ |

```text
base_hours = 2n₁ + 4n₂ + 8n₃ + 16n₅ + 32n₈ + 52n₁₃
budget_hours = base_hours × contingency
cost = budget_hours × blended_hourly_rate
```

---

## 7. Person-days and sprint capacity (optional)

Useful for staffing, not only money.

```text
person_days = person_hours / 8          # focused day
```

| SP | Typical person-days |
| ---: | ---: |
| 1 | 0.25 |
| 2 | 0.5 |
| 3 | 1 |
| 5 | 2 |
| 8 | 4 |
| 13 | 6.5 |

**Sprint capacity (rough):** if one engineer has ~6 focused days/sprint after meetings:

```text
focused_hours_per_sprint ≈ 6 × 8 = 48 h
≈ one 8 SP + one 5 SP, or three 5 SPs, etc.
```

Prefer **historical velocity in SP/sprint** for delivery dates; use this hour map primarily for **cost**.

---

## 8. Cost formula (checklist)

1. Break work into tickets with **calibrated SP** (suggested FE/BE defs).
2. Convert each ticket with the **Typical** column (§3).
3. Sum FE + BE hours for the epic/project.
4. Multiply by **contingency** (§3).
5. Multiply by **role rates** (or blended rate).
6. Add non-engineering cost separately (PM, QA, design) if not already in rates.

```text
engineering_cost =
  contingency
  × Σ map(SP_i)
  × hourly_rate
```

---

## 9. Recalibrating the hour map (do this quarterly)

The table in §3 is a **starting baseline**. Improve it with your own data:

1. For Done tickets, record **actual focused hours** (or Jira worklog).
2. Group by **final calibrated SP** (not the original wrong estimate).
3. Replace “Typical” with the **median** actual hours per SP band.
4. Keep ranges as P25–P75 if you have enough samples (≥10 tickets per band).

Until you have logs, keep §3 and prefer **calibrated SP** over original SP (calibration showed original backend SP especially low).

---

## 10. Anti-patterns

| Don’t | Do instead |
| --- | --- |
| Estimate only in hours, skip SP | SP first (scope), hours second (cost) |
| Use `hours = SP × 4` for 13s the same as 1s | Use the stepped table |
| Cost from **uncalibrated** historical SP | Re-score with suggested defs, then convert |
| Hide FE+BE in one SP | Split tracks, sum hours |
| Assume calendar days = person-hours | Person-hours are focused effort; calendar needs WIP/wait buffers |

---

## 11. One-line summary

**Score with suggested story points → convert with the table (1→2h … 13→52h) → add ~25% contingency → multiply by rate.**  
Revisit the hour column when you have real worklogs per SP band.
