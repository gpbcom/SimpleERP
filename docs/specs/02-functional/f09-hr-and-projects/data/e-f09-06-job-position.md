🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 👥 [F9 HR and projects](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-F9-06 Job position

# 🗃️ E-F9-06 Job position

**Status:** ✅ specified

## Purpose

A job to fill.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| title | text | yes | - | - | Site manager | no | no |
| salary range | money per period | no | - | - | 42,000 to 50,000 per year | no | no |
| skills, interviewers | lists | no | - | - | - | no | no |
| published | yes or no | yes | - | no | yes | no | no |

## Relations

Its table is [`hr.job_position`](../../../03-technical/data-model/tables/hr.md#hrjob_position).

- **Refers to:** [E-F1-03 User](../../f01-administration/data/e-f01-03-user.md) (optional)
- **Lists it holds:** interviewer
- **Referred to by:** [E-F9-07 Applicant](e-f09-07-applicant.md),
  [E-F9-36 Employee referral](e-f09-36-employee-referral.md), [E-F9-38 Job offer](e-f09-38-job-offer.md),
  [E-F9-44 Sourcing search](e-f09-44-sourcing-search.md),
  [E-F4-07 Evaluation grid](../../f04-meetings/data/e-f04-07-evaluation-grid.md),
  [E-F4-21 Interview debrief](../../f04-meetings/data/e-f04-21-interview-debrief.md),
  [E-F18-05 Job posting](../../f18-hosted-websites-and-domains/data/e-f18-05-job-posting.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : UC-F9-05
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

## Open questions

None.

---

⬅️ [E-F9-05 HR duty](e-f09-05-hr-duty.md) · ⬆️ [Up](README.md) · ➡️ [E-F9-07 Applicant](e-f09-07-applicant.md)
