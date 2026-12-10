🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 📦 [F7 Purchasing and stock](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-F7-28 Warehouse

# 🗃️ E-F7-28 Warehouse

**Status:** ✅ specified

## Purpose

A building or a yard that holds locations, with its address and whether it is the company's own or a third party's.
The locations of [E-F7-07](e-f07-07-location.md) belong to one warehouse, the stock value is reported by warehouse
([reports](../reports.md)), and a third-party warehouse is the one of
[UC-F7-16](../use-cases/06-benchmark-additions/uc-f07-16-work-with-third-party-warehouses-and-channels.md).

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| name | text | yes | unique in the company | - | Lyon | no | no |
| code | text | yes | unique in the company, short | - | LYO | no | no |
| site | company site (E-F1-02) | no | a site of the company; none for a third-party warehouse | - | Lyon head office | no | no |
| address | text | yes | - | the site address | 12 rue de la Gare, 69007 Lyon | no | no |
| kind | own, third-party | yes | one of the two | own | own | no | no |
| state | Active, Archived | yes | the lifecycle below; a warehouse with stock is not archived | Active | Active | no | no |

## Relations

Its table is [`stock.warehouse`](../../../03-technical/data-model/tables/stock.md#stockwarehouse).

```mermaid
erDiagram
  WAREHOUSE ||--o{ LOCATION : holds
  WAREHOUSE }o--o| COMPANY_SITE : stands_on
```

- [E-F7-07 Location](e-f07-07-location.md): each location belongs to one warehouse.
- [E-F1-02 Company site](../../f01-administration/data/e-f01-02-company-site.md): the site a warehouse stands on.

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : created, UC-F7-13
  Active --> Archived : no longer used, UC-F7-13
  Archived --> Active : used again, UC-F7-13
```

## Indexes and search

By name, code, kind and state.

## Retention

Kept as long as a location, a transfer or a stock move refers to it; an Archived warehouse is kept.

## Audit

Every change, since it moves the stock reports of the locations it holds.

## Import and export

CSV import and export of warehouses.

## Used by

- [UC-F7-13 Set up warehouses, routes and
  rules](../use-cases/03-replenish/uc-f07-13-set-up-warehouses-routes-and-rules.md)
- [UC-F7-16 Work with third-party warehouses and
  channels](../use-cases/06-benchmark-additions/uc-f07-16-work-with-third-party-warehouses-and-channels.md)

## Open questions

None.

---

⬅️ [E-F7-27 Slotting proposal](e-f07-27-slotting-proposal.md) · ⬆️ [Up](README.md) ·
➡️ [E-F7-29 Stock move](e-f07-29-stock-move.md)
