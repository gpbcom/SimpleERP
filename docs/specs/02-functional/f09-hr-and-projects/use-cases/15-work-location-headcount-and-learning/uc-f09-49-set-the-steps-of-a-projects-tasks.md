🏠 [Specs](../../../../README.md) › 🧩 [Functional capabilities](../../../README.md) ›
👥 [F9 HR and projects](../../README.md) › 📝 [Use cases](../README.md) › 📝 [Use cases: FL-F9-15](README.md) ›
📝 UC-F9-49 Set the steps of a project's tasks

# 📝 UC-F9-49 Set the steps of a project's tasks

**Status:** ✅ specified

## Summary

The project's manager sets the steps its tasks go through. A project starts with To do, In progress, Blocked and Done,
and its manager renames, adds and orders steps and says whether each counts as open or as done. A step that still has
tasks asks where to move them before it is removed
([BR-F9-48](../../business-rules/br-f09-48-a-project-has-its-own-steps-each-open-or-done.md)).

## Personas

- [U02 Manager](../../../../01-users/personas/u02-manager.md), the manager of a project
- [U24 Engagement manager](../../../../01-users/personas/u24-engagement-manager.md), the manager of a customer project

## Goal

The project's tasks follow the way the team works, and the reports of every project stay comparable.

## Trigger

A project is created, or its team asks for another step.

## Frequency

At the start of a project, then when the team's way of working changes.

## Preconditions

- The project exists ([E-F9-18 Project](../../data/e-f09-18-project-and-task.md)).
- The user is the project's manager ([UC-F9-17](../06-plan-and-deliver-work/uc-f09-17-manage-projects-and-tasks.md)).

## Postconditions

- **Succeeded:** the project's steps are the ones the manager set, each open or done, and every task is in one of them.
- **Failed:** the steps stay as they were, and no task is lost.

## Main flow

1. The manager opens the project's steps
   ([S-F9-46](../../screens/15-work-location-headcount-and-learning/s-f09-46-project-steps.md)): To do, In progress,
   Blocked and Done, in that order, for a new project.
2. The manager renames a step, or adds one, for example "In review", with its place in the order.
3. For each step the manager says whether it counts as open or as done.
4. The manager drags the steps into the order the board shows.
5. The manager saves; the board, the list and the Gantt of the project use the new steps at once, and the reports count
   each step as open or done as set.

## Alternative flows

- 2a. The project comes from a template: it starts with the template's steps instead of the four.
- 5a. The manager changes a step from open to done: the tasks in it become Closed, and the people they are assigned
  to are told.

## Error flows

- 2e. Two steps share a name: refused, the name is shown.
- 3e. No step would count as done, or none as open: refused, one of each stays.
- 5e. The manager removes a step that holds 3 tasks: SimpleERP asks where to move them and removes the step only after
  the choice; if the manager cancels, nothing changes.
- Any step: a service does not answer; the call is retried first
  ([BR-F3-32](../../../f03-assistant/business-rules/br-f03-32-retry-before-an-error.md)), then the message follows the
  error pattern ([D122](../../../../06-decisions/ux/d122-error-message-standard.md)) and the steps stay as they were.

## Business rules

- [BR-F9-48 A project has its own steps, each open or
  done](../../business-rules/br-f09-48-a-project-has-its-own-steps-each-open-or-done.md)

## Entities

- [E-F9-57 Project step](../../data/e-f09-57-project-step.md): created, renamed, ordered, set open or done, removed
- [E-F9-58 Project task](../../data/e-f09-58-project-task.md): moved to another step when its step is removed
- [E-F9-18 Project](../../data/e-f09-18-project-and-task.md): read

## Permissions

The project's manager sets the steps. The team members move their tasks between steps and cannot change the steps. A
customer who sees shared parts sees the names of the steps and never edits them.

## Notifications

- The assignees of a task, in the app: the task became Closed or Open again because its step changed meaning, or was
  moved to another step because its step was removed.

## Audit events

Each step created, renamed, ordered, set open or done, or removed, and each task moved because of it, with who and when.

## AI involvement

The AI assistant prepares the change for confirmation
([BR-F3-07](../../../f03-assistant/business-rules/br-f03-07-no-deletes-no-irreversible-acts.md)); it never removes a
step alone.

## API, MCP and A2A exposure

T5 operations on a project's steps with the caller's rights; the MCP tool of F9; no A2A skill.

## Screens

- [S-F9-46 Project steps](../../screens/15-work-location-headcount-and-learning/s-f09-46-project-steps.md)

## Flowchart

See [FL-F9-15 Work location, headcount, careers and
learning](../../flows/fl-f09-15-work-location-headcount-and-learning.md#flowchart).

## Sequence diagram

```mermaid
sequenceDiagram
  actor M as Project manager
  participant S as Project steps
  participant T as Tasks
  M->>S: Add In review, open, after In progress
  M->>S: Remove Blocked
  S-->>M: 3 tasks are in Blocked, move them where?
  M->>S: Move them to To do
  S->>T: 3 tasks go to To do
  S-->>M: Steps saved
```

## Acceptance criteria

1. **Given** a new project **when** its manager opens the steps **then** To do, In progress and Blocked count as open
   and Done counts as done.
2. **Given** a step "In review" set as open **when** a task is moved into it **then** the task stays Open and counts in
   the open totals.
3. **Given** a step "Blocked" holding 3 tasks **when** the manager removes it **then** SimpleERP asks where to move the
   3 tasks and removes nothing before the answer.
4. **Given** the only step that counts as done **when** the manager removes it **then** it is refused.
5. **Given** a step changed from open to done **when** it is saved **then** its tasks become Closed.

## Non-functional notes

None.

## Regulatory references

None.

## Related use cases

- [UC-F9-17 Manage projects and tasks](../06-plan-and-deliver-work/uc-f09-17-manage-projects-and-tasks.md)
- [UC-F9-31 Follow a project as a
  customer](../11-capacity-rounds-and-partners/uc-f09-31-follow-a-project-as-a-customer.md)
- [UC-F9-29 Plan capacity across
  projects](../11-capacity-rounds-and-partners/uc-f09-29-plan-capacity-across-projects.md)

## Open questions

None.

---

⬅️ [UC-F9-48 Manage the HR lists](uc-f09-48-manage-the-hr-lists.md) · ⬆️ [Up](README.md)
