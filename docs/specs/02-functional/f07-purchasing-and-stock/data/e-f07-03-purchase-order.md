🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
📦 [F7 Purchasing and stock](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F7-03 Purchase order

# 🗃️ E-F7-03 Purchase order

**Status:** ✅ specified

## Purpose

A purchase order in purchasing and stock.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| number | text | yes | unique; one sequence per year, numbered from the draft, gaps allowed (BR-F1-05) | sequence | PO-2026-077 | no | no |
| supplier | supplier (E-F7-01) | yes | a supplier of the company | - | Rexel | no | no |
| request | purchase request (E-F7-02) | no | an Approved request | - | - | no | no |
| lines | list of lines | yes | at least one; the line fields below | - | 200 m cable | no | yes |
| expected date | date | yes | lead time | - | 2026-11-12 | no | no |
| kind | standard, blanket, dropship | yes | - | standard | standard | no | no |
| state | Draft, Sent, Confirmed, Partly received, Received, Billed, Cancelled | yes | the lifecycle below | Draft | Confirmed | no | no |

### Line fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| item | item (E-F7-06) | yes | an item of the company | - | Cable 3G2.5 | no | no |
| quantity ordered | number | yes | more than 0, in the purchase unit | 1 | 200 | no | no |
| quantity received | number | yes | 0 or more, set by the receipts | 0 | 120 | no | no |
| unit price | money | yes | 0 or more | the supplier's price list | 0.82 EUR | no | no |

## Relations

Its table is
[`purchasing.purchase_order`](../../../03-technical/data-model/tables/purchasing.md#purchasingpurchase_order).

```mermaid
erDiagram
  PURCHASE_ORDER }o--|| SUPPLIER_RECORD : placed_with
  PURCHASE_ORDER }o--o| PURCHASE_REQUEST : answers
  PURCHASE_ORDER ||--|{ ORDER_LINE : holds
  ORDER_LINE }o--|| ITEM : orders
  SUPPLIER_INVOICE }o--o| PURCHASE_ORDER : bills
```

- [E-F7-01 Supplier record](e-f07-01-supplier-record.md)
- [E-F7-02 Purchase request](e-f07-02-purchase-request.md)
- [E-F7-06 Item](e-f07-06-item.md)
- [E-F7-05 Supplier invoice](e-f07-05-supplier-invoice.md): matched with the order and its receipts.
- [E-F7-22 Delivery note](e-f07-22-delivery-note.md): the receipts of the order.

## Lifecycle

```mermaid
stateDiagram-v2
  state "Partly received" as PartlyReceived
  [*] --> Draft : the buyer creates the order, UC-F7-12
  Draft --> Sent : the order is sent to the supplier, UC-F7-02
  Sent --> Confirmed : the supplier confirms, UC-F7-02
  Confirmed --> PartlyReceived : a first receipt is done, UC-F7-04
  PartlyReceived --> Received : the last receipt is done, UC-F7-04
  Confirmed --> Received : the whole order is received at once, UC-F7-04
  Received --> Billed : the supplier invoice is matched, UC-F7-01
  Draft --> Cancelled : the order is withdrawn, UC-F7-02
  Sent --> Cancelled : the order is withdrawn, UC-F7-02
  Confirmed --> Cancelled : the order is withdrawn before any receipt, UC-F7-02
  Billed --> [*] : nothing is left to do, UC-F7-01
  Cancelled --> [*] : the order is closed, UC-F7-02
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

- [UC-F7-01](../use-cases/01-procure/uc-f07-01-request-and-approve-a-purchase.md)
- [UC-F7-02](../use-cases/01-procure/uc-f07-02-order-from-a-supplier.md)
- [UC-F7-04](../use-cases/01-procure/uc-f07-04-capture-and-match-supplier-invoices.md)
- [UC-F7-05](../use-cases/03-replenish/uc-f07-05-replenish-stock.md)
- [UC-F7-12](../use-cases/01-procure/uc-f07-12-use-the-supplier-portal.md)

## Open questions

None.

---

⬅️ [E-F7-02 Purchase request](e-f07-02-purchase-request.md) · ⬆️ [Up](README.md) ·
➡️ [E-F7-04 Transfer](e-f07-04-transfer.md)
