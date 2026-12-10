🏠 [Specs](../../../../README.md) › 🧩 [Functional capabilities](../../../README.md) ›
🔧 [F2 No-code configuration](../../README.md) › 🖥️ [Screens](../README.md) ›
🗂️ [Views: No-code configuration menu](README.md) › 🗂️ S-F2-L35 Document folders

# 🗂️ S-F2-L35 Document folders

**Status:** ✅ specified; example images in step S8

## Personas

| Persona | Rows they see | What differs |
|---|---|---|
| [U16 Office worker](../../../../01-users/personas/u16-office-worker.md) | the records their roles' record rules allow (T2) | columns, facets and actions as their roles' field rules allow (D488) |
| [U05 Accounting](../../../../01-users/personas/u05-accounting.md) | the records their roles' record rules allow (T2) | columns, facets and actions as their roles' field rules allow (D488) |
| [U07 Administrator](../../../../01-users/personas/u07-administrator.md) | the records their roles' record rules allow (T2) | columns, facets and actions as their roles' field rules allow (D488) |

## Purpose

The aggregated list of every [E-F2-35 Document folder](../../data/e-f02-35-document-folder.md) the user may see: to
find, filter, total and act on many document folders at once
([D484](../../../../06-decisions/ux/d484-aggregated-list-view-per-record-type-and-persona-workspaces.md),
[D485](../../../../06-decisions/ux/d485-every-entity-has-an-aggregated-view.md)). Written from the [list view
template](../../../../_templates/list-view.md) and the [aggregated list view
pattern](../../../../04-ux/design-system/patterns/aggregated-list-view.md).

## Entry points

- **Menu:** No-code configuration › Document folders, in the capability's menu (D495).
- **Workspaces:** 3 persona workspaces embed it, each on its persona's default saved view (D493): see Shown in.
- **Global search:** typing "document folders" offers this view.
- **AI assistant:** "show the document folders that need attention" opens it with the filter as editable chips (D486).

## Wireframe

```text
+--------------------------------------------------------------------------------------------------------------+
| Document folders    No-code configuration › Document folders   [+ New]                                       |
| [count]   [chart: count by state]                                                                            |
| [View: All v] [* Describe what you want to see...] [Filter] [Chart] [Export] [Ask about this list]           |
| FACETS            | (chips)                                                  n of N results                  |
| state             | [ ] NAME   PARENT   STATE   INHERIT                                                        |
| Related records   |                                                                                          |
| Counts, totals, facets and the chart use only the records you may see.                                       |
+--------------------------------------------------------------------------------------------------------------+
```

## Columns

| Label | Field | Format | Sortable |
|---|---|---|---|
| Name | name | link to the record | yes |
| Parent | parent | link to the record | yes |
| State | state | badge: Active, Archived | yes |
| Inherit rights | inherit rights | yes or no | yes |

Secrets are never a column (VR-4).

## Facets

| Facet | Values | Counted on |
|---|---|---|
| State | Active, Archived | the visible rows (D488) |
| Parent | each value | the visible rows (D488) |
| Inherit rights | yes, no | the visible rows (D488) |

Eligible for: None: these records are neither people who can be scheduled nor work to schedule (D511).

## Related-record filters

- Folders of a chosen parent, or of the parents that match a filter.
- From the other side: the folders that have documents, or none ([S-F2-L13](s-f02-l13-documents.md)).

## KPI strip

- Count of the visible rows.
- Needs attention: count of the folders with no `manage` holder.

Recomputed on the filtered visible rows (D487, C-16).

## Default chart

Count by state (VR-8); the Chart button turns the filtered list into a chart the user can pin to their home screen
(C-09).

## Saved views

- All.
- Active.
- Archived.
- Recently changed.

Each persona's default saved view is set in its workspace (see Shown in).

## Map layout

None: no place.

## Actions

| Action | Where | Who | Result |
|---|---|---|---|
| New folder | header | the personas whose roles may create it | the record's own page (Row opens) |
| Archive | bulk bar | the holders of `manage` | archives the selected folders that hold no listed document; audited (T3) |
| Export | toolbar, bulk bar | every persona of the list | CSV or XLSX of the visible rows and columns; audited (T3) |
| Ask about this list | toolbar | every persona of the list | an answer from the visible rows only, with its sources (D489) |
| Chart | toolbar | every persona of the list | a C-09 chart of the filtered rows, pinnable |
| Open › | row | every persona of the list | the record's own page (Row opens) |

Each action is offered within the role and checked again on the server (VR-10).

## Inline edit

- name: editable in its cell unless the folder is archived.

## Hidden fields

None: no personal data and no secret among its fields.

## Row opens

Open › goes to the folder in [S-F2-13 Documents workspace](../07-benchmark-additions/s-f02-13-documents-workspace.md),
with its access rights in a side panel.

## States

- **Loading:** the KPI strip, the facets and the table as placeholders.
- **Listed:** the first 50 document folders of the saved view, with the KPI strip and the facet counts.
- **Filtered:** the chips of the filter or the plain words, and the result count.
- **No result:** "Nothing matches these filters", with Clear filters.
- **Empty:** no document folders the user may see yet, with the create action when allowed.
- **Selected:** the bulk bar with the actions allowed on every selected row.
- **Error:** the query failed, with Retry.

## Responsive behaviour

On a phone the table keeps its columns and scrolls sideways, the facet panel becomes a drawer and the KPI strip stays
(VR-14, D491).

## Accessibility

The KPI strip, the facet panel, the toolbar and the table are named landmarks; the result count is announced when the
filters change; each chip has its remove button; the facet drawer returns the focus to its button.

## Example images

Drawn in step S8 (36k) from this page: one row per persona and device for each state of the view, light and dark
([D490](../../../../06-decisions/ux/d490-example-images-for-every-persona-that-can-open-a-view.md),
[D500](../../../../06-decisions/ux/d500-images-live-in-the-specs-folders.md)).

| Shows | Device | Light | Dark |
|---|---|---|---|
| Listed, U16, view All | desktop | ![Listed, U16, view All, light](../../images/lists/s-f02-l35-document-folders-u16-office-worker-desktop-light.png) | ![Listed, U16, view All, dark](../../images/lists/s-f02-l35-document-folders-u16-office-worker-desktop-dark.png) |
| Listed, U16, view All | phone | ![Listed, U16, view All, light](../../images/lists/s-f02-l35-document-folders-u16-office-worker-phone-light.png) | ![Listed, U16, view All, dark](../../images/lists/s-f02-l35-document-folders-u16-office-worker-phone-dark.png) |
| Listed, U05, view All | desktop | ![Listed, U05, view All, light](../../images/lists/s-f02-l35-document-folders-u05-accounting-desktop-light.png) | ![Listed, U05, view All, dark](../../images/lists/s-f02-l35-document-folders-u05-accounting-desktop-dark.png) |
| Listed, U05, view All | phone | ![Listed, U05, view All, light](../../images/lists/s-f02-l35-document-folders-u05-accounting-phone-light.png) | ![Listed, U05, view All, dark](../../images/lists/s-f02-l35-document-folders-u05-accounting-phone-dark.png) |
| Listed, U07, view All | desktop | ![Listed, U07, view All, light](../../images/lists/s-f02-l35-document-folders-u07-administrator-desktop-light.png) | ![Listed, U07, view All, dark](../../images/lists/s-f02-l35-document-folders-u07-administrator-desktop-dark.png) |
| Listed, U07, view All | phone | ![Listed, U07, view All, light](../../images/lists/s-f02-l35-document-folders-u07-administrator-phone-light.png) | ![Listed, U07, view All, dark](../../images/lists/s-f02-l35-document-folders-u07-administrator-phone-dark.png) |

## Components

[C-03 Data table](../../../../04-ux/design-system/components/c-03-data-table.md),
[C-15 Facet panel](../../../../04-ux/design-system/components/c-15-facet-panel.md),
[C-16 KPI strip](../../../../04-ux/design-system/components/c-16-kpi-strip.md),
[C-09 Chart](../../../../04-ux/design-system/components/c-09-chart.md).

## Shown in

| Where | Pages |
|---|---|
| Menu | [No-code configuration › Document folders](README.md) |
| Workspaces | [U16](../../../../04-ux/views/u16-office-worker/workspace.md), [U05](../../../../04-ux/views/u05-accounting/workspace.md), [U07](../../../../04-ux/views/u07-administrator/workspace.md) |
| Flows | [FL-F2-07](../../flows/fl-f02-07-benchmark-additions.md) |

## Open questions

None.

---

⬅️ [S-F2-L34 Cleaning rules](s-f02-l34-cleaning-rules.md) · ⬆️ [Up](page-2.md)
➡️ [S-F2-L36 File settings](s-f02-l36-file-settings.md)
