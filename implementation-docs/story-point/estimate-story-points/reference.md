# Story point scales

Fibonacci only: 1, 2, 3, 5, 8, 13. Calibrated against Daroom GitLab MRs (rx, oms-panel, mono-core).

## Frontend

**Gate:** one place, one page, or one flow?

| Answer | Typical SP |
| --- | ---: |
| One place | 1–2 |
| One page / one section | 3–5 |
| One flow / multi-area | 8–13 |

### 1 — one place, tiny

Copy, style, flag, or one-line wiring. No new API. No new UI section.

### 2 — one simple change

- One simple GET or one simple POST
- Or one UI change in **one panel**
- Or simple logic

Examples: doctor badge on one order screen; wiring a missing analytics event.

### 3 — one section, or the same small change twice

- One UI section with light business logic
- Pageable GET, or POST + update
- Same small change in **two panels**
- Bundle of several tiny fixes
- Perf-only tweaks on an existing page

Examples: delivery-code field with validation; order-detail performance work.

### 5 — a page or a feature with related components

- **New page**
- Meaningful change to an existing page’s layout or behavior
- Multi-API feature with business logic in related components

Examples: customer transactions page; wallet pay modal on status change; visit tags + filter.

### 8 — an existing flow, or many related sections

- Change an existing user flow (checkout, address, permissions)
- Multi-section redesign across many lists
- Multiple API and UI changes in the same flow, with dependencies

Examples: province/city/address delivery flow; header and filter redesign across panels.

### 13 — unclear major flow

Major flow change without a clear plan, heavy backend coordination, or high uncertainty across many parts of the system.

### Frontend calibration

1. Same display field in admin and vendor → at least **2**; **3** if style or logic differs per panel.
2. "Refactor page X" → **5** only if layout or behavior changes. Pure performance → **3**.
3. Shared headers/filters across many list pages → **8**, not 5.

## Backend

**Gate:** field, CRUD, combine APIs, money/status logic, or new flow?

| Answer | SP |
| --- | ---: |
| Field / DTO only | 1 |
| DB field + DTOs | 2 |
| Local table + CRUD + API | 3 |
| Multi-resource API / contained calc | 5 |
| Significant logic in existing modules | 8 |
| New flow / engine across modules | 13 |

### 1 — DTO field only

Add or change a field on an existing request/response DTO. No migration. No new behavior.

### 2 — DB field, little behavior

New column or enum value, plus entities, DTOs, and mappers. Persistence and exposure only.

Examples: rejection-reason key; doctor phone-match flag.

### 3 — local CRUD

New table or small entity with CRUD, basic service logic, and APIs. Behavior stays inside that resource.

Example: regenerate an existing doctor banner via a new API.

### 5 — combine resources, contained logic

New or changed API that joins or combines resources, including migrations. Limited side effects on money or status.

Examples: wallet transaction list; ice-pack quantity pricing; generic page plus related products; service-level field and API.

### 8 — business logic in existing modules

Significant logic integrated with current pricing, payment, order status, or assignment.

Floor of **8** when the work changes how money is calculated or how an order advances.

Examples: fee or commission rules; wallet payment plus status change; delivery-code generate and validate; handling-type logic; regulated vs sourcing amounts; migration that rewrites historical order money.

### 13 — new flow or engine

A new flow that changes how orders move and wires several modules.

Examples: vendor routing engine; standard vs special sourcing flow.

Not 13: a read API over existing data, even if the product name sounds large. That is **5**.

### Backend calibration

1. Money or order-status side effects → floor **8**, not 2–3.
2. New decision path (who receives the order, standard vs special) → **13**.
3. API + JOIN alone → **5**. API + payment or status side effects → **8**.
4. Migration that rewrites historical money or orders → **8**, not 3.
5. Updating existing classification logic without a new engine → **5**, not 13.

### Anti-patterns

| Mistake | Wrong | Right |
| --- | ---: | ---: |
| Fee / commission / rule engine scored like a column | 2–3 | 8 |
| Routing or sourcing scored like a new table | 3 | 13 |
| Multi-resource read API scored as a new module | 13 | 5 |
| Evolving existing segment logic scored as a new flow | 8 | 5 |
| Two-panel display scored as a one-line fix | 1 | 2–3 |
| New page scored as a section tweak | 3 | 5 |
