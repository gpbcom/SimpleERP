🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🏭 [SC05 Manufacturing](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC05-13 Operation qualification

# 🗃️ E-SC05-13 Operation qualification

**Status:** ✅ specified

## Purpose

A person's qualification for an operation.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| person, operation | records | yes | BR-SC05-13 | - | P. N., welding | yes | no |
| valid to | date | no | - | - | 2027-11 | no | no |

## Relations

Its table is [`hr.qualification`](../../../03-technical/data-model/tables/hr.md#hrqualification).

- **Refers to:** [E-F9-01 Employee record](../../../02-functional/f09-hr-and-projects/data/e-f09-01-employee-record.md),
  [E-F9-30 Qualification type](../../../02-functional/f09-hr-and-projects/data/e-f09-30-qualification-type.md),
  [E-F9-31 Attribute reading](../../../02-functional/f09-hr-and-projects/data/e-f09-31-attribute-reading.md) (optional),
  [E-F1-03 User](../../../02-functional/f01-administration/data/e-f01-03-user.md) (optional)
- **Referred to by:** [E-SC03-16 Staffing need](../../sc03-services/data/e-sc03-16-staffing-need.md),
  [E-SC19-03 Check-up certificate](../../sc19-trades-and-home-services/data/e-sc19-03-check-up-certificate.md),
  [E-SC19-09 Label](../../sc19-trades-and-home-services/data/e-sc19-09-label.md),
  [E-SC19-10 Regulated record](../../sc19-trades-and-home-services/data/e-sc19-10-regulated-record.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : UC-SC05-13
```

## Indexes and search

By number, date, partner.

## Retention

Kept for the period of its kind of record in the country pack (D293), or else its kind's default in the
[retention schedule](../../../05-non-functional/data-retention.md).

## Audit

Every change.

## Import and export

CSV, FEC where relevant.

## Used by

- [UC-SC05-13](../use-cases/05-suppliers-and-customers/uc-sc05-13-qualify-staff-for-operations.md)

## Open questions

None.

---

⬅️ [E-SC05-12 Instrument](e-sc05-12-instrument.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC05-14 Management review](e-sc05-14-management-review.md)
