🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🎓 [SC12 Education and training](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC12-15 Class

# 🗃️ E-SC12-15 Class

**Status:** ✅ specified

## Purpose

A school class.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| name, year, teachers | records | yes | - | - | 6e B, 2026, 9 | no | no |

## Relations

Its table is [`sc12.school_class`](../../../03-technical/data-model/tables/sc12.md#sc12school_class).

- **Refers to:** [E-F9-01 Employee record](../../../02-functional/f09-hr-and-projects/data/e-f09-01-employee-record.md)
  (optional)
- **Lists it holds:** teacher
- **Referred to by:** [E-SC12-14 Student](e-sc12-14-student.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : UC-SC12-16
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

- [UC-SC12-16](../use-cases/05-private-school/uc-sc12-16-organise-classes-and-timetables.md)

## Open questions

None.

---

⬅️ [E-SC12-14 Student](e-sc12-14-student.md) · ⬆️ [Up](README.md) · ➡️ [E-SC12-16 Grade](e-sc12-16-grade.md)
