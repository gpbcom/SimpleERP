🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🛒 [F6 Customers and sales](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F6-07 Subscription contract

# 🗃️ E-F6-07 Subscription contract

**Status:** ✅ specified

## Purpose

A recurring contract with a customer. It issues the invoices on schedule, sends the reminders of the customer's profile
and applies the renewals and the indexation. It is also the contract a sector record creates when it bills over time: a
coworking membership ([E-SC10-20](../../../08-sectors/sc10-real-estate/data/e-sc10-20-membership.md)) or a basket
subscription ([E-SC13-20](../../../08-sectors/sc13-agriculture-and-food/data/e-sc13-20-basket-subscription.md)) keeps
only what is special to it and never invoices itself
([BR-F6-24](../business-rules/br-f06-24-a-sector-contract-that-bills-over-time-is-a-subscription-contract.md),
[D599](../../../06-decisions/foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md), point 8).

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| reference | text | yes | unique in the company | generated | SUB-2026-014 | no | no |
| customer | customer record (E-F6-01) | yes | a customer of the company | - | Durand SA | no | no |
| source | record type and id | no | the sector record that created it: a membership or a basket subscription | - | Membership M-2026-31 | no | no |
| lines | list of line rows | yes | at least one; the fields below | - | Boiler maintenance | no | yes |
| period | month, quarter, year | yes | how often an invoice is issued | year | year | no | no |
| billing day | number | yes | 1 to 28 | 1 | 1 | no | no |
| schedule | every period, dated instalments | yes | dated instalments add up exactly to the fixed price | every period | dated instalments | no | no |
| instalments | list of due date and amount | when dated instalments | adds up to the price; each date in the term | - | 2026-05-01, 90.00 EUR | no | no |
| start date | date | yes | - | today | 2026-11-01 | no | no |
| end date | date | no | after the start; a fixed term ends there | - | 2027-10-31 | no | no |
| next invoice date | date | when Active | computed from the period and the billing day | computed | 2026-12-01 | no | no |
| renewal | automatic, with notice | yes | - | automatic | automatic | no | no |
| notice | days | when with notice | 0 or more | 30 | 30 | no | no |
| index | text | no | an index published for the country (Syntec, INSEE) | - | Syntec | no | no |
| indexation date | date | when an index is set | - | - | 2027-01-01 | no | no |
| payment method | card at the provider, SEPA debit, transfer | yes | - | transfer | SEPA debit | no | no |
| mandate | direct debit mandate (E-F6-29) | for a SEPA debit | an Active mandate of the customer (BR-F6-25) | - | RUM-2026-0881 | no | no |
| state | Draft, Active, Paused, Ended | yes | the lifecycle below | Draft | Active | no | no |

### Line fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| position | number | yes | 1 or more, in order | next | 1 | no | no |
| item | item (E-F7-06) | no | an item of the company | - | Maintenance | no | no |
| description | text | yes | - | the item's name | Boiler maintenance | no | no |
| quantity | quantity | yes | more than 0 | 1 | 12 | no | no |
| unit price | amount excl. VAT | yes | the published price list unless changed | the price list's | 49.00 EUR | no | no |
| VAT rate | percent | yes | a rate of the country pack, BR-F6-08 | the item's | 20 % | no | no |
| usage | yes or no | yes | when yes, the line is billed from metered readings (BR-F6-10, E-F6-10) | no | no | no | no |
| indexed | yes or no | yes | follows the contract's index | no | yes | no | no |

## Relations

Its table is
[`sales.subscription_contract`](../../../03-technical/data-model/tables/sales.md#salessubscription_contract).

```mermaid
erDiagram
  CUSTOMER_RECORD ||--o{ SUBSCRIPTION_CONTRACT : holds
  SUBSCRIPTION_CONTRACT ||--|{ CONTRACT_LINE : holds
  SUBSCRIPTION_CONTRACT ||--o{ INVOICE : invoiced_by
  SUBSCRIPTION_CONTRACT }o--o| DIRECT_DEBIT_MANDATE : paid_by
  SUBSCRIPTION_CONTRACT |o--o| MEMBERSHIP : created_by
  SUBSCRIPTION_CONTRACT |o--o| BASKET_SUBSCRIPTION : created_by
  SUBSCRIPTION_CONTRACT ||--o{ RATE_PLAN : meters
```

- [E-F6-01 Customer record](e-f06-01-customer-record.md) and [E-F6-05 Invoice](e-f06-05-invoice.md): its invoices have
  kind subscription.
- [E-F6-29 Direct debit mandate](e-f06-29-direct-debit-mandate.md) and [E-F6-10 Rate plan and
  meter](e-f06-10-rate-plan-and-meter.md)
- [E-SC10-20 Membership](../../../08-sectors/sc10-real-estate/data/e-sc10-20-membership.md) and
  [E-SC13-20 Basket subscription](../../../08-sectors/sc13-agriculture-and-food/data/e-sc13-20-basket-subscription.md):
  the sector records that create a contract.

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Draft : sales prepare the contract, or a sector record creates it, UC-F6-10, BR-F6-24
  Draft --> Active : the customer confirms and the first invoice is due, UC-F6-10
  Active --> Active : renewed for a new period, or indexed on its date, UC-F6-10
  Active --> Paused : the customer or the sector record pauses it; no invoice is issued, UC-F6-10
  Paused --> Active : it resumes, UC-F6-10
  Active --> Ended : cancelled within the notice, or its fixed term ends, UC-F6-10
  Paused --> Ended : cancelled while paused, UC-F6-10
  Draft --> Ended : withdrawn before it started, UC-F6-10
  Ended --> [*] : invoices already issued stay, BR-F6-07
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

- [UC-F6-10](../use-cases/04-subscriptions/uc-f06-10-manage-subscriptions.md)
- [UC-F6-11](../use-cases/02-quote-to-order/uc-f06-11-use-the-customer-portal.md)

## Open questions

None.

---

⬅️ [E-F6-06 Customer payment](e-f06-06-customer-payment.md) · ⬆️ [Up](README.md) ·
➡️ [E-F6-08 Sales price list](e-f06-08-sales-price-list.md)
