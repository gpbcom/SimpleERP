🏠 [Specs](../../../../README.md) › 🧩 [Functional capabilities](../../../README.md) ›
🔧 [F2 No-code configuration](../../README.md) › 🖥️ [Screens](../README.md) ›
🖥️ [Screens: FL-F2-07 Benchmark additions](README.md) › 🖥️ S-F2-13 Documents workspace

# 🖥️ S-F2-13 Documents workspace

**Status:** ✅ specified

## Personas

- [U16 Office worker](../../../../01-users/personas/u16-office-worker.md)
- [U05 Accounting](../../../../01-users/personas/u05-accounting.md)
- [U07 Administrator](../../../../01-users/personas/u07-administrator.md)

## Purpose

Manage documents in a workspace.

## Entry points

No-code configuration in the menu; the AI assistant (BR-F3-34).

## Wireframe

```text
+----------------------------------------------------------------------------------------------+
| Documents    No-code configuration › Documents       [Upload]   [Bin]   [Settings]           |
|----------------------------------------------------------------------------------------------|
| FOLDERS            | [ ] NAME                  SIZE     STATE        SCAN            OWNER     |
| v Accounting       | [ ] Lemoine bill 118.pdf  1.2 MB   To validate  clean           Léa       |
|   Supplier bills * | [ ] Site-video.mp4        3.0 GB   To sort      Being checked   Marc      |
|   Quotes 2026      | [ ] Offer-scan.pdf        2.1 MB   To sort      Blocked: virus  Léa       |
| Inbox              | [ ] Plan.dwg              85 MB    To sort      clean           Marc      |
|                    | Upload of Site-video.mp4: 62 % [pause]                                    |
| [Delete] [Tag] [Move]    Open (clean files only)                                             |
+----------------------------------------------------------------------------------------------+
```

See also the images in the flow page (D120).

**Example images** (as drawn in its flow, light and dark, D120):

| Shows | Device | Light | Dark |
|---|---|---|---|
| FL-F2-07 step 2, U16 | desktop | ![FL-F2-07 step 2, U16, light](../../images/07-benchmark-additions/u16-office-worker/2-documents-desktop-light.png) | ![FL-F2-07 step 2, U16, dark](../../images/07-benchmark-additions/u16-office-worker/2-documents-desktop-dark.png) |
| FL-F2-07 step 2, U16 | phone | ![FL-F2-07 step 2, U16, light](../../images/07-benchmark-additions/u16-office-worker/2-documents-phone-light.png) | ![FL-F2-07 step 2, U16, dark](../../images/07-benchmark-additions/u16-office-worker/2-documents-phone-dark.png) |
| Empty | desktop | ![Empty, light](../../images/states/s-f02-13-documents-empty-desktop-light.png) | ![Empty, dark](../../images/states/s-f02-13-documents-empty-desktop-dark.png) |
| Loading | desktop | ![Loading, light](../../images/states/s-f02-13-documents-loading-desktop-light.png) | ![Loading, dark](../../images/states/s-f02-13-documents-loading-desktop-dark.png) |
| Read-only | desktop | ![Read-only, light](../../images/states/s-f02-13-documents-read-only-desktop-light.png) | ![Read-only, dark](../../images/states/s-f02-13-documents-read-only-desktop-dark.png) |
| Uploading | desktop | ![Uploading, light](../../images/states/s-f02-13-documents-uploading-desktop-light.png) | ![Uploading, dark](../../images/states/s-f02-13-documents-uploading-desktop-dark.png) |
| Offline | phone | ![Offline, light](../../images/states/s-f02-13-documents-offline-phone-light.png) | ![Offline, dark](../../images/states/s-f02-13-documents-offline-phone-dark.png) |

## Fields and columns

As [E-F2-13 Document](../../data/e-f02-13-document.md): name, size, state, scan result, owner, folder, tags and linked
record. The folder tree is [E-F2-35 Document folder](../../data/e-f02-35-document-folder.md). The file address is never
shown.

## Actions

| Action | Who | Result |
|---|---|---|
| Upload | those who may add to the folder | sends the file, in parts when large, with a progress bar and Resume ([UC-F2-36](../../use-cases/07-benchmark-additions/uc-f02-36-add-and-open-a-file.md)) |
| Open | those who may read the folder | only when the scan result is clean (or skipped): gives a link that expires after 5 minutes; otherwise it is off |
| Delete | the owner, the administrator | the document goes to the Bin for 30 days; refused for a document kept by law, with its date ([UC-F2-37](../../use-cases/07-benchmark-additions/uc-f02-37-delete-a-document-and-restore-it-from-the-bin.md)) |
| Bin | every persona of the page | [S-F2-36 Bin](s-f02-36-bin.md) |
| Settings | the administrator | [S-F2-37 File settings](s-f02-37-file-settings.md) |
| Tag, Move, Validate | as the main flow of [UC-F2-13](../../use-cases/07-benchmark-additions/uc-f02-13-manage-documents-in-a-workspace.md) | audited |

## States

- Normal: Manage documents in a workspace, as the wireframe shows.
- Empty: No document yet in this folder, with Upload and the scanner mail-in address.
- Uploading: a progress bar per file, with Pause and Resume; after a cut connection, "Resume" sends only the parts
  missing.
- Being checked: the scan is queued or running; the badge says "Being checked" and Open is off.
- Blocked: the scan found a virus; the badge says "Blocked: a virus was found", Open is off and only Delete is left.
- Too large: a file over the limit is refused before sending, with the limit ("Too large: the limit is 100 MB").
- Link expired: Open gives a new link; an old one answers that it has expired.
- Loading: skeleton rows in place of the list ([C-03](../../../../04-ux/design-system/components/c-03-data-table.md));
  actions are disabled until it has loaded.
- Error: the error message pattern (D122).
- Read-only: folders shared for reading; signed documents; a document in the Bin.
- Offline: Not available offline (D38): on a phone or a computer, the offline banner replaces the actions and nothing is
  changed until the network is back; nothing is queued.

Shown entities (VD-15): [E-F2-13 Document](../../data/e-f02-13-document.md),
[E-F2-35 Document folder](../../data/e-f02-35-document-folder.md).

Entity states shown (VD-15):

| Entity | State | What changes | Personas | Images |
|---|---|---|---|---|
| E-F2-13 Document | To sort | Badge "To sort"; a new record starts here; next: To validate (UC-F2-13); fields editable within the role | U05, U07, U16 | `u05-accounting/s-f02-13-documents-workspace-e-f02-13-document-to-sort-desktop-{light,dark}.png`, `u07-administrator/s-f02-13-documents-workspace-e-f02-13-document-to-sort-desktop-{light,dark}.png`, `u16-office-worker/s-f02-13-documents-workspace-e-f02-13-document-to-sort-{desktop,phone}-{light,dark}.png` |
| E-F2-13 Document | To validate | Badge "To validate"; next: Done (UC-F2-13); fields editable within the role | U05, U07, U16 | `u05-accounting/s-f02-13-documents-workspace-e-f02-13-document-to-validate-desktop-{light,dark}.png`, `u07-administrator/s-f02-13-documents-workspace-e-f02-13-document-to-validate-desktop-{light,dark}.png`, `u16-office-worker/s-f02-13-documents-workspace-e-f02-13-document-to-validate-{desktop,phone}-{light,dark}.png` |
| E-F2-13 Document | Being checked | Badge "Being checked" (scan result queued or scanning); Open is off; next: clean, infected or failed (UC-F2-36) | U05, U07, U16 | `u05-accounting/s-f02-13-documents-workspace-e-f02-13-document-being-checked-desktop-{light,dark}.png`, `u07-administrator/s-f02-13-documents-workspace-e-f02-13-document-being-checked-desktop-{light,dark}.png`, `u16-office-worker/s-f02-13-documents-workspace-e-f02-13-document-being-checked-{desktop,phone}-{light,dark}.png` |
| E-F2-13 Document | Blocked | Badge "Blocked: a virus was found" (scan result infected); Open is off; only Delete is offered, then the Bin (UC-F2-36, UC-F2-37) | U05, U07, U16 | `u05-accounting/s-f02-13-documents-workspace-e-f02-13-document-blocked-desktop-{light,dark}.png`, `u07-administrator/s-f02-13-documents-workspace-e-f02-13-document-blocked-desktop-{light,dark}.png`, `u16-office-worker/s-f02-13-documents-workspace-e-f02-13-document-blocked-{desktop,phone}-{light,dark}.png` |
| E-F2-13 Document | Done | Badge "Done"; final: read-only, no next state; the history shows how it got here | U05, U07, U16 | `u05-accounting/s-f02-13-documents-workspace-e-f02-13-document-done-desktop-{light,dark}.png`, `u07-administrator/s-f02-13-documents-workspace-e-f02-13-document-done-desktop-{light,dark}.png`, `u16-office-worker/s-f02-13-documents-workspace-e-f02-13-document-done-{desktop,phone}-{light,dark}.png` |

State images: each name is a file under the capability's `images/states/` folder, one per device and theme the braces
list; step S8 (36k) draws them, and a system state has none. Rows without a hand-written text are derived from each
entity's Lifecycle (step 36j): the badge is the state's name, the next states are its transitions, and a final state is
read-only.

## Responsive behaviour

Desktop; approvals and lists also on the phone.

## Accessibility

Labelled controls; amounts and states as text.

## Components

- [C-03 Data table](../../../../04-ux/design-system/components/c-03-data-table.md)
- [C-02 Form field](../../../../04-ux/design-system/components/c-02-form-field.md)
- [C-05 Modal](../../../../04-ux/design-system/components/c-05-modal.md) (the Delete confirmation)

## Shown in

- [FL-F2-07 Benchmark additions](../../flows/fl-f02-07-benchmark-additions.md)

## Open questions

None.

---

⬅️ [S-F2-12 Spreadsheet](s-f02-12-spreadsheet.md) · ⬆️ [Up](README.md) ·
➡️ [S-F2-14 Signature requests](s-f02-14-signature-requests.md)
