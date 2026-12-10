🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
📦 [F7 Purchasing and stock](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F7-05 Supplier invoice

# 🗃️ E-F7-05 Supplier invoice

**Status:** ✅ specified

## Purpose

A supplier invoice in purchasing and stock.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| number | text | yes | the supplier's number, unique for the supplier | - | FA-77281 | no | no |
| supplier | supplier (E-F7-01) | yes | a supplier of the company | - | Rexel | no | no |
| source | e-invoice, PDF read by AI, typed | yes | - | - | e-invoice | no | no |
| lines | list of lines | yes | at least one; the line fields below | - | 200 m cable | no | no |
| match | order and receipt | yes | BR-F7-03 | - | PO-2026-077 | no | no |
| differences | list | no | - | - | price +2 % | no | no |
| state | Received, Matched, Held, Sent to accounting | yes | the lifecycle below | Received | Matched | no | no |

### Line fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| item or description | item (E-F7-06) or text | yes | - | - | Cable 3G2.5 | no | no |
| quantity | number | yes | more than 0 | - | 200 | no | no |
| unit price excl. VAT | money | yes | 0 or more | - | 0.82 EUR | no | no |
| VAT rate | percentage | yes | a rate of the country pack | - | 20 | no | no |

## Relations

Its table is
[`purchasing.supplier_invoice`](../../../03-technical/data-model/tables/purchasing.md#purchasingsupplier_invoice).

```mermaid
erDiagram
  SUPPLIER_INVOICE }o--|| SUPPLIER_RECORD : from
  SUPPLIER_INVOICE }o--o| PURCHASE_ORDER : matches
  SUPPLIER_INVOICE }o--o{ TRANSFER : matches
```

- [E-F7-01 Supplier record](e-f07-01-supplier-record.md)
- [E-F7-03 Purchase order](e-f07-03-purchase-order.md)
- [E-F7-04 Transfer](e-f07-04-transfer.md): the receipts the invoice is matched with.

## Lifecycle

```mermaid
stateDiagram-v2
  state "Sent to accounting" as SentToAccounting
  [*] --> Received : the invoice arrives, UC-F7-24
  Received --> Matched : the order and the receipt are matched, UC-F7-04
  Matched --> SentToAccounting : the match holds, BR-F7-03
  Matched --> Held : the invoice differs from the order or the receipt, UC-F7-04
  Held --> SentToAccounting : the difference is accepted or corrected, BR-F7-03
  SentToAccounting --> [*] : accounting posts it, BR-F7-03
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

- [UC-F7-04](../use-cases/01-procure/uc-f07-04-capture-and-match-supplier-invoices.md)
- [UC-F7-24 Measure the carbon of purchases](../use-cases/09-compliance-and-carbon/uc-f07-24-measure-the-carbon-of-purchases.md)

## Open questions

None.

---

⬅️ [E-F7-04 Transfer](e-f07-04-transfer.md) · ⬆️ [Up](README.md) · ➡️ [E-F7-06 Item](e-f07-06-item.md)
