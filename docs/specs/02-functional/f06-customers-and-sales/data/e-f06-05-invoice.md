🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🛒 [F6 Customers and sales](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F6-05 Invoice

# 🗃️ E-F6-05 Invoice

**Status:** ✅ specified

## Purpose

An invoice or credit note, numbered without gaps when it is issued. Its state follows what is paid; its e-invoicing
status is the platform's answer, and the two never mix.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| number | text | when Issued | continuous, never reused, given when the invoice is issued, never to a draft (BR-F6-07) | sequence | F-2026-0412 | no | no |
| customer | customer record (E-F6-01) | yes | a customer of the company; its name and address are kept as they were at issue | - | Durand SA | no | no |
| order | order (E-F6-04) | no | an order of the same customer | - | O-2026-0088 | no | no |
| kind | deposit, progress, final, credit note, subscription | yes | - | final | progress | no | no |
| credited invoice | invoice (E-F6-05) | for a credit note | an issued invoice of the same customer | - | F-2026-0412 | no | no |
| issue date | date | when Issued | not in the future | - | 2026-11-03 | no | no |
| lines | list of line rows | yes | at least one; the fields below | - | Progress step 2 | no | yes |
| retention | money | no | 5 % when the contract says | - | 620 EUR | no | no |
| totals | excl. VAT, VAT per rate, incl. VAT | yes | BR-F6-08 | computed | 12,201.50 / 2,440.30 / 14,641.80 | no | no |
| VAT mention | text | when no VAT | BR-F6-08 | - | Autoliquidation | no | no |
| due date | date | yes | for a business customer, at most the country pack's cap (France: 60 days from the invoice, or 45 days end of month, CR-FR-018) | +30 days | 2026-12-03 | no | no |
| amount paid | amount with currency | yes | the payments and credit notes allocated to it | 0 | 5,000.00 EUR | no | no |
| amount due | amount with currency | yes | totals less the amount paid | computed | 9,641.80 EUR | no | no |
| e-invoicing status | Sent, Received, Paid, Refused | no | set by the platform, never typed | - | Received | no | no |
| state | Draft, Issued, Partly paid, Paid, Overdue | yes | the first lifecycle below; an issued invoice never goes back to Draft (BR-F6-07) | Draft | Overdue | no | no |

### Line fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| position | number | yes | 1 or more, in order | next | 1 | no | no |
| order line | order line (E-F6-04) | no | a line of the order of the invoice | - | Labour 3 days | no | no |
| item | item (E-F7-06) | no | an item of the company | - | Labour | no | no |
| description | text | yes | - | the order line's | Progress step 2 | no | no |
| quantity | quantity | yes | more than 0 (negative on a credit note) | 1 | 1 | no | no |
| unit price | amount excl. VAT | yes | - | the order line's | 12,201.50 EUR | no | no |
| discount | percent | no | 0 to 100 | 0 | 0 % | no | no |
| VAT rate | percent | yes | a rate of the country pack, BR-F6-08 | the order line's | 20 % | no | no |
| line total | amount excl. VAT | yes | quantity times unit price less the discount | computed | 12,201.50 EUR | no | no |

## Relations

Its table is [`sales.invoice`](../../../03-technical/data-model/tables/sales.md#salesinvoice).

```mermaid
erDiagram
  CUSTOMER_RECORD ||--o{ INVOICE : is_invoiced
  ORDER ||--o{ INVOICE : invoiced_by
  INVOICE ||--|{ INVOICE_LINE : holds
  INVOICE ||--o{ PAYMENT_ALLOCATION : paid_by
  INVOICE |o--o{ INVOICE : credited_by
  INVOICE ||--o{ PAYMENT_REMINDER : reminded_by
```

- [E-F6-01 Customer record](e-f06-01-customer-record.md) and [E-F6-04 Order](e-f06-04-order.md)
- [E-F6-06 Customer payment](e-f06-06-customer-payment.md): the allocations that pay it.
- [E-F6-21 Payment reminder](e-f06-21-payment-reminder.md) and [E-F6-17 Invoice dispute](e-f06-17-invoice-dispute.md)

## Lifecycle

The state of the invoice, which follows what is paid:

```mermaid
stateDiagram-v2
  state "Partly paid" as PartlyPaid
  [*] --> Draft : accounting prepares the invoice, UC-F6-06
  Draft --> Issued : the number is given and the invoice frozen, BR-F6-07, UC-F6-06
  Issued --> PartlyPaid : a payment covers part of the amount due, UC-F6-07
  Issued --> Paid : the amount due is zero, by payment or by a credit note, UC-F6-07, UC-F6-09
  Issued --> Overdue : the due date passes unpaid, UC-F6-08
  PartlyPaid --> Paid : the rest is paid, UC-F6-07
  PartlyPaid --> Overdue : the due date passes with a balance, UC-F6-08
  Overdue --> PartlyPaid : a part is paid, UC-F6-07
  Overdue --> Paid : the rest is paid, UC-F6-07
  Paid --> [*] : an issued invoice never goes back to draft, BR-F6-07
```

A draft that is deleted leaves no number, and a mistake in an issued invoice is corrected by a credit note
([BR-F6-07](../business-rules/br-f06-07-invoice-numbers-never-break.md)), never by going back to Draft.

The e-invoicing status, which the platform sets after the invoice is issued and which never moves the state above:

```mermaid
stateDiagram-v2
  [*] --> Sent : the issued invoice goes to the platform, UC-F6-19, UC-F8-38
  Sent --> Received : the customer's platform confirms receipt, UC-F6-06
  Received --> Paid : the platform reports the payment, UC-F6-06
  Sent --> Refused : the platform or the customer refuses it, UC-F6-06
  Received --> Refused : the customer refuses it, UC-F6-06
  Paid --> [*] : nothing more to report, UC-F6-06
  Refused --> [*] : a credit note and a new invoice follow, BR-F6-07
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

- [UC-F6-06](../use-cases/03-invoice-and-get-paid/uc-f06-06-invoice-deposits-progress-and-final.md)
- [UC-F6-08](../use-cases/03-invoice-and-get-paid/uc-f06-08-remind-late-payers.md)
- [UC-F6-09](../use-cases/03-invoice-and-get-paid/uc-f06-09-credit-note-and-refund.md)
- [UC-F6-11](../use-cases/02-quote-to-order/uc-f06-11-use-the-customer-portal.md)
- [UC-F6-19 Invoice a public buyer through Chorus Pro](../use-cases/07-special-invoicing/uc-f06-19-invoice-a-public-buyer-through-chorus-pro.md)
- [UC-F6-20 Invoice several payers with funders and caps](../use-cases/07-special-invoicing/uc-f06-20-invoice-several-payers-with-funders-and-caps.md)
- [UC-F6-22 Issue a pro-forma invoice and a statement of account](../use-cases/07-special-invoicing/uc-f06-22-issue-a-pro-forma-invoice-and-a-statement-of-account.md)
- [UC-F6-23 Agree an instalment plan](../use-cases/08-collect-and-settle/uc-f06-23-agree-an-instalment-plan.md)
- [UC-F6-24 Handle a disputed invoice](../use-cases/08-collect-and-settle/uc-f06-24-handle-a-disputed-invoice.md)
- [UC-F6-26 Read sales and margin reports](../use-cases/09-sell-on-the-road-and-steer-sales/uc-f06-26-read-sales-and-margin-reports.md)

## Open questions

None.

---

⬅️ [E-F6-04 Order](e-f06-04-order.md) · ⬆️ [Up](README.md) ·
➡️ [E-F6-06 Customer payment](e-f06-06-customer-payment.md)
