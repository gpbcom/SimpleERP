🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 💼 [SC03 Services](../README.md) › 🗃️ [Data](README.md) ›
🗃️ E-SC03-04 Staffing assignment

# 🗃️ E-SC03-04 Staffing assignment

**Status:** ✅ specified

## Purpose

A consultant on an engagement.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| engagement, consultant | records | yes | - | - | E-207, S. B. | yes | no |
| role, dates, load | text, dates, percent | yes | BR-SC03-04 | 100 % | Senior, Nov, 60 % | no | no |
| state | tentative, confirmed | yes | - | tentative | confirmed | no | no |

## Relations

Its table is
[`projects.resource_allocation`](../../../03-technical/data-model/tables/projects.md#projectsresource_allocation).

- **Refers to:** [E-F9-01 Employee record](../../../02-functional/f09-hr-and-projects/data/e-f09-01-employee-record.md),
  [E-F9-18 Project](../../../02-functional/f09-hr-and-projects/data/e-f09-18-project-and-task.md)
- **Referred to by:** [E-SC03-17 Assignment contract](e-sc03-17-assignment-contract.md),
  [E-SC03-15 Resource plan](e-sc03-15-resource-plan.md), [E-SC03-16 Staffing need](e-sc03-16-staffing-need.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Tentative : UC-SC03-04
  Tentative --> Confirmed : UC-SC03-03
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

- [UC-SC03-03](../use-cases/02-staff-and-plan/uc-sc03-03-staff-the-engagement.md)
- [UC-SC03-04](../use-cases/02-staff-and-plan/uc-sc03-04-plan-resources-and-utilisation.md)

## Open questions

None.

---

⬅️ [E-SC03-03 Rate card](e-sc03-03-rate-card.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC03-05 Timesheet](e-sc03-05-timesheet.md)
