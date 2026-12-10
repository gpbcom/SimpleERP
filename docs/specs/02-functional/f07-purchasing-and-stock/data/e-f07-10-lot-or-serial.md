🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
📦 [F7 Purchasing and stock](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F7-10 Lot or serial

# 🗃️ E-F7-10 Lot or serial

**Status:** ✅ specified

## Purpose

A lot or serial in purchasing and stock.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| number | text | yes | unique per item | - | L2611 | no | no |
| item | item | yes | - | - | Cable 3G2.5 | no | no |
| expiry | dates | no | - | - | 2027-06-30 | no | no |
| moves | transfers | yes | traced | - | receipt, delivery to Durand SA | no | no |

## Relations

Its table is [`stock.lot`](../../../03-technical/data-model/tables/stock.md#stocklot).

- **Refers to:** [E-F7-06 Item](e-f07-06-item.md)
- **Referred to by:** [E-F12-06 Component consumption](../../f12-manufacturing/data/e-f12-06-component-consumption.md),
  [E-F12-04 Manufacturing order](../../f12-manufacturing/data/e-f12-04-manufacturing-order.md),
  [E-F12-08 Non-conformity](../../f12-manufacturing/data/e-f12-08-non-conformity.md),
  [E-F6-09 Rental](../../f06-customers-and-sales/data/e-f06-09-rental.md),
  [E-SC05-15 Bonded stock](../../../08-sectors/sc05-manufacturing/data/e-sc05-15-bonded-stock.md),
  [E-SC05-16 Graded unit](../../../08-sectors/sc05-manufacturing/data/e-sc05-16-graded-unit.md),
  [E-SC13-09 Direct sale](../../../08-sectors/sc13-agriculture-and-food/data/e-sc13-09-direct-sale.md),
  [E-SC13-11 Organic record](../../../08-sectors/sc13-agriculture-and-food/data/e-sc13-11-organic-record.md),
  [E-SC13-15 Recall](../../../08-sectors/sc13-agriculture-and-food/data/e-sc13-15-recall.md),
  [E-SC14-17 Leased device](../../../08-sectors/sc14-it-and-software/data/e-sc14-17-leased-device.md),
  [E-SC15-17 Device lot](../../../08-sectors/sc15-wholesale-and-distribution/data/e-sc15-17-device-lot.md),
  [E-SC15-14 Pallet](../../../08-sectors/sc15-wholesale-and-distribution/data/e-sc15-14-pallet.md) and 9 others, shown
  on the [interactive page](../../../03-technical/data-model/data-model.html)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : UC-F7-03
```

## Indexes and search

By number, item, location, date.

## Retention

Accounting documents 10 years (Code de commerce L123-22); moves kept (BR-F7-05). See
[CR-FR-002 Accounting records kept 10 years](../../../10-country-packs/france/accounting/cr-fr-002-accounting-records-kept-ten-years.md).

## Audit

Every change.

## Import and export

CSV import and export.

## Used by

- [UC-F7-03](../use-cases/02-receive-and-store/uc-f07-03-receive-goods.md)
- [UC-F7-06](../use-cases/04-pick-pack-and-ship/uc-f07-06-pick-pack-and-ship.md)
- [UC-F7-08](../use-cases/05-count-trace-and-analyse/uc-f07-08-trace-lots-and-serials-recall.md)

## Open questions

None.

---

⬅️ [E-F7-09 Reordering rule](e-f07-09-reordering-rule.md) · ⬆️ [Up](README.md) ·
➡️ [E-F7-11 Stock count](e-f07-11-stock-count.md)
