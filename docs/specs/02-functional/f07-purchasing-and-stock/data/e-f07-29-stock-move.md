🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 📦 [F7 Purchasing and stock](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-F7-29 Stock move

# 🗃️ E-F7-29 Stock move

**Status:** ✅ specified

## Purpose

One quantity of an item that left a location and reached another. A done transfer
([E-F7-04](e-f07-04-transfer.md)) is made of stock moves; they are never changed, and a mistake is corrected by a move
in the opposite direction. The stock of an item at a location is the sum of its moves, kept ready as a computed table
that no entity page describes ([stock service](../../../03-technical/data-model/services/stock.md)).

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| transfer | transfer (E-F7-04) | yes | a transfer that is Done | - | TR-2026-0412 | no | no |
| item | item (E-F7-06) | yes | an item of the transfer | - | Cable 3G2.5 | no | no |
| lot or serial | lot or serial (E-F7-10) | no | required when the item is tracked (BR-F7-05) | - | L2611 | no | no |
| from location | location (E-F7-07) | yes | differs from the to location | - | Lyon/A/03/2 | no | no |
| to location | location (E-F7-07) | yes | - | - | Lyon/Dock/1 | no | no |
| quantity | number | yes | more than 0, in the item unit | - | 200 | no | no |
| moved at | date and time | yes | not in the future | now | 2026-11-18 09:42 | no | no |
| reverses | stock move (E-F7-29) | no | a move not yet reversed | - | - | no | no |
| state | Recorded | yes | the lifecycle below | Recorded | Recorded | no | no |

## Relations

Its table is [`stock.stock_move`](../../../03-technical/data-model/tables/stock.md#stockstock_move).

```mermaid
erDiagram
  STOCK_MOVE }o--|| TRANSFER : made_by
  STOCK_MOVE }o--|| ITEM : moves
  STOCK_MOVE }o--o| LOT_OR_SERIAL : traces
  STOCK_MOVE }o--|| LOCATION : from
  STOCK_MOVE }o--|| LOCATION : to
```

- [E-F7-04 Transfer](e-f07-04-transfer.md): the document that the move belongs to.
- [E-F7-06 Item](e-f07-06-item.md), [E-F7-10 Lot or serial](e-f07-10-lot-or-serial.md) and
  [E-F7-07 Location](e-f07-07-location.md): what moved and where.

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Recorded : a transfer is done, UC-F7-03
```

## Indexes and search

By item, lot or serial, location and moved at.

## Retention

Kept with the stock records for ten years
([CR-FR-002](../../../10-country-packs/france/accounting/cr-fr-002-accounting-records-kept-ten-years.md)).

## Audit

Every move is its own audit line: who did the transfer, when, and the quantity.

## Import and export

CSV export of the moves of a period; no import, a move is made by a transfer.

## Used by

- [UC-F7-03 Receive goods](../use-cases/02-receive-and-store/uc-f07-03-receive-goods.md)
- [UC-F7-06 Pick, pack and ship](../use-cases/04-pick-pack-and-ship/uc-f07-06-pick-pack-and-ship.md)
- [UC-F7-07 Count stock](../use-cases/05-count-trace-and-analyse/uc-f07-07-count-stock.md)

## Open questions

None.

---

⬅️ [E-F7-28 Warehouse](e-f07-28-warehouse.md) · ⬆️ [Up](README.md) ·
➡️ [E-F7-30 Item category](e-f07-30-item-category.md)
