🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🌐 [F18 Hosted websites and domains (hosted edition)](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F18-06 Application

# 🗃️ E-F18-06 Application

**Status:** ✅ specified

## Purpose

An application from any channel.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| candidate, opening, channels, stage | records | yes | BR-F18-08, BR-F18-09 | - | C-88, Carer, site+Indeed, interview | yes | yes |

## Relations

Its table is [`hr.applicant`](../../../03-technical/data-model/tables/hr.md#hrapplicant).

- **Refers to:** [E-F9-06 Job position](../../f09-hr-and-projects/data/e-f09-06-job-position.md),
  [E-F9-56 Recruitment stage](../../f09-hr-and-projects/data/e-f09-56-recruitment-stage.md)
- **Referred to by:** [E-F9-36 Employee referral](../../f09-hr-and-projects/data/e-f09-36-employee-referral.md),
  [E-F9-38 Job offer](../../f09-hr-and-projects/data/e-f09-38-job-offer.md),
  [E-F9-45 Prospect](../../f09-hr-and-projects/data/e-f09-45-prospect.md),
  [E-F4-20 Human review request](../../f04-meetings/data/e-f04-20-human-review-request.md),
  [E-F4-21 Interview debrief](../../f04-meetings/data/e-f04-21-interview-debrief.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Interview : UC-F18-07
  Interview --> New : UC-F18-07
  Interview --> Rejected : BR-F18-09
```

## Indexes and search

By number, date, partner.

## Retention

Unsuccessful candidates:
[CR-FR-195 Candidates' personal data](../../../10-country-packs/france/data-protection/cr-fr-195-candidate-data.md).

## Audit

Every change.

## Import and export

CSV, FEC where relevant.

## Used by

- [UC-F18-06](../use-cases/02-careers/uc-f18-06-post-openings-to-linkedin-and-indeed.md)
- [UC-F18-07](../use-cases/02-careers/uc-f18-07-handle-one-pipeline-of-applications.md)

## Open questions

None.

---

⬅️ [E-F18-05 Job posting](e-f18-05-job-posting.md) · ⬆️ [Up](README.md) · ➡️ [E-F18-07 Domain](e-f18-07-domain.md)
