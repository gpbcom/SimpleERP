🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🛒 [F6 Customers and sales](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F6-06 Customer payment

# 🗃️ E-F6-06 Customer payment

**Status:** ✅ specified

## Purpose

Money received or refunded.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| customer | customer record (E-F6-01) | yes | a customer of the company | - | Durand SA | no | no |
| direction | received, refund | yes | a refund is a new row, never a change | received | received | no | no |
| amount | money | yes | more than 0 | - | 4,150 EUR | no | no |
| received on | date | yes | not in the future | today | 2026-11-12 | no | no |
| method | card, wallet, SEPA debit, transfer, cheque, cash | yes | - | - | card | no | no |
| provider reference | text | no | never a card number (BR-F6-02) | - | pi_3Q... | no | no |
| mandate | direct debit mandate (E-F6-29) | for a SEPA debit | an Active mandate of the customer (BR-F6-25) | - | RUM-2026-0881 | no | no |
| bank line | bank line (E-F8-04) | no | the line that shows the money | - | VIR DURAND SA | no | no |
| allocations | list of invoice and amount | no | each an issued invoice of the customer; the amounts do not exceed the payment | - | F-2026-0412, 4,150 EUR | no | no |
| unallocated | amount | yes | the payment less its allocations | computed | 0 EUR | no | no |
| state | Unmatched, Matched, Failed, Reversed | yes | the lifecycle below | Unmatched | Matched | no | no |

## Relations

Its table is [`sales.customer_payment`](../../../03-technical/data-model/tables/sales.md#salescustomer_payment).

```mermaid
erDiagram
  CUSTOMER_RECORD ||--o{ CUSTOMER_PAYMENT : pays
  CUSTOMER_PAYMENT ||--o{ PAYMENT_ALLOCATION : allocated_to
  INVOICE ||--o{ PAYMENT_ALLOCATION : paid_by
  DIRECT_DEBIT_MANDATE ||--o{ CUSTOMER_PAYMENT : debited_under
  BANK_LINE ||--o| CUSTOMER_PAYMENT : shows
```

- [E-F6-01 Customer record](e-f06-01-customer-record.md) and [E-F6-05 Invoice](e-f06-05-invoice.md)
- [E-F6-29 Direct debit mandate](e-f06-29-direct-debit-mandate.md)
- [E-F8-04 Bank line](../../f08-accounting/data/e-f08-04-bank-line.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Unmatched : a provider status, a transfer or a bank line shows the money, UC-F6-07
  [*] --> Matched : a refund row is allocated to its credit note, UC-F6-09
  [*] --> Failed : the card is refused or the debit rejected before it is booked, UC-F6-07
  Unmatched --> Matched : it is allocated to one or several invoices, UC-F6-07
  Matched --> Reversed : the bank rejects the debit afterwards, UC-F8-05
  Failed --> [*] : the customer is told, UC-F6-07
  Reversed --> [*] : the invoices return to their balance, UC-F8-05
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

- [UC-F6-07](../use-cases/03-invoice-and-get-paid/uc-f06-07-get-paid-online-and-reconcile.md)
- [UC-F6-09](../use-cases/03-invoice-and-get-paid/uc-f06-09-credit-note-and-refund.md)

## Open questions

None.

---

⬅️ [E-F6-05 Invoice](e-f06-05-invoice.md) · ⬆️ [Up](README.md) ·
➡️ [E-F6-07 Subscription contract](e-f06-07-subscription-contract.md)
