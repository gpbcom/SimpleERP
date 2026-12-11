🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [Tables by service](README.md) › 📐 Projects

# 📐 Projects

**Status:** ✅ specified

Projects, tasks and their resources. Schema `projects`. How to read the columns:
[Tables by service](README.md#how-to-read-a-page).

## Entities

| Entity | Table | Kind | Database | Part of | Refers to | Note |
|---|---|---|---|---|---|---|
| [E-F9-17 Timesheet line](../../../02-functional/f09-hr-and-projects/data/e-f09-17-timesheet-line.md) | `timesheet_line` | record | company | - | `hr.employee`, `project`, `project_task` | Not a line of one parent entity page: has its own states up to billed; carries the day worked |
| [E-F9-18 Project](../../../02-functional/f09-hr-and-projects/data/e-f09-18-project-and-task.md) | `project` | record | company | - | `identity.user_account` | The project alone: its tasks and steps are child tables below, no longer child rows of one table |
| [E-F9-57 Project step](../../../02-functional/f09-hr-and-projects/data/e-f09-57-project-step.md) | `project_step` | line | company | `project` | - | Ordered, deleted with its project. Four steps with no project belong to tasks outside any project (D599) |
| [E-F9-58 Project task](../../../02-functional/f09-hr-and-projects/data/e-f09-58-project-task.md) | `project_task` | record | company | - | `project`, `project_step`, `project_task`, `identity.user_account` | Parent task and dependencies point to `project_task`; no project for a task an outreach sequence creates, and the message points to its task; assignees are child rows |
| [E-F9-25 Resource allocation](../../../02-functional/f09-hr-and-projects/data/e-f09-25-resource-allocation.md) | `resource_allocation` | record | company | - | `hr.employee`, `project` | - |
| [E-F9-27 Subcontractor assignment](../../../02-functional/f09-hr-and-projects/data/e-f09-27-subcontractor-assignment.md) | `subcontractor_assignment` | record | company | - | `project`, `purchasing.supplier` | - |
| [E-F9-37 Field worksheet](../../../02-functional/f09-hr-and-projects/data/e-f09-37-field-worksheet.md) | `field_worksheet` | document | company | - | `project`, `hr.employee`, `sales.customer`, `sales.invoice`, `stock.item` | Frozen once the customer signs |
| [E-F9-51 Change request](../../../02-functional/f09-hr-and-projects/data/e-f09-51-change-request.md) | `change_request` | record | company | - | `project`, `sales.customer` | - |

---

⬅️ [Till](pos.md) · ⬆️ [Up](README.md) · ➡️ [Purchasing](purchasing.md)
