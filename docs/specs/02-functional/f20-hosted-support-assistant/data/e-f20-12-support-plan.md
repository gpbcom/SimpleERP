🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🛟 [F20 Hosted support assistant (hosted edition)](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F20-12 Hosted offer

# 🗃️ E-F20-12 Hosted offer

**Status:** ✅ specified

## Purpose

One row per version of the single hosted offer ([D374](../../../06-decisions/vision/d374-revenue-and-pricing.md)),
kept by the publisher: its price, the quotas it includes, its support times, its promises and the date it starts. There
are no plans: a customer is on the version in force, and a new version applies only after its notice
([BR-F20-24](../business-rules/br-f20-24-a-new-version-of-the-offer-applies-after-its-notice.md),
[D599](../../../06-decisions/foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md), point 1). The file name
keeps the old word "plan" so that links stay valid.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| version | whole number | yes | one more than the last version, never reused | 1 | 3 | no | no |
| state | choice: announced, in force, ended | yes | follows the dates, see Lifecycle | announced | in force | no | no |
| published on | date | yes | the day the publisher publishes it, never changed | today | 2026-12-15 | no | no |
| starts on | date | yes | at least 30 days after `published on`, except version 1 (BR-F20-24) | - | 2027-01-15 | no | no |
| monthly price | amount in EUR, excluding VAT | yes | 0 or more, as in the published price list | - | the published price | no | no |
| included AI tokens a month | whole number | yes | 0 or more | - | 2 000 000 | no | no |
| included connector calls a month | whole number | yes | 0 or more | - | the published quota | no | no |
| included scraped pages a month | whole number | yes | 0 or more | - | the published quota | no | no |
| included storage in GB | whole number | yes | 0 or more | - | the published quota | no | no |
| price of an extra unit | one amount per kind, in EUR excluding VAT | yes | as in the published price list | - | the published price | no | no |
| price of an extra GB a month | amount in EUR, excluding VAT | yes | as in the published price list | - | the published price | no | no |
| first answer, urgent request | hours | yes | 1 or more | 1 | 1 | no | no |
| first answer, other requests | working days | yes | 1 or more | 1 | 1 | no | no |
| service hours of the engineers | days and times, Paris time | yes | - | - | Monday to Friday, 8:00 to 19:00 | no | no |
| calls with an engineer a month | whole number | yes | 0 or more | - | 2 | no | no |
| price of an extra call | amount in EUR, excluding VAT | yes | as in the published price list | - | the published price | no | no |
| availability promise | percentage a month | yes | 99.5 for this version of the rules | 99.5 | 99.5 | no | no |
| maintenance window | day and times, Paris time | yes | Sunday 2:00 to 6:00, announced 7 days ahead, not counted | Sunday 2:00 to 6:00 | Sunday 2:00 to 6:00 | no | no |

## Relations

Its table is
[`support_assistant.hosted_offer`](../../../03-technical/data-model/tables/support-assistant.md#support_assistanthosted_offer).

```mermaid
erDiagram
  HOSTED_OFFER ||--o{ HOSTED_QUOTA : "sets the included units of"
  HOSTED_OFFER ||--o{ ENGINEER_CALL : "limits the calls of"
  HOSTED_OFFER ||--o{ SERVICE_CREDIT : "sets the targets of"
```

- [E-F22-05 Hosted quota](../../f22-unified-cost-management/data/e-f22-05-hosted-quota.md): each month's allowance of a
  company copies the included units of the version in force on the first day of the month.
- [E-F20-19 Engineer call](e-f20-19-engineer-call.md): booked inside the service hours and the calls a month.
- [E-F20-16 Service credit](e-f20-16-service-credit.md): computed against the promises of the version in force.
- [E-F20-13 Maintenance notice](e-f20-13-maintenance-notice.md): follows the maintenance window.

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Announced : the publisher publishes the version, UC-F20-33
  Announced --> InForce : its start date arrives, UC-F20-33
  InForce --> Ended : the next version starts, UC-F20-33
  Ended --> [*]
```

A version in force is never changed or deleted: a change is a new version. The first version has no announcement and
starts on the day it is published.

## Indexes and search

By version, by start date, by state.

## Retention

Kept for ever: an invoice and a service credit must show the version they applied.

## Audit

Every publication, with the publisher, the day and the version it follows.

## Import and export

CSV of the versions, for the publisher and the owner of a hosted company.

## Used by

- [UC-F20-19](../use-cases/04-govern-the-assistant/uc-f20-19-choose-a-support-plan-and-see-its-times.md)
- [UC-F20-33 Publish a new version of the hosted
  offer](../use-cases/04-govern-the-assistant/uc-f20-33-publish-a-new-version-of-the-hosted-offer.md)
- [UC-F20-24 Credit missed service-level targets](../use-cases/06-after-an-incident/uc-f20-24-credit-missed-service-level-targets.md)

## Open questions

None.

---

⬅️ [E-F20-11 Assistant policy](e-f20-11-assistant-policy.md) · ⬆️ [Up](README.md) ·
➡️ [E-F20-13 Maintenance notice](e-f20-13-maintenance-notice.md)
