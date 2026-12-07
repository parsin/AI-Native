# Suggested Frontend Story Point Definition

Calibrated from Mahdiye Talebi’s last-20 Done tasks against GitLab MRs (`rx`, `oms-panel`).  
Use this scale for frontend estimation. Original team consensus remains in [`front-end-story-point-definition.md`](./front-end-story-point-definition.md).

**Unit of change:** be explicit whether work is one place, one page, or one flow.

---

## 1 Story Point

Tiny fix in **one** place:

- Copy, style, flag, or one-line wiring
- No new API
- No new UI section

## 2 Story Points

- One simple GET **or** one simple POST
- **Or** one UI change in **one panel**
- **Or** simple logic

## 3 Story Points

- One UI section with light business logic
- Pageable GET
- POST + update
- **Or** the same small change in **two panels**
- **Or** a bundle of several tiny fixes
- Perf-only tweaks on an existing page

## 5 Story Points

- **New page**
- **Or** meaningful change to an existing page’s UI/structure
- **Or** multi-API feature with business logic in related components  
  (examples: wallet payment modal, packing qty + factor display, visit tags + filter)

## 8 Story Points

- Change an **existing user flow**  
  (examples: checkout/address, permissions, multi-section redesign across many lists)
- Multiple areas with significant dependencies
- Multiple API and UI changes within the same flow

## 13 Story Points

- Major flow change without a clear implementation plan
- Heavy backend coordination required
- High uncertainty or dependencies across many parts of the system

---

## Calibration rules

1. **Same display field in admin + vendor** → at least **2**; usually **3** if styles or logic differ per panel.
2. **“Refactor page X”** → **5** only if layout or behavior changes; pure performance work → **3**.
3. **Touching many shared headers/filters across list pages** (broad redesign smell) → start at **8**, not **5**.
4. Prefer the **nearest Fibonacci step up** when work sits between two bands (frontend underestimation averaged ~1 step / ~28%).

### Gate question (before locking SP)

> Is this **one place**, **one page**, or **one flow**?

| Answer | Typical SP |
| --- | ---: |
| One place | 1–2 |
| One page / one section | 3–5 |
| One flow / multi-area | 8–13 |

### Calibrated examples from DART review

| SP | Example |
| ---: | --- |
| 2 | Doctor badge on order (DART-1321); PostHog event wiring fix (DART-1341) |
| 3 | Delivery code entry with validation (DART-1304); order detail performance (DART-1275) |
| 5 | Customer transactions page (DART-1322); wallet pay on status change (DART-1313); visit tags (DART-1282) |
| 8 | Address/delivery flow change (DART-1370); header/filter redesign across panels (DART-1315) |
