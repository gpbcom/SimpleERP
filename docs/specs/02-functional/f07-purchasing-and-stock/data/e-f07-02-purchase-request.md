🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
📦 [F7 Purchasing and stock](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F7-02 Purchase request

# 🗃️ E-F7-02 Purchase request

**Status:** ✅ specified

## Purpose

A purchase request in purchasing and stock.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| requester | user | yes | a user of the company | the creator | Claire P. | yes | no |
| supplier | supplier (E-F7-01) | no | a supplier of the company; the buyer may choose it later | - | Rexel | no | no |
| lines | list of lines | yes | at least one; the line fields below | - | 200 m cable | no | yes |
| project or department | record | no | - | - | Villeurbanne site | no | no |
| amount | money | yes | the total of the lines | computed | 164 EUR excl. VAT | no | no |
| state | Draft, To approve, Approved, Refused, Ordered | yes | BR-F7-01, the lifecycle below | Draft | Approved | no | no |

### Line fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| item | item (E-F7-06) | yes | an item of the company | - | Cable 3G2.5 | no | no |
| quantity | number | yes | more than 0, in the item unit | 1 | 200 | no | no |
| estimated price | money | no | 0 or more | the supplier's price list | 0.82 EUR | no | no |

## Relations

Its table is
[`purchasing.purchase_request`](../../../03-technical/data-model/tables/purchasing.md#purchasingpurchase_request).

```mermaid
erDiagram
  PURCHASE_REQUEST }o--o| SUPPLIER_RECORD : suggests
  PURCHASE_REQUEST ||--|{ REQUEST_LINE : holds
  REQUEST_LINE }o--|| ITEM : asks
  PURCHASE_ORDER }o--o| PURCHASE_REQUEST : answers
```

- [E-F7-01 Supplier record](e-f07-01-supplier-record.md)
- [E-F7-06 Item](e-f07-06-item.md)
- [E-F7-03 Purchase order](e-f07-03-purchase-order.md): the order made from an approved request.

## Lifecycle

```mermaid
stateDiagram-v2
  state "To approve" as ToApprove
  [*] --> Draft : the requester creates the request, UC-F7-01
  Draft --> ToApprove : the requester submits it, UC-F7-20
  ToApprove --> Approved : the approver approves, UC-F7-01
  ToApprove --> Refused : the approver refuses, UC-F7-01
  Approved --> Ordered : the buyer orders it, UC-F7-01
  Refused --> [*] : the requester is told, UC-F7-01
  Ordered --> [*] : a purchase order exists, UC-F7-01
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
- [UC-F7-20 Order from an approved catalogue or punch-out](../use-cases/08-catalogues-and-stock-levels/uc-f07-20-order-from-an-approved-catalogue-or-punch-out.md)

## Open questions

None.

---

⬅️ [E-F7-01 Supplier record](e-f07-01-supplier-record.md) · ⬆️ [Up](README.md) ·
➡️ [E-F7-03 Purchase order](e-f07-03-purchase-order.md)
