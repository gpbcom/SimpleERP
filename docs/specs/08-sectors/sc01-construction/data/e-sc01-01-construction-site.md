🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🏗️ [SC01 Construction](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC01-01 Construction site

# 🗃️ E-SC01-01 Construction site

**Status:** ✅ specified

## Purpose

A construction site.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| reference, name | text | yes | unique | auto | S-14, Villa Martin | no | no |
| customer, address | contact, address | yes | - | - | J. Martin, Lyon | yes | no |
| lots, budget | list, amount | yes | - | - | 4 lots, 182 000 EUR | no | yes |
| state | planned, running, accepted, closed | yes | - | planned | running | no | no |

## Relations

Its table is [`projects.project`](../../../03-technical/data-model/tables/projects.md#projectsproject).

- **Refers to:** [E-F1-03 User](../../../02-functional/f01-administration/data/e-f01-03-user.md),
  [E-F2-01 Custom field](../../../02-functional/f02-no-code-configuration/data/e-f02-01-custom-field.md) (optional)
- **Lists it holds:** milestone
- **Referred to by:**
  [E-F22-09 Allocation rule](../../../02-functional/f22-unified-cost-management/data/e-f22-09-allocation-rule.md),
  [E-F9-51 Change request](../../../02-functional/f09-hr-and-projects/data/e-f09-51-change-request.md),
  [E-F9-37 Field worksheet](../../../02-functional/f09-hr-and-projects/data/e-f09-37-field-worksheet.md),
  [E-F9-58 Project task](../../../02-functional/f09-hr-and-projects/data/e-f09-58-project-task.md),
  [E-F9-25 Resource allocation](../../../02-functional/f09-hr-and-projects/data/e-f09-25-resource-allocation.md),
  [E-F9-27 Subcontractor assignment](../../../02-functional/f09-hr-and-projects/data/e-f09-27-subcontractor-assignment.md),
  [E-F9-17 Timesheet line](../../../02-functional/f09-hr-and-projects/data/e-f09-17-timesheet-line.md),
  [E-F7-02 Purchase request](../../../02-functional/f07-purchasing-and-stock/data/e-f07-02-purchase-request.md),
  [E-SC01-10 Acceptance record](e-sc01-10-acceptance-record.md), [E-SC01-13 As-built file](e-sc01-13-as-built-file.md),
  [E-SC01-16 Off-plan lot](e-sc01-16-off-plan-lot.md), [E-SC01-15 Revision formula](e-sc01-15-revision-formula.md) and
  18 others, shown on the [interactive page](../../../03-technical/data-model/data-model.html)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Planned : UC-SC01-01
  Planned --> Running : UC-SC01-01
  Running --> Accepted : UC-SC01-01
  Accepted --> Closed : UC-SC01-14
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

- [UC-SC01-01](../use-cases/01-win-the-work/uc-sc01-01-open-a-site.md)
- [UC-SC01-14](../use-cases/04-bill-and-subcontract/uc-sc01-14-follow-site-profitability.md)
- [UC-SC01-15](../use-cases/03-run-the-site/uc-sc01-15-ask-the-assistant-about-a-site.md)

## Open questions

None.

---

⬆️ [Up](README.md) · ➡️ [E-SC01-02 Quote lot](e-sc01-02-quote-lot.md)
