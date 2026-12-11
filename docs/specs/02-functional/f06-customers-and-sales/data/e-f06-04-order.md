🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🛒 [F6 Customers and sales](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F6-04 Order

# 🗃️ E-F6-04 Order

**Status:** ✅ specified

## Purpose

An accepted quote to deliver or carry out.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| number | text | yes | unique; one sequence per kind of document and per year, numbered from the draft, gaps allowed (BR-F1-05, D599) | sequence | O-2026-0088 | no | no |
| customer | customer record (E-F6-01) | yes | the customer of the quote | - | Durand SA | no | no |
| quote | quote (E-F6-03) | no | an Accepted quote of the same customer | - | D-2026-0001 v2 | no | no |
| frame contract | frame contract (E-F6-25) | no | a contract of the same customer | - | FC-2026-004 | no | no |
| lines | list of line rows | yes | at least one; the fields below | - | Labour 3 days | no | yes |
| progress | percent | yes | 0 to 100, from the delivered quantities | 0 | 40 % | no | no |
| state | Open, In progress, Done, Cancelled | yes | the lifecycle below | Open | In progress | no | no |

### Line fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| position | number | yes | 1 or more, in order | next | 1 | no | no |
| item | item (E-F7-06) | no | an item of the company | - | Labour | no | no |
| description | text | yes | - | the quote line's | Labour 3 days | no | no |
| quantity | quantity | yes | more than 0 | the quote line's | 3 | no | no |
| unit price | amount excl. VAT | yes | as the accepted quote | the quote line's | 650.00 EUR | no | no |
| discount | percent | no | 0 to 100 | 0 | 5 % | no | no |
| VAT rate | percent | yes | a rate of the country pack | the quote line's | 20 % | no | no |
| delivered quantity | quantity | yes | 0 up to the quantity, by the deliveries of F7 | 0 | 1 | no | no |
| invoiced quantity | quantity | yes | 0 up to the quantity, by the invoices | 0 | 0 | no | no |

## Relations

Its table is [`sales.sales_order`](../../../03-technical/data-model/tables/sales.md#salessales_order).

```mermaid
erDiagram
  CUSTOMER_RECORD ||--o{ ORDER : places
  QUOTE ||--o| ORDER : becomes
  FRAME_CONTRACT ||--o{ ORDER : called_off_by
  ORDER ||--|{ ORDER_LINE : holds
  ORDER ||--o{ INVOICE : invoiced_by
  ORDER ||--o{ DELIVERY_NOTE : delivered_by
```

- [E-F6-01 Customer record](e-f06-01-customer-record.md) and [E-F6-03 Quote](e-f06-03-quote.md)
- [E-F6-25 Frame contract](e-f06-25-frame-contract.md)
- [E-F6-05 Invoice](e-f06-05-invoice.md): invoices of the order.
- [E-F7-22 Delivery note](../../f07-purchasing-and-stock/data/e-f07-22-delivery-note.md): what delivers it.

## Lifecycle

```mermaid
stateDiagram-v2
  state "In progress" as InProgress
  [*] --> Open : UC-F6-05
  Open --> InProgress : UC-F6-05
  InProgress --> Done : UC-F6-05
  Open --> Cancelled : UC-F6-05
  InProgress --> Cancelled : UC-F6-05
```

## Indexes and search

By number, customer, date.

## Retention

Invoices and accounting documents 10 years (Code de commerce L123-22); leads 3 years after the last contact
(CNIL). See
[CR-FR-002 Accounting records kept 10 years](../../../10-country-packs/france/accounting/cr-fr-002-accounting-records-kept-ten-years.md),
[CR-FR-052 Personal data kept no longer than needed](../../../10-country-packs/france/data-protection/cr-fr-052-storage-limitation.md).

## Audit

Every change.

## Import and export

CSV import and export.

## Used by

- [UC-F6-05](../use-cases/02-quote-to-order/uc-f06-05-turn-a-quote-into-an-order-and-follow-it.md)
- [UC-F6-18 Set a credit limit and hold orders](../use-cases/06-accounts-and-credit/uc-f06-18-set-a-credit-limit-and-hold-orders.md)
- [UC-F6-21 Take orders offline on the road](../use-cases/09-sell-on-the-road-and-steer-sales/uc-f06-21-take-orders-offline-on-the-road.md)

## Open questions

None.

---

⬅️ [E-F6-03 Quote](e-f06-03-quote.md) · ⬆️ [Up](README.md) · ➡️ [E-F6-05 Invoice](e-f06-05-invoice.md)
