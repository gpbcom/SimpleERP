🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 🔌 [F24 Integrations hub](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-F24-05 Calendar link

# 🗃️ E-F24-05 Calendar link

**Status:** ✅ specified

## Purpose

A synchronised calendar or address book.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| user, calendar, direction | records | yes | - | - | PM, work, both | yes | no |

## Relations

Its table is [`meetings.calendar_sync`](../../../03-technical/data-model/tables/meetings.md#meetingscalendar_sync).

- **Refers to:** [E-F1-03 User](../../f01-administration/data/e-f01-03-user.md),
  [E-F3-07 Personal connection](../../f03-assistant/data/e-f03-07-personal-connection.md) (optional)
- **Referred to by:** [E-F4-26 Employee calendar](../../f04-meetings/data/e-f04-26-employee-calendar.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : UC-F24-05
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

- [UC-F24-05](../use-cases/02-office-suites/uc-f24-05-sync-mail-calendars-and-contacts.md)
- [UC-F24-25 Connect my own calendar and mail on the phone](../use-cases/07-employees-and-their-tools/uc-f24-25-connect-my-own-calendar-and-mail-on-the-phone.md)

## Open questions

None.

---

⬅️ [E-F24-04 Linked document](e-f24-04-linked-document.md) · ⬆️ [Up](README.md) ·
➡️ [E-F24-06 Sync job](e-f24-06-sync-job.md)
