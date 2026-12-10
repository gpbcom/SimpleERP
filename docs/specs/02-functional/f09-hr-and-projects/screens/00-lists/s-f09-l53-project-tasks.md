🏠 [Specs](../../../../README.md) › 🧩 [Functional capabilities](../../../README.md) ›
👥 [F9 HR and projects](../../README.md) › 🖥️ [Screens](../README.md) › 🗂️ [Views: HR and projects menu](README.md) ›
🗂️ S-F9-L53 Project tasks

# 🗂️ S-F9-L53 Project tasks

**Status:** ✅ specified

## Personas

| Persona | Rows they see | What differs |
|---|---|---|
| [U02 Manager](../../../../01-users/personas/u02-manager.md) | the records their roles' record rules allow (T2) | columns, facets and actions as their roles' field rules allow (D488) |
| [U24 Engagement manager](../../../../01-users/personas/u24-engagement-manager.md) | the records their roles' record rules allow (T2) | columns, facets and actions as their roles' field rules allow (D488) |
| [U09 Customer](../../../../01-users/personas/u09-customer.md) | only their own records, through the portal or the AI assistant | columns, facets and actions as their roles' field rules allow (D488) |
| [U03 Sales](../../../../01-users/personas/u03-sales.md) | the records their roles' record rules allow (T2) | columns, facets and actions as their roles' field rules allow (D488) |
| [U14 Field worker](../../../../01-users/personas/u14-field-worker.md) | the records their roles' record rules allow (T2) | columns, facets and actions as their roles' field rules allow (D488) |
| [U13 Owner](../../../../01-users/personas/u13-owner.md) | the records their roles' record rules allow (T2) | columns, facets and actions as their roles' field rules allow (D488) |
| [U10 Supplier](../../../../01-users/personas/u10-supplier.md) | only their own records, through the portal or the AI assistant | columns, facets and actions as their roles' field rules allow (D488) |
| [U06 Human resources](../../../../01-users/personas/u06-hr.md) | only the tasks assigned to them, such as the prepared LinkedIn messages of their outreach sequences (D570) | the saved view "Messages to send" and Send on each such task |

## Purpose

The aggregated list of every [E-F9-58 Project task](../../data/e-f09-58-project-task.md) the user may see: to find,
filter, total and act on many tasks at once
([D484](../../../../06-decisions/ux/d484-aggregated-list-view-per-record-type-and-persona-workspaces.md),
[D485](../../../../06-decisions/ux/d485-every-entity-has-an-aggregated-view.md)). Written from the
[list view template](../../../../_templates/list-view.md) and the
[aggregated list view pattern](../../../../04-ux/design-system/patterns/aggregated-list-view.md).

## Entry points

- **Menu:** HR and projects › Project tasks, in the capability's menu (D495).
- **Workspaces:** 8 persona workspaces embed it, each on its persona's default saved view (D493): see Shown in.
- **Global search:** typing "tasks" offers this view.
- **AI assistant:** "show the tasks that are overdue" opens it with the filter as editable chips (D486).

## Wireframe

```text
+--------------------------------------------------------------------------------------------------------------+
| Project tasks    HR and projects › Project tasks   [+ New]                                                   |
| [count] [Overdue] [estimated hours]   [chart: count by step]                                                 |
| [View: All v] [* Describe what you want to see...] [Filter] [Chart] [Export] [Ask about this list]           |
| FACETS            | (chips)                                                  n of N results                  |
| project           | [ ] TITLE   PROJECT   STEP   ASSIGNEES   DUE   HOURS                                     |
| step              | [ ] ...                                                         Open >                   |
| assignee          |                                                                                          |
| Counts, totals, facets and the chart use only the records you may see.                                       |
+--------------------------------------------------------------------------------------------------------------+
```

## Columns

| Label | Field | Format | Sortable |
|---|---|---|---|
| Title | title | text | yes |
| Project | project | text | yes |
| Step | step | text with a badge Open or Closed | yes |
| Assignees | assignees | text | yes |
| Planned start | planned start | date | yes |
| Due | due | date | yes |
| Estimated hours | estimated hours | number, right-aligned | yes |

Secrets are never a column (VR-4).

## Facets

| Facet | Values | Counted on |
|---|---|---|
| Project | each project | the visible rows (D488) |
| Step | each step name | the visible rows (D488) |
| Open or closed | Open, Closed | the visible rows (D488) |
| Assignee | each user | the visible rows (D488) |
| Due | overdue, this week, later, none | the visible rows (D488) |

Eligible for: None: these records are neither people who can be scheduled nor work to schedule (D511).

## Related-record filters

- Tasks of a chosen project ([E-F9-18 Project](../../data/e-f09-18-project-and-task.md)), or of a chosen step.
- Prepared outreach message: the tasks that carry one, for the HR user they are assigned to
  ([E-F9-47 Outreach message](../../data/e-f09-47-outreach-message.md)).
- The timesheet lines that took hours on a task ([E-F9-17 Timesheet line](../../data/e-f09-17-timesheet-line.md)).

## KPI strip

- Count of the visible rows.
- Needs attention: count of Open tasks due before today.
- Total of estimated hours.

Recomputed on the filtered visible rows (D487, C-16).

## Default chart

Count by step (VR-8); the Chart button turns the filtered list into a chart the user can pin to their home screen
(C-09).

## Saved views

- All.
- Mine: assigned to me.
- Open: tasks in a step that counts as open.
- Needs attention: overdue.
- Recently changed.
- Messages to send: the open tasks that carry a prepared outreach message, soonest to expire first (U06, D570).

Each persona's default saved view is set in its workspace (see Shown in).

## Map layout

None: no place.

## Actions

| Action | Where | Who | Result |
|---|---|---|---|
| New project task | header | the personas whose roles may create it | the record's own page (Row opens) |
| Move to a step | bulk bar | the personas whose roles may change it | the tasks go to the chosen step of their project; audited (T3) |
| Assign | bulk bar | the personas whose roles may change it | the assignees change; audited |
| Tag | bulk bar | every persona of the list | tags the selected rows; audited |
| Delete | bulk bar | when the record's rules and the role allow | deleted; audited |
| Export | toolbar, bulk bar | every persona of the list | CSV or XLSX of the visible rows and columns; audited (T3) |
| Ask about this list | toolbar | every persona of the list | an answer from the visible rows only, with its sources (D489) |
| Chart | toolbar | every persona of the list | a C-09 chart of the filtered rows, pinnable |
| Open › | row | every persona of the list | the record's own page (Row opens) |
| Send | row, on a task carrying a prepared outreach message | the HR user the task is assigned to | the message goes out through Unipile within the account's limits (BR-F9-41); the task closes as Done, outcome sent (D570) |

Each action is offered within the role and checked again on the server (VR-10).

## Inline edit

- step: editable in its cell, among the steps of the task's project, unless the record's rules lock it.
- due: editable in its cell.

## Hidden fields

| Field | Why | Shown to | Hidden for |
|---|---|---|---|
| worksheet | personal data | the roles whose field rules may read it, and the person concerned | the other personas of this list: never a column, a facet, a filter, a chart axis or a plain-words filter target |
| prepared outreach message | a prospect's personal data (BR-F9-39) | the HR user the task is assigned to, and HR as the [record rules](../../permissions.md#record-rules) allow | every other persona of this list: the task itself is not listed for them |

## Row opens

Open › goes to [S-F9-17 Projects](../06-plan-and-deliver-work/s-f09-17-projects.md), on the task.

## States

- **Loading:** the KPI strip, the facets and the table as placeholders.
- **Listed:** the first 50 tasks of the saved view, with the KPI strip and the facet counts.
- **Filtered:** the chips of the filter or the plain words, and the result count.
- **No result:** "Nothing matches these filters", with Clear filters.
- **Empty:** no task the user may see yet, with the create action when allowed.
- **Selected:** the bulk bar with the actions allowed on every selected row.
- **Error:** the query failed, with Retry.

## Responsive behaviour

On a phone the table keeps its columns and scrolls sideways, the facet panel becomes a drawer and the KPI strip stays
(VR-14, D491).

## Accessibility

The KPI strip, the facet panel, the toolbar and the table are named landmarks; the result count is announced when the
filters change; each chip has its remove button; the facet drawer returns the focus to its button; Open or Closed is a
word, not only a colour.

## Example images

Drawn in the image round from this page: one row per persona and device, light and dark
([D490](../../../../06-decisions/ux/d490-example-images-for-every-persona-that-can-open-a-view.md),
[D500](../../../../06-decisions/ux/d500-images-live-in-the-specs-folders.md)). The files are named by the plan.

| Shows | Device | Light | Dark |
|---|---|---|---|
| Listed, U02, view Open | desktop | ![Listed, U02, view Open, light](../../images/lists/s-f09-l53-project-tasks-u02-manager-desktop-light.png) | ![Listed, U02, view Open, dark](../../images/lists/s-f09-l53-project-tasks-u02-manager-desktop-dark.png) |
| Listed, U02, view Open | phone | ![Listed, U02, view Open, light](../../images/lists/s-f09-l53-project-tasks-u02-manager-phone-light.png) | ![Listed, U02, view Open, dark](../../images/lists/s-f09-l53-project-tasks-u02-manager-phone-dark.png) |
| Listed, U24, view Open | desktop | ![Listed, U24, view Open, light](../../images/lists/s-f09-l53-project-tasks-u24-engagement-manager-desktop-light.png) | ![Listed, U24, view Open, dark](../../images/lists/s-f09-l53-project-tasks-u24-engagement-manager-desktop-dark.png) |
| Listed, U24, view Open | phone | ![Listed, U24, view Open, light](../../images/lists/s-f09-l53-project-tasks-u24-engagement-manager-phone-light.png) | ![Listed, U24, view Open, dark](../../images/lists/s-f09-l53-project-tasks-u24-engagement-manager-phone-dark.png) |
| Listed, U09, view Open | desktop | ![Listed, U09, view Open, light](../../images/lists/s-f09-l53-project-tasks-u09-customer-desktop-light.png) | ![Listed, U09, view Open, dark](../../images/lists/s-f09-l53-project-tasks-u09-customer-desktop-dark.png) |
| Listed, U09, view Open | phone | ![Listed, U09, view Open, light](../../images/lists/s-f09-l53-project-tasks-u09-customer-phone-light.png) | ![Listed, U09, view Open, dark](../../images/lists/s-f09-l53-project-tasks-u09-customer-phone-dark.png) |
| Listed, U03, view Open | desktop | ![Listed, U03, view Open, light](../../images/lists/s-f09-l53-project-tasks-u03-sales-desktop-light.png) | ![Listed, U03, view Open, dark](../../images/lists/s-f09-l53-project-tasks-u03-sales-desktop-dark.png) |
| Listed, U03, view Open | phone | ![Listed, U03, view Open, light](../../images/lists/s-f09-l53-project-tasks-u03-sales-phone-light.png) | ![Listed, U03, view Open, dark](../../images/lists/s-f09-l53-project-tasks-u03-sales-phone-dark.png) |
| Listed, U14, view Open | desktop | ![Listed, U14, view Open, light](../../images/lists/s-f09-l53-project-tasks-u14-field-worker-desktop-light.png) | ![Listed, U14, view Open, dark](../../images/lists/s-f09-l53-project-tasks-u14-field-worker-desktop-dark.png) |
| Listed, U14, view Open | phone | ![Listed, U14, view Open, light](../../images/lists/s-f09-l53-project-tasks-u14-field-worker-phone-light.png) | ![Listed, U14, view Open, dark](../../images/lists/s-f09-l53-project-tasks-u14-field-worker-phone-dark.png) |
| Listed, U13, view Open | desktop | ![Listed, U13, view Open, light](../../images/lists/s-f09-l53-project-tasks-u13-owner-desktop-light.png) | ![Listed, U13, view Open, dark](../../images/lists/s-f09-l53-project-tasks-u13-owner-desktop-dark.png) |
| Listed, U13, view Open | phone | ![Listed, U13, view Open, light](../../images/lists/s-f09-l53-project-tasks-u13-owner-phone-light.png) | ![Listed, U13, view Open, dark](../../images/lists/s-f09-l53-project-tasks-u13-owner-phone-dark.png) |
| Listed, U10, view Open | desktop | ![Listed, U10, view Open, light](../../images/lists/s-f09-l53-project-tasks-u10-supplier-desktop-light.png) | ![Listed, U10, view Open, dark](../../images/lists/s-f09-l53-project-tasks-u10-supplier-desktop-dark.png) |
| Listed, U10, view Open | phone | ![Listed, U10, view Open, light](../../images/lists/s-f09-l53-project-tasks-u10-supplier-phone-light.png) | ![Listed, U10, view Open, dark](../../images/lists/s-f09-l53-project-tasks-u10-supplier-phone-dark.png) |
| Listed, U06, view Messages to send | desktop | ![Listed, U06, view Messages to send, light](../../images/lists/s-f09-l53-project-tasks-u06-hr-desktop-light.png) | ![Listed, U06, view Messages to send, dark](../../images/lists/s-f09-l53-project-tasks-u06-hr-desktop-dark.png) |
| Listed, U06, view Messages to send | phone | ![Listed, U06, view Messages to send, light](../../images/lists/s-f09-l53-project-tasks-u06-hr-phone-light.png) | ![Listed, U06, view Messages to send, dark](../../images/lists/s-f09-l53-project-tasks-u06-hr-phone-dark.png) |

## Components

[C-03 Data table](../../../../04-ux/design-system/components/c-03-data-table.md),
[C-15 Facet panel](../../../../04-ux/design-system/components/c-15-facet-panel.md),
[C-16 KPI strip](../../../../04-ux/design-system/components/c-16-kpi-strip.md),
[C-09 Chart](../../../../04-ux/design-system/components/c-09-chart.md).

## Shown in

| Where | Pages |
|---|---|
| Menu | [HR and projects › Project tasks](README.md) |
| Workspaces | [U02](../../../../04-ux/views/u02-manager/workspace.md), [U24](../../../../04-ux/views/u24-engagement-manager/workspace.md), [U09](../../../../04-ux/views/u09-customer/workspace.md), [U03](../../../../04-ux/views/u03-sales/workspace.md), [U14](../../../../04-ux/views/u14-field-worker/workspace.md), [U13](../../../../04-ux/views/u13-owner/workspace.md), [U10](../../../../04-ux/views/u10-supplier/workspace.md), [U06](../../../../04-ux/views/u06-hr/workspace.md) |
| Flows | [FL-F9-06](../../flows/fl-f09-06-plan-and-deliver-work.md), [FL-F9-14](../../flows/fl-f09-14-source-candidates-on-linkedin.md) |

## Open questions

None.

---

⬅️ [S-F9-L52 Online courses](s-f09-l52-online-courses.md) · ⬆️ [Up](README.md)
