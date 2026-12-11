🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🏭 [SC05 Manufacturing](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC05-09 Quality action

# 🗃️ E-SC05-09 Quality action

**Status:** ✅ specified

## Purpose

A corrective or preventive action.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| reference, source | text | yes | - | auto | CA-41, audit | no | no |
| root cause, action, check | text | yes | BR-SC05-09 | - | worn jig | no | no |
| state | open, done, effective | yes | - | open | effective | no | no |

## Relations

Its table is [`sc05.quality_action`](../../../03-technical/data-model/tables/sc05.md#sc05quality_action).

- **Referred to by:** [E-SC05-14 Management review](e-sc05-14-management-review.md),
  [E-SC05-08 Audit](e-sc05-08-audit.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Open : UC-SC05-09
  Open --> Done : BR-SC05-09
  Done --> Effective : UC-SC05-09
```

## Indexes and search

By number, date, partner.

## Retention

As long as the quality system and certification need them, at least the product's life.

## Audit

Every change.

## Import and export

CSV, FEC where relevant.

## Used by

- [UC-SC05-08](../use-cases/04-quality-system/uc-sc05-08-run-internal-audits.md)
- [UC-SC05-09](../use-cases/04-quality-system/uc-sc05-09-handle-corrective-and-preventive-actions.md)
- [UC-SC05-15](../use-cases/04-quality-system/uc-sc05-15-ask-the-assistant-about-quality.md)

## Open questions

None.

---

⬅️ [E-SC05-08 Audit](e-sc05-08-audit.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC05-10 Supplier rating](e-sc05-10-supplier-rating.md)
