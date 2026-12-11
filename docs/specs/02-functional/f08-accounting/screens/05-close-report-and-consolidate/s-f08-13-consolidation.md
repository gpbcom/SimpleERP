🏠 [Specs](../../../../README.md) › 🧩 [Functional capabilities](../../../README.md) ›
📒 [F8 Accounting](../../README.md) › 🖥️ [Screens](../README.md) ›
🖥️ [Screens: FL-F8-05 Close, report and consolidate](README.md) › 🖥️ S-F8-13 Consolidation

# 🖥️ S-F8-13 Consolidation

**Status:** ✅ specified

## Personas

- [U08 External accountant](../../../../01-users/personas/u08-external-accountant.md): consolidates the group and reads
  the received balances.
- [U13 Owner](../../../../01-users/personas/u13-owner.md): reads the group statements and who shares.

## Purpose

Consolidate the group in the parent company, from the balances its subsidiaries share
([UC-F8-13](../../use-cases/05-close-report-and-consolidate/uc-f08-13-consolidate-the-group.md)): invite a subsidiary,
map its accounts, see which balances are received or missing, and produce the group statements. A subsidiary accepts or
stops sharing on [S-F8-40](s-f08-40-sharing-with-the-group.md).

## Entry points

Accounting in the menu; the AI assistant (BR-F3-34).

## Wireframe

```text
+--------------------------------------------------------------------+
| Consolidation   Group: Acme group   Period: 2026-11     [Close]    |
|--------------------------------------------------------------------|
| Member           Sharing   Last received  Balances   Consolidation  |
| Acme Bâtiment    Sharing   2026-11        212        included       |
| Acme Services    Sharing   2026-11        198        included       |
| Acme Suisse      Stopped   2026-09        0          not shared     |
| [Invite a company]   [Map accounts]   [Consolidate]                |
|--------------------------------------------------------------------|
| Intercompany  Acme Bâtiment / Acme Services  10,000.00   gap 0.00  |
+--------------------------------------------------------------------+
```

**Example images** (as drawn in its flow, light and dark, D120):

| Shows | Device | Light | Dark |
|---|---|---|---|
| FL-F8-05 step 3, U08 | desktop | ![FL-F8-05 step 3, U08, light](../../images/05-close-report-and-consolidate/u08-external-accountant/3-consolidate-desktop-light.png) | ![FL-F8-05 step 3, U08, dark](../../images/05-close-report-and-consolidate/u08-external-accountant/3-consolidate-desktop-dark.png) |
| Empty | desktop | ![Empty, light](../../images/states/s-f08-13-consolidation-empty-desktop-light.png) | ![Empty, dark](../../images/states/s-f08-13-consolidation-empty-desktop-dark.png) |
| Loading | desktop | ![Loading, light](../../images/states/s-f08-13-consolidation-loading-desktop-light.png) | ![Loading, dark](../../images/states/s-f08-13-consolidation-loading-desktop-dark.png) |
| Read-only | desktop | ![Read-only, light](../../images/states/s-f08-13-consolidation-read-only-desktop-light.png) | ![Read-only, dark](../../images/states/s-f08-13-consolidation-read-only-desktop-dark.png) |
| Offline | desktop | ![Offline, light](../../images/states/s-f08-13-consolidation-offline-desktop-light.png) | ![Offline, dark](../../images/states/s-f08-13-consolidation-offline-desktop-dark.png) |

## Fields and columns

| Label | Data | Format | Editable | Required |
|---|---|---|---|---|
| Group, group currency | E-F8-11 | text | yes while Draft or Active | yes |
| Member, sharing | E-F8-11 members | text and badge | yes: add and remove | yes |
| Last received, balances | E-F8-46 | month and count | no | no |
| Account mapping | E-F8-11 mapping | list of account numbers | yes | yes |
| Intercompany pairs and gap | E-F8-46 | amounts | no | no |

## Actions

| Action | Where | Who may use it | Result |
|---|---|---|---|
| Invite a company | members | accountant | the member is added, Invited, and the subsidiary is told |
| Map accounts | members | accountant | the member's account numbers are mapped to the group chart |
| Consolidate | header | accountant | the group statements are produced and the balances used become Consolidated |
| Remove a member | members | accountant | the member's sharing is Stopped; what was received stays |

## States

- Normal: Consolidate the group, as the wireframe shows.
- Empty: No group yet, with Set up the group; or no balance received for the period, with the members that are missing.
- Loading: skeleton rows in place of the list ([C-03](../../../../04-ux/design-system/components/c-03-data-table.md));
  actions are disabled until it has loaded.
- Error: the error message pattern (D122).
- Read-only: a Closed group, and balances that are Consolidated (CR-FR-003).
- Offline: Not available offline: a back-office screen on live, shared data (D38: only today's schedule, time and
  intervention records work offline). The app shows that it is offline and reloads the screen when the network is back.

Shown entities (VD-15): [E-F8-11 Consolidation group](../../data/e-f08-11-consolidation-group.md),
[E-F8-46 Received balance](../../data/e-f08-46-received-balance.md).

Entity states shown (VD-15):

| Entity | State | What changes | Personas | Images |
|---|---|---|---|---|
| E-F8-11 Consolidation group | Draft | Badge "Draft"; a new record starts here; next: Active (UC-F8-41); fields editable within the role | U08, U13 | `u08-external-accountant/s-f08-13-consolidation-e-f08-11-consolidation-group-draft-desktop-{light,dark}.png`, `u13-owner/s-f08-13-consolidation-e-f08-11-consolidation-group-draft-{desktop,phone}-{light,dark}.png` |
| E-F8-11 Consolidation group | Active | Badge "Active"; next: Closed (UC-F8-13); fields editable within the role | U08, U13 | `u08-external-accountant/s-f08-13-consolidation-e-f08-11-consolidation-group-active-desktop-{light,dark}.png`, `u13-owner/s-f08-13-consolidation-e-f08-11-consolidation-group-active-{desktop,phone}-{light,dark}.png` |
| E-F8-11 Consolidation group | Closed | Badge "Closed"; final: read-only, no next state; the history shows how it got here | U08, U13 | `u08-external-accountant/s-f08-13-consolidation-e-f08-11-consolidation-group-closed-desktop-{light,dark}.png`, `u13-owner/s-f08-13-consolidation-e-f08-11-consolidation-group-closed-{desktop,phone}-{light,dark}.png` |
| E-F8-46 Received balance | Received | Badge "Received"; a new record starts here; next: Superseded or Consolidated (UC-F8-41, UC-F8-13); fields editable within the role | U08, U13 | `u08-external-accountant/s-f08-13-consolidation-e-f08-46-received-balance-received-desktop-{light,dark}.png`, `u13-owner/s-f08-13-consolidation-e-f08-46-received-balance-received-desktop-{light,dark}.png` |
| E-F8-46 Received balance | Superseded | Badge "Superseded"; final: read-only, no next state; the history shows how it got here | U08, U13 | `u08-external-accountant/s-f08-13-consolidation-e-f08-46-received-balance-superseded-desktop-{light,dark}.png`, `u13-owner/s-f08-13-consolidation-e-f08-46-received-balance-superseded-desktop-{light,dark}.png` |
| E-F8-46 Received balance | Consolidated | Badge "Consolidated"; final: read-only, no next state; the history shows how it got here | U08, U13 | `u08-external-accountant/s-f08-13-consolidation-e-f08-46-received-balance-consolidated-desktop-{light,dark}.png`, `u13-owner/s-f08-13-consolidation-e-f08-46-received-balance-consolidated-desktop-{light,dark}.png` |

State images: each name is a file under the capability's `images/states/` folder, one per device and theme the braces
list; step S8 (36k) draws them, and a system state has none. Rows without a hand-written text are derived from each
entity's Lifecycle (step 36j): the badge is the state's name, the next states are its transitions, and a final state is
read-only.

## Responsive behaviour

Desktop; approvals and receipts also on the phone.

## Accessibility

Labelled controls; amounts and states as text.

## Components

- [C-03 Data table](../../../../04-ux/design-system/components/c-03-data-table.md)
- [C-02 Form field](../../../../04-ux/design-system/components/c-02-form-field.md)

## Shown in

- [FL-F8-05 Close, report and consolidate](../../flows/fl-f08-05-close-report-and-consolidate.md)

## Open questions

None.

---

⬅️ [S-F8-12 Expenses](../02-purchase-to-pay/s-f08-12-expenses.md) · ⬆️ [Up](README.md) ·
➡️ [S-F8-14 Accountant workspace](../01-set-up-and-post/s-f08-14-accountant-workspace.md)
