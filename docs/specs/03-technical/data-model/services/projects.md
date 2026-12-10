🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [Tables by service](README.md) › 📐 Projects

# 📐 Projects

**Status:** ✅ specified

Projects, tasks and their resources. Schema `projects`. How to read the columns:
[Tables by service](README.md#how-to-read-a-page).

## Entities

| Entity | Table | Kind | Database | Part of | Refers to | Note |
|---|---|---|---|---|---|---|
| [E-F9-17 Timesheet line](../../../02-functional/f09-hr-and-projects/data/e-f09-17-timesheet-line.md) | `timesheet_line` | record | company | - | `hr.employee`, `project` | Not a line of one parent entity page: has its own states up to billed |
| [E-F9-18 Project and task](../../../02-functional/f09-hr-and-projects/data/e-f09-18-project-and-task.md) | `project` | record | company | - | - | Tasks are child rows; a task of an outreach sequence has no project |
| [E-F9-25 Resource allocation](../../../02-functional/f09-hr-and-projects/data/e-f09-25-resource-allocation.md) | `resource_allocation` | record | company | - | `hr.employee`, `project` | - |
| [E-F9-27 Subcontractor assignment](../../../02-functional/f09-hr-and-projects/data/e-f09-27-subcontractor-assignment.md) | `subcontractor_assignment` | record | company | - | `project`, `purchasing.supplier` | - |
| [E-F9-37 Field worksheet](../../../02-functional/f09-hr-and-projects/data/e-f09-37-field-worksheet.md) | `field_worksheet` | document | company | - | `project`, `hr.employee`, `sales.customer`, `sales.invoice`, `stock.item` | Frozen once the customer signs |
| [E-F9-51 Change request](../../../02-functional/f09-hr-and-projects/data/e-f09-51-change-request.md) | `change_request` | record | company | - | `project`, `sales.customer` | - |

---

⬅️ [Till](pos.md) · ⬆️ [Up](README.md) · ➡️ [Purchasing](purchasing.md)
