🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 👥 [F9 HR and projects](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-F9-57 Project step

# 🗃️ E-F9-57 Project step

**Status:** ✅ specified

## Purpose

A step a project's tasks go through, such as To do or Blocked. Each project has its own steps, which its manager
renames, adds and orders, and each step counts as open or as done so that reports stay comparable
([D599](../../../06-decisions/foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md), point 7;
[UC-F9-49](../use-cases/15-work-location-headcount-and-learning/uc-f09-49-set-the-steps-of-a-projects-tasks.md)).

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| project | link to [E-F9-18 Project](e-f09-18-project-and-task.md) | yes, except for the four steps of tasks outside any project | an existing project; those four steps are kept by SimpleERP and no one edits them | - | Villeurbanne, 40 flats | no | no |
| name | text | yes | up to 60 characters; unique within the project | - | Blocked | no | yes |
| order | number | yes | whole number from 1; each step of a project has its own place | after the last step | 3 | no | no |
| counts as | choice | yes | open, done; at least one step of each stays in the project | open | open | no | no |

## Relations

Its table is [`projects.project_step`](../../../03-technical/data-model/tables/projects.md#projectsproject_step).

```mermaid
erDiagram
  PROJECT ||--|{ PROJECT_STEP : "has"
  PROJECT_STEP ||--o{ PROJECT_TASK : "holds"
```

- [E-F9-18 Project](e-f09-18-project-and-task.md): the steps are deleted with their project
- [E-F9-58 Project task](e-f09-58-project-task.md): its `step` is a project step

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : a project starts with To do, In progress, Blocked and Done, or its manager adds one, UC-F9-49
  Active --> Active : the manager renames it, reorders it or changes whether it counts as open or done, UC-F9-49
  Active --> [*] : the manager removes it, after its tasks are moved to another step, UC-F9-49
```

A project starts with four steps: To do and In progress (open), Blocked (open) and Done (done). A step that still
holds tasks is never removed before they are moved
([BR-F9-48](../business-rules/br-f09-48-a-project-has-its-own-steps-each-open-or-done.md)).

## Indexes and search

By project and order; unique on project and name, and on project and order.

## Retention

Kept for the period of its kind of record in the France country pack, not the accounting one. See
[CR-FR-047 HR records retention](../../../10-country-packs/france/labour/cr-fr-047-hr-records-retention.md).

## Audit

Every change.

## Import and export

CSV export with the project's tasks; the steps of a project template are copied to each project made from it.

## Used by

- [UC-F9-49 Set the steps of a project's
  tasks](../use-cases/15-work-location-headcount-and-learning/uc-f09-49-set-the-steps-of-a-projects-tasks.md)
- [UC-F9-17 Manage projects and tasks](../use-cases/06-plan-and-deliver-work/uc-f09-17-manage-projects-and-tasks.md)

## Open questions

None.

---

⬅️ [E-F9-56 Recruitment stage](e-f09-56-recruitment-stage.md) · ⬆️ [Up](README.md) ·
➡️ [E-F9-58 Project task](e-f09-58-project-task.md)
