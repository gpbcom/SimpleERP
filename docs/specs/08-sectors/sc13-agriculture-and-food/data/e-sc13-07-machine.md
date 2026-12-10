🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🌾 [SC13 Agriculture and food](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC13-07 Machine

# 🗃️ E-SC13-07 Machine

**Status:** ✅ specified

## Purpose

A farm machine.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| name, hours, fuel | records | yes | - | - | tractor T1, 4 210 h | no | no |

## Relations

Its table is
[`manufacturing.equipment`](../../../03-technical/data-model/tables/manufacturing.md#manufacturingequipment).

- **Refers to:** [E-F2-01 Custom field](../../../02-functional/f02-no-code-configuration/data/e-f02-01-custom-field.md)
  (optional), [E-F12-02 Work centre](../../../02-functional/f12-manufacturing/data/e-f12-02-work-centre.md) (optional)
- **Referred to by:** [E-F9-16 Shift](../../../02-functional/f09-hr-and-projects/data/e-f09-16-shift.md),
  [E-F12-16 Calibration](../../../02-functional/f12-manufacturing/data/e-f12-16-calibration.md),
  [E-F12-10 Maintenance request](../../../02-functional/f12-manufacturing/data/e-f12-10-maintenance-request.md),
  [E-F12-27 Safety register](../../../02-functional/f12-manufacturing/data/e-f12-27-safety-register.md),
  [E-SC13-18 Field job](e-sc13-18-field-job.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Overdue : UC-SC13-08
  Overdue --> Flagged : UC-SC13-08
  Flagged --> Overdue : UC-SC13-08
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

- [UC-SC13-08](../use-cases/03-farm-business/uc-sc13-08-manage-machinery-fuel-and-maintenance.md)
- [UC-SC13-18](../use-cases/03-farm-business/uc-sc13-18-follow-costs-per-crop-herd-and-product.md)

## Open questions

None.

---

⬅️ [E-SC13-06 Veterinary treatment](e-sc13-06-veterinary-treatment.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC13-08 Seasonal contract](e-sc13-08-seasonal-contract.md)
