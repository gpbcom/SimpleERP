🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🌾 [SC13 Agriculture and food](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC13-04 Lot

# 🗃️ E-SC13-04 Lot

**Status:** ✅ specified

## Purpose

A harvest or batch lot.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| number, product, quantity | records | yes | BR-SC13-06 | auto | W-2611, wheat, 32 t | no | no |
| origin, blocked | links, yes or no | yes | - | no | Les Prés | no | no |

## Relations

Its table is [`stock.lot`](../../../03-technical/data-model/tables/stock.md#stocklot).

- **Refers to:** [E-F7-06 Item](../../../02-functional/f07-purchasing-and-stock/data/e-f07-06-item.md)
- **Referred to by:**
  [E-F12-06 Component consumption](../../../02-functional/f12-manufacturing/data/e-f12-06-component-consumption.md),
  [E-F12-04 Manufacturing order](../../../02-functional/f12-manufacturing/data/e-f12-04-manufacturing-order.md),
  [E-F12-08 Non-conformity](../../../02-functional/f12-manufacturing/data/e-f12-08-non-conformity.md),
  [E-F6-09 Rental](../../../02-functional/f06-customers-and-sales/data/e-f06-09-rental.md),
  [E-SC05-15 Bonded stock](../../sc05-manufacturing/data/e-sc05-15-bonded-stock.md),
  [E-SC05-16 Graded unit](../../sc05-manufacturing/data/e-sc05-16-graded-unit.md),
  [E-SC13-09 Direct sale](e-sc13-09-direct-sale.md), [E-SC13-11 Organic record](e-sc13-11-organic-record.md),
  [E-SC13-15 Recall](e-sc13-15-recall.md),
  [E-SC14-17 Leased device](../../sc14-it-and-software/data/e-sc14-17-leased-device.md),
  [E-SC15-17 Device lot](../../sc15-wholesale-and-distribution/data/e-sc15-17-device-lot.md),
  [E-SC15-14 Pallet](../../sc15-wholesale-and-distribution/data/e-sc15-14-pallet.md) and 9 others, shown on the
  [interactive page](../../../03-technical/data-model/data-model.html)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Blocked : UC-SC13-04
  Blocked --> Expired : UC-SC13-17
  Blocked --> Refused : UC-SC13-04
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

- [UC-SC13-04](../use-cases/01-crops/uc-sc13-04-record-harvests-yields-and-lots.md)
- [UC-SC13-13](../use-cases/05-food-processing/uc-sc13-13-manage-recipes-and-batches-for-processing.md)
- [UC-SC13-14](../use-cases/05-food-processing/uc-sc13-14-trace-lots-from-field-to-customer.md)
- [UC-SC13-17](../use-cases/05-food-processing/uc-sc13-17-manage-shelf-life-rotation-and-recalls.md)

## Open questions

None.

---

⬅️ [E-SC13-03 Field operation](e-sc13-03-field-operation.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC13-05 Animal](e-sc13-05-animal.md)
