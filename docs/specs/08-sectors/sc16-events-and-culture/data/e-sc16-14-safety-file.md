🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🎭 [SC16 Events and culture](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC16-14 Safety file

# 🗃️ E-SC16-14 Safety file

**Status:** ✅ specified

## Purpose

The safety file and checks.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| venue or event, checks, state | records | yes | BR-SC16-09 | - | Hall A, 2026 check, OK | no | no |

## Relations

Its table is [`sc16.safety_file`](../../../03-technical/data-model/tables/sc16.md#sc16safety_file).

- **Refers to:** [E-SC16-01 Show](e-sc16-01-show.md) (optional), [E-SC16-03 Venue room](e-sc16-03-venue-room.md)
  (optional)
- **Lists it holds:** check

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Open : UC-SC16-13
  Open --> Complete : every check is recorded and the event may open, UC-SC16-13
  Open --> Overdue : a periodic check is late, UC-SC16-13
  Overdue --> Complete : UC-SC16-13
  Open --> Blocked : the opening is refused, UC-SC16-13
  Overdue --> Blocked : the opening is refused, UC-SC16-13
  Blocked --> Complete : UC-SC16-13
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

- [UC-SC16-13](../use-cases/04-on-site/uc-sc16-13-keep-the-safety-file-and-register.md)

## Open questions

None.

---

⬅️ [E-SC16-13 Event till](e-sc16-13-event-till.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC16-15 Show declaration](e-sc16-15-show-declaration.md)
