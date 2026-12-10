🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🏭 [SC05 Manufacturing](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC05-12 Instrument

# 🗃️ E-SC05-12 Instrument

**Status:** ✅ specified

## Purpose

A measuring instrument.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| reference | text | yes | unique | - | CAL-12 caliper | no | no |
| last, next calibration | dates | yes | BR-SC05-12 | - | 2026-05, 2027-05 | no | no |

## Relations

Its table is
[`manufacturing.equipment`](../../../03-technical/data-model/tables/manufacturing.md#manufacturingequipment).

- **Refers to:** [E-F2-01 Custom field](../../../02-functional/f02-no-code-configuration/data/e-f02-01-custom-field.md)
  (optional), [E-F12-02 Work centre](../../../02-functional/f12-manufacturing/data/e-f12-02-work-centre.md) (optional)
- **Referred to by:** [E-F9-16 Shift](../../../02-functional/f09-hr-and-projects/data/e-f09-16-shift.md),
  [E-F12-16 Calibration](../../../02-functional/f12-manufacturing/data/e-f12-16-calibration.md),
  [E-F12-10 Maintenance request](../../../02-functional/f12-manufacturing/data/e-f12-10-maintenance-request.md),
  [E-F12-27 Safety register](../../../02-functional/f12-manufacturing/data/e-f12-27-safety-register.md),
  [E-SC13-18 Field job](../../sc13-agriculture-and-food/data/e-sc13-18-field-job.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Blocked : UC-SC05-12
  Blocked --> Overdue : UC-SC05-12
  Overdue --> Blocked : UC-SC05-12
  Blocked --> Flagged : BR-SC05-12
  Flagged --> Blocked : UC-SC05-12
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

- [UC-SC05-12](../use-cases/04-quality-system/uc-sc05-12-calibrate-measuring-equipment.md)

## Open questions

None.

---

⬅️ [E-SC05-11 8D report](e-sc05-11-8d-report.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC05-13 Operation qualification](e-sc05-13-operation-qualification.md)
