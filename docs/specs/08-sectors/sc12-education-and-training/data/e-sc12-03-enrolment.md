🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🎓 [SC12 Education and training](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC12-03 Enrolment

# 🗃️ E-SC12-03 Enrolment

**Status:** ✅ specified

## Purpose

A learner on a session.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| learner, session | records | yes | - | - | J. Martin, S-41 | yes | no |
| state | enrolled, attended, completed, cancelled | yes | - | enrolled | completed | no | no |

## Relations

Its table is [`sc12.enrolment`](../../../03-technical/data-model/tables/sc12.md#sc12enrolment).

- **Refers to:** [E-F5-18 Contact](../../../02-functional/f05-social-media/data/e-f05-18-contact.md),
  [E-SC12-02 Course session](e-sc12-02-course-session.md)
- **Referred to by:** [E-SC12-20 Apprenticeship contract](e-sc12-20-apprenticeship-contract.md),
  [E-SC12-06 Attendance sheet](e-sc12-06-attendance-sheet.md),
  [E-SC12-08 Completion certificate](e-sc12-08-completion-certificate.md),
  [E-SC12-09 Survey answer](e-sc12-09-survey-answer.md), [E-SC12-05 Training funding](e-sc12-05-training-funding.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Enrolled : UC-SC12-03
  Enrolled --> Attended : UC-SC12-05
  Attended --> Completed : UC-SC12-03
  Enrolled --> Cancelled : UC-SC12-03
  Attended --> Cancelled : UC-SC12-03
```

## Indexes and search

By number, date, partner.

## Retention

For the legal periods, then deleted:
[CR-FR-052 Personal data kept no longer than needed](../../../10-country-packs/france/data-protection/cr-fr-052-storage-limitation.md).

## Audit

Every change.

## Import and export

CSV, FEC where relevant.

## Used by

- [UC-SC12-03](../use-cases/02-enrol-and-fund/uc-sc12-03-enrol-learners-with-quotes-and-agreements.md)
- [UC-SC12-05](../use-cases/02-enrol-and-fund/uc-sc12-05-send-invitations-and-needs-assessments.md)

## Open questions

None.

---

⬅️ [E-SC12-02 Course session](e-sc12-02-course-session.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC12-04 Training agreement](e-sc12-04-training-agreement.md)
