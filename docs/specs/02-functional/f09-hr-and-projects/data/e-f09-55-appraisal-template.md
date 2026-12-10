🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 👥 [F9 HR and projects](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-F9-55 Appraisal template

# 🗃️ E-F9-55 Appraisal template

**Status:** ✅ specified

## Purpose

The form of an appraisal, with its questions and how often it runs, such as the yearly review
([D599](../../../06-decisions/foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md), point 6;
[UC-F9-48](../use-cases/15-work-location-headcount-and-learning/uc-f09-48-manage-the-hr-lists.md)).

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| name | text | yes | up to 80 characters; unique among the company's appraisal templates | - | Yearly review | no | no |
| questions | ordered list of question, each with its text, its answer kind (text, score from 1 to 5, yes or no) and who answers (employee, manager) | yes | at least 1; up to 50 | - | How did the year go? (text, employee) | no | no |
| rhythm | choice | yes | once, yearly, every six months, every quarter | yearly | yearly | no | no |
| origin | choice | yes | country pack, company | country pack for a starting value, company for one HR adds | country pack | no | no |
| state | choice | yes | active, hidden; the lifecycle below | active | active | no | no |

## Relations

Its table is [`hr.appraisal_template`](../../../03-technical/data-model/tables/hr.md#hrappraisal_template).

```mermaid
erDiagram
  APPRAISAL_TEMPLATE ||--o{ APPRAISAL : "is the form of"
```

- [E-F9-11 Appraisal](e-f09-11-appraisal.md): its `template` is an appraisal template

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : HR starts from the country pack's value or adds its own, UC-F9-48
  Active --> Hidden : HR hides it, UC-F9-48
  Hidden --> Active : HR shows it again, UC-F9-48
```

A value already used is hidden, never deleted
([BR-F9-47](../business-rules/br-f09-47-hr-lists-start-with-the-country-pack-and-hide-used-values.md)): a hidden value
is no longer offered for new records, and the records that use it keep it. A value never used may be deleted. Changing
the questions never changes an appraisal already started: it keeps the questions it began with.

## Indexes and search

By name, rhythm, state and origin; filter "hidden".

## Retention

Kept for the period of its kind of record in the France country pack, not the accounting one. See
[CR-FR-047 HR records retention](../../../10-country-packs/france/labour/cr-fr-047-hr-records-retention.md).

## Audit

Every change.

## Import and export

CSV export; the starting values are imported from the country pack, never from a file.

## Used by

- [UC-F9-48 Manage the HR lists](../use-cases/15-work-location-headcount-and-learning/uc-f09-48-manage-the-hr-lists.md)
- [UC-F9-11 Run appraisals and track skills](../use-cases/04-grow/uc-f09-11-run-appraisals-and-track-skills.md)

## Open questions

None.

---

⬅️ [E-F9-54 Approval type](e-f09-54-approval-type.md) · ⬆️ [Up](README.md) ·
➡️ [E-F9-56 Recruitment stage](e-f09-56-recruitment-stage.md)
