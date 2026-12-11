🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🌾 [SC13 Agriculture and food](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC13-12 Batch

# 🗃️ E-SC13-12 Batch

**Status:** ✅ specified

## Purpose

A processing batch of the shared recipes capability
([E-F12-25 Recipe](../../../02-functional/f12-manufacturing/data/e-f12-25-recipe.md)), with what the farm adds: the
farm's lots used and the output lot.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| recipe, lots used, output lot | records | yes | BR-SC13-06 | - | jam, apples A-3, J-77 | no | no |

## Relations

Its table is
[`manufacturing.manufacturing_order`](../../../03-technical/data-model/tables/manufacturing.md#manufacturingmanufacturing_order).

- **Refers to:** [E-F7-06 Item](../../../02-functional/f07-purchasing-and-stock/data/e-f07-06-item.md),
  [E-F12-01 Bill of materials](../../../02-functional/f12-manufacturing/data/e-f12-01-bill-of-materials.md) (optional),
  [E-F12-04 Manufacturing order](../../../02-functional/f12-manufacturing/data/e-f12-04-manufacturing-order.md)
  (optional), [E-F6-01 Customer record](../../../02-functional/f06-customers-and-sales/data/e-f06-01-customer-record.md)
  (optional), [E-F6-05 Invoice](../../../02-functional/f06-customers-and-sales/data/e-f06-05-invoice.md) (optional),
  [E-F7-10 Lot or serial](../../../02-functional/f07-purchasing-and-stock/data/e-f07-10-lot-or-serial.md) (optional)
- **Lists it holds:** part
- **Referred to by:**
  [E-F12-06 Component consumption](../../../02-functional/f12-manufacturing/data/e-f12-06-component-consumption.md),
  [E-F12-31 Kanban card](../../../02-functional/f12-manufacturing/data/e-f12-31-kanban-card.md),
  [E-F12-12 Master plan line](../../../02-functional/f12-manufacturing/data/e-f12-12-master-plan-line.md),
  [E-F12-08 Non-conformity](../../../02-functional/f12-manufacturing/data/e-f12-08-non-conformity.md),
  [E-F12-21 Work-in-progress valuation](../../../02-functional/f12-manufacturing/data/e-f12-21-work-in-progress-valuation.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : UC-SC13-13
```

## Indexes and search

By number, date, partner.

## Retention

Lots per [CR-FR-061 Food traceability](../../../10-country-packs/france/products/cr-fr-061-food-traceability.md).

## Audit

Every change.

## Import and export

CSV, FEC where relevant.

## Used by

- [UC-SC13-13](../use-cases/05-food-processing/uc-sc13-13-manage-recipes-and-batches-for-processing.md)
- [UC-SC13-14](../use-cases/05-food-processing/uc-sc13-14-trace-lots-from-field-to-customer.md)

## Open questions

None.

---

⬅️ [E-SC13-11 Organic record](e-sc13-11-organic-record.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC13-13 Hygiene reading](e-sc13-13-hygiene-reading.md)
