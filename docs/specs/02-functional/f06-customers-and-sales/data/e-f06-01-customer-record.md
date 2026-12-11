🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🛒 [F6 Customers and sales](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F6-01 Customer record

# 🗃️ E-F6-01 Customer record

**Status:** ✅ specified

## Purpose

A company or person who buys, with its contacts.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| name | text | yes | - | - | Durand SA | maybe | yes |
| kind | company, person | yes | - | company | company | no | no |
| SIREN | text | for French companies | 9 digits, checked | - | 552 100 554 | no | no |
| contacts | people | no | each a contact (E-F5-18) holding this customer | - | J. Durand | yes | yes |
| price list | price list (E-F6-08) | no | - | default | Trade | no | no |
| reminder profile | reminder profile (E-F6-28) | yes | an Active profile | the default profile | Standard | no | no |
| state | Active, Archived | yes | the lifecycle below | Active | Active | no | no |

## Relations

Its table is [`sales.customer`](../../../03-technical/data-model/tables/sales.md#salescustomer).

```mermaid
erDiagram
  CUSTOMER_RECORD }o--o| PRICE_LIST : buys_at
  CUSTOMER_RECORD }o--|| REMINDER_PROFILE : reminded_by
  CUSTOMER_RECORD ||--o{ QUOTE : receives
  CUSTOMER_RECORD ||--o{ ORDER : places
  CUSTOMER_RECORD ||--o{ INVOICE : is_invoiced
  CUSTOMER_RECORD ||--o{ DIRECT_DEBIT_MANDATE : signs
```

- [E-F6-08 Sales price list](e-f06-08-sales-price-list.md)
- [E-F6-28 Reminder profile](e-f06-28-reminder-profile.md)
- [E-F6-03 Quote](e-f06-03-quote.md), [E-F6-04 Order](e-f06-04-order.md), [E-F6-05 Invoice](e-f06-05-invoice.md) and
  [E-F6-06 Customer payment](e-f06-06-customer-payment.md): each holds its customer.
- [E-F6-29 Direct debit mandate](e-f06-29-direct-debit-mandate.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : the customer record is created, UC-F6-17
  Active --> Archived : no sale is expected: the record is archived, never deleted, UC-F6-17
  Archived --> Active : the customer buys again, UC-F6-17
```

## Indexes and search

By number, customer, date.

## Retention

Invoices and accounting documents 10 years (Code de commerce L123-22); leads 3 years after the last contact (CNIL). See
[CR-FR-002 Accounting records kept 10 years](../../../10-country-packs/france/accounting/cr-fr-002-accounting-records-kept-ten-years.md),
[CR-FR-052 Personal data kept no longer than needed](../../../10-country-packs/france/data-protection/cr-fr-052-storage-limitation.md).

## Audit

Every change.

## Import and export

CSV import and export.

## Used by

- [UC-F6-01](../use-cases/01-lead-to-quote/uc-f06-01-capture-and-qualify-a-lead.md)
- [UC-F6-11](../use-cases/02-quote-to-order/uc-f06-11-use-the-customer-portal.md)
- [UC-F6-17 Organise accounts with their timeline and emails](../use-cases/06-accounts-and-credit/uc-f06-17-organise-accounts-with-their-timeline-and-emails.md)
- [UC-F10-25 Serve a customer with their profile](../../f10-point-of-sale/use-cases/10-clienteling-transfers-and-tax-free/uc-f10-25-serve-a-customer-with-their-profile.md)

## Open questions

None.

---

⬆️ [Up](README.md) · ➡️ [E-F6-02 Opportunity](e-f06-02-opportunity.md)
