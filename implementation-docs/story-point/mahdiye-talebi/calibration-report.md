# Story Point Calibration Report

**Assignee:** Mahdiye Talebi  
**Scope:** Last 20 Done frontend tasks (rx + oms-panel)  
**Method:** Re-estimate from merged GitLab MRs against the team frontend story point definition  
**Date:** 30 September 2026

---

# 1. Purpose

This report compares Mahdiye's original story point estimates with a post-hoc measurement based on the actual merge request changes in GitLab. The goal is to see how close pre-work estimates were to the team's shared Fibonacci scale.

Services reviewed:

- **rx** — Next.js 15 pharmacy panel (`jahat/project-x/front-end/rx`)
- **oms-panel** — React/Vite OMS panel (`jahat/project-x/front-end/oms-panel`)

# 2. Frontend Story Point Definition

The following definition (team consensus) was used as the sole scoring rubric for every re-estimate in this report.

## 1 Story Point

- Very small and straightforward changes
- Any task smaller than 2 Story Points

## 2 Story Points

- One simple GET API
- One simple POST API
- One UI change
- Simple logic

## 3 Story Points

- Pageable GET API
- POST + Update API
- UI change with business logic
- Adding or changing one UI section
- A combination of multiple small changes

## 5 Story Points

- Changing the UI of an existing page
- Creating a new page
- More than one GET API
- POST + Update API with business logic
- Complexity in related components
- Multiple UI and logic changes within the same feature

## 8 Story Points

- Changing an existing flow
- Changing core/business logic
- Adding a related feature or flow in another area
- Changes affecting multiple related components or sections
- Multiple API and UI changes within the same flow
- Significant dependencies between different parts of the feature

## 13 Story Points

- Changing a flow without a clear implementation plan
- Major flow or logic changes affecting multiple areas
- Requires dedicated planning and plan review
- Requires significant communication and coordination with the Backend team
- High uncertainty or dependencies across multiple parts of the system

# 3. Accuracy Summary

| Metric | Value |
| --- | --- |
| Tasks reviewed | 20 |
| Tasks with original SP | 18 |
| Tasks without original SP | 2 (DART-1341, DART-1282) |
| Exact match | 6 / 18 (**33%**) |
| Within ±1 SP | 12 / 18 (**67%**) |
| Original underestimated | 11 |
| Original overestimated | 1 |
| Average absolute delta | 1.06 SP |
| Sum original SP | 53 |
| Sum re-estimated SP (tasks with original) | 68 |
| Sum re-estimated SP (all 20 tasks) | 75 |
| Net calibration gap | original was **~28% low** on measured tasks |

**Main pattern:** estimates tend to land one Fibonacci step low, especially for multi-panel display work, new pages, and broad UI redesigns. The only clear overestimate was a performance refactor scored as a full page change.

# 4. Task Comparison Table

| Task | Orig | Re-est | Δ | Service | Files | MRs |
| --- | ---: | ---: | ---: | --- | ---: | --- |
| DART-1370 | 8 | 8 | 0 | rx | 33 | !861 |
| DART-1348 | 2 | 3 | +1 | rx | 12 | !850 |
| DART-1347 | 3 | 3 | 0 | oms-panel | 8 | !466 |
| DART-1345 | 2 | 2 | 0 | oms-panel | 4 | !461 |
| DART-1341 | — | 2 | n/a (no original) | rx | 7 | !842 |
| DART-1336 | 3 | 5 | +2 | oms-panel | 16 | !468 |
| DART-1335 | 1 | 2 | +1 | oms-panel | 6 | !470 |
| DART-1331 | 1 | 2 | +1 | oms-panel | 6 | !472 |
| DART-1329 | 1 | 2 | +1 | oms-panel | 6 | !462 |
| DART-1322 | 3 | 5 | +2 | rx | 13 | !845 |
| DART-1321 | 2 | 2 | 0 | oms-panel | 2 | !463 |
| DART-1315 | 5 | 8 | +3 | oms-panel | 137 | !456, !454 |
| DART-1313 | 3 | 5 | +2 | oms-panel | 6 | !455 |
| DART-1307 | 1 | 3 | +2 | oms-panel | 30 | !449 |
| DART-1306 | 5 | 5 | 0 | rx | 23 | !818 |
| DART-1304 | 2 | 3 | +1 | oms-panel | 5 | !450 |
| DART-1294 | 5 | 5 | 0 | oms-panel | 20 | !451 |
| DART-1289 | 1 | 2 | +1 | oms-panel | 4 | !443 |
| DART-1282 | — | 5 | n/a (no original) | oms-panel | 9 | !440 |
| DART-1275 | 5 | 3 | -2 | rx | 11 | !816 |

# 5. Per-Task Rationale

Each rationale maps the GitLab change set to the definition in Section 2.

## DART-1370 — 8 SP (original: 8)

**Summary:** انتخاب استان/شهر و آدرس تحویل در ثبت سفارش  
**Service / MRs:** rx !861 · **Files changed:** 33  
**Delta:** 0

Changing existing address/delivery flow across basket, profile, map; new DualField + SearchAddress components; multi-area dependencies → 8

## DART-1348 — 3 SP (original: 2)

**Summary:** PostHog session-recording review  
**Service / MRs:** rx !850 · **Files changed:** 12  
**Delta:** +1

Multiple small UI fixes across auth/OTP/modals from recording review → combination of small changes = 3

## DART-1347 — 3 SP (original: 3)

**Summary:** ارائه کد تحویل/اسنپ‌باکس به داروخانه  
**Service / MRs:** oms-panel !466 · **Files changed:** 8  
**Delta:** 0

UI section + display from API after delivery confirm → 3

## DART-1345 — 2 SP (original: 2)

**Summary:** add delivery code admin  
**Service / MRs:** oms-panel !461 · **Files changed:** 4  
**Delta:** 0

Simple UI change on admin → 2

## DART-1341 — 2 SP (original: —)

**Summary:** مشکل کال نشدن PostHog در سبد خرید  
**Service / MRs:** rx !842 · **Files changed:** 7  
**Delta:** n/a (no original)

Bugfix wiring events; simple logic across few files → 2

## DART-1336 — 5 SP (original: 3)

**Summary:** ورود تعداد بسته‌بندی سرد و نمایش در فاکتور  
**Service / MRs:** oms-panel !468 · **Files changed:** 16  
**Delta:** +2

UI+business logic across factor/pricing admin+vendor; multiple related components → 5

## DART-1335 — 2 SP (original: 1)

**Summary:** نمایش Handling Type در پنل اپراتور و داروخانه  
**Service / MRs:** oms-panel !470 · **Files changed:** 6  
**Delta:** +1

One UI display field but in two panels → 2

## DART-1331 — 2 SP (original: 1)

**Summary:** نمایش Service Level در پنل اپراتور و داروخانه  
**Service / MRs:** oms-panel !472 · **Files changed:** 6  
**Delta:** +1

Same pattern as Handling Type → 2

## DART-1329 — 2 SP (original: 1)

**Summary:** نمایش Value Segment در پنل اپراتور  
**Service / MRs:** oms-panel !462 · **Files changed:** 6  
**Delta:** +1

Simple UI display change → 2

## DART-1322 — 5 SP (original: 3)

**Summary:** صفحه تراکنش‌های مشتری در پروفایل  
**Service / MRs:** rx !845 · **Files changed:** 13  
**Delta:** +2

New page + GET API + infinite scroll components → 5

## DART-1321 — 2 SP (original: 2)

**Summary:** نمایش نشان پزشک روی سفارش در پنل ادمین  
**Service / MRs:** oms-panel !463 · **Files changed:** 2  
**Delta:** 0

One UI change, 2 files → 2

## DART-1315 — 8 SP (original: 5)

**Summary:** یکسان‌سازی هدر جداول/کارت‌ها و بازطراحی سرچ  
**Service / MRs:** oms-panel !456, !454 · **Files changed:** 137  
**Delta:** +3

Large redesign across many pages (74+63 files); changing existing UI broadly + related sections → 8

## DART-1313 — 5 SP (original: 3)

**Summary:** پرداخت از کیف پول هنگام تغییر به در حال آماده‌سازی  
**Service / MRs:** oms-panel !455 · **Files changed:** 6  
**Delta:** +2

Modal flow with GET balance + POST payment business logic on status change → 5

## DART-1307 — 3 SP (original: 1)

**Summary:** add general type  
**Service / MRs:** oms-panel !449 · **Files changed:** 30  
**Delta:** +2

Mechanical type plumbing across ~30 service files; combo of multiple small changes → 3

## DART-1306 — 5 SP (original: 5)

**Summary:** ریفکتور صفحه orders  
**Service / MRs:** rx !818 · **Files changed:** 23  
**Delta:** 0

Changing existing page layout to query-param filters + hooks refactor → 5

## DART-1304 — 3 SP (original: 2)

**Summary:** ورود کد تحویل پیک در پنل داروخانه  
**Service / MRs:** oms-panel !450 · **Files changed:** 5  
**Delta:** +1

UI section with validation business logic before ship → 3

## DART-1294 — 5 SP (original: 5)

**Summary:** فعال/غیرفعال کردن دسترسی اپراتور  
**Service / MRs:** oms-panel !451 · **Files changed:** 20  
**Delta:** 0

Changing existing permissions UI with logic across related components → 5

## DART-1289 — 2 SP (original: 1)

**Summary:** تغییرات لیست ویزیت‌ها  
**Service / MRs:** oms-panel !443 · **Files changed:** 4  
**Delta:** +1

Rename + link columns; simple UI combo → 2

## DART-1282 — 5 SP (original: —)

**Summary:** سیستم تگ روی ویزیت‌ها  
**Service / MRs:** oms-panel !440 · **Files changed:** 9  
**Delta:** n/a (no original)

New tags modal + filter + GET/PATCH APIs within visits page → 5

## DART-1275 — 3 SP (original: 5)

**Summary:** پرفورمنس صفحات order  
**Service / MRs:** rx !816 · **Files changed:** 11  
**Delta:** -2

Performance refactor of existing order detail; not new page/flow → 3

# 6. Calibration Takeaways

1. **Display-only fields across admin + vendor** were often scored as 1 SP; the definition treats a simple UI change as 2, and dual-panel work closer to a combo of small changes.
2. **New pages** (e.g. customer transactions) belong at 5, not 3.
3. **Broad redesigns** that touch many list/filter headers (DART-1315) fit 8: changing existing UI across many related sections.
4. **Wallet / packing flows with business logic** land at 5 even when file count looks moderate.
5. **Performance-only refactors** should not automatically inherit a 5 just because they touch an important page.

# 7. Sources

- Frontend story point definition: [`../front-end-story-point-definition.md`](../front-end-story-point-definition.md)
- Task re-estimation spreadsheet: [`DART-last-20-reestimation.xlsx`](./DART-last-20-reestimation.xlsx)
- Evidence: merged MRs in `jahat/project-x/front-end/rx` and `jahat/project-x/front-end/oms-panel`

# 8. Summary

Mahdiye’s last 20 Done frontend tasks were re-scored from GitLab MR diffs using the team Fibonacci definition (1 / 2 / 3 / 5 / 8 / 13).

**How close were the original estimates?**

- Of **18** tasks that had an original SP, **6 matched exactly (33%)** and **12 were within ±1 SP (67%)**.
- Average absolute gap: **1.06 SP**.
- Total original SP on those 18 tasks: **53**. Re-estimated total: **68** (~**28% low** overall).
- Direction: **11 underestimated**, **1 overestimated**, **6 exact**. Pattern is systematic underestimation by roughly one Fibonacci step.

**Largest gaps**

| Task | Original → Re-est | Why it moved |
| --- | --- | --- |
| DART-1315 | 5 → 8 | Broad header/filter redesign across many pages (~137 files) |
| DART-1336 | 3 → 5 | Packing qty + factor display with business logic across panels |
| DART-1322 | 3 → 5 | New customer transactions page |
| DART-1313 | 3 → 5 | Wallet payment flow on status change |
| DART-1307 | 1 → 3 | General type plumbing across ~30 service files |
| DART-1275 | 5 → 3 | Performance-only order refactor (only overestimate) |

**Practical takeaway:** treat dual-panel display work as at least 2 SP, new pages as 5, and multi-section redesigns as 8. Avoid scoring tiny display tickets as 1 when they touch more than one panel or several small UI pieces.
