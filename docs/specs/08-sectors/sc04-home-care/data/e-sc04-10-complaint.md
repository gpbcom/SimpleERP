🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🏠 [SC04 Home care](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC04-10 Complaint

# 🗃️ E-SC04-10 Complaint

**Status:** ✅ specified

## Purpose

A complaint and its handling.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| recipient, date | records | yes | - | - | M. Petit, 2 Nov | yes | no |
| subject, answer | text | yes | BR-SC04-14 | - | late visit | yes | no |
| state | open, answered, closed | yes | - | open | closed | no | no |

## Relations

Its table is [`support.customer_request`](../../../03-technical/data-model/tables/support.md#supportcustomer_request).

- **Refers to:**
  [E-F6-01 Customer record](../../../02-functional/f06-customers-and-sales/data/e-f06-01-customer-record.md) (optional),
  [E-F16-02 Intent](../../../02-functional/f16-customer-support-agents/data/e-f16-02-intent.md) (optional),
  [E-F16-15 Outreach](../../../02-functional/f16-customer-support-agents/data/e-f16-15-outreach.md) (optional),
  [E-F16-06 Queue](../../../02-functional/f16-customer-support-agents/data/e-f16-06-queue.md) (optional),
  [E-F16-05 Service-level policy](../../../02-functional/f16-customer-support-agents/data/e-f16-05-service-level-policy.md)
  (optional)
- **Referred to by:** [E-SC05-11 8D report](../../sc05-manufacturing/data/e-sc05-11-8d-report.md),
  [E-SC14-16 Tracked feature](../../sc14-it-and-software/data/e-sc14-16-tracked-feature.md),
  [E-F16-14 Chat session](../../../02-functional/f16-customer-support-agents/data/e-f16-14-chat-session.md),
  [E-F16-10 Intent candidate](../../../02-functional/f16-customer-support-agents/data/e-f16-10-intent-candidate.md),
  [E-F16-12 Work request](../../../02-functional/f16-customer-support-agents/data/e-f16-12-work-request.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Open : UC-SC04-12
  Open --> Answered : UC-SC04-12
  Answered --> Closed : UC-SC04-12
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

- [UC-SC04-12](../use-cases/05-people-and-quality/uc-sc04-12-handle-quality-complaints-and-satisfaction.md)

## Open questions

None.

---

⬅️ [E-SC04-09 Tax-credit certificate](e-sc04-09-tax-credit-certificate.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC04-11 Carer qualification](e-sc04-11-carer-qualification.md)
