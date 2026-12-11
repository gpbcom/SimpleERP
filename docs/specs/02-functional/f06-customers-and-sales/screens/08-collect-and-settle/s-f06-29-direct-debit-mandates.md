🏠 [Specs](../../../../README.md) › 🧩 [Functional capabilities](../../../README.md) ›
🛒 [F6 Customers and sales](../../README.md) › 🖥️ [Screens](../README.md) ›
🖥️ [Screens: FL-F6-08 Collect and settle](README.md) › 🖥️ S-F6-29 Direct debit mandates

# 🖥️ S-F6-29 Direct debit mandates

**Status:** ✅ specified

## Personas

- [U05 Accounting](../../../../01-users/personas/u05-accounting.md): creates, suspends, resumes and revokes mandates
- [U03 Sales](../../../../01-users/personas/u03-sales.md): creates a mandate with a subscription
- [U09 Customer](../../../../01-users/personas/u09-customer.md): signs and revokes their own mandate on the portal

## Purpose

Create, send, follow and revoke the direct debit mandates of the customers.

## Entry points

Accounting › Direct debit mandates; the customer record; a subscription; the customer portal for the customer.

## Wireframe

```text
+--------------------------------------------------------------------+
| Direct debit mandates                              [New mandate]   |
|--------------------------------------------------------------------|
| Reference        Customer             Used for      Account  State |
| RUM-2026-0881    Brasserie du Parc    SUB-2026-014  ...1234  Active |
| RUM-2026-0902    Studio Nova          Membership    ...5521  Pending|
| RUM-2026-0777    Ferme du Lac         SUB-2026-009  ...9033  Suspended |
| [Send to sign] [Suspend] [Resume] [Revoke]                         |
+--------------------------------------------------------------------+
```

**Example images** (as drawn in its flow, light and dark, D120):

| Shows | Device | Light | Dark |
|---|---|---|---|
| FL-F6-08 step 5, U05 | desktop | ![FL-F6-08 step 5, U05, light](../../images/08-collect-and-settle/u05-accounting/5-direct-debit-mandates-desktop-light.png) | ![FL-F6-08 step 5, U05, dark](../../images/08-collect-and-settle/u05-accounting/5-direct-debit-mandates-desktop-dark.png) |
| FL-F6-08 step 5, U09 | phone | ![FL-F6-08 step 5, U09, light](../../images/08-collect-and-settle/u09-customer/5-direct-debit-mandates-phone-light.png) | ![FL-F6-08 step 5, U09, dark](../../images/08-collect-and-settle/u09-customer/5-direct-debit-mandates-phone-dark.png) |
| Empty | desktop | ![Empty, light](../../images/states/s-f06-29-direct-debit-mandates-empty-desktop-light.png) | ![Empty, dark](../../images/states/s-f06-29-direct-debit-mandates-empty-desktop-dark.png) |
| Loading | desktop | ![Loading, light](../../images/states/s-f06-29-direct-debit-mandates-loading-desktop-light.png) | ![Loading, dark](../../images/states/s-f06-29-direct-debit-mandates-loading-desktop-dark.png) |
| Read-only | desktop | ![Read-only, light](../../images/states/s-f06-29-direct-debit-mandates-read-only-desktop-light.png) | ![Read-only, dark](../../images/states/s-f06-29-direct-debit-mandates-read-only-desktop-dark.png) |
| Offline | phone | ![Offline, light](../../images/states/s-f06-29-direct-debit-mandates-offline-phone-light.png) | ![Offline, dark](../../images/states/s-f06-29-direct-debit-mandates-offline-phone-dark.png) |

## Fields and columns

| Label | Data | Format | Editable | Required |
|---|---|---|---|---|
| Reference | E-F6-29 | text | no | yes |
| Customer | E-F6-29 | name | while Pending | yes |
| Debtor account | E-F6-29 | masked IBAN | while Pending | yes |
| Creditor account | E-F6-29 | bank account | while Pending | yes |
| Scheme, sequence | E-F6-29 | text | scheme while Pending | yes |
| Used for | E-F6-29 | link | while Pending | yes |
| Signed on, signature | E-F6-29 | date and file | no | when Active |
| State | E-F6-29 | badge | no | yes |

## Actions

| Action | Where | Who may use it | Result |
|---|---|---|---|
| New mandate | header | accounting, sales | a Pending mandate is created |
| Send to sign | row | accounting, sales | the customer receives the mandate on the portal |
| Sign | portal | customer | the mandate becomes Active |
| Suspend, Resume | row | accounting | debits stop or restart |
| Revoke | row | accounting, customer | the mandate becomes Revoked and no debit is sent |

## States

- Normal: the mandates with their state and the actions the state allows.
- Empty: No mandate yet, with New mandate.
- Loading: skeleton rows in place of the list ([C-03](../../../../04-ux/design-system/components/c-03-data-table.md));
  actions are disabled until it has loaded.
- Error: the error message pattern ([D122](../../../../06-decisions/ux/d122-error-message-standard.md)); an invalid IBAN
  shows its reason next to the field.
- Read-only: a Revoked or Expired mandate: values shown, no action offered.
- Offline: Not available offline: a back-office screen on live, shared data
  ([D38](../../../../06-decisions/ux/d38-offline-field-tasks.md): only today's schedule, time and intervention records
  work offline). The app shows that it is offline and reloads the screen when the network is back.

Shown entities (VD-15): [E-F6-29 Direct debit mandate](../../data/e-f06-29-direct-debit-mandate.md).

Entity states shown (VD-15):

| Entity | State | What changes | Personas | Images |
|---|---|---|---|---|
| E-F6-29 Direct debit mandate | Pending | Badge "Pending"; a new record starts here; next: Active or Expired (BR-F6-25, UC-F6-32); fields editable within the role | U05, U09, U03 | `u05-accounting/s-f06-29-direct-debit-mandates-e-f06-29-direct-debit-mandate-pending-desktop-{light,dark}.png`, `u09-customer/s-f06-29-direct-debit-mandates-e-f06-29-direct-debit-mandate-pending-phone-{light,dark}.png`, `u03-sales/s-f06-29-direct-debit-mandates-e-f06-29-direct-debit-mandate-pending-desktop-{light,dark}.png` |
| E-F6-29 Direct debit mandate | Active | Badge "Active"; next: Suspended or Revoked (UC-F6-32); fields editable within the role | U05, U09, U03 | `u05-accounting/s-f06-29-direct-debit-mandates-e-f06-29-direct-debit-mandate-active-desktop-{light,dark}.png`, `u09-customer/s-f06-29-direct-debit-mandates-e-f06-29-direct-debit-mandate-active-phone-{light,dark}.png`, `u03-sales/s-f06-29-direct-debit-mandates-e-f06-29-direct-debit-mandate-active-desktop-{light,dark}.png` |
| E-F6-29 Direct debit mandate | Expired | Badge "Expired"; final: read-only, no next state; the history shows how it got here | U05, U09, U03 | `u05-accounting/s-f06-29-direct-debit-mandates-e-f06-29-direct-debit-mandate-expired-desktop-{light,dark}.png`, `u09-customer/s-f06-29-direct-debit-mandates-e-f06-29-direct-debit-mandate-expired-phone-{light,dark}.png`, `u03-sales/s-f06-29-direct-debit-mandates-e-f06-29-direct-debit-mandate-expired-desktop-{light,dark}.png` |
| E-F6-29 Direct debit mandate | Suspended | Badge "Suspended"; next: Active or Revoked (UC-F6-32); fields editable within the role | U05, U09, U03 | `u05-accounting/s-f06-29-direct-debit-mandates-e-f06-29-direct-debit-mandate-suspended-desktop-{light,dark}.png`, `u09-customer/s-f06-29-direct-debit-mandates-e-f06-29-direct-debit-mandate-suspended-phone-{light,dark}.png`, `u03-sales/s-f06-29-direct-debit-mandates-e-f06-29-direct-debit-mandate-suspended-desktop-{light,dark}.png` |
| E-F6-29 Direct debit mandate | Revoked | Badge "Revoked"; final: read-only, no next state; the history shows how it got here | U05, U09, U03 | `u05-accounting/s-f06-29-direct-debit-mandates-e-f06-29-direct-debit-mandate-revoked-desktop-{light,dark}.png`, `u09-customer/s-f06-29-direct-debit-mandates-e-f06-29-direct-debit-mandate-revoked-phone-{light,dark}.png`, `u03-sales/s-f06-29-direct-debit-mandates-e-f06-29-direct-debit-mandate-revoked-desktop-{light,dark}.png` |

State images: each name is a file under the capability's `images/states/` folder, one per device and theme the braces
list; step S8 (36k) draws them, and a system state has none. Rows without a hand-written text are derived from each
entity's Lifecycle (step 36j): the badge is the state's name, the next states are its transitions, and a final state is
read-only.

## Responsive behaviour

Desktop for accounting; the customer signs and revokes on a phone.

## Accessibility

Every control is reachable by keyboard; states and errors are announced to screen readers and never rely on colour
alone; each field has its visible label.

## Components

- [C-03 Data table](../../../../04-ux/design-system/components/c-03-data-table.md)
- [C-02 Form field](../../../../04-ux/design-system/components/c-02-form-field.md)
- [C-01 Button](../../../../04-ux/design-system/components/c-01-button.md)

## Shown in

- [FL-F6-08 Collect and settle](../../flows/fl-f06-08-collect-and-settle.md)

## Open questions

None.

---

⬅️ [S-F6-28 Warranty claims](../10-partners-contracts-and-warranties/s-f06-28-warranty-claims.md) · ⬆️ [Up](README.md) ·
➡️ [S-F6-L01 Customer records](../00-lists/s-f06-l01-customer-records.md)
