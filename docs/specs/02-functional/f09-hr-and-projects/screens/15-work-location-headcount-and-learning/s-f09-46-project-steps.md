🏠 [Specs](../../../../README.md) › 🧩 [Functional capabilities](../../../README.md) ›
👥 [F9 HR and projects](../../README.md) › 🖥️ [Screens](../README.md) › 🖥️ [Screens: FL-F9-15](README.md) ›
🖥️ S-F9-46 Project steps

# 🖥️ S-F9-46 Project steps

**Status:** ✅ specified

## Personas

- [U02 Manager](../../../../01-users/personas/u02-manager.md): sets the steps of the projects they manage.
- [U24 Engagement manager](../../../../01-users/personas/u24-engagement-manager.md): sets the steps of a customer
  project.

## Purpose

Set the steps of a project's tasks: rename, add and order them, say whether each counts as open or as done, and move the
tasks of a step that goes
([BR-F9-48](../../business-rules/br-f09-48-a-project-has-its-own-steps-each-open-or-done.md)).

## Entry points

HR and projects › a project › Steps; the "Edit steps" button of the project's board; the AI assistant
([BR-F3-34](../../../f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md)).

## Wireframe

```text
+---------------------------------------------------------------------------------------------+
| Villeurbanne, 40 flats  ›  Steps                                            [+ Add a step]  |
| ------------------------------------------------------------------------------------------- |
|  ::  STEP            COUNTS AS    TASKS                                                     |
|  ::  To do           Open         12                                       [Rename] [Remove]|
|  ::  In progress     Open         7                                        [Rename] [Remove]|
|  ::  Blocked         Open         3                                        [Rename] [Remove]|
|  ::  Done            Done         25                                       [Rename] [Remove]|
|                                                                      [Cancel]  [Save]       |
| Remove "Blocked": 3 tasks are in it. Move them to [To do v]   [Move and remove]             |
+---------------------------------------------------------------------------------------------+
```

Example images of the empty, loading, read-only and offline states, drawn in the image round
([D120](../../../../06-decisions/ux/d120-png-mockups.md)): `s-f09-46-project-steps-empty-desktop-{light,dark}.png`,
`s-f09-46-project-steps-loading-desktop-{light,dark}.png`, `s-f09-46-project-steps-offline-desktop-{light,dark}.png`,
`s-f09-46-project-steps-read-only-desktop-{light,dark}.png`.

**Example images** (drawn in the image round, light and dark, D120):

| Shows | Device | Light | Dark |
|---|---|---|---|
| Empty | desktop | ![Empty, light](../../images/states/s-f09-46-project-steps-empty-desktop-light.png) | ![Empty, dark](../../images/states/s-f09-46-project-steps-empty-desktop-dark.png) |
| Loading | desktop | ![Loading, light](../../images/states/s-f09-46-project-steps-loading-desktop-light.png) | ![Loading, dark](../../images/states/s-f09-46-project-steps-loading-desktop-dark.png) |
| Read-only | desktop | ![Read-only, light](../../images/states/s-f09-46-project-steps-read-only-desktop-light.png) | ![Read-only, dark](../../images/states/s-f09-46-project-steps-read-only-desktop-dark.png) |
| Offline | desktop | ![Offline, light](../../images/states/s-f09-46-project-steps-offline-desktop-light.png) | ![Offline, dark](../../images/states/s-f09-46-project-steps-offline-desktop-dark.png) |

## Fields and columns

| Label | Data | Format | Editable | Required |
|---|---|---|---|---|
| Step | E-F9-57 name | text | yes | yes |
| Order | E-F9-57 order | handle to drag | yes | yes |
| Counts as | E-F9-57 counts as | choice: Open, Done | yes | yes |
| Tasks | number of E-F9-58 tasks in the step | number | no | no |

## Actions

| Action | Where | Who may use it | Result |
|---|---|---|---|
| Add a step | header | the project's manager | a new step, after the last one (UC-F9-49) |
| Rename | row | the project's manager | the step takes the new name |
| Reorder | row handle | the project's manager | the steps take the new order |
| Remove | row | the project's manager | asks where to move its tasks, then removes the step |
| Save | footer | the project's manager | the board, list and Gantt use the new steps |

## States

- Normal: the project's steps in order, with what each counts as and how many tasks it holds.
- Empty: not reachable: a project always has at least two steps.
- Loading: skeleton rows in place of the list ([C-03](../../../../04-ux/design-system/components/c-03-data-table.md));
  actions are disabled until it has loaded.
- Error: the error message pattern ([D122](../../../../06-decisions/ux/d122-error-message-standard.md)); a duplicate
  name, or a project left with no open step or no done step, is refused with the reason.
- Read-only: a team member who is not the manager, or a customer: the steps are shown with no action.
- Offline: Not available offline: a back-office screen on live, shared data
  ([D38](../../../../06-decisions/ux/d38-offline-field-tasks.md)). The app shows that it is offline and reloads the
  screen when the network is back.

Shown entities (VD-15): [E-F9-57 Project step](../../data/e-f09-57-project-step.md),
[E-F9-58 Project task](../../data/e-f09-58-project-task.md).

Entity states shown (VD-15):

| Entity | State | What changes | Personas | Images |
|---|---|---|---|---|
| E-F9-57 Project step | Active | Badge "Active"; a new record starts here, with the project's four steps; next: removed after its tasks are moved (UC-F9-49); fields editable within the role | U02, U24 | `u02-manager/s-f09-46-project-steps-e-f09-57-project-step-active-{desktop,phone}-{light,dark}.png`; `u24-engagement-manager/s-f09-46-project-steps-e-f09-57-project-step-active-{desktop,phone}-{light,dark}.png` |
| E-F9-58 Project task | Open | Badge "Open"; its step counts as open; next: Closed when moved to a step that counts as done (UC-F9-17); the tasks of a removed step are moved by the manager (UC-F9-49) | U02, U24 | `u02-manager/s-f09-46-project-steps-e-f09-58-project-task-open-{desktop,phone}-{light,dark}.png`; `u24-engagement-manager/s-f09-46-project-steps-e-f09-58-project-task-open-{desktop,phone}-{light,dark}.png` |
| E-F9-58 Project task | Closed | Badge "Closed"; its step counts as done; next: Open when moved back (UC-F9-17) | U02, U24 | `u02-manager/s-f09-46-project-steps-e-f09-58-project-task-closed-{desktop,phone}-{light,dark}.png`; `u24-engagement-manager/s-f09-46-project-steps-e-f09-58-project-task-closed-{desktop,phone}-{light,dark}.png` |

State images: each name is a file under the capability's `images/states/` folder, one per persona, device and theme; the
image round draws them.

## Responsive behaviour

On a phone the steps are a list with the counts; renaming and reordering are on a desktop.

## Accessibility

What a step counts as is a word, not only a colour; reordering has keyboard buttons (move up, move down) beside the drag
handle.

## Components

- [C-02 Form field](../../../../04-ux/design-system/components/c-02-form-field.md)
- [C-03 Data table](../../../../04-ux/design-system/components/c-03-data-table.md)
- [C-01 Button](../../../../04-ux/design-system/components/c-01-button.md)

## Shown in

- [FL-F9-15 Work location, headcount, careers and
  learning](../../flows/fl-f09-15-work-location-headcount-and-learning.md)

## Open questions

None.

---

⬅️ [S-F9-45 HR settings](s-f09-45-hr-settings.md) · ⬆️ [Up](README.md) ·
➡️ [S-F9-L01 Employee records](../00-lists/s-f09-l01-employee-records.md)
