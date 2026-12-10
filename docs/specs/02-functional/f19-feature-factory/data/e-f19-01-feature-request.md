🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🏭 [F19 Feature factory (hosted edition)](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F19-01 Feature request

# 🗃️ E-F19-01 Feature request

**Status:** ✅ specified

## Purpose

A need described to the chatbot.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| company, author, description | records | yes | BR-F19-03 | - | Acme, owner, gate booking | no | no |

## Relations

Its table is [`factory.feature_request`](../../../03-technical/data-model/tables/factory.md#factoryfeature_request).

- **Refers to:** [E-F1-03 User](../../f01-administration/data/e-f01-03-user.md)
- **Referred to by:** [E-F24-16 Connector request](../../f24-integrations-hub/data/e-f24-16-connector-request.md),
  [E-F19-17 Catalogue change](e-f19-17-catalogue-change.md),
  [E-F19-11 Delivery commitment](e-f19-11-delivery-commitment.md),
  [E-F19-07 Feature promotion](e-f19-07-feature-promotion.md),
  [E-F19-02 Feature specification](e-f19-02-feature-specification.md),
  [E-F19-03 Feature subscription](e-f19-03-feature-subscription.md),
  [E-F19-10 Feature withdrawal](e-f19-10-feature-withdrawal.md), [E-F19-18 Funding pledge](e-f19-18-funding-pledge.md),
  [E-F19-04 Generated plugin version](e-f19-04-generated-plugin-version.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : BR-F19-03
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

- [UC-F19-01](../use-cases/01-describe-and-order/uc-f19-01-describe-a-feature-in-plain-words.md)
- [UC-F19-02](../use-cases/01-describe-and-order/uc-f19-02-refine-the-feature-with-the-chatbot.md)
- [UC-F19-09](../use-cases/03-try-install-and-maintain/uc-f19-09-ask-for-changes.md)

## Open questions

None.

---

⬆️ [Up](README.md) · ➡️ [E-F19-02 Feature specification](e-f19-02-feature-specification.md)
