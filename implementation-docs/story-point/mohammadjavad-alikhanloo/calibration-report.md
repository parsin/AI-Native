# Story Point Calibration Report

**Assignee:** MohammadJavad AliKhanloo  
**Scope:** Last 20 Done backend tasks (mono-core)  
**Method:** Re-estimate from merged GitLab MRs against the team backend story point definition  
**Date:** 30 September 2026

---

# 1. Purpose

This report compares MohammadJavad's original story point estimates with a post-hoc measurement based on the actual merge request changes in GitLab (`jahat/project-x/back-end/mono-core`). The goal is to see how close pre-work estimates were to the team's shared Fibonacci scale for backend work.

# 2. Backend Story Point Definition

The following definition (team consensus / example reference) was used as the sole scoring rubric for every re-estimate in this report.

## 1 Story Point

Add a new field to an existing API request or response DTO.

## 2 Story Points

Add a new database field and update all related API request/response DTOs.

## 3 Story Points

Add a new database table, including CRUD operations, business logic, and APIs.

## 5 Story Points

Add a new API that fetches and combines multiple resources using specific query logic (e.g., JOINs), including database migrations and front-end integration.

## 8 Story Points

Add significant new business logic to existing modules, including integration with current functionality.

## 13 Story Points

Add a new flow or module to the project and integrate it with existing modules.

# 3. Accuracy Summary

| Metric | Value |
| --- | --- |
| Tasks reviewed | 20 |
| Exact match | 2 / 20 (**10%**) |
| Within ±1 SP | 4 / 20 (**20%**) |
| Original underestimated | 15 |
| Original overestimated | 3 |
| Average absolute delta | 4.10 SP |
| Sum original SP | 75 |
| Sum re-estimated SP | 133 |
| Net calibration gap | original was **~77% low** |

**Main pattern:** backend estimates are often **far too low** for new flows (routing, sourcing) and for significant business-logic work scored as 2–3 SP. A few tickets were overestimated (Value Segment update, generic-page API).

# 4. Task Comparison Table

| Task | Orig | Re-est | Δ | Files | MRs |
| --- | ---: | ---: | ---: | ---: | --- |
| DART-1404 | 2 | 5 | +3 | 7 | !853, !854 |
| DART-1364 | 2 | 2 | 0 | 11 | !818 |
| DART-1363 | 3 | 8 | +5 | 10 | !844 |
| DART-1359 | 2 | 8 | +6 | 12 | !843 |
| DART-1357 | 2 | 8 | +6 | 33 | !839, !840 |
| DART-1356 | 3 | 8 | +5 | 19 | !824, !831 |
| DART-1354 | 3 | 13 | +10 | 31 | !833 |
| DART-1352 | 3 | 13 | +10 | 28 | !832 |
| DART-1350 | 3 | 8 | +5 | 19 | !812, !823 |
| DART-1334 | 3 | 5 | +2 | 37 | !797, !809 |
| DART-1332 | 3 | 8 | +5 | 30 | !816 |
| DART-1330 | 3 | 5 | +2 | 10 | !820, !821 |
| DART-1328 | 8 | 5 | -3 | 17 | !791 |
| DART-1326 | 3 | 2 | -1 | 5 | !793, !800 |
| DART-1325 | 2 | 3 | +1 | 8 | !787, !808 |
| DART-1323 | 5 | 8 | +3 | 18 | !786, !815 |
| DART-1312 | 13 | 5 | -8 | 17 | !783 |
| DART-1305 | 3 | 8 | +5 | 24 | !774 |
| DART-1302 | 1 | 3 | +2 | 6 | !775 |
| DART-1298 | 8 | 8 | 0 | 18 | !779 |

# 5. Per-Task Rationale

Each rationale maps the GitLab change set to the definition in Section 2.

## DART-1404 — 5 SP (original: 2)

**Summary:** پیاده‌سازی استثناهای مالی  
**Service / MRs:** mono-core !853, !854 · **Files changed:** 7  
**Delta:** +3

Exception rules in fee/cost calculation on existing CostService; business logic + config → 5 (significant logic in existing module)

## DART-1364 — 2 SP (original: 2)

**Summary:** اضافه کردن key به api ریجکت  
**Service / MRs:** mono-core !818 · **Files changed:** 11  
**Delta:** 0

Add key field/enum to rejection API and propagate DTOs → 2 (DB/API field + related DTOs)

## DART-1363 — 8 SP (original: 3)

**Summary:** Data migration برای سیستم جدید سفارش  
**Service / MRs:** mono-core !844 · **Files changed:** 10  
**Delta:** +5

Significant migration/calc fix integrated with existing order modules → 8

## DART-1359 — 8 SP (original: 2)

**Summary:** Commission Policy قابل تنظیم در سطح داروخانه  
**Service / MRs:** mono-core !843 · **Files changed:** 12  
**Delta:** +6

Significant configurable wage/commission logic in existing modules → 8

## DART-1357 — 8 SP (original: 2)

**Summary:** Rule Engine هزینه خدمات داروم و ارسال  
**Service / MRs:** mono-core !839, !840 · **Files changed:** 33  
**Delta:** +6

Significant fee rule logic + migration into CostService/OrderCost (26+7 files); existing module enhancement → 8

## DART-1356 — 8 SP (original: 3)

**Summary:** ساختار مالی مستقل اجزای سفارش و Snapshot  
**Service / MRs:** mono-core !824, !831 · **Files changed:** 19  
**Delta:** +5

Wage APIs + entity/reason CRUD + migration; substantial financial module work → 8

## DART-1354 — 13 SP (original: 3)

**Summary:** Routing Engine محدودیت گروه مشتری و نوع تأمین  
**Service / MRs:** mono-core !833 · **Files changed:** 31  
**Delta:** +10

New routing-policy flow: migration, vendor assignment, basket/order integrations → 13 (new flow/module)

## DART-1352 — 13 SP (original: 3)

**Summary:** Flow انتخاب Standard و Special Sourcing  
**Service / MRs:** mono-core !832 · **Files changed:** 28  
**Delta:** +10

New sourcing flow integrated with existing order/vendor modules → 13

## DART-1350 — 8 SP (original: 3)

**Summary:** ذخیره مستقل regulated_amount و sourcing_amount  
**Service / MRs:** mono-core !812, !823 · **Files changed:** 19  
**Delta:** +5

DB fields + pricing business logic across order pricing services → 8

## DART-1334 — 5 SP (original: 3)

**Summary:** ذخیره تعداد و محاسبه هزینه بسته‌بندی سرد  
**Service / MRs:** mono-core !797, !809 · **Files changed:** 37  
**Delta:** +2

New calc model + fields + APIs for ice-pack (multi-resource pricing) → 5

## DART-1332 — 8 SP (original: 3)

**Summary:** پیاده‌سازی منطق Handling Type مشتری  
**Service / MRs:** mono-core !816 · **Files changed:** 30  
**Delta:** +5

Significant classification logic integrated across order/common modules (30 files) → 8

## DART-1330 — 5 SP (original: 3)

**Summary:** پیاده‌سازی منطق Service Level مشتری  
**Service / MRs:** mono-core !820, !821 · **Files changed:** 10  
**Delta:** +2

New field/logic + APIs for service level (smaller than Handling Type) → 5

## DART-1328 — 5 SP (original: 8)

**Summary:** بروزرسانی منطق Value Segment  
**Service / MRs:** mono-core !791 · **Files changed:** 17  
**Delta:** -3

Update existing segment logic + related APIs/DTOs → 5 (not a full new flow)

## DART-1326 — 2 SP (original: 3)

**Summary:** تشخیص و علامت‌گذاری شماره مشتری مطابق پزشک  
**Service / MRs:** mono-core !793, !800 · **Files changed:** 5  
**Delta:** -1

Flag field + API exposure → 2

## DART-1325 — 3 SP (original: 2)

**Summary:** API لیست تراکنش‌های کیف‌پول مشتری  
**Service / MRs:** mono-core !787, !808 · **Files changed:** 8  
**Delta:** +1

New list API with related DTOs/services → 3

## DART-1323 — 8 SP (original: 5)

**Summary:** API پرداخت با کیف‌پول برای سفارش مشتری  
**Service / MRs:** mono-core !786, !815 · **Files changed:** 18  
**Delta:** +3

Significant wallet payment business logic integrated with order payment → 8

## DART-1312 — 5 SP (original: 13)

**Summary:** API صفحه جنریک و محصولات مرتبط  
**Service / MRs:** mono-core !783 · **Files changed:** 17  
**Delta:** -8

API combining multiple resources (generic page + related products) + migrations → 5 (not a brand-new module)

## DART-1305 — 8 SP (original: 3)

**Summary:** تولید و اعتبارسنجی کد تحویل پیک  
**Service / MRs:** mono-core !774 · **Files changed:** 24  
**Delta:** +5

Significant delivery-code system integrated with order status flow → 8

## DART-1302 — 3 SP (original: 1)

**Summary:** ساخت مجدد بنر پزشک  
**Service / MRs:** mono-core !775 · **Files changed:** 6  
**Delta:** +2

New API + integration with existing doctor banner module → 3

## DART-1298 — 8 SP (original: 8)

**Summary:** API پرداخت سفارش از کیف پول و تغییر وضعیت  
**Service / MRs:** mono-core !779 · **Files changed:** 18  
**Delta:** 0

Significant wallet payment + status transition logic in existing modules → 8

# 6. Calibration Takeaways

1. **New flows/modules** (routing engine, standard/special sourcing) belong at **13**, not 3.
2. **Significant business logic in existing modules** (fees, wages, wallet payment, delivery codes, handling type) belongs at **8**, not 2–3.
3. **DTO/DB field tasks** (rejection key, doctor flag) were close: 2 SP is the right band.
4. **Do not default large domain words to 13** — DART-1312 (generic page products API) was a multi-resource API (5), not a new module.
5. **Updating existing logic** (Value Segment) is closer to 5 than 8 when it is an evolution of current behavior rather than a new payment/routing flow.

# 7. Sources

- Backend story point definition: [`../back-end-story-point-definition.md`](../back-end-story-point-definition.md)
- Task re-estimation spreadsheet: [`DART-last-20-reestimation.xlsx`](./DART-last-20-reestimation.xlsx)
- Evidence: merged MRs in `jahat/project-x/back-end/mono-core`

# 8. Summary

MohammadJavad’s last 20 Done backend tasks were re-scored from GitLab MR diffs using the team backend Fibonacci definition (1 / 2 / 3 / 5 / 8 / 13).

**How close were the original estimates?**

- Of **20** tasks, **2 matched exactly (10%)** and **4 were within ±1 SP (20%)**.
- Average absolute gap: **4.10 SP** (much wider than frontend).
- Total original SP: **75**. Re-estimated total: **133** (~**77% low** overall).
- Direction: **15 underestimated**, **3 overestimated**, **2 exact**. Dominant pattern is underestimation of flow-level and business-logic work.

**Largest gaps**

| Task | Original → Re-est | Why it moved |
| --- | --- | --- |
| DART-1354 | 3 → 13 | New routing-policy flow: migration, vendor assignment, basket/order integrations |
| DART-1352 | 3 → 13 | New sourcing flow integrated with existing order/vendor modules |
| DART-1312 | 13 → 5 | API combining multiple resources (generic page + related products) + migrations |
| DART-1359 | 2 → 8 | Significant configurable wage/commission logic in existing modules |
| DART-1357 | 2 → 8 | Significant fee rule logic + migration into CostService/OrderCost (26+7 files); existin... |
| DART-1363 | 3 → 8 | Significant migration/calc fix integrated with existing order modules |
| DART-1356 | 3 → 8 | Wage APIs + entity/reason CRUD + migration; substantial financial module work |
| DART-1350 | 3 → 8 | DB fields + pricing business logic across order pricing services |

**Practical takeaway:** score new engines/flows (routing, sourcing) as **13**; score fee/wallet/delivery business logic as **8**; reserve **2–3** for field/table CRUD-sized work. Treat the original 2–3 SP cluster on financial and routing tickets as the main calibration risk.
