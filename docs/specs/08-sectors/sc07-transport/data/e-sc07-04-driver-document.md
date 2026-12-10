🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🚛 [SC07 Transport and logistics](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC07-04 Driver document

# 🗃️ E-SC07-04 Driver document

**Status:** ✅ specified

## Purpose

A licence, card or training of a driver.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| driver, kind | records | yes | BR-SC07-05 | - | M. D., driver card | yes | no |
| valid to | date | yes | - | - | 2028-04 | no | no |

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
  [*] --> Active : UC-SC07-04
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

- [UC-SC07-04](../use-cases/02-fleet-and-drivers/uc-sc07-04-manage-drivers-and-their-documents.md)

## Open questions

None.

---

⬅️ [E-SC07-03 Fleet vehicle](e-sc07-03-fleet-vehicle.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC07-05 Consignment note](e-sc07-05-consignment-note.md)
