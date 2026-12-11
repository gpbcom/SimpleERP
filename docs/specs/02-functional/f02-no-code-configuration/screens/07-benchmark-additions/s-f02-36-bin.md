🏠 [Specs](../../../../README.md) › 🧩 [Functional capabilities](../../../README.md) ›
🔧 [F2 No-code configuration](../../README.md) › 🖥️ [Screens](../README.md) ›
🖥️ [Screens: FL-F2-07 Benchmark additions](README.md) › 🖥️ S-F2-36 Bin

# 🖥️ S-F2-36 Bin

**Status:** ✅ specified

## Personas

- [U16 Office worker](../../../../01-users/personas/u16-office-worker.md)
- [U05 Accounting](../../../../01-users/personas/u05-accounting.md)
- [U07 Administrator](../../../../01-users/personas/u07-administrator.md)

The owner sees the documents they deleted. The administrator sees the whole company's bin.

## Purpose

See the documents deleted in the last 30 days, restore one, or erase some at once
([UC-F2-37](../../use-cases/07-benchmark-additions/uc-f02-37-delete-a-document-and-restore-it-from-the-bin.md),
[BR-F2-35](../../business-rules/br-f02-35-a-deleted-document-stays-30-days-in-the-bin.md)). This screen is the list of
the [E-F2-13 Documents](../../data/e-f02-13-document.md) whose "deleted at" is filled.

## Entry points

- Documents workspace ([S-F2-13](s-f02-13-documents-workspace.md)) › Bin.
- No-code configuration › Bin, in the capability's menu.
- The notification "Your document will be erased in 3 days".

## Wireframe

```text
+--------------------------------------------------------------------------------------------------------+
| Bin    Documents › Bin                                           Erased 30 days after deletion         |
| [ ] NAME                     FOLDER          DELETED BY    DELETED AT    ERASED IN     KEPT BY LAW     |
| [ ] Quote-2026-044.pdf       Quotes 2026     Léa Martin    2026-11-28    18 days       -               |
| [ ] Site-video.mp4           Site 12         Marc Dubois   2026-12-08    28 days       -               |
| [ ] Lemoine bill 118.pdf     Supplier bills  Léa Martin    2026-12-09    29 days       -               |
| n of N results                                                                                         |
| [Restore]  [Erase now]  (administrator)                                                                |
+--------------------------------------------------------------------------------------------------------+
```

**Example images** (drawn from its wireframe, light and dark, D120):

| Shows | Device | Light | Dark |
|---|---|---|---|
| Listed, U16 | desktop | ![Listed, U16, light](../../images/07-benchmark-additions/u16-office-worker/36-bin-desktop-light.png) | ![Listed, U16, dark](../../images/07-benchmark-additions/u16-office-worker/36-bin-desktop-dark.png) |
| Listed, U07 | desktop | ![Listed, U07, light](../../images/07-benchmark-additions/u07-administrator/36-bin-desktop-light.png) | ![Listed, U07, dark](../../images/07-benchmark-additions/u07-administrator/36-bin-desktop-dark.png) |
| Listed, U16 | phone | ![Listed, U16, light](../../images/07-benchmark-additions/u16-office-worker/36-bin-phone-light.png) | ![Listed, U16, dark](../../images/07-benchmark-additions/u16-office-worker/36-bin-phone-dark.png) |
| Empty | desktop | ![Empty, light](../../images/states/s-f02-36-bin-empty-desktop-light.png) | ![Empty, dark](../../images/states/s-f02-36-bin-empty-desktop-dark.png) |
| Loading | desktop | ![Loading, light](../../images/states/s-f02-36-bin-loading-desktop-light.png) | ![Loading, dark](../../images/states/s-f02-36-bin-loading-desktop-dark.png) |
| Error | desktop | ![Error, light](../../images/states/s-f02-36-bin-error-desktop-light.png) | ![Error, dark](../../images/states/s-f02-36-bin-error-desktop-dark.png) |
| Read-only | desktop | ![Read-only, light](../../images/states/s-f02-36-bin-read-only-desktop-light.png) | ![Read-only, dark](../../images/states/s-f02-36-bin-read-only-desktop-dark.png) |
| Offline | desktop | ![Offline, light](../../images/states/s-f02-36-bin-offline-desktop-light.png) | ![Offline, dark](../../images/states/s-f02-36-bin-offline-desktop-dark.png) |

## Fields and columns

| Label | Field | Format | Sortable |
|---|---|---|---|
| Name | name | text | yes |
| Folder | folder | text, its path | yes |
| Deleted by | deleted by | user | yes |
| Deleted at | deleted at | date | yes |
| Erased in | deleted at plus 30 days | days left, red under 4 | yes |
| Kept by law | kept until | date, only when set | no |

A document under a legal period never reaches the Bin, so "Kept by law" is empty unless the period ended after the
deletion.

## Actions

| Action | Who | Result |
|---|---|---|
| Restore | the owner, the administrator | the document returns to its folder (to Inbox if the folder is archived); audited |
| Erase now | the administrator | after a confirmation that says it cannot be undone, the file and the row are erased; audited |
| Back to the documents | every persona of the page | [S-F2-13](s-f02-13-documents-workspace.md) |

## States

- Normal: the deleted documents, soonest erased first, as the wireframe shows.
- Empty: "The bin is empty. Deleted documents stay here for 30 days."
- Loading: skeleton rows ([C-03](../../../../04-ux/design-system/components/c-03-data-table.md)); actions disabled.
- Error: the error message pattern (D122); Retry.
- Read-only: a person who may only read the folders sees the list without Restore.
- Offline: not available offline (D38): the banner replaces the actions; nothing is queued.

Shown entities (VD-15): [E-F2-13 Document](../../data/e-f02-13-document.md).

Entity states shown (VD-15):

| Entity | State | What changes | Personas | Images |
|---|---|---|---|---|
| E-F2-13 Document | In the bin | Row with "Erased in N days"; Restore offered; next: To sort, To validate or Done as before (UC-F2-37), or erased after 30 days | U05, U07, U16 | `u05-accounting/s-f02-36-bin-e-f02-13-document-in-the-bin-desktop-{light,dark}.png`, `u07-administrator/s-f02-36-bin-e-f02-13-document-in-the-bin-desktop-{light,dark}.png`, `u16-office-worker/s-f02-36-bin-e-f02-13-document-in-the-bin-{desktop,phone}-{light,dark}.png` |

State images: each name is a file under the capability's `images/states/` folder, one per device and theme the braces
list; step S8 (36k) draws them, and a system state has none.

## Responsive behaviour

Desktop; on a phone the columns fold into a card per document with Restore.

## Accessibility

"Erased in" is text, never colour alone; Restore and Erase now are named by the document; the confirmation is a modal
with the focus on Cancel.

## Components

- [C-03 Data table](../../../../04-ux/design-system/components/c-03-data-table.md)
- [C-02 Form field](../../../../04-ux/design-system/components/c-02-form-field.md)
- [C-05 Modal](../../../../04-ux/design-system/components/c-05-modal.md)

## Shown in

- [FL-F2-07 Benchmark additions](../../flows/fl-f02-07-benchmark-additions.md)

## Open questions

None.

---

⬅️ [S-F2-35 Data cleaning](../13-low-code-bulk-and-cleaning/s-f02-35-data-cleaning.md) · ⬆️ [Up](README.md) ·
➡️ [S-F2-37 File settings](s-f02-37-file-settings.md)
