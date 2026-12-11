🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 💼 [SC03 Services](../README.md) › 🗃️ [Data](README.md) ›
🗃️ E-SC03-11 Skill

# 🗃️ E-SC03-11 Skill

**Status:** ✅ specified

## Purpose

A skill or certification of a consultant.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| consultant, skill | records | yes | - | - | S. B., cloud architecture | yes | no |
| level, expiry | 1 to 5, date | no | BR-SC03-13 | - | 4, 2027-06-30 | no | no |

## Relations

Its table is [`hr.qualification`](../../../03-technical/data-model/tables/hr.md#hrqualification).

- **Refers to:** [E-F9-01 Employee record](../../../02-functional/f09-hr-and-projects/data/e-f09-01-employee-record.md),
  [E-F9-30 Qualification type](../../../02-functional/f09-hr-and-projects/data/e-f09-30-qualification-type.md),
  [E-F9-31 Attribute reading](../../../02-functional/f09-hr-and-projects/data/e-f09-31-attribute-reading.md) (optional),
  [E-F1-03 User](../../../02-functional/f01-administration/data/e-f01-03-user.md) (optional)
- **Referred to by:** [E-SC03-16 Staffing need](e-sc03-16-staffing-need.md),
  [E-SC19-03 Check-up certificate](../../sc19-trades-and-home-services/data/e-sc19-03-check-up-certificate.md),
  [E-SC19-09 Label](../../sc19-trades-and-home-services/data/e-sc19-09-label.md),
  [E-SC19-10 Regulated record](../../sc19-trades-and-home-services/data/e-sc19-10-regulated-record.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> New : UC-SC03-13
  New --> Validated : UC-SC03-13
```

## Indexes and search

By number, date, partner.

## Retention

While the consultant is employed, then per
[CR-FR-047 HR records retention](../../../10-country-packs/france/labour/cr-fr-047-hr-records-retention.md).

## Audit

Every change.

## Import and export

CSV, FEC where relevant.

## Used by

- [UC-SC03-03](../use-cases/02-staff-and-plan/uc-sc03-03-staff-the-engagement.md)
- [UC-SC03-13](../use-cases/05-client-and-people/uc-sc03-13-manage-consultants-skills-and-certifications.md)

## Open questions

None.

---

⬅️ [E-SC03-10 Freelance contract](e-sc03-10-freelance-contract.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC03-12 Shared item](e-sc03-12-shared-item.md)
