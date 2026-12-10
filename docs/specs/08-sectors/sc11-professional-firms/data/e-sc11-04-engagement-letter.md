🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › ⚖️ [SC11 Professional firms](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC11-04 Engagement letter

# 🗃️ E-SC11-04 Engagement letter

**Status:** ✅ specified

## Purpose

The agreement with the client.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| client, matter, fees | records | yes | BR-SC11-04 | - | Acme, M-221, hourly 250 | no | no |
| signed | date | no | - | - | 3 Nov | no | no |

## Relations

Its table is [`sc11.engagement_letter`](../../../03-technical/data-model/tables/sc11.md#sc11engagement_letter).

- **Refers to:**
  [E-F6-01 Customer record](../../../02-functional/f06-customers-and-sales/data/e-f06-01-customer-record.md),
  [E-SC11-05 Matter](e-sc11-05-matter.md)
- **Lists it holds:** fee

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Draft : UC-SC11-03
  Draft --> Sent : UC-SC11-03
  Sent --> Signed : the client signs before work, UC-SC11-03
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

- [UC-SC11-03](../use-cases/01-client-intake/uc-sc11-03-sign-the-engagement-letter-and-fee-agreement.md)

## Open questions

None.

---

⬅️ [E-SC11-03 Conflict check](e-sc11-03-conflict-check.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC11-05 Matter](e-sc11-05-matter.md)
