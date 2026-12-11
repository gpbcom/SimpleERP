🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🎭 [SC16 Events and culture](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC16-07 Ticket order

# 🗃️ E-SC16-07 Ticket order

**Status:** ✅ specified

## Purpose

A ticket purchase.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| buyer, event, seats | records | yes | BR-SC16-03 | - | J. Martin, Jazz Night, 2 | yes | no |
| category, price, VAT | records | yes | BR-SC16-14 | - | balcony, 32, reduced | no | no |
| state | paid, refunded, exchanged | yes | - | paid | paid | no | no |

## Relations

Its table is [`sc16.ticket_order`](../../../03-technical/data-model/tables/sc16.md#sc16ticket_order).

- **Refers to:** [E-F8-33 Tax rate](../../../02-functional/f08-accounting/data/e-f08-33-tax-rate.md),
  [E-F6-01 Customer record](../../../02-functional/f06-customers-and-sales/data/e-f06-01-customer-record.md),
  [E-SC16-01 Show](e-sc16-01-show.md), [E-SC16-20 Screening](e-sc16-20-screening.md) (optional)
- **Referred to by:** [E-SC16-18 Ticket refund](e-sc16-18-ticket-refund.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Paid : UC-SC16-05
  Paid --> Refunded : UC-SC16-17
  Refunded --> Exchanged : UC-SC16-17
```

## Indexes and search

By number, date, partner.

## Retention

As an accounting record:
[CR-FR-002 Accounting records kept 10 years](../../../10-country-packs/france/accounting/cr-fr-002-accounting-records-kept-ten-years.md).

## Audit

Every change.

## Import and export

CSV, FEC where relevant.

## Used by

- [UC-SC16-05](../use-cases/02-ticketing/uc-sc16-05-sell-tickets-with-seat-maps-and-price-categories.md)
- [UC-SC16-17](../use-cases/02-ticketing/uc-sc16-17-handle-cancellations-and-refunds.md)
- [UC-SC16-19](../use-cases/04-on-site/uc-sc16-19-communicate-with-attendees.md)

## Open questions

None.

---

⬅️ [E-SC16-06 Performer declaration](e-sc16-06-performer-declaration.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC16-08 Admission ticket](e-sc16-08-admission-ticket.md)
