🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 📦 [SC15 Wholesale and distribution](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC15-06 Purchase proposal

# 🗃️ E-SC15-06 Purchase proposal

**Status:** ✅ specified

## Purpose

A proposed purchase.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| supplier, lines, minimum | records | yes | - | - | Acme, 22, 1 pallet | no | no |

## Relations

Its table is
[`purchasing.purchase_request`](../../../03-technical/data-model/tables/purchasing.md#purchasingpurchase_request).

- **Refers to:** [E-F1-03 User](../../../02-functional/f01-administration/data/e-f01-03-user.md),
  [E-F2-01 Custom field](../../../02-functional/f02-no-code-configuration/data/e-f02-01-custom-field.md) (optional),
  [E-F9-03 Department](../../../02-functional/f09-hr-and-projects/data/e-f09-03-department.md) (optional),
  [E-F9-18 Project](../../../02-functional/f09-hr-and-projects/data/e-f09-18-project-and-task.md) (optional),
  [E-F7-01 Supplier record](../../../02-functional/f07-purchasing-and-stock/data/e-f07-01-supplier-record.md)
  (optional), [E-F7-06 Item](../../../02-functional/f07-purchasing-and-stock/data/e-f07-06-item.md) (optional)
- **Lists it holds:** line
- **Referred to by:**
  [E-F7-13 Call for tenders](../../../02-functional/f07-purchasing-and-stock/data/e-f07-13-call-for-tenders.md),
  [E-F7-03 Purchase order](../../../02-functional/f07-purchasing-and-stock/data/e-f07-03-purchase-order.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : UC-SC15-07
```

## Indexes and search

By number, date, partner.

## Retention

Kept for the period of its kind of record in the country pack (D293), or else its kind's default in the
[retention schedule](../../../05-non-functional/data-retention.md).

## Audit

Every change.

## Import and export

CSV, FEC where relevant.

## Used by

- [UC-SC15-07](../use-cases/02-orders/uc-sc15-07-drop-ship-from-suppliers.md)
- [UC-SC15-17](../use-cases/04-import-and-suppliers/uc-sc15-17-buy-against-forecasts-and-supplier-minimums.md)

## Open questions

None.

---

⬅️ [E-SC15-05 Pick wave](e-sc15-05-pick-wave.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC15-07 Return authorisation](e-sc15-07-return-authorisation.md)
