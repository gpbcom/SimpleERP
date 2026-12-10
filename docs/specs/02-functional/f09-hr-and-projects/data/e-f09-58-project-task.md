🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 👥 [F9 HR and projects](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-F9-58 Project task

# 🗃️ E-F9-58 Project task

**Status:** ✅ specified

## Purpose

One piece of work of a project, or one task that no project holds, such as a prepared LinkedIn message to send. Taken
out of E-F9-18, which keeps the project
([D599](../../../06-decisions/foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md), point 7).

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| project | link to [E-F9-18 Project](e-f09-18-project-and-task.md) | yes, except for a task an outreach sequence creates | an existing project the user may see | - | Villeurbanne, 40 flats | no | yes |
| title | text | yes | up to 200 characters | - | Wiring, floor 2 | no | yes |
| step | link to [E-F9-57 Project step](e-f09-57-project-step.md) | yes | a step of the task's project; for a task with no project, one of the four steps kept for it | the project's first open step | In progress | no | yes |
| assignees | list of user | no | each a user of the company; up to 20 | the user who creates it | Marc Durand, Léa Moreau | yes | no |
| dependencies | list of task of E-F9-58 | no | tasks of the same project; never a loop, direct or through others; refused on save | - | Wiring, floor 1 | no | no |
| planned start | date | no | - | - | 2026-11-16 | no | no |
| due | date | no | not before the planned start | - | 2026-11-27 | no | no |
| estimated hours | number | no | above 0, in hours | - | 16 | no | no |
| parent task | link to a task of E-F9-58 | no | a task of the same project; never itself nor one of its own sub-tasks | - | Electrics | no | no |
| worksheet | form, signature | no | for field tasks; [E-F9-37 Field worksheet](e-f09-37-field-worksheet.md) | - | Boiler check | maybe | no |

### Task created by an outreach sequence

In prepared mode, each LinkedIn message an outreach sequence must send waits as a task in the task list of the HR user
who owns the sequence, outside any project, and the task carries Send
([D570](../../../06-decisions/f09-hr-and-projects/d570-linkedin-sending-prepared-by-default.md),
[UC-F9-41](../use-cases/02-recruit/uc-f09-41-run-a-linkedin-outreach-sequence.md)). It has no project, its title says
what
to send, and its assignee, its due date and its step are set as below. These fields were on E-F9-18 and moved here.

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| prepared outreach message | outreach message (E-F9-47) | for a task an outreach sequence creates | one prepared message per task; the task shows its text and Send, which sends it through Unipile within the account's limits (BR-F9-41) | - | Follow-up 1 to Julien R., site manager | yes | no |
| assignee | user | for a task an outreach sequence creates | the HR user who owns the sequence, or the one who took it over; it is the task's only assignee | the sequence's owner | Claire P. | yes | no |
| due, expires at | date and time | for a task an outreach sequence creates | the message's prepared at and expires at, 7 days later (D570) | - | 2026-11-10 09:30, 2026-11-17 09:30 | no | no |
| outcome | sent, expired, cancelled | once the task is closed | as the message's status | - | sent | no | no |

## Relations

Its table is [`projects.project_task`](../../../03-technical/data-model/tables/projects.md#projectsproject_task).

```mermaid
erDiagram
  PROJECT ||--o{ PROJECT_TASK : "has"
  PROJECT_STEP ||--o{ PROJECT_TASK : "holds"
  PROJECT_TASK ||--o{ PROJECT_TASK : "is the parent of"
  PROJECT_TASK }o--o{ PROJECT_TASK : "depends on"
  PROJECT_TASK ||--o{ TIMESHEET_LINE : "takes"
```

- [E-F9-18 Project](e-f09-18-project-and-task.md)
- [E-F9-57 Project step](e-f09-57-project-step.md)
- [E-F9-17 Timesheet line](e-f09-17-timesheet-line.md): the hours worked on the task
- [E-F9-37 Field worksheet](e-f09-37-field-worksheet.md)
- [E-F9-47 Outreach message](e-f09-47-outreach-message.md): for a task an outreach sequence creates

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Open : a user creates the task in the project's first open step, UC-F9-17
  [*] --> Open : an outreach message is prepared, D570, UC-F9-41
  Open --> Open : a user moves it to another open step, UC-F9-17
  Open --> Closed : a user moves it to a step that counts as done, UC-F9-17
  Open --> Closed : the message is sent, expired or cancelled, D570
  Closed --> Open : a user moves it back to an open step, UC-F9-17
```

A task is Open while its step counts as open and Closed while it counts as done
([BR-F9-48](../business-rules/br-f09-48-a-project-has-its-own-steps-each-open-or-done.md)); the step's name is what
people see. A task an outreach sequence creates starts in To do, outside any project, and closes in Done with its
outcome: sent on HR's click, expired after 7 days, or cancelled by a reply, a refusal or day 60
([BR-F9-37](../business-rules/br-f09-37-outreach-stops-at-a-reply-a-refusal-or-day-60.md)).

## Indexes and search

By project, step, assignee, due date and title; filter "overdue" (due before today and Open) and "blocked".

## Retention

Kept for the period of its kind of record in the France country pack, not the accounting one. See
[CR-FR-047 HR records retention](../../../10-country-packs/france/labour/cr-fr-047-hr-records-retention.md). A task an
outreach sequence creates is erased with its message and its prospect
([BR-F9-39](../business-rules/br-f09-39-prospects-kept-only-as-long-as-needed.md)).

## Audit

Every change.

## Import and export

CSV; import of tasks into a project, each with its step by name.

## Used by

- [UC-F9-17 Manage projects and tasks](../use-cases/06-plan-and-deliver-work/uc-f09-17-manage-projects-and-tasks.md)
- [UC-F9-18 Run field service](../use-cases/06-plan-and-deliver-work/uc-f09-18-run-field-service.md)
- [UC-F9-29 Plan capacity across
  projects](../use-cases/11-capacity-rounds-and-partners/uc-f09-29-plan-capacity-across-projects.md)
- [UC-F9-31 Follow a project as a
  customer](../use-cases/11-capacity-rounds-and-partners/uc-f09-31-follow-a-project-as-a-customer.md)
- [UC-F9-32 Work with subcontractors and freelancers on
  projects](../use-cases/11-capacity-rounds-and-partners/uc-f09-32-work-with-subcontractors-and-freelancers-on-projects.md)
- [UC-F9-41 Run a LinkedIn outreach sequence](../use-cases/02-recruit/uc-f09-41-run-a-linkedin-outreach-sequence.md)
- [UC-F9-42 Turn a positive reply into an
  applicant](../use-cases/02-recruit/uc-f09-42-turn-a-positive-reply-into-an-applicant.md)
- [UC-F9-49 Set the steps of a project's
  tasks](../use-cases/15-work-location-headcount-and-learning/uc-f09-49-set-the-steps-of-a-projects-tasks.md)

## Open questions

None.

---

⬅️ [E-F9-57 Project step](e-f09-57-project-step.md) · ⬆️ [Up](README.md)
