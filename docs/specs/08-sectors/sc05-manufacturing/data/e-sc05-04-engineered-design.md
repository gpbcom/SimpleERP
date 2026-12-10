🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🏭 [SC05 Manufacturing](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC05-04 Engineered design

# 🗃️ E-SC05-04 Engineered design

**Status:** ✅ specified

## Purpose

A project's own design.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| project, version | records | yes | - | 1 | P-88, v2 | no | no |
| BoM, routing | records | yes | BR-SC05-04 | - | 42 lines | no | no |
| approved | date, by | no | - | - | 3 Nov | no | no |

## Relations

Its table is [`sc05.engineered_design`](../../../03-technical/data-model/tables/sc05.md#sc05engineered_design).

- **Refers to:**
  [E-F12-01 Bill of materials](../../../02-functional/f12-manufacturing/data/e-f12-01-bill-of-materials.md),
  [E-F9-18 Project](../../../02-functional/f09-hr-and-projects/data/e-f09-18-project-and-task.md),
  [E-F1-03 User](../../../02-functional/f01-administration/data/e-f01-03-user.md) (optional)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : UC-SC05-04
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

- [UC-SC05-04](../use-cases/02-made-to-order/uc-sc05-04-engineer-to-order.md)

## Open questions

None.

---

⬅️ [E-SC05-03 Configuration rule](e-sc05-03-configuration-rule.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC05-05 Customer-supplied part](e-sc05-05-customer-supplied-part.md)
