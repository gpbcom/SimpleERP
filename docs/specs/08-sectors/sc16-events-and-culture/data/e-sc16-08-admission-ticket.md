🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🎭 [SC16 Events and culture](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC16-08 Admission ticket

# 🗃️ E-SC16-08 Admission ticket

**Status:** ✅ specified

## Purpose

A ticket of the shared ticketing model
([E-F5-12 Event ticket](../../../02-functional/f05-social-media/data/e-f05-12-event-ticket.md)), with what venues add:
the seat and the scan's time and gate.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| order, barcode, seat | records | yes | unique barcode | - | O-88, 4471…, B12 | no | no |
| scanned | time, gate | no | BR-SC16-04 | - | 20:12, B | no | no |

## Relations

Its table is [`marketing.event_ticket`](../../../03-technical/data-model/tables/marketing.md#marketingevent_ticket).

- **Refers to:** [E-F5-18 Contact](../../../02-functional/f05-social-media/data/e-f05-18-contact.md) (optional),
  [E-F5-11 Ticket type and seat map](../../../02-functional/f05-social-media/data/e-f05-11-ticket-type-and-seat-map.md)
  (optional), [E-F6-04 Order](../../../02-functional/f06-customers-and-sales/data/e-f06-04-order.md) (optional)
- **Referred to by:** [E-SC16-19 Cashless account](e-sc16-19-cashless-account.md),
  [E-SC18-14 Tournament](../../sc18-sports-and-fitness/data/e-sc18-14-tournament.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Sent : UC-SC16-05
  Sent --> Paid : UC-SC16-05
```

## Indexes and search

By number, date, partner.

## Retention

Kept for the period of its kind of record in the country pack (D293), or else its kind's default in the
[retention schedule](../../../05-non-functional/data-retention.md).

## Audit

Every change.

## Import and export

CSV, FEC where relevant.

## Used by

- [UC-SC16-05](../use-cases/02-ticketing/uc-sc16-05-sell-tickets-with-seat-maps-and-price-categories.md)
- [UC-SC16-06](../use-cases/02-ticketing/uc-sc16-06-control-access-by-scanning.md)
- [UC-SC16-07](../use-cases/02-ticketing/uc-sc16-07-run-the-box-office-on-the-day.md)

## Open questions

None.

---

⬅️ [E-SC16-07 Ticket order](e-sc16-07-ticket-order.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC16-09 Accreditation](e-sc16-09-accreditation.md)
