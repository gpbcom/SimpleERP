🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 👥 [F9 HR and projects](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-F9-17 Timesheet line

# 🗃️ E-F9-17 Timesheet line

**Status:** ✅ specified

## Purpose

Time spent on a task on a given day.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| employee | employee | yes | - | - | Paul Martin | no | no |
| day | date | yes | the day worked; not in the future; in a period no validated timesheet has locked, BR-F9-10 | today | 2026-11-12 | no | no |
| project | link to [E-F9-18 Project](e-f09-18-project-and-task.md) | yes | a project the employee may log time on | - | Villeurbanne, 40 flats | no | no |
| task | link to [E-F9-58 Project task](e-f09-58-project-task.md) | yes | a task of the chosen project | - | Wiring, floor 2 | no | no |
| hours | number | yes | above 0, in hours; the employee's lines of one day total at most 24 | - | 7.5 | no | no |
| state | draft, submitted, validated, billed | yes | BR-F9-10 | draft | validated | no | no |

## Relations

Its table is [`projects.timesheet_line`](../../../03-technical/data-model/tables/projects.md#projectstimesheet_line).

```mermaid
erDiagram
  EMPLOYEE_RECORD ||--o{ TIMESHEET_LINE : "logs"
  PROJECT ||--o{ TIMESHEET_LINE : "is worked on in"
  PROJECT_TASK ||--o{ TIMESHEET_LINE : "takes"
```

- [E-F9-01 Employee record](e-f09-01-employee-record.md)
- [E-F9-18 Project](e-f09-18-project-and-task.md)
- [E-F9-58 Project task](e-f09-58-project-task.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Draft : BR-F9-10
  Draft --> Submitted : UC-F9-16
  Submitted --> Validated : UC-F9-16
  Validated --> Billed : UC-F9-16
```

## Indexes and search

By number, date, partner.

## Retention

Kept for the period of its kind of record in the France country pack, not the accounting one. See
[CR-FR-047 HR records retention](../../../10-country-packs/france/labour/cr-fr-047-hr-records-retention.md).

## Audit

Every change.

## Import and export

CSV, FEC where relevant.

## Used by

- [UC-F9-16](../use-cases/03-time/uc-f09-16-record-and-validate-timesheets.md)

## Open questions

None.

---

⬅️ [E-F9-16 Shift](e-f09-16-shift.md) · ⬆️ [Up](README.md) ·
➡️ [E-F9-18 Project](e-f09-18-project-and-task.md)
