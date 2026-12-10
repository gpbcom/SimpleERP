🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🎓 [SC12 Education and training](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC12-11 Trainer profile

# 🗃️ E-SC12-11 Trainer profile

**Status:** ✅ specified

## Purpose

A trainer and their skills.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| person, skills, availability | records | yes | BR-SC12-09 | - | U39, Excel, Mon-Thu | yes | no |

## Relations

Its table is [`sc12.trainer_profile`](../../../03-technical/data-model/tables/sc12.md#sc12trainer_profile).

- **Refers to:** [E-F9-01 Employee record](../../../02-functional/f09-hr-and-projects/data/e-f09-01-employee-record.md)
  (optional),
  [E-F7-01 Supplier record](../../../02-functional/f07-purchasing-and-stock/data/e-f07-01-supplier-record.md) (optional)
- **Lists it holds:** availability
- **Referred to by:** [E-SC12-02 Course session](e-sc12-02-course-session.md),
  [E-SC12-21 Driving lesson](e-sc12-21-driving-lesson.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : BR-SC12-09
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

- [UC-SC12-11](../use-cases/01-offer-and-sessions/uc-sc12-11-manage-trainers.md)

## Open questions

None.

---

⬅️ [E-SC12-10 Training invoice](e-sc12-10-training-invoice.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC12-12 Quality evidence](e-sc12-12-quality-evidence.md)
