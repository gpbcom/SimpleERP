🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 📦 [F7 Purchasing and stock](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-F7-30 Item category

# 🗃️ E-F7-30 Item category

**Status:** ✅ specified

## Purpose

How items are grouped: the category of an item sets its costing method and valuation mode
([BR-F7-07](../business-rules/br-f07-07-costing-method-per-category.md)), and the stock value and the carbon of
purchases are reported by category.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| name | text | yes | unique in the company | - | Electrical | no | no |
| parent category | item category (E-F7-30) | no | not itself, no loop | - | Supplies | no | no |
| costing method | standard, average, FIFO | yes | one of the three (BR-F7-07) | average | average | no | no |
| valuation mode | perpetual, periodic | yes | one of the two (BR-F7-07) | perpetual | perpetual | no | no |
| state | Active, Archived | yes | the lifecycle below | Active | Active | no | no |

## Relations

Its table is [`stock.item_category`](../../../03-technical/data-model/tables/stock.md#stockitem_category).

```mermaid
erDiagram
  ITEM_CATEGORY ||--o{ ITEM : groups
  ITEM_CATEGORY }o--o| ITEM_CATEGORY : child_of
```

- [E-F7-06 Item](e-f07-06-item.md): each item has one category.
- [E-F7-20 Emission factor](e-f07-20-emission-factor.md): a factor may be set for a category.

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : created, UC-F7-13
  Active --> Archived : no longer used, UC-F7-13
  Archived --> Active : used again, UC-F7-13
```

## Indexes and search

By name, parent category and state.

## Retention

Kept as long as an item refers to it; an Archived category is kept.

## Audit

Every change, above all of the costing method and the valuation mode, with who and when.

## Import and export

CSV import and export of categories.

## Used by

- [UC-F7-13 Set up warehouses, routes and
  rules](../use-cases/03-replenish/uc-f07-13-set-up-warehouses-routes-and-rules.md)
- [UC-F7-09 Value stock and landed costs](../use-cases/02-receive-and-store/uc-f07-09-value-stock-and-landed-costs.md)

## Open questions

None.

---

⬅️ [E-F7-29 Stock move](e-f07-29-stock-move.md) · ⬆️ [Up](README.md) · ➡️ [E-F7-31 Carrier](e-f07-31-carrier.md)
