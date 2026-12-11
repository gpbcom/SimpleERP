🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🌾 [SC13 Agriculture and food](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC13-03 Field operation

# 🗃️ E-SC13-03 Field operation

**Status:** ✅ specified

## Purpose

A treatment or fertilisation.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| plot, date, product, dose | records | yes | BR-SC13-02 | - | Les Prés, 3 Apr, product X, 1 l/ha | no | no |
| operator | person | no | not required by the register (CR-FR-161) | - | U40 | yes | no |

## Relations

Its table is [`sc13.field_operation`](../../../03-technical/data-model/tables/sc13.md#sc13field_operation).

- **Refers to:** [E-SC13-01 Plot](e-sc13-01-plot.md),
  [E-F7-06 Item](../../../02-functional/f07-purchasing-and-stock/data/e-f07-06-item.md),
  [E-F1-03 User](../../../02-functional/f01-administration/data/e-f01-03-user.md) (optional)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : BR-SC13-02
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

- [UC-SC13-02](../use-cases/01-crops/uc-sc13-02-record-treatments-and-inputs.md)
- [UC-SC13-03](../use-cases/01-crops/uc-sc13-03-record-fertilisation-and-the-nitrogen-plan.md)
- [UC-SC13-20](../use-cases/03-farm-business/uc-sc13-20-ask-the-assistant.md)

## Open questions

None.

---

⬅️ [E-SC13-02 Crop plan](e-sc13-02-crop-plan.md) · ⬆️ [Up](README.md) · ➡️ [E-SC13-04 Lot](e-sc13-04-lot.md)
