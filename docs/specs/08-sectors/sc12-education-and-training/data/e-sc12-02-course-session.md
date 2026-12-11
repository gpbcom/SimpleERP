🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🎓 [SC12 Education and training](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC12-02 Course session

# 🗃️ E-SC12-02 Course session

**Status:** ✅ specified

## Purpose

A dated delivery of a course.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| course, dates, place | records | yes | - | - | Excel advanced, 3-4 Dec, Lyon | no | no |
| trainer, room, places | records | yes | BR-SC12-09 | - | U39, room 2, 10 | no | no |

## Relations

Its table is [`sc12.course_session`](../../../03-technical/data-model/tables/sc12.md#sc12course_session).

- **Refers to:** [E-SC12-01 Course](e-sc12-01-course.md), [E-SC12-11 Trainer profile](e-sc12-11-trainer-profile.md),
  [E-F2-17 Bookable resource setting](../../../02-functional/f02-no-code-configuration/data/e-f02-17-bookable-resource-setting.md)
  (optional)
- **Referred to by:** [E-SC12-06 Attendance sheet](e-sc12-06-attendance-sheet.md),
  [E-SC12-03 Enrolment](e-sc12-03-enrolment.md), [E-SC12-12 Quality evidence](e-sc12-12-quality-evidence.md),
  [E-SC12-04 Training agreement](e-sc12-04-training-agreement.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Planned : UC-SC12-02
  Planned --> Open : UC-SC12-02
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

- [UC-SC12-02](../use-cases/01-offer-and-sessions/uc-sc12-02-plan-sessions-with-trainers-and-rooms.md)
- [UC-SC12-16](../use-cases/05-private-school/uc-sc12-16-organise-classes-and-timetables.md)
- [UC-SC12-20](../use-cases/03-deliver-and-assess/uc-sc12-20-ask-the-assistant.md)

## Open questions

None.

---

⬅️ [E-SC12-01 Course](e-sc12-01-course.md) · ⬆️ [Up](README.md) · ➡️ [E-SC12-03 Enrolment](e-sc12-03-enrolment.md)
