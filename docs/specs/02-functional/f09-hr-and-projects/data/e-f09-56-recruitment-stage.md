🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 👥 [F9 HR and projects](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-F9-56 Recruitment stage

# 🗃️ E-F9-56 Recruitment stage

**Status:** ✅ specified

## Purpose

A stage an applicant goes through, such as New, Interview or Hired, with its place in the order and whether it ends
the process ([D599](../../../06-decisions/foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md), point 6;
[UC-F9-48](../use-cases/15-work-location-headcount-and-learning/uc-f09-48-manage-the-hr-lists.md)).

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| name | text | yes | up to 80 characters; unique among the company's recruitment stages | - | Interview | no | no |
| order | number | yes | whole number from 1; each visible stage has its own place | after the last stage | 3 | no | no |
| ends the process | yes or no | yes | yes: an applicant in this stage is no longer in the pipeline, and its term starts, [BR-F9-11](../business-rules/br-f09-11-candidate-data-has-a-term.md) | no | no | no | no |
| origin | choice | yes | country pack, company | country pack for a starting value, company for one HR adds | country pack | no | no |
| state | choice | yes | active, hidden; the lifecycle below | active | active | no | no |

## Relations

Its table is [`hr.recruitment_stage`](../../../03-technical/data-model/tables/hr.md#hrrecruitment_stage).

```mermaid
erDiagram
  RECRUITMENT_STAGE ||--o{ APPLICANT : "holds"
```

- [E-F9-07 Applicant](e-f09-07-applicant.md): its `stage` is a recruitment stage

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : HR starts from the country pack's value or adds its own, UC-F9-48
  Active --> Hidden : HR hides it, UC-F9-48
  Hidden --> Active : HR shows it again, UC-F9-48
```

A value already used is hidden, never deleted
([BR-F9-47](../business-rules/br-f09-47-hr-lists-start-with-the-country-pack-and-hide-used-values.md)): a hidden value
is no longer offered for new records, and the records that use it keep it. A value never used may be deleted. At least
one stage that ends the process stays visible, so that an applicant can always leave the pipeline.

## Indexes and search

By order, name, state and origin; filter "hidden".

## Retention

Kept for the period of its kind of record in the France country pack, not the accounting one. See
[CR-FR-047 HR records retention](../../../10-country-packs/france/labour/cr-fr-047-hr-records-retention.md).

## Audit

Every change.

## Import and export

CSV export; the starting values are imported from the country pack, never from a file.

## Used by

- [UC-F9-48 Manage the HR lists](../use-cases/15-work-location-headcount-and-learning/uc-f09-48-manage-the-hr-lists.md)
- [UC-F9-06 Run the applicant pipeline](../use-cases/02-recruit/uc-f09-06-run-the-applicant-pipeline.md)

## Open questions

None.

---

⬅️ [E-F9-55 Appraisal template](e-f09-55-appraisal-template.md) · ⬆️ [Up](README.md) ·
➡️ [E-F9-57 Project step](e-f09-57-project-step.md)
