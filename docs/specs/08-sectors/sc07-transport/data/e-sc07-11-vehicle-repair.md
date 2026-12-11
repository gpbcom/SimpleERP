🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🚛 [SC07 Transport and logistics](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC07-11 Vehicle repair

# 🗃️ E-SC07-11 Vehicle repair

**Status:** ✅ specified

## Purpose

A maintenance or repair job.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| vehicle, kind | records | yes | - | - | AB-123, brakes | no | no |
| date, cost | date, amount | yes | - | - | 3 Nov, 840 | no | no |

## Relations

Its table is [`sc07.vehicle_repair`](../../../03-technical/data-model/tables/sc07.md#sc07vehicle_repair).

- **Refers to:** [E-F9-13 Company vehicle](../../../02-functional/f09-hr-and-projects/data/e-f09-13-company-vehicle.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : UC-SC07-11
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

- [UC-SC07-11](../use-cases/02-fleet-and-drivers/uc-sc07-11-maintain-vehicles-and-their-inspections.md)

## Open questions

None.

---

⬅️ [E-SC07-10 Fuel and toll line](e-sc07-10-fuel-and-toll-line.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC07-12 Charter](e-sc07-12-charter.md)
