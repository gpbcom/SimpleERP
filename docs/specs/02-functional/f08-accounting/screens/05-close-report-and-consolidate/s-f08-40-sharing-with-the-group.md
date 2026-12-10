🏠 [Specs](../../../../README.md) › 🧩 [Functional capabilities](../../../README.md) ›
📒 [F8 Accounting](../../README.md) › 🖥️ [Screens](../README.md) ›
🖥️ [Screens: FL-F8-05 Close, report and consolidate](README.md) › 🖥️ S-F8-40 Sharing with the group

# 🖥️ S-F8-40 Sharing with the group

**Status:** ✅ specified

## Personas

- [U07 Administrator](../../../../01-users/personas/u07-administrator.md): accepts, declines and stops the sharing
- [U05 Accounting](../../../../01-users/personas/u05-accounting.md): sends a closed month and reads what was sent
- [U13 Owner](../../../../01-users/personas/u13-owner.md): reads who receives the balances

## Purpose

Accept, check and stop the sharing of a subsidiary's account balances with its parent company, and see what was sent.

## Entry points

Accounting › Sharing with the group; the invitation received by the administrator; the AI assistant.

## Wireframe

```text
+---------------------------------------------------------------+
| Sharing with the group                      Consent: Active   |
|---------------------------------------------------------------|
| Acme Holding asks to receive the balances of your accounts.   |
| Shared: account number, label, debit, credit, balance, per    |
|         closed month.                                         |
| Never shared: entries, customers, suppliers, employees,       |
|         documents.                                            |
| Accepted by Claire P. on 2026-12-03     [x] Send each closing |
|                                                               |
| Month     Accounts   Sent on             Result               |
| 2026-11   212        2026-12-01 18:30    Received             |
| 2026-10   210        2026-11-02 18:30    Received             |
|                                                               |
| [Accept] [Decline]      [Send a month now] [Stop sharing]     |
+---------------------------------------------------------------+
```

**Example images** (as drawn in its flow, light and dark, D120):

| Shows | Device | Light | Dark |
|---|---|---|---|
| FL-F8-05 step 4, U07 | desktop | ![FL-F8-05 step 4, U07, light](../../images/05-close-report-and-consolidate/u07-administrator/4-sharing-desktop-light.png) | ![FL-F8-05 step 4, U07, dark](../../images/05-close-report-and-consolidate/u07-administrator/4-sharing-desktop-dark.png) |
| FL-F8-05 step 4, U05 | desktop | ![FL-F8-05 step 4, U05, light](../../images/05-close-report-and-consolidate/u05-accounting/4-sharing-desktop-light.png) | ![FL-F8-05 step 4, U05, dark](../../images/05-close-report-and-consolidate/u05-accounting/4-sharing-desktop-dark.png) |
| Empty | desktop | ![Empty, light](../../images/states/s-f08-40-sharing-with-the-group-empty-desktop-light.png) | ![Empty, dark](../../images/states/s-f08-40-sharing-with-the-group-empty-desktop-dark.png) |
| Loading | desktop | ![Loading, light](../../images/states/s-f08-40-sharing-with-the-group-loading-desktop-light.png) | ![Loading, dark](../../images/states/s-f08-40-sharing-with-the-group-loading-desktop-dark.png) |
| Read-only | desktop | ![Read-only, light](../../images/states/s-f08-40-sharing-with-the-group-read-only-desktop-light.png) | ![Read-only, dark](../../images/states/s-f08-40-sharing-with-the-group-read-only-desktop-dark.png) |
| Offline | phone | ![Offline, light](../../images/states/s-f08-40-sharing-with-the-group-offline-phone-light.png) | ![Offline, dark](../../images/states/s-f08-40-sharing-with-the-group-offline-phone-dark.png) |

## Fields and columns

| Label | Data | Format | Editable | Required |
|---|---|---|---|---|
| Parent company, group name | E-F8-45 | text | no | yes |
| What is shared | E-F8-45 scope | text, fixed | no | yes |
| Accepted by, accepted on | E-F8-45 | name and date | no | when Active |
| Send each closing | E-F8-45 send automatically | switch | yes while Active | yes |
| Month, accounts, sent on, result | the sendings of E-F8-45 | list | no | no |
| Stop reason | E-F8-45 | text | yes when stopping | no |

## Actions

| Action | Where | Who may use it | Result |
|---|---|---|---|
| Accept | header | administrator | the consent becomes Active; the credential is created |
| Decline | header | administrator | the consent becomes Declined and the parent is told |
| Send a month now | list | administrator, accounting | the balances of a closed month go to the parent |
| Stop sharing | header | administrator | after confirming, the consent becomes Stopped; what was received stays at the parent |

## States

- Normal: the consent with what is shared, the sendings and the actions the state allows.
- Empty: No invitation yet, with the explanation of what sharing means.
- Loading: skeleton rows in place of the list ([C-03](../../../../04-ux/design-system/components/c-03-data-table.md));
  actions are disabled until it has loaded.
- Error: the error message pattern ([D122](../../../../06-decisions/ux/d122-error-message-standard.md)); a sending the
  parent refuses shows the month and the reason.
- Read-only: a Declined or Stopped consent: values shown, no action offered.
- Offline: Not available offline: a back-office screen on live, shared data
  ([D38](../../../../06-decisions/ux/d38-offline-field-tasks.md): only today's schedule, time and intervention records
  work offline). The app shows that it is offline and reloads the screen when the network is back.

Shown entities (VD-15): [E-F8-45 Sharing consent](../../data/e-f08-45-sharing-consent.md).

Entity states shown (VD-15):

| Entity | State | What changes | Personas | Images |
|---|---|---|---|---|
| E-F8-45 Sharing consent | Invited | Badge "Invited"; a new record starts here; next: Active or Declined (UC-F8-41, BR-F8-33); fields editable within the role | U07, U05, U13 | `u07-administrator/s-f08-40-sharing-with-the-group-e-f08-45-sharing-consent-invited-{desktop,phone}-{light,dark}.png`, `u05-accounting/s-f08-40-sharing-with-the-group-e-f08-45-sharing-consent-invited-desktop-{light,dark}.png`, `u13-owner/s-f08-40-sharing-with-the-group-e-f08-45-sharing-consent-invited-desktop-{light,dark}.png` |
| E-F8-45 Sharing consent | Active | Badge "Active"; next: Stopped (UC-F8-41); fields editable within the role | U07, U05, U13 | `u07-administrator/s-f08-40-sharing-with-the-group-e-f08-45-sharing-consent-active-{desktop,phone}-{light,dark}.png`, `u05-accounting/s-f08-40-sharing-with-the-group-e-f08-45-sharing-consent-active-desktop-{light,dark}.png`, `u13-owner/s-f08-40-sharing-with-the-group-e-f08-45-sharing-consent-active-desktop-{light,dark}.png` |
| E-F8-45 Sharing consent | Declined | Badge "Declined"; final: read-only, no next state; the history shows how it got here | U07, U05, U13 | `u07-administrator/s-f08-40-sharing-with-the-group-e-f08-45-sharing-consent-declined-{desktop,phone}-{light,dark}.png`, `u05-accounting/s-f08-40-sharing-with-the-group-e-f08-45-sharing-consent-declined-desktop-{light,dark}.png`, `u13-owner/s-f08-40-sharing-with-the-group-e-f08-45-sharing-consent-declined-desktop-{light,dark}.png` |
| E-F8-45 Sharing consent | Stopped | Badge "Stopped"; final: read-only, no next state; the history shows how it got here | U07, U05, U13 | `u07-administrator/s-f08-40-sharing-with-the-group-e-f08-45-sharing-consent-stopped-{desktop,phone}-{light,dark}.png`, `u05-accounting/s-f08-40-sharing-with-the-group-e-f08-45-sharing-consent-stopped-desktop-{light,dark}.png`, `u13-owner/s-f08-40-sharing-with-the-group-e-f08-45-sharing-consent-stopped-desktop-{light,dark}.png` |

State images: each name is a file under the capability's `images/states/` folder, one per device and theme the braces
list; step S8 (36k) draws them, and a system state has none. Rows without a hand-written text are derived from each
entity's Lifecycle (step 36j): the badge is the state's name, the next states are its transitions, and a final state is
read-only.

## Responsive behaviour

Desktop; the invitation and the stop also work on a phone.

## Accessibility

Every control is reachable by keyboard; states and errors are announced to screen readers and never rely on colour
alone; each field has its visible label.

## Components

- [C-03 Data table](../../../../04-ux/design-system/components/c-03-data-table.md)
- [C-02 Form field](../../../../04-ux/design-system/components/c-02-form-field.md)
- [C-01 Button](../../../../04-ux/design-system/components/c-01-button.md)

## Shown in

- [FL-F8-05 Close, report and consolidate](../../flows/fl-f08-05-close-report-and-consolidate.md)

## Open questions

None.

---

⬅️ [S-F8-39 Cash-basis books](../12-audit-leases-and-special-books/s-f08-39-cash-basis-books.md) · ⬆️ [Up](README.md)
