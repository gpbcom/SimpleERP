🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🌾 [SC13 Agriculture and food](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC13-20 Basket subscription

# 🗃️ E-SC13-20 Basket subscription

**Status:** ✅ specified

## Purpose

The baskets of one member for one season, with their size, pick-up point, absences and swaps
([D557](../../../06-decisions/sectors/d557-benchmark-gaps-sc13-agriculture-and-food.md)). Creating it creates a
subscription contract
([E-F6-07](../../../02-functional/f06-customers-and-sales/data/e-f06-07-subscription-contract.md)), which holds the
season's fixed price, the dated instalments and their invoices
([BR-F6-24](../../../02-functional/f06-customers-and-sales/business-rules/br-f06-24-a-sector-contract-that-bills-over-time-is-a-subscription-contract.md)).
The baskets follow the harvest, so the weeks, absences and swaps stay here.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| member | customer (E-F6-01) | yes | a customer of the company | - | Marie L. | no | no |
| season | crop plan (E-SC13-02) | yes | an open season | - | Summer 2026 | no | no |
| size | small, medium, large | yes | one of the three | medium | medium | no | no |
| pick-up point | text | yes | from the settings | - | Market | no | no |
| first week | number | yes | within the season | 1 | 1 | no | no |
| subscription contract | subscription contract (E-F6-07) | yes | created with the subscription, its price is the weeks times the weekly price of the size | - | SUB-2026-0012 | no | no |
| absences | list of weeks | no | before the cut-off, within the season | none | 27 | no | no |
| signed on | date | yes | - | today | 2026-04-18 | no | no |
| state | Pending, Active, Paused, Ended | yes | the lifecycle below | Pending | Active | no | no |
| owner | user | yes | a user of the company | the creator | Claire P. | yes | no |

## Relations

Its table is [`sc13.basket_subscription`](../../../03-technical/data-model/tables/sc13.md#sc13basket_subscription).

```mermaid
erDiagram
  BASKET_SUBSCRIPTION }o--|| CUSTOMER : is held by
  BASKET_SUBSCRIPTION }o--|| CROP_PLAN : follows
  BASKET_SUBSCRIPTION ||--|| SUBSCRIPTION_CONTRACT : billed through
```

- [E-F6-01](../../../02-functional/f06-customers-and-sales/data/e-f06-01-customer-record.md)
- [E-SC13-02 Crop plan](e-sc13-02-crop-plan.md)
- [E-F6-07](../../../02-functional/f06-customers-and-sales/data/e-f06-07-subscription-contract.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Pending : the member signs, UC-SC13-24
  Pending --> Active : the first instalment of the contract is paid, UC-SC13-24
  Active --> Paused : the farm is closed for some weeks, UC-SC13-24
  Paused --> Active : baskets resume, UC-SC13-24
  Active --> Ended : the season ends, BR-SC13-19
  Pending --> Ended : the member withdraws before the first instalment, UC-SC13-24
  Ended --> [*] : UC-SC13-24
```

## Indexes and search

By member, season, size, pick-up point and state.

## Retention

Kept for the season and three years after, and ten years for the payments
([CR-FR-002](../../../10-country-packs/france/accounting/cr-fr-002-accounting-records-kept-ten-years.md)).

## Audit

Every contract, instalment, absence, swap and pick-up, with who, when and the old and new value.

## Import and export

Export of the week's pick-up list per point as PDF; import of members as CSV.

## Used by

- [UC-SC13-24](../use-cases/06-vineyards-contractors-and-cooperatives/uc-sc13-24-sell-basket-subscriptions.md)
- [UC-SC13-10 Sell directly](../use-cases/04-sales-and-certification/uc-sc13-10-sell-directly.md)

## Open questions

None.

---

⬅️ [E-SC13-19 Member delivery](e-sc13-19-member-delivery.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC13-21 Timber lot](e-sc13-21-timber-lot.md)
