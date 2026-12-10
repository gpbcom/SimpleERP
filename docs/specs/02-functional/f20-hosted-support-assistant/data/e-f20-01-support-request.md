🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🛟 [F20 Hosted support assistant (hosted edition)](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F20-01 Support request

# 🗃️ E-F20-01 Support request

**Status:** ✅ specified

## Purpose

A customer's problem.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| company, author, title, status, offer version | records | yes | BR-F20-02 | open | Acme, admin, invoices fail, waiting for you | yes | no |

## Relations

Its table is
[`support_assistant.support_request`](../../../03-technical/data-model/tables/support-assistant.md#support_assistantsupport_request).

- **Refers to:** [E-F1-03 User](../../f01-administration/data/e-f01-03-user.md),
  [E-F20-12 Hosted offer](e-f20-12-support-plan.md)
- **Referred to by:** [E-F20-20 Access grant](e-f20-20-access-grant.md),
  [E-F20-05 Cluster reading](e-f20-05-cluster-reading.md),
  [E-F20-18 Support conversation export](e-f20-18-support-conversation-export.md),
  [E-F20-04 Diagnosis](e-f20-04-diagnosis.md), [E-F20-19 Engineer call](e-f20-19-engineer-call.md),
  [E-F20-06 Fix proposal](e-f20-06-fix-proposal.md), [E-F20-10 Rating](e-f20-10-rating.md)

## Lifecycle

```mermaid
stateDiagram-v2
  state "Waiting for you" as WaitingForYou
  [*] --> Open : UC-F20-01
  Open --> WaitingForYou : a question or an approval is asked, UC-F20-02
  WaitingForYou --> Open : the customer answers, UC-F20-02
  Open --> Fixed : the fix is checked, UC-F20-07
```

## Indexes and search

By number, date, partner.

## Retention

2 years after closing, then erased:
[CR-FR-052 Personal data kept no longer than needed](../../../10-country-packs/france/data-protection/cr-fr-052-storage-limitation.md).

## Audit

Every change.

## Import and export

CSV, FEC where relevant.

## Used by

- [UC-F20-01](../use-cases/01-talk-it-through/uc-f20-01-report-a-problem-in-plain-words.md)
- [UC-F20-02](../use-cases/01-talk-it-through/uc-f20-02-answer-clarifying-questions.md)
- [UC-F20-08](../use-cases/03-incidents/uc-f20-08-escalate-to-an-engineer.md)
- [UC-F20-09](../use-cases/01-talk-it-through/uc-f20-09-follow-the-request.md)
- [UC-F20-20](../use-cases/04-govern-the-assistant/uc-f20-20-export-a-support-conversation.md)
- [UC-F20-28 Report something broken from the screen](../use-cases/07-employees-help/uc-f20-28-report-something-broken-from-the-screen.md)

## Open questions

None.

---

⬆️ [Up](README.md) · ➡️ [E-F20-02 Message](e-f20-02-message.md)
