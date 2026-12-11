🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
📣 [F5 Social media and marketing](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F5-05 Email or SMS campaign

# 🗃️ E-F5-05 Email or SMS campaign

**Status:** ✅ specified

## Purpose

An email or SMS campaign. Its send date and time follow the SMS sending window of
[UC-F5-09](../use-cases/05-benchmark-additions/uc-f05-09-send-sms-campaigns.md)
([D575](../../../06-decisions/foundations/d575-answers-of-2026-11-27-on-the-last-open-points.md),
[D573](../../../06-decisions/foundations/d573-precedence-between-spec-pages.md)).

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| channel | email, SMS | yes | - | - | email | no | no |
| audience | segment | yes | BR-F5-08 | - | Customers Lyon | no | no |
| variants | A, B | no | - | - | 2 subjects | no | no |
| send at | date and time | no | required to be Scheduled; for SMS, inside the sending window ([UC-F5-09](../use-cases/05-benchmark-additions/uc-f05-09-send-sms-campaigns.md)): by default 8:00 to 20:00, never on Sundays or public holidays, as the company may narrow it | now | Saturday 10:00 | no | no |
| state | draft, scheduled, sent | yes | - | draft | sent | no | no |

## Relations

Its table is [`marketing.campaign`](../../../03-technical/data-model/tables/marketing.md#marketingcampaign).

- **Refers to:** [E-F5-09 Contact segment](e-f05-09-contact-segment.md)
- **Lists it holds:** variant
- **Referred to by:** [E-F5-16 A/B test](e-f05-16-a-b-test.md), [E-F5-17 Campaign budget](e-f05-17-campaign-budget.md),
  [E-F5-13 Landing page and form](e-f05-13-landing-page-and-form.md),
  [E-SC16-17 Attendee message](../../../08-sectors/sc16-events-and-culture/data/e-sc16-17-attendee-message.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Draft : UC-F5-23
  Draft --> Scheduled : UC-F5-08
  Scheduled --> Sent : UC-F5-08
```

## Indexes and search

By name, date, owner.

## Retention

Kept for the period of its kind of record in the country pack (D293), or else its kind's default in the
[retention schedule](../../../05-non-functional/data-retention.md).

## Audit

Every change.

## Import and export

CSV.

## Used by

- [UC-F5-08](../use-cases/05-benchmark-additions/uc-f05-08-run-email-campaigns.md)
- [UC-F5-09](../use-cases/05-benchmark-additions/uc-f05-09-send-sms-campaigns.md)
- [UC-F5-16 Keep emails delivered](../use-cases/06-audiences-consent-and-journeys/uc-f05-16-keep-emails-delivered.md)
- [UC-F5-23 Track campaign budget, cost per lead and return](../use-cases/09-brand-tests-and-return-on-investment/uc-f05-23-track-campaign-budget-cost-per-lead-and-return.md)

## Open questions

None.

---

⬅️ [E-F5-04 Social message](e-f05-04-social-message.md) · ⬆️ [Up](README.md) ·
➡️ [E-F5-06 Journey](e-f05-06-journey.md)
