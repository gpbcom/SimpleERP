🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 👥 [F9 HR and projects](../README.md) ›
📏 [Business rules](README.md) › 📏 BR-F9-48 A project has its own steps, each open or done

# 📏 BR-F9-48 A project has its own steps, each open or done

**Status:** ✅ specified

## Statement

Each project has its own steps for its tasks, starting with To do, In progress, Blocked and Done; the project's manager
renames, adds and orders them; each step counts as open or as done, whatever its name; and a step that still holds tasks
is removed only after the manager chooses where to move them.

## Why

Teams work in different ways, so each project names its own steps. Reports across projects stay comparable because every
step counts as open or done, and no task is lost when a step goes. The owner's answer: "Every project starts with To do,
In progress, Blocked, Done. Its manager can rename, add and order steps. Each step counts as open or done, so reports
stay comparable" ([D599](../../../06-decisions/foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md), point
7).

## Examples

| Case | Result |
|---|---|
| A new project | Four steps: To do (open), In progress (open), Blocked (open), Done (done) |
| The manager adds "In review" and sets it as open | Tasks in it count in the open totals of every report |
| The manager adds "Delivered" and sets it as done | Tasks in it count as done, and the task closes |
| The manager removes "Blocked" which holds 3 tasks | SimpleERP asks where to move the 3 tasks; nothing is removed before the choice |
| The manager removes the only step that counts as done | Refused: one step that counts as done stays |
| A task is moved to a step that counts as done | The task is Closed, and its customer-visible progress moves |

## Applies to

- [UC-F9-49 Set the steps of a project's
  tasks](../use-cases/15-work-location-headcount-and-learning/uc-f09-49-set-the-steps-of-a-projects-tasks.md)
- [UC-F9-17 Manage projects and tasks](../use-cases/06-plan-and-deliver-work/uc-f09-17-manage-projects-and-tasks.md)
- [E-F9-57 Project step](../data/e-f09-57-project-step.md)
- [E-F9-58 Project task](../data/e-f09-58-project-task.md)

## Exceptions

A task that no project holds, such as a prepared LinkedIn message, uses the four starting steps, which no one edits.

## Configurable

Yes: the manager sets the names, the order and whether each step counts as open or done, for one project. A project
template carries its steps to the projects made from it.

## Open questions

None.

---

⬅️ [BR-F9-47 HR lists start with the country pack and hide used values](br-f09-47-hr-lists-start-with-the-country-pack-and-hide-used-values.md) ·
⬆️ [Up](README.md)
