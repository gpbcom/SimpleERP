🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🤲 [SC08 Non-profit association](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC08-10 Mission

# 🗃️ E-SC08-10 Mission

**Status:** ✅ specified

## Purpose

A volunteer mission.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| title, date, places | records | yes | - | - | Food drive, 5 Dec, 12 | no | no |
| volunteers | list | no | - | - | 9 | yes | no |

## Relations

Its table is [`sc08.mission`](../../../03-technical/data-model/tables/sc08.md#sc08mission).

- **Refers to:** [E-F5-18 Contact](../../../02-functional/f05-social-media/data/e-f05-18-contact.md) (optional)
- **Lists it holds:** volunteer
- **Referred to by:** [E-SC08-11 Volunteer hours](e-sc08-11-volunteer-hours.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : UC-SC08-10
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

- [UC-SC08-10](../use-cases/04-volunteers/uc-sc08-10-recruit-and-register-volunteers-for-missions.md)

## Open questions

None.

---

⬅️ [E-SC08-09 Grant report](e-sc08-09-grant-report.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC08-11 Volunteer hours](e-sc08-11-volunteer-hours.md)
