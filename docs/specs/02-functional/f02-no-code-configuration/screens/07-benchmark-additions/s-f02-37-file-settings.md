🏠 [Specs](../../../../README.md) › 🧩 [Functional capabilities](../../../README.md) ›
🔧 [F2 No-code configuration](../../README.md) › 🖥️ [Screens](../README.md) ›
🖥️ [Screens: FL-F2-07 Benchmark additions](README.md) › 🖥️ S-F2-37 File settings

# 🖥️ S-F2-37 File settings

**Status:** ✅ specified

## Personas

- [U07 Administrator](../../../../01-users/personas/u07-administrator.md)

## Purpose

Set the file limits and the virus scan of the company, and see the storage it uses
([UC-F2-38](../../use-cases/07-benchmark-additions/uc-f02-38-set-the-file-limits-and-the-scan.md),
[E-F2-36 File setting](../../data/e-f02-36-file-setting.md)). The limits can only be lowered
([BR-F2-33](../../business-rules/br-f02-33-a-file-stays-within-the-size-limits.md)).

## Entry points

- No-code configuration › File settings, in the capability's menu.
- The storage warning at 80 % or 100 % (hosted edition).
- Documents workspace ([S-F2-13](s-f02-13-documents-workspace.md)) › Settings.

## Wireframe

```text
+------------------------------------------------------------------------------+
| File settings    No-code configuration › File settings                       |
|------------------------------------------------------------------------------|
| Largest document        [ 100 ] MB     (at most 100 MB)                      |
| Largest media file      [   5 ] GB     (at most 5 GB: recordings, videos,    |
|                                         CAD files, imports)                  |
| Virus scan              (o) On   ( ) Off   Off is for the laptop profile     |
| Deleted documents       30 days in the Bin (fixed)                           |
|------------------------------------------------------------------------------|
| Storage used            18.4 GB   [##########--------]  of 50 GB included     |
|                         Documents 12.1 GB · Media 5.9 GB · Bin 0.4 GB        |
|                         Hosted edition: warning at 80 % and 100 %            |
|------------------------------------------------------------------------------|
| [Save]   [Back to the defaults]                                              |
+------------------------------------------------------------------------------+
```

**Example images** (drawn from its wireframe, light and dark, D120):

| Shows | Device | Light | Dark |
|---|---|---|---|
| Normal, U07 | desktop | ![Normal, U07, light](../../images/07-benchmark-additions/u07-administrator/37-file-settings-desktop-light.png) | ![Normal, U07, dark](../../images/07-benchmark-additions/u07-administrator/37-file-settings-desktop-dark.png) |
| Storage at 80 %, U07 | desktop | ![Storage at 80 %, light](../../images/07-benchmark-additions/u07-administrator/37-file-settings-storage-warning-desktop-light.png) | ![Storage at 80 %, dark](../../images/07-benchmark-additions/u07-administrator/37-file-settings-storage-warning-desktop-dark.png) |
| Empty | desktop | ![Empty, light](../../images/states/s-f02-37-file-settings-empty-desktop-light.png) | ![Empty, dark](../../images/states/s-f02-37-file-settings-empty-desktop-dark.png) |
| Loading | desktop | ![Loading, light](../../images/states/s-f02-37-file-settings-loading-desktop-light.png) | ![Loading, dark](../../images/states/s-f02-37-file-settings-loading-desktop-dark.png) |
| Error | desktop | ![Error, light](../../images/states/s-f02-37-file-settings-error-desktop-light.png) | ![Error, dark](../../images/states/s-f02-37-file-settings-error-desktop-dark.png) |
| Read-only | desktop | ![Read-only, light](../../images/states/s-f02-37-file-settings-read-only-desktop-light.png) | ![Read-only, dark](../../images/states/s-f02-37-file-settings-read-only-desktop-dark.png) |
| Offline | desktop | ![Offline, light](../../images/states/s-f02-37-file-settings-offline-desktop-light.png) | ![Offline, dark](../../images/states/s-f02-37-file-settings-offline-desktop-dark.png) |

## Fields and columns

| Field | Control | Rule |
|---|---|---|
| Largest document | number, MB | 1 to 100, never above 100 |
| Largest media file | number, GB | 1 to 5, never above 5 |
| Virus scan | on / off | Off only on the laptop profile; a warning says new files then open unchecked |
| Storage used | read-only meter | sum of the sizes of the documents, the bin included; the included amount only in the hosted edition |

## Actions

| Action | Who | Result |
|---|---|---|
| Save | U07 | saves the limits and the scan; applies to the next file; audited |
| Back to the defaults | U07 | puts 100 MB, 5 GB and the scan on, after a confirmation |

## States

- Normal: the form with the saved values, as the wireframe shows.
- Empty: never: the setting exists from the company's creation.
- Loading: placeholders in the layout of the wireframe; Save is disabled.
- Error: a limit above its maximum, "Invalid limit: 200 MB. Must be at most 100 MB." or the scan off on a server; what
  was typed stays.
- Read-only: a person who is not an administrator sees no entry to this screen.
- Offline: not available offline (D38): the banner replaces Save.

Shown entities (VD-15): [E-F2-36 File setting](../../data/e-f02-36-file-setting.md).

Entity states shown (VD-15):

| Entity | State | What changes | Personas | Images |
|---|---|---|---|---|
| E-F2-36 File setting | Active | Badge "Active"; created with the company with the defaults; no other state; fields editable by the administrator (UC-F2-38) | U07 | `u07-administrator/s-f02-37-file-settings-e-f02-36-file-setting-active-desktop-{light,dark}.png` |

State images: each name is a file under the capability's `images/states/` folder, one per device and theme the braces
list; step S8 (36k) draws them, and a system state has none.

## Responsive behaviour

Desktop and tablet; on a phone the fields stack and the meter keeps its text.

## Accessibility

The meter has its values as text; each field has its label, its unit and its maximum; errors are announced and linked
to their field.

## Components

- [C-03 Data table](../../../../04-ux/design-system/components/c-03-data-table.md)
- [C-02 Form field](../../../../04-ux/design-system/components/c-02-form-field.md)
- [C-05 Modal](../../../../04-ux/design-system/components/c-05-modal.md)

## Shown in

- [FL-F2-07 Benchmark additions](../../flows/fl-f02-07-benchmark-additions.md)

## Open questions

None.

---

⬅️ [S-F2-36 Bin](s-f02-36-bin.md) · ⬆️ [Up](README.md) ·
➡️ [S-F2-L01 Custom fields](../00-lists/s-f02-l01-custom-fields.md)
