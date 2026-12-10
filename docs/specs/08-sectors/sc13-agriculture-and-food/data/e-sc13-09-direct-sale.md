🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🌾 [SC13 Agriculture and food](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC13-09 Direct sale

# 🗃️ E-SC13-09 Direct sale

**Status:** ✅ specified

## Purpose

A sale at the farm or market.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| lot, quantity, place | records | yes | - | - | W-2611, 5 kg flour, market | no | no |

## Relations

Its table is [`sc13.direct_sale`](../../../03-technical/data-model/tables/sc13.md#sc13direct_sale).

- **Refers to:** [E-F7-10 Lot or serial](../../../02-functional/f07-purchasing-and-stock/data/e-f07-10-lot-or-serial.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : UC-SC13-10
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

- [UC-SC13-10](../use-cases/04-sales-and-certification/uc-sc13-10-sell-directly.md)

## Open questions

None.

---

⬅️ [E-SC13-08 Seasonal contract](e-sc13-08-seasonal-contract.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC13-10 Cooperative statement](e-sc13-10-cooperative-statement.md)
