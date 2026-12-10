🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 👥 [F9 HR and projects](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-F9-18 Project

# 🗃️ E-F9-18 Project

**Status:** ✅ specified

## Purpose

A project: its manager, its steps, its milestones and its budget. Its file keeps the name `e-f09-18-project-and-task.md`
so that no link breaks, but since the owner's interview of 2026-12-10
([D599](../../../06-decisions/foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md), point 7) the entity is
the project alone: its tasks are [E-F9-58 Project task](e-f09-58-project-task.md), and the steps they go through are
[E-F9-57 Project step](e-f09-57-project-step.md).

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| name | text | yes | up to 120 characters | - | Villeurbanne, 40 flats | no | yes |
| manager | user | yes | a user of the company; sets the project's steps ([UC-F9-49](../use-cases/15-work-location-headcount-and-learning/uc-f09-49-set-the-steps-of-a-projects-tasks.md)) | the user who creates it | Marc Durand | yes | no |
| steps | ordered list of E-F9-57 | yes | at least 1 step that counts as open and 1 that counts as done | To do, In progress, Blocked, Done | To do, In progress, Blocked, Done | no | no |
| tasks | list of E-F9-58 | no | the tasks of the project, with no dependency loop | - | Wiring, floor 2 | no | yes |
| milestones | list | no | - | - | Electrics done | no | no |
| budget | money | no | - | - | 120,000 | no | no |
| state | choice | yes | new, planned, active, delivered, done; the lifecycle below | new | active | no | no |

## Relations

Its table is [`projects.project`](../../../03-technical/data-model/tables/projects.md#projectsproject).

```mermaid
erDiagram
  PROJECT ||--|{ PROJECT_STEP : "has"
  PROJECT ||--o{ PROJECT_TASK : "has"
  PROJECT ||--o{ TIMESHEET_LINE : "is worked on in"
```

- [E-F9-57 Project step](e-f09-57-project-step.md)
- [E-F9-58 Project task](e-f09-58-project-task.md)
- [E-F9-17 Timesheet line](e-f09-17-timesheet-line.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> New : UC-F9-29
  New --> Planned : UC-F9-18
  Planned --> Active : UC-F9-31
  Active --> Delivered : UC-F9-17
  Delivered --> Done : UC-F9-17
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

- [UC-F9-17](../use-cases/06-plan-and-deliver-work/uc-f09-17-manage-projects-and-tasks.md)
- [UC-F9-18](../use-cases/06-plan-and-deliver-work/uc-f09-18-run-field-service.md)
- [UC-F9-29 Plan capacity across projects](../use-cases/11-capacity-rounds-and-partners/uc-f09-29-plan-capacity-across-projects.md)
- [UC-F9-31 Follow a project as a customer](../use-cases/11-capacity-rounds-and-partners/uc-f09-31-follow-a-project-as-a-customer.md)
- [UC-F9-32 Work with subcontractors and freelancers on projects](../use-cases/11-capacity-rounds-and-partners/uc-f09-32-work-with-subcontractors-and-freelancers-on-projects.md)
- [UC-F9-49 Set the steps of a project's
  tasks](../use-cases/15-work-location-headcount-and-learning/uc-f09-49-set-the-steps-of-a-projects-tasks.md)

## Open questions

None.

---

⬅️ [E-F9-17 Timesheet line](e-f09-17-timesheet-line.md) · ⬆️ [Up](README.md) ·
➡️ [E-F9-19 Contract template](e-f09-19-contract-template.md)
