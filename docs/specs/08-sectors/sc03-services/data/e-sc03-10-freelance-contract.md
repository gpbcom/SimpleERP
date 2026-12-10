🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 💼 [SC03 Services](../README.md) › 🗃️ [Data](README.md) ›
🗃️ E-SC03-10 Freelance contract

# 🗃️ E-SC03-10 Freelance contract

**Status:** ✅ specified

## Purpose

A freelancer or subcontractor engaged.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| supplier, engagement | records | yes | - | - | J. D. (freelance), E-207 | no | no |
| documents, vigilance date | files, date | yes | BR-SC03-09 | - | 2026-10-02 | no | no |
| lending | yes, no | yes | BR-SC03-08 | no | no | no | no |

## Relations

Its table is
[`projects.subcontractor_assignment`](../../../03-technical/data-model/tables/projects.md#projectssubcontractor_assignment).

- **Refers to:** [E-F9-18 Project](../../../02-functional/f09-hr-and-projects/data/e-f09-18-project-and-task.md),
  [E-F7-01 Supplier record](../../../02-functional/f07-purchasing-and-stock/data/e-f07-01-supplier-record.md)
- **Lists it holds:** document
- **Referred to by:** [E-SC01-03 Site phase](../../sc01-construction/data/e-sc01-03-site-phase.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : BR-SC03-09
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

- [UC-SC03-09](../use-cases/03-deliver-and-record/uc-sc03-09-engage-freelancers-and-subcontractors.md)

## Open questions

None.

---

⬅️ [E-SC03-09 Revenue position](e-sc03-09-revenue-position.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC03-11 Skill](e-sc03-11-skill.md)
