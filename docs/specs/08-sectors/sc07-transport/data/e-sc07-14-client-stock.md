🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🚛 [SC07 Transport and logistics](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC07-14 Client stock

# 🗃️ E-SC07-14 Client stock

**Status:** ✅ specified

## Purpose

Goods stored for a client.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| client, product, location | records | yes | - | - | Acme, box B2, A-12 | no | no |
| pallets, since | number, date | yes | BR-SC07-13 | - | 40, 1 Nov | no | no |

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
  [*] --> Active : BR-SC07-13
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

- [UC-SC07-14](../use-cases/06-logistics-for-clients/uc-sc07-14-run-warehouse-logistics-for-clients.md)
- [UC-SC07-15](../use-cases/06-logistics-for-clients/uc-sc07-15-bill-storage-and-handling.md)

## Open questions

None.

---

⬅️ [E-SC07-13 Transport invoice line](e-sc07-13-transport-invoice-line.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC07-15 Cabotage operation](e-sc07-15-cabotage-operation.md)
