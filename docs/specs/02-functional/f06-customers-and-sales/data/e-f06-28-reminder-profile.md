🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 🛒 [F6 Customers and sales](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-F6-28 Reminder profile

# 🗃️ E-F6-28 Reminder profile

**Status:** ✅ specified

## Purpose

The sequence of reminders a customer receives for late invoices: when each step goes out, by which channel, and
whether the legal late penalties and the fixed recovery fee are added. Every customer record holds one
([E-F6-01](e-f06-01-customer-record.md)); the payment reminders and the formal notice follow it
([UC-F6-08](../use-cases/03-invoice-and-get-paid/uc-f06-08-remind-late-payers.md),
[BR-F6-05](../business-rules/br-f06-05-reminders-run-on-their-own.md)).

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| name | text | yes | unique in the company | - | Standard | no | no |
| steps | list of step rows | yes | at least one; the fields below | - | 3 days before, then 7, 15 and 30 days after | no | no |
| late penalties and fixed fee | yes or no | yes | as the country pack sets them, the fixed fee for business customers only (CR-FR-019) | yes | yes | no | no |
| default | yes or no | yes | one default profile per company | no | yes | no | no |
| state | Active, Archived | yes | the lifecycle below | Active | Active | no | no |

### Step fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| position | number | yes | 1 or more, in order | next | 4 | no | no |
| days from the due date | whole number | yes | negative before the due date, positive after; increasing | - | 30 | no | no |
| kind | reminder, formal notice | yes | a formal notice only as the last step | reminder | formal notice | no | no |
| channel | email, post | yes | post when the email bounced (UC-F6-08, 2e) | email | email | no | no |
| message | text | yes | a template of the company, in the customer's language | - | Reminder 3 | no | no |


## Relations

Its table is [`sales.reminder_profile`](../../../03-technical/data-model/tables/sales.md#salesreminder_profile).

```mermaid
erDiagram
  REMINDER_PROFILE ||--o{ CUSTOMER_RECORD : applies_to
  REMINDER_PROFILE ||--|{ STEP : holds
  PAYMENT_REMINDER }o--|| REMINDER_PROFILE : follows
```

- [E-F6-01 Customer record](e-f06-01-customer-record.md): each customer holds a reminder profile.
- [E-F6-21 Payment reminder](e-f06-21-payment-reminder.md): the steps sent follow the profile.
- [E-F6-22 Formal notice](e-f06-22-formal-notice.md): the last step of a profile.

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : accounting creates the profile, UC-F6-08
  Active --> Archived : the profile is no longer given to customers, UC-F6-08
  Archived --> Active : the profile is used again, UC-F6-08
```

## Indexes and search

By name, default and state.

## Retention

Kept as long as a customer or a reminder refers to it; an Archived profile is kept.

## Audit

Every change, since a change moves the reminders of every customer that holds the profile.

## Import and export

CSV import and export of profiles and steps.

## Used by

- [UC-F6-08 Remind late payers](../use-cases/03-invoice-and-get-paid/uc-f06-08-remind-late-payers.md)
- [UC-F6-17 Organise accounts with their timeline and
  emails](../use-cases/06-accounts-and-credit/uc-f06-17-organise-accounts-with-their-timeline-and-emails.md)

## Open questions

None.

---

⬅️ [E-F6-27 Warranty](e-f06-27-warranty.md) · ⬆️ [Up](README.md) ·
➡️ [E-F6-29 Direct debit mandate](e-f06-29-direct-debit-mandate.md)
