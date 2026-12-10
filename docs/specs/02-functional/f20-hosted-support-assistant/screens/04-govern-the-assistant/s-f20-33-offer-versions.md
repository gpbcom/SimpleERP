🏠 [Specs](../../../../README.md) › 🧩 [Functional capabilities](../../../README.md) ›
🛟 [F20 Hosted support assistant (hosted edition)](../../README.md) › 🖥️ [Screens](../README.md) ›
🖥️ [Screens: FL-F20-04 Govern the AI assistant](README.md) › 🖥️ S-F20-33 Offer versions

# 🖥️ S-F20-33 Offer versions

**Status:** ✅ specified

## Personas

- [U48 Hosting engineer](../../../../01-users/personas/u48-hosting-engineer.md): publishes a new version.
- [U13 Owner](../../../../01-users/personas/u13-owner.md): reads the versions and the notice, on desktop and phone.
- [U07 Administrator](../../../../01-users/personas/u07-administrator.md): reads the versions and the notice.

## Purpose

Show every version of the hosted offer with its price, quotas, times and start date, and let the publisher publish a new
one with its 30 days of notice.

## Entry points

Hosted support assistant in the menu, Offer versions; the notice banner of [S-F20-19](s-f20-19-support-plans.md); the AI
assistant (BR-F3-34).

## Wireframe

```text
+---------------------------------------------------------------------------------------------+
| Offer versions                                                        [New version] (U48)   |
|---------------------------------------------------------------------------------------------|
| Version  State      Starts on    Price          AI tokens  Connector  Scraped  Storage       |
| 4        Announced  2027-01-15   published      2.5 M      quota      quota    quota GB      |
| 3        In force   2026-06-01   published      2 M        quota      quota    quota GB      |
| 2        Ended      2025-09-01   published      1.5 M      quota      quota    quota GB      |
|---------------------------------------------------------------------------------------------|
| Version 4: what changes against version 3                                                   |
|   AI tokens a month 2 M -> 2.5 M       Extra GB a month: unchanged                          |
|   First answer, urgent: 1 hour, unchanged       Availability: 99.5 % a month, unchanged     |
|   Applies from 2027-01-15, announced 2026-12-15 (31 days).                  [Open the notice]|
+---------------------------------------------------------------------------------------------+
| New version                                                                                 |
| Starts on [2027-01-15]  Price [......]  AI tokens [.....]  Connector calls [.....]          |
| Scraped pages [.....]  Storage GB [.....]  Extra GB a month [.....]  Calls [..]             |
| First answer: urgent [1] h   others [1] working day         [Check]  [Publish]  [Cancel]   |
+---------------------------------------------------------------------------------------------+
```

**Example images** (as drawn in its flow, light and dark, D120):

| Shows | Device | Light | Dark |
|---|---|---|---|
| FL-F20-04 step 6, U48 | desktop | ![FL-F20-04 step 6, U48, light](../../images/04-govern-the-assistant/u48-hosting-engineer/6-offer-versions-desktop-light.png) | ![FL-F20-04 step 6, U48, dark](../../images/04-govern-the-assistant/u48-hosting-engineer/6-offer-versions-desktop-dark.png) |
| FL-F20-04 step 6, U48 | phone | ![FL-F20-04 step 6, U48, light](../../images/04-govern-the-assistant/u48-hosting-engineer/6-offer-versions-phone-light.png) | ![FL-F20-04 step 6, U48, dark](../../images/04-govern-the-assistant/u48-hosting-engineer/6-offer-versions-phone-dark.png) |
| Error E2, U48 | desktop | ![Error E2, U48, light](../../images/04-govern-the-assistant/u48-hosting-engineer/e2-offer-versions-too-soon-desktop-light.png) | ![Error E2, U48, dark](../../images/04-govern-the-assistant/u48-hosting-engineer/e2-offer-versions-too-soon-desktop-dark.png) |
| Empty | desktop | ![Empty, light](../../images/states/s-f20-33-offer-versions-empty-desktop-light.png) | ![Empty, dark](../../images/states/s-f20-33-offer-versions-empty-desktop-dark.png) |
| Loading | desktop | ![Loading, light](../../images/states/s-f20-33-offer-versions-loading-desktop-light.png) | ![Loading, dark](../../images/states/s-f20-33-offer-versions-loading-desktop-dark.png) |
| Read-only | desktop | ![Read-only, light](../../images/states/s-f20-33-offer-versions-read-only-desktop-light.png) | ![Read-only, dark](../../images/states/s-f20-33-offer-versions-read-only-desktop-dark.png) |
| Offline | phone | ![Offline, light](../../images/states/s-f20-33-offer-versions-offline-phone-light.png) | ![Offline, dark](../../images/states/s-f20-33-offer-versions-offline-phone-dark.png) |

## Fields and columns

| Label | Data | Format | Editable | Required |
|---|---|---|---|---|
| Version | E-F20-12 version | number | no | yes |
| State | E-F20-12 state | badge: Announced, In force, Ended | no | yes |
| Starts on | E-F20-12 starts on | date | engineer, in a new version | yes |
| Price | E-F20-12 monthly price | amount excluding VAT | engineer, in a new version | yes |
| AI tokens, connector calls, scraped pages, storage in GB | E-F20-12 included quotas | whole numbers | engineer, in a new version | yes |
| Extra unit and extra GB prices | E-F20-12 prices | amounts excluding VAT | engineer, in a new version | yes |
| First answer, calls, service hours | E-F20-12 support times | hours, days, text | engineer, in a new version | yes |
| What changes | difference with the version in force | text | no | no |

## Actions

| Action | Where | Who | Result |
|---|---|---|---|
| New version | header | hosting engineer | opens the form, started from the version in force |
| Check | form | hosting engineer | shows what changes and the earliest start date (BR-F20-24) |
| Publish | form | hosting engineer | the version is Announced and every owner and administrator is told |
| Open the notice | row | owner, administrator | shows the notice as customers read it |

## States

- Normal: the versions, newest first, with the one in force marked, and what changes in an announced version.
- Empty: never empty: version 1 exists from the day the hosted edition starts.
- Loading: the headings and the table as placeholders; the values follow within 1 second (D408).
- Error: the error message pattern (D122); a start date less than 30 days away is refused with the earliest date, and a
  missing price or quota is named.
- Read-only: owners and administrators read; the form and the New version button are absent.
- Offline: The versions last loaded stay visible. Publishing needs the network: nothing is queued (D38).

Shown entities (VD-15): [E-F20-12 Hosted offer](../../data/e-f20-12-support-plan.md).

Entity states shown (VD-15):

| Entity | State | What changes | Personas | Images |
|---|---|---|---|---|
| E-F20-12 Hosted offer | Announced | Badge "Announced"; a new version starts here with the notice banner; next: In force (UC-F20-33) | U48, U13, U07 | `u48-hosting-engineer/s-f20-33-offer-versions-e-f20-12-support-plan-announced-{desktop,phone}-{light,dark}.png`, `u13-owner/s-f20-33-offer-versions-e-f20-12-support-plan-announced-{desktop,phone}-{light,dark}.png` |
| E-F20-12 Hosted offer | In force | Badge "In force"; the version customers are on; read-only; next: Ended (UC-F20-33) | U48, U13, U07 | `u48-hosting-engineer/s-f20-33-offer-versions-e-f20-12-support-plan-in-force-{desktop,phone}-{light,dark}.png`, `u13-owner/s-f20-33-offer-versions-e-f20-12-support-plan-in-force-{desktop,phone}-{light,dark}.png` |
| E-F20-12 Hosted offer | Ended | Badge "Ended"; kept for ever for invoices; read-only; final state | U48, U13, U07 | `u48-hosting-engineer/s-f20-33-offer-versions-e-f20-12-support-plan-ended-desktop-{light,dark}.png` |

State images: each name is a file under the capability's `images/states/` folder, one per device and theme the braces
list; step S8 (36k) draws them, and a system state has none. Rows without a hand-written text are derived from each
entity's Lifecycle (step 36j): the badge is the state's name, the next states are its transitions, and a final state is
read-only.

## Responsive behaviour

Desktop for the publisher; the owner reads the versions and the notice also on the phone.

## Accessibility

Labelled controls; prices, dates and states as text; the difference with the version in force is a list, not colour
alone.

## Components

- [C-03 Data table](../../../../04-ux/design-system/components/c-03-data-table.md)
- [C-02 Form field](../../../../04-ux/design-system/components/c-02-form-field.md)
- [C-10 Empty state](../../../../04-ux/design-system/components/c-10-empty-state.md)

## Shown in

- [FL-F20-04 Govern the AI assistant](../../flows/fl-f20-04-govern-the-assistant.md)

## Open questions

None.

---

⬅️ [S-F20-20 Export](s-f20-20-export.md) · ⬆️ [Up](README.md)
