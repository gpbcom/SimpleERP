🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🏭 [F19 Feature factory (hosted edition)](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F19-07 Feature promotion

# 🗃️ E-F19-07 Feature promotion

**Status:** ✅ specified

## Purpose

A feature offered to every hosted customer.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| feature, promoter, terms accepted, status | records | yes | BR-F19-10 | - | gate booking, Acme, 2026-12-10, listed | no | no |

## Relations

Its table is [`factory.feature_promotion`](../../../03-technical/data-model/tables/factory.md#factoryfeature_promotion).

- **Refers to:** [E-F19-01 Feature request](e-f19-01-feature-request.md)
- **Referred to by:** [E-F19-08 Promotion credit](e-f19-08-promotion-credit.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Started : the owner opens the promotion, UC-F19-12
  Started --> Submitted : the terms are accepted and it is submitted, UC-F19-20, UC-F19-12
  Submitted --> Listed : the hosting engineer approves it, UC-F19-13
  Submitted --> Refused : the hosting engineer rejects it, UC-F19-13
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

- [UC-F19-12](../use-cases/04-promote/uc-f19-12-promote-the-feature-to-every-hosted-customer.md)
- [UC-F19-13](../use-cases/04-promote/uc-f19-13-review-a-promotion-for-genericity-and-privacy.md)
- [UC-F19-14](../use-cases/04-promote/uc-f19-14-publish-it-in-the-hosted-store.md)
- [UC-F19-20](../use-cases/04-promote/uc-f19-20-accept-the-licence-terms-of-a-promotion.md)

## Open questions

None.

---

⬅️ [E-F19-06 Try-out copy](e-f19-06-try-out-copy.md) · ⬆️ [Up](README.md) ·
➡️ [E-F19-08 Promotion credit](e-f19-08-promotion-credit.md)
