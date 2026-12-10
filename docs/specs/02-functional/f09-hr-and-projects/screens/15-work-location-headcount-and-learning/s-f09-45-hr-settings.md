🏠 [Specs](../../../../README.md) › 🧩 [Functional capabilities](../../../README.md) ›
👥 [F9 HR and projects](../../README.md) › 🖥️ [Screens](../README.md) › 🖥️ [Screens: FL-F9-15](README.md) ›
🖥️ S-F9-45 HR settings

# 🖥️ S-F9-45 HR settings

**Status:** ✅ specified

## Personas

- [U06 Human resources](../../../../01-users/personas/u06-hr.md): manages the four lists, on a desktop, and reads them
  on a phone.

## Purpose

Manage on one screen the time-off types, the approval types, the appraisal templates and the recruitment stages, each
list starting with the country pack's values
([BR-F9-47](../../business-rules/br-f09-47-hr-lists-start-with-the-country-pack-and-hide-used-values.md)).

## Entry points

HR and projects › Settings › HR settings; the link "Manage types" beside a list in the time-off, approval, appraisal and
recruitment forms; the AI assistant
([BR-F3-34](../../../f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md)).

## Wireframe

```text
+---------------------------------------------------------------------------------------------+
| HR settings                                                                                 |
| [Time-off types] [Approval types] [Appraisal templates] [Recruitment stages]   [+ Add]      |
| ------------------------------------------------------------------------------------------- |
| NAME            UNIT     PAID   ALLOCATION   APPROVAL   DOCUMENT   ORIGIN        STATE       |
| Paid leave      days     yes    yes          yes        no         Country pack  Active      |
| Sick leave      days     yes    no           no         yes        Country pack  Active      |
| Unpaid leave    days     no     no           yes        no         Country pack  Hidden  [Show]|
| Study day       days     yes    no           yes        no         Company       Active      |
|                                                                [Edit] [Hide] [Delete]       |
+---------------------------------------------------------------------------------------------+
```

Example images of the empty, loading, read-only and offline states, drawn in the image round
([D120](../../../../06-decisions/ux/d120-png-mockups.md)): `s-f09-45-hr-settings-empty-desktop-{light,dark}.png`,
`s-f09-45-hr-settings-empty-phone-{light,dark}.png`, `s-f09-45-hr-settings-loading-desktop-{light,dark}.png`,
`s-f09-45-hr-settings-loading-phone-{light,dark}.png`, `s-f09-45-hr-settings-offline-desktop-{light,dark}.png`,
`s-f09-45-hr-settings-offline-phone-{light,dark}.png`, `s-f09-45-hr-settings-read-only-desktop-{light,dark}.png`,
`s-f09-45-hr-settings-read-only-phone-{light,dark}.png`.

**Example images** (drawn in the image round, light and dark, D120):

| Shows | Device | Light | Dark |
|---|---|---|---|
| Empty | desktop | ![Empty, light](../../images/states/s-f09-45-hr-settings-empty-desktop-light.png) | ![Empty, dark](../../images/states/s-f09-45-hr-settings-empty-desktop-dark.png) |
| Loading | desktop | ![Loading, light](../../images/states/s-f09-45-hr-settings-loading-desktop-light.png) | ![Loading, dark](../../images/states/s-f09-45-hr-settings-loading-desktop-dark.png) |
| Read-only | desktop | ![Read-only, light](../../images/states/s-f09-45-hr-settings-read-only-desktop-light.png) | ![Read-only, dark](../../images/states/s-f09-45-hr-settings-read-only-desktop-dark.png) |
| Offline | desktop | ![Offline, light](../../images/states/s-f09-45-hr-settings-offline-desktop-light.png) | ![Offline, dark](../../images/states/s-f09-45-hr-settings-offline-desktop-dark.png) |

## Fields and columns

| Label | Data | Format | Editable | Required |
|---|---|---|---|---|
| Name | name of the value, E-F9-53 to E-F9-56 | text | yes | yes |
| Unit | E-F9-53 unit | days, half-days, hours | yes | yes (time-off types) |
| Paid, allocation, approval, document | E-F9-53 | yes or no | yes | yes (time-off types) |
| Approvers and fields | E-F9-54 approvers and fields | ordered list | yes | approvers yes (approval types) |
| Questions and rhythm | E-F9-55 questions and rhythm | ordered list and choice | yes | questions yes (appraisal templates) |
| Order and ends the process | E-F9-56 order and ends the process | number and yes or no | yes | yes (recruitment stages) |
| Origin | origin | Country pack or Company | no | yes |
| State | state | badge: Active, Hidden | by action | yes |

## Actions

| Action | Where | Who may use it | Result |
|---|---|---|---|
| Add | header | HR | a new value of the open list, with the origin Company (UC-F9-48) |
| Edit | row | HR | the value changes; records already made keep what they had |
| Hide | row | HR | the value is no longer offered; records that use it keep it (BR-F9-47) |
| Show | hidden row | HR | the value is offered again |
| Delete | row | HR | only a value no record uses; refused otherwise, with Hide offered |
| Reorder | recruitment stages | HR | the stages take the new order |

## States

- Normal: the open list with its values, their origin and their state.
- Empty: "No value yet": for a company with no country pack, with Add.
- Loading: skeleton rows in place of the list ([C-03](../../../../04-ux/design-system/components/c-03-data-table.md));
  actions are disabled until it has loaded.
- Error: the error message pattern ([D122](../../../../06-decisions/ux/d122-error-message-standard.md)); a value in use
  that is deleted, or the last stage that ends the process that is hidden, is refused with the reason.
- Read-only: a role that may only read: the lists are shown with no action.
- Offline: Not available offline: a back-office screen on live, shared data
  ([D38](../../../../06-decisions/ux/d38-offline-field-tasks.md): only today's schedule, time and intervention records
  work offline). The app shows that it is offline and reloads the screen when the network is back.

Shown entities (VD-15): [E-F9-53 Time-off type](../../data/e-f09-53-time-off-type.md),
[E-F9-54 Approval type](../../data/e-f09-54-approval-type.md),
[E-F9-55 Appraisal template](../../data/e-f09-55-appraisal-template.md),
[E-F9-56 Recruitment stage](../../data/e-f09-56-recruitment-stage.md).

Entity states shown (VD-15):

| Entity | State | What changes | Personas | Images |
|---|---|---|---|---|
| E-F9-53 Time-off type | Active | Badge "Active"; a new record starts here, from the country pack or added by HR; next: Hidden (UC-F9-48); fields editable within the role | U06 | `u06-hr/s-f09-45-hr-settings-e-f09-53-time-off-type-active-{desktop,phone}-{light,dark}.png` |
| E-F9-53 Time-off type | Hidden | Badge "Hidden"; greyed in the list and no longer offered in forms; next: Active (UC-F9-48); the records that use it keep it | U06 | `u06-hr/s-f09-45-hr-settings-e-f09-53-time-off-type-hidden-{desktop,phone}-{light,dark}.png` |
| E-F9-54 Approval type | Active | Badge "Active"; a new record starts here, from the country pack or added by HR; next: Hidden (UC-F9-48); fields editable within the role | U06 | `u06-hr/s-f09-45-hr-settings-e-f09-54-approval-type-active-{desktop,phone}-{light,dark}.png` |
| E-F9-54 Approval type | Hidden | Badge "Hidden"; greyed in the list and no longer offered in forms; next: Active (UC-F9-48); the records that use it keep it | U06 | `u06-hr/s-f09-45-hr-settings-e-f09-54-approval-type-hidden-{desktop,phone}-{light,dark}.png` |
| E-F9-55 Appraisal template | Active | Badge "Active"; a new record starts here, from the country pack or added by HR; next: Hidden (UC-F9-48); fields editable within the role | U06 | `u06-hr/s-f09-45-hr-settings-e-f09-55-appraisal-template-active-{desktop,phone}-{light,dark}.png` |
| E-F9-55 Appraisal template | Hidden | Badge "Hidden"; greyed in the list and no longer offered in forms; next: Active (UC-F9-48); the records that use it keep it | U06 | `u06-hr/s-f09-45-hr-settings-e-f09-55-appraisal-template-hidden-{desktop,phone}-{light,dark}.png` |
| E-F9-56 Recruitment stage | Active | Badge "Active"; a new record starts here, from the country pack or added by HR; next: Hidden (UC-F9-48); fields editable within the role | U06 | `u06-hr/s-f09-45-hr-settings-e-f09-56-recruitment-stage-active-{desktop,phone}-{light,dark}.png` |
| E-F9-56 Recruitment stage | Hidden | Badge "Hidden"; greyed in the list and no longer offered in forms; next: Active (UC-F9-48); the records that use it keep it | U06 | `u06-hr/s-f09-45-hr-settings-e-f09-56-recruitment-stage-hidden-{desktop,phone}-{light,dark}.png` |

State images: each name is a file under the capability's `images/states/` folder, one per persona, device and theme; the
image round draws them. Rows are derived from each entity's Lifecycle: the badge is the state's name, the next states
are its transitions.

## Responsive behaviour

On a phone, HR reads each list as cards and may hide or show a value; adding and editing are on a desktop.

## Accessibility

State and origin are words, not only colours; each tab is reachable by keyboard; a refusal names the field and the
reason.

## Components

- [C-02 Form field](../../../../04-ux/design-system/components/c-02-form-field.md)
- [C-03 Data table](../../../../04-ux/design-system/components/c-03-data-table.md)
- [C-01 Button](../../../../04-ux/design-system/components/c-01-button.md)

## Shown in

- [FL-F9-15 Work location, headcount, careers and
  learning](../../flows/fl-f09-15-work-location-headcount-and-learning.md)

## Open questions

None.

---

⬅️ [S-F9-44 Online courses](s-f09-44-online-courses.md) · ⬆️ [Up](README.md) ·
➡️ [S-F9-46 Project steps](s-f09-46-project-steps.md)
