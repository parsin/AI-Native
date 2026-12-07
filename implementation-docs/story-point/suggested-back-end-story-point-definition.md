# Suggested Backend Story Point Definition

Calibrated from MohammadJavad AliKhanloo’s last-20 Done tasks against GitLab MRs (`mono-core`).  
Use this scale for backend estimation. Original team consensus remains in [`back-end-story-point-definition.md`](./back-end-story-point-definition.md).

**Unit of change:** field → CRUD → combine APIs → change money/status logic → new routing/sourcing flow.

---

## 1 Story Point

Add or change a field on an existing API request/response DTO only.

- No migration
- No new behavior

**Example:** response flag or rename in one DTO.

## 2 Story Points

Add a new database column (or enum value) and update related entities, DTOs, and mappers.

- Little or no new behavior beyond persistence/exposure

**Examples:** rejection reason `key` (DART-1364); doctor phone-match flag (DART-1326).

## 3 Story Points

Add a new table (or small entity) with CRUD, basic service logic, and APIs.

- Behavior stays local to that resource

**Examples:** simple CRUD resource; regenerate doctor banner API (DART-1302).

## 5 Story Points

New or changed API that **combines resources** or uses non-trivial query logic, including migrations.

- Logic is contained; limited side effects on money/status flows

**Examples:** wallet transaction list (DART-1325); ice-pack quantity pricing (DART-1334); generic page + related products (DART-1312); service-level field + API (DART-1330).

## 8 Story Points

Add **significant business logic** inside existing modules, integrated with current flows.

Typical domains: pricing, payment, order status, vendor assignment.

**Examples:** fee/commission rules (DART-1357, DART-1359); wallet pay + status (DART-1323, DART-1298); delivery-code generate/validate (DART-1305); handling-type logic (DART-1332); regulated/sourcing amounts (DART-1350); order calc data migration (DART-1363).

## 13 Story Points

Add a **new flow or engine** that changes how orders move through the system and wires multiple modules.

**Examples:** routing engine with vendor policy (DART-1354); standard vs special sourcing flow (DART-1352).

---

## Calibration rules

1. If work changes **how money is calculated** or **how an order advances**, default floor is **8**, not 2–3.
2. If work introduces a **new decision path** (who gets the order, standard vs special supply), default is **13**.
3. **“API + JOIN / multi-resource read”** alone is **5**; **“API + payment or status side effects”** is **8**.
4. **Migration that rewrites historical money/orders** → treat as **8**, not 3.
5. Do **not** use **13** only because the domain sounds large. Ask: *new flow/engine, or API over existing data?*
6. Prefer the **nearest Fibonacci step up** when unsure — backend underestimation was severe (~77% low on this sample).

### Gate question (before locking SP)

> Is this a **field**, **CRUD**, **combine APIs**, **money/status logic**, or **new routing flow**?

| Answer | Typical SP |
| --- | ---: |
| Field / DTO only | 1 |
| DB field + DTOs | 2 |
| Local table + CRUD + API | 3 |
| Multi-resource API / contained calc | 5 |
| Significant logic in existing modules | 8 |
| New flow / engine across modules | 13 |

### Anti-patterns observed in calibration

| Anti-pattern | Wrong SP | Calibrated SP |
| --- | ---: | ---: |
| Fee / commission / rule engine scored like a column | 2–3 | 8 |
| Routing / sourcing scored like a new table | 3 | 13 |
| Multi-resource read API scored as “new module” | 13 | 5 |
| Evolving existing segment logic scored as full flow | 8 | 5 |

### Calibrated examples from DART review

| SP | Example |
| ---: | --- |
| 2 | Rejection key (DART-1364); doctor match flag (DART-1326) |
| 3 | Regenerate doctor banner (DART-1302); wallet transaction list (DART-1325) |
| 5 | Ice-pack pricing (DART-1334); generic + related products (DART-1312); Value Segment update (DART-1328) |
| 8 | Daroom service fee rules (DART-1357); wallet payment (DART-1323 / DART-1298); delivery codes (DART-1305) |
| 13 | Routing engine (DART-1354); standard/special sourcing (DART-1352) |
