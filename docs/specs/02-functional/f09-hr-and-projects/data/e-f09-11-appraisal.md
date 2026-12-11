🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 👥 [F9 HR and projects](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-F9-11 Appraisal

# 🗃️ E-F9-11 Appraisal

**Status:** ✅ specified

## Purpose

An appraisal and its goals.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| employee | employee | yes | - | - | Paul Martin | yes | no |
| template | link to [E-F9-55 Appraisal template](e-f09-55-appraisal-template.md) | yes | a visible template | - | Yearly review | no | no |
| kinds | self, manager, 360 | yes | - | - | self, manager | no | no |
| goals | list | no | - | - | B2 habilitation | no | no |

## Relations

Its table is [`hr.appraisal`](../../../03-technical/data-model/tables/hr.md#hrappraisal).

- **Refers to:** [E-F9-55 Appraisal template](e-f09-55-appraisal-template.md),
  [E-F9-01 Employee record](e-f09-01-employee-record.md),
  [E-F23-11 Goal](../../f23-what-if-simulation/data/e-f23-11-goal.md) (optional)
- **Lists it holds:** goal

- [E-F9-55 Appraisal template](e-f09-55-appraisal-template.md): the list value this record uses; a hidden value stays on
  the records that already use it

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : UC-F9-11
```

## Indexes and search

By number, date, partner.

## Retention

Kept for the period of its kind of record in the France country pack, not the accounting one. See
[CR-FR-047 HR records retention](../../../10-country-packs/france/labour/cr-fr-047-hr-records-retention.md).

## Audit

Every change.

## Import and export

CSV, FEC where relevant.

## Used by

- [UC-F9-11](../use-cases/04-grow/uc-f09-11-run-appraisals-and-track-skills.md)

## Open questions

None.

---

⬅️ [E-F9-10 Attendance](e-f09-10-attendance.md) · ⬆️ [Up](README.md) ·
➡️ [E-F9-12 Qualification](e-f09-12-certification.md)
