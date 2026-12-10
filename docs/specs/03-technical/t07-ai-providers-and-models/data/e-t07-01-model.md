🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) ›
🧠 [T7 AI providers and models](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-T07-01 Model

# 🗃️ E-T07-01 Model

**Status:** ✅ specified

## Purpose

A model that may be called.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| name, source, checksum, licence, runtime | records | yes | REQ-T07-07 | - | small-chat, local, sha, open, llama.cpp | no | no |

The main fields only; the rest is generated from the code (D406).

## Relations

Its table is [`ai.ai_model`](../../data-model/tables/ai.md#aiai_model).

- **Referred to by:** [E-T03-02 AI action detail](../../t03-audit-trail/data/e-t03-02-ai-action-detail.md),
  [E-F22-21 Routing rule](../../../02-functional/f22-unified-cost-management/data/e-f22-21-routing-rule.md),
  [E-F9-31 Attribute reading](../../../02-functional/f09-hr-and-projects/data/e-f09-31-attribute-reading.md),
  [E-F4-15 Accuracy measure](../../../02-functional/f04-meetings/data/e-f04-15-accuracy-measure.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : REQ-T07-07
```

## Indexes and search

By company and id.

## Retention

Kept for the period of its kind of record in the country pack (D293), or else its kind's default in the
[retention schedule](../../../05-non-functional/data-retention.md).

## Audit

Every change (T3).

## Import and export

With the company's export (T1).

## Used by

- [T7 requirements](../requirements/README.md)

## Open questions

None.

---

⬆️ [Up](README.md) · ➡️ [E-T07-02 AI feature setting](e-t07-02-ai-feature-setting.md)
