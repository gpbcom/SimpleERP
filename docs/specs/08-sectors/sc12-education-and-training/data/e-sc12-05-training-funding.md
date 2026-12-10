🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🎓 [SC12 Education and training](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC12-05 Training funding

# 🗃️ E-SC12-05 Training funding

**Status:** ✅ specified

## Purpose

A learner's funding decision; the funder's agreement with its share and cap is the shared
[E-F6-14 Funder agreement](../../../02-functional/f06-customers-and-sales/data/e-f06-14-funder-agreement.md),
[UC-F6-20](../../../02-functional/f06-customers-and-sales/use-cases/07-special-invoicing/uc-f06-20-invoice-several-payers-with-funders-and-caps.md).

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| enrolment, funder, share | records | yes | BR-SC12-05 | - | J. Martin, skills operator, 540 | no | no |
| state | requested, granted, refused | yes | - | requested | granted | no | no |

## Relations

Its table is [`sc12.training_funding`](../../../03-technical/data-model/tables/sc12.md#sc12training_funding).

- **Refers to:**
  [E-F6-14 Funder agreement](../../../02-functional/f06-customers-and-sales/data/e-f06-14-funder-agreement.md),
  [E-SC12-03 Enrolment](e-sc12-03-enrolment.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Requested : UC-SC12-04
  Requested --> Granted : UC-SC12-04
  Requested --> Refused : UC-SC12-04
```

## Indexes and search

By number, date, partner.

## Retention

As an accounting record:
[CR-FR-002 Accounting records kept 10 years](../../../10-country-packs/france/accounting/cr-fr-002-accounting-records-kept-ten-years.md).

## Audit

Every change.

## Import and export

CSV, FEC where relevant.

## Used by

- [UC-SC12-04](../use-cases/02-enrol-and-fund/uc-sc12-04-get-funding.md)

## Open questions

None.

---

⬅️ [E-SC12-04 Training agreement](e-sc12-04-training-agreement.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC12-06 Attendance sheet](e-sc12-06-attendance-sheet.md)
