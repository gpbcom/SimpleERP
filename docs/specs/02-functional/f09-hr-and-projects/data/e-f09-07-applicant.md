🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 👥 [F9 HR and projects](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-F9-07 Applicant

# 🗃️ E-F9-07 Applicant

**Status:** ✅ specified

## Purpose

A candidate for a job.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| name, contact | text | yes | - | - | Karim B. | yes | no |
| job | job position | yes | - | - | Site manager | no | no |
| stage | link to [E-F9-56 Recruitment stage](e-f09-56-recruitment-stage.md) | yes | a visible stage | the first stage | Interview | no | no |
| source | board, referral, sourcing, site | yes | - | - | LinkedIn | no | no |
| kept until | date | yes | BR-F9-11 | +2 years | 2028-11-10 | no | no |

## Relations

Its table is [`hr.applicant`](../../../03-technical/data-model/tables/hr.md#hrapplicant).

- **Refers to:** [E-F9-06 Job position](e-f09-06-job-position.md),
  [E-F9-56 Recruitment stage](e-f09-56-recruitment-stage.md)
- **Referred to by:** [E-F9-36 Employee referral](e-f09-36-employee-referral.md),
  [E-F9-38 Job offer](e-f09-38-job-offer.md), [E-F9-45 Prospect](e-f09-45-prospect.md),
  [E-F4-20 Human review request](../../f04-meetings/data/e-f04-20-human-review-request.md),
  [E-F4-21 Interview debrief](../../f04-meetings/data/e-f04-21-interview-debrief.md)

- [E-F9-56 Recruitment stage](e-f09-56-recruitment-stage.md): the list value this record uses; a hidden value stays on
  the records that already use it

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : BR-F9-11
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

- [UC-F9-05](../use-cases/02-recruit/uc-f09-05-publish-jobs-and-source-candidates.md)
- [UC-F9-06](../use-cases/02-recruit/uc-f09-06-run-the-applicant-pipeline.md)
- [UC-F9-07](../use-cases/02-recruit/uc-f09-07-make-an-offer-and-hire.md)
- [UC-F9-08](../use-cases/02-recruit/uc-f09-08-run-referrals.md)

## Open questions

None.

---

⬅️ [E-F9-06 Job position](e-f09-06-job-position.md) · ⬆️ [Up](README.md) ·
➡️ [E-F9-08 Time-off allocation](e-f09-08-time-off-allocation.md)
