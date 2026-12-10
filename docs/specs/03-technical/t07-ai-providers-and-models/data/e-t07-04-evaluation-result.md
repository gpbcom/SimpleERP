🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) ›
🧠 [T7 AI providers and models](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-T07-04 Evaluation result

# 🗃️ E-T07-04 Evaluation result

**Status:** ✅ specified

## Purpose

An evaluation set and its run.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| feature, set, score, threshold | records | yes | REQ-T07-05 | - | minutes, v3, 0.91, 0.85 | no | no |

The main fields only; the rest is generated from the code (D406).

## Relations

Its table is [`ai.evaluation_run`](../../data-model/tables/ai.md#aievaluation_run).

- **Refers to:**
  [E-F1-09 AI feature setting](../../../02-functional/f01-administration/data/e-f01-09-ai-feature-setting.md)
  (optional), [E-F3-17 Evaluation question](../../../02-functional/f03-assistant/data/e-f03-17-evaluation-question.md)
  (optional)
- **Lists it holds:** result

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Recorded : REQ-T07-05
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

⬅️ [E-T07-03 Prompt template version](e-t07-03-prompt-template-version.md) · ⬆️ [Up](README.md)
