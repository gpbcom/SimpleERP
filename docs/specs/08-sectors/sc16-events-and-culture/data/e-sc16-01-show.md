🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🎭 [SC16 Events and culture](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC16-01 Show

# 🗃️ E-SC16-01 Show

**Status:** ✅ specified

## Purpose

An event as the venue plans it, with venue, capacity and budget; its sessions and ticket types are the shared
[E-F5-07 Registration event](../../../02-functional/f05-social-media/data/e-f05-07-registration-event.md) and
[E-F5-11 Ticket type and seat map](../../../02-functional/f05-social-media/data/e-f05-11-ticket-type-and-seat-map.md).

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| name, dates, venue | records | yes | - | - | Jazz Night, 12 Dec, Hall A | no | no |
| capacity, state | number, state | yes | BR-SC16-03 | - | 800, on sale | no | no |

## Relations

Its table is [`sc16.live_show`](../../../03-technical/data-model/tables/sc16.md#sc16live_show).

- **Refers to:**
  [E-F5-07 Registration event](../../../02-functional/f05-social-media/data/e-f05-07-registration-event.md) (optional)
- **Referred to by:** [E-SC16-04 Artist contract](e-sc16-04-artist-contract.md),
  [E-SC16-17 Attendee message](e-sc16-17-attendee-message.md),
  [E-SC16-19 Cashless account](e-sc16-19-cashless-account.md), [E-SC16-02 Event budget](e-sc16-02-event-budget.md),
  [E-SC16-06 Performer declaration](e-sc16-06-performer-declaration.md),
  [E-SC16-14 Safety file](e-sc16-14-safety-file.md), [E-SC16-15 Show declaration](e-sc16-15-show-declaration.md),
  [E-SC16-07 Ticket order](e-sc16-07-ticket-order.md), [E-SC16-18 Ticket refund](e-sc16-18-ticket-refund.md),
  [E-SC16-21 Tour date](e-sc16-21-tour-date.md)

## Lifecycle

```mermaid
stateDiagram-v2
  state "On sale" as OnSale
  [*] --> Planned : the producer creates it with its budget, UC-SC16-01
  Planned --> Approved : the owner approves the budget, UC-SC16-01
  Approved --> OnSale : the tickets are sold, BR-SC16-03
  Approved --> Held : it takes place without a sale, UC-SC16-01
  OnSale --> Held : it takes place, BR-SC16-03
  Planned --> Cancelled : UC-SC16-01
  Approved --> Cancelled : UC-SC16-01
  OnSale --> Cancelled : UC-SC16-01
```

Paid and held seats are states of the tickets, not of the show (BR-SC16-03).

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

- [UC-SC16-01](../use-cases/01-plan-and-book/uc-sc16-01-plan-an-event-and-its-budget.md)
- [UC-SC16-18](../use-cases/05-declarations-and-reports/uc-sc16-18-report-after-the-event.md)
- [UC-SC16-20](../use-cases/05-declarations-and-reports/uc-sc16-20-ask-the-assistant.md)

## Open questions

None.

---

⬆️ [Up](README.md) · ➡️ [E-SC16-02 Event budget](e-sc16-02-event-budget.md)
