🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🎓 [SC12 Education and training](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC12-06 Attendance sheet

# 🗃️ E-SC12-06 Attendance sheet

**Status:** ✅ specified

## Purpose

Signatures per half-day.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| session, half-day | records | yes | BR-SC12-04 | - | S-41, 3 Dec am | no | no |
| signatures | list | yes | - | - | 9 of 10 | yes | no |

## Relations

Its table is [`sc12.attendance_sheet`](../../../03-technical/data-model/tables/sc12.md#sc12attendance_sheet).

- **Refers to:** [E-SC12-02 Course session](e-sc12-02-course-session.md), [E-SC12-03 Enrolment](e-sc12-03-enrolment.md)
  (optional)
- **Lists it holds:** signature

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Confirmed : UC-SC12-06
  Confirmed --> Complete : UC-SC12-06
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

- [UC-SC12-06](../use-cases/03-deliver-and-assess/uc-sc12-06-sign-attendance-per-half-day.md)
- [UC-SC12-20](../use-cases/03-deliver-and-assess/uc-sc12-20-ask-the-assistant.md)

## Open questions

None.

---

⬅️ [E-SC12-05 Training funding](e-sc12-05-training-funding.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC12-07 E-learning record](e-sc12-07-e-learning-record.md)
