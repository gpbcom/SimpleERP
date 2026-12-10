🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
📦 [F7 Purchasing and stock](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F7-04 Transfer

# 🗃️ E-F7-04 Transfer

**Status:** ✅ specified

## Purpose

A transfer in purchasing and stock.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| kind | receipt, internal, delivery, return | yes | - | - | receipt | no | no |
| step | input, quality, stock, pick, pack, output | yes | - | - | input | no | no |
| from location | location (E-F7-07) | yes | differs from the to location | - | Lyon/Dock/1 | no | no |
| to location | location (E-F7-07) | yes | - | - | Lyon/A/03/2 | no | no |
| partner | supplier (E-F7-01) or customer (E-F6-01) | no | a supplier for a receipt, a customer for a delivery | - | Rexel | no | no |
| purchase order | purchase order (E-F7-03) | no | an order of the same supplier | - | PO-2026-077 | no | no |
| lines | list of lines | yes | at least one; the line fields below, BR-F7-05 | - | cable, lot L2611 | no | no |
| planned date | date | no | - | today | 2026-11-18 | no | no |
| batch or wave | text | no | - | - | Wave 46-3 | no | no |
| carrier | carrier (E-F7-31) | no | an Active carrier | - | Colissimo | no | no |
| state | Planned, In progress, In transit, Done, Lost, Cancelled | yes | the lifecycle below | Planned | Done | no | no |

### Line fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| item | item (E-F7-06) | yes | an item of the company | - | Cable 3G2.5 | no | no |
| lot or serial | lot or serial (E-F7-10) | no | required when the item is tracked (BR-F7-05) | - | L2611 | no | no |
| quantity planned | number | yes | more than 0, in the item unit | - | 200 | no | no |
| quantity moved | number | yes | 0 or more; set when the line is moved | 0 | 200 | no | no |

Each line moved becomes a stock move ([E-F7-29](e-f07-29-stock-move.md)) when the transfer is Done. **In transit** is
the state of a transfer between two stores of the point of sale: the sending store has sent it and the receiving store
has not scanned it in yet
([UC-F10-26](../../f10-point-of-sale/use-cases/10-clienteling-transfers-and-tax-free/uc-f10-26-look-up-and-transfer-stock-between-stores.md)).
Reserving the stock for a customer is not a state: it is set on the lines.

## Relations

Its table is [`stock.transfer`](../../../03-technical/data-model/tables/stock.md#stocktransfer).

```mermaid
erDiagram
  TRANSFER }o--|| LOCATION : from
  TRANSFER }o--|| LOCATION : to
  TRANSFER }o--o| CARRIER : carried_by
  TRANSFER }o--o| PURCHASE_ORDER : receives
  TRANSFER ||--o{ STOCK_MOVE : records
```

- [E-F7-07 Location](e-f07-07-location.md)
- [E-F7-31 Carrier](e-f07-31-carrier.md)
- [E-F7-29 Stock move](e-f07-29-stock-move.md): the moves of a Done transfer.
- [E-F7-03 Purchase order](e-f07-03-purchase-order.md)
- [E-F7-22 Delivery note](e-f07-22-delivery-note.md): the receipt or delivery document.

## Lifecycle

```mermaid
stateDiagram-v2
  state "In progress" as InProgress
  state "In transit" as InTransit
  [*] --> Planned : the transfer is asked or generated, UC-F7-06
  Planned --> InProgress : the picking or the receiving starts, UC-F7-06
  InProgress --> Done : every line is moved and the stock moves are recorded, UC-F7-03
  InProgress --> InTransit : a store sends it to another store, UC-F10-26
  InTransit --> Done : the receiving store scans it in, UC-F10-26
  InTransit --> Lost : it is not received within the expected days and is claimed, UC-F10-26
  Planned --> Cancelled : the transfer is no longer needed, UC-F7-06
  InProgress --> Cancelled : the transfer is abandoned before any line is moved, UC-F7-06
  Done --> [*] : the stock moves are final, UC-F7-03
  Lost --> [*] : the loss is claimed, UC-F10-26
  Cancelled --> [*] : nothing moved, UC-F7-06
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
- [UC-F7-10](../use-cases/04-pick-pack-and-ship/uc-f07-10-handle-returns-and-scrap.md)
- [UC-F10-26 Look up and transfer stock between stores](../../f10-point-of-sale/use-cases/10-clienteling-transfers-and-tax-free/uc-f10-26-look-up-and-transfer-stock-between-stores.md)
- [UC-F11-28 Fulfil online orders from a store](../../f11-online-shop/use-cases/10-fulfil-from-stores-and-report/uc-f11-28-fulfil-online-orders-from-a-store.md)

## Open questions

None.

---

⬅️ [E-F7-03 Purchase order](e-f07-03-purchase-order.md) · ⬆️ [Up](README.md) ·
➡️ [E-F7-05 Supplier invoice](e-f07-05-supplier-invoice.md)
