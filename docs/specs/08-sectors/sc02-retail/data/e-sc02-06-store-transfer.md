🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🛍️ [SC02 Retail](../README.md) › 🗃️ [Data](README.md) ›
🗃️ E-SC02-06 Store transfer

# 🗃️ E-SC02-06 Store transfer

**Status:** ✅ specified

## Purpose

Stock moved between stores.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| from, to | stores | yes | different | - | Lyon 2 to Lyon 1 | no | no |
| lines | product, quantity | yes | > 0 | - | 3 x Shirt S1 M | no | no |
| state | draft, sent, in transit, received | yes | BR-SC02-07 | draft | received | no | no |

## Relations

Its table is [`stock.transfer`](../../../03-technical/data-model/tables/stock.md#stocktransfer).

- **Refers to:** [E-F7-07 Location](../../../02-functional/f07-purchasing-and-stock/data/e-f07-07-location.md),
  [E-F7-03 Purchase order](../../../02-functional/f07-purchasing-and-stock/data/e-f07-03-purchase-order.md) (optional),
  [E-F7-01 Supplier record](../../../02-functional/f07-purchasing-and-stock/data/e-f07-01-supplier-record.md)
  (optional), [E-F6-01 Customer record](../../../02-functional/f06-customers-and-sales/data/e-f06-01-customer-record.md)
  (optional), [E-F7-31 Carrier](../../../02-functional/f07-purchasing-and-stock/data/e-f07-31-carrier.md) (optional),
  [E-F7-06 Item](../../../02-functional/f07-purchasing-and-stock/data/e-f07-06-item.md) (optional),
  [E-F7-10 Lot or serial](../../../02-functional/f07-purchasing-and-stock/data/e-f07-10-lot-or-serial.md) (optional)
- **Lists it holds:** line
- **Referred to by:**
  [E-F7-05 Supplier invoice](../../../02-functional/f07-purchasing-and-stock/data/e-f07-05-supplier-invoice.md),
  [E-F7-22 Delivery note](../../../02-functional/f07-purchasing-and-stock/data/e-f07-22-delivery-note.md),
  [E-F7-12 Landed cost](../../../02-functional/f07-purchasing-and-stock/data/e-f07-12-landed-cost.md),
  [E-F7-27 Slotting proposal](../../../02-functional/f07-purchasing-and-stock/data/e-f07-27-slotting-proposal.md),
  [E-F7-29 Stock move](../../../02-functional/f07-purchasing-and-stock/data/e-f07-29-stock-move.md)

## Lifecycle

```mermaid
stateDiagram-v2
  state "In progress" as InProgress
  state "In transit" as InTransit
  [*] --> Planned : UC-SC02-04
  Planned --> InProgress : the store prepares it, UC-SC02-04
  InProgress --> InTransit : the store sends it, BR-SC02-07
  InTransit --> Done : the receiving store scans it in, UC-SC02-04
```

## Indexes and search

By number, date, partner.

## Retention

As an accounting record:
[CR-FR-002 Accounting records kept 10 years](../../../10-country-packs/france/accounting/cr-fr-002-accounting-records-kept-ten-years.md).

## Audit

Every change.

## Import and export

CSV, FEC where relevant.

## Used by

- [UC-SC02-04](../use-cases/02-keep-stock-right/uc-sc02-04-transfer-stock-between-stores.md)
- [UC-SC02-15](../use-cases/05-unsold-goods-and-performance/uc-sc02-15-ask-the-assistant-about-a-store.md)

## Open questions

None.

---

⬅️ [E-SC02-05 Replenishment rule](e-sc02-05-replenishment-rule.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC02-07 Shelf label](e-sc02-07-shelf-label.md)
