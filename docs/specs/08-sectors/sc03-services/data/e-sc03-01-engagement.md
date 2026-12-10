🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 💼 [SC03 Services](../README.md) › 🗃️ [Data](README.md) ›
🗃️ E-SC03-01 Engagement

# 🗃️ E-SC03-01 Engagement

**Status:** ✅ specified

## Purpose

A client engagement.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| reference, client | text, contact | yes | unique | auto | E-207, Acme | no | no |
| model | time, fixed, milestones, retainer | yes | BR-SC03-06 | time | fixed | no | no |
| budget, estimate at completion | amounts | yes | - | - | 120 000, 128 000 | no | no |
| state | pre-sales, running, closed | yes | BR-SC03-02 | pre-sales | running | no | no |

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
  [E-SC01-10 Acceptance record](../../sc01-construction/data/e-sc01-10-acceptance-record.md),
  [E-SC01-13 As-built file](../../sc01-construction/data/e-sc01-13-as-built-file.md),
  [E-SC01-16 Off-plan lot](../../sc01-construction/data/e-sc01-16-off-plan-lot.md),
  [E-SC01-15 Revision formula](../../sc01-construction/data/e-sc01-15-revision-formula.md) and 18 others, shown on the
  [interactive page](../../../03-technical/data-model/data-model.html)

## Lifecycle

```mermaid
stateDiagram-v2
  state "Pre-sales" as PreSales
  [*] --> PreSales : UC-SC03-01
  PreSales --> Running : UC-SC03-01
  Running --> Closed : UC-SC03-10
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

- [UC-SC03-01](../use-cases/01-win-and-price/uc-sc03-01-win-an-engagement-and-write-its-statement-of-work.md)
- [UC-SC03-10](../use-cases/04-bill-and-recognise/uc-sc03-10-follow-the-engagement-s-budget-and-margin.md)
- [UC-SC03-15](../use-cases/03-deliver-and-record/uc-sc03-15-ask-the-assistant-about-an-engagement.md)

## Open questions

None.

---

⬆️ [Up](README.md) · ➡️ [E-SC03-02 Statement of work](e-sc03-02-statement-of-work.md)
