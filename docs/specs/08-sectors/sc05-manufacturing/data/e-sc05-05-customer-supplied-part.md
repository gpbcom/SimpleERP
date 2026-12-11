🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🏭 [SC05 Manufacturing](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC05-05 Customer-supplied part

# 🗃️ E-SC05-05 Customer-supplied part

**Status:** ✅ specified

## Purpose

A part owned by a customer.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| customer, product | records | yes | BR-SC05-05 | - | Acme, casting C4 | no | no |
| quantity | number | yes | >= 0 | - | 50 | no | no |

## Relations

Its table is [`stock.stock_owner`](../../../03-technical/data-model/tables/stock.md#stockstock_owner).

- **Refers to:** [E-F1-03 User](../../../02-functional/f01-administration/data/e-f01-03-user.md),
  [E-F7-06 Item](../../../02-functional/f07-purchasing-and-stock/data/e-f07-06-item.md),
  [E-F7-07 Location](../../../02-functional/f07-purchasing-and-stock/data/e-f07-07-location.md),
  [E-F7-01 Supplier record](../../../02-functional/f07-purchasing-and-stock/data/e-f07-01-supplier-record.md)
  (optional), [E-F6-01 Customer record](../../../02-functional/f06-customers-and-sales/data/e-f06-01-customer-record.md)
  (optional), [E-F7-10 Lot or serial](../../../02-functional/f07-purchasing-and-stock/data/e-f07-10-lot-or-serial.md)
  (optional)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : BR-SC05-05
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

- [UC-SC05-05](../use-cases/02-made-to-order/uc-sc05-05-handle-customer-supplied-parts.md)

## Open questions

None.

---

⬅️ [E-SC05-04 Engineered design](e-sc05-04-engineered-design.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC05-06 Label template](e-sc05-06-label-template.md)
