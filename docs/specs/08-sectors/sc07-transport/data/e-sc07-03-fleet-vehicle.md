🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🚛 [SC07 Transport and logistics](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC07-03 Fleet vehicle

# 🗃️ E-SC07-03 Fleet vehicle

**Status:** ✅ specified

## Purpose

A truck, van or trailer.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| plate, kind | text | yes | unique | - | AB-123, 19 t | no | no |
| licence copy | number, validity | no | BR-SC07-02 | - | copy 14 | no | no |
| inspection, maintenance | dates | no | BR-SC07-10 | - | 2027-03 | no | no |

## Relations

Its table is [`hr.company_vehicle`](../../../03-technical/data-model/tables/hr.md#hrcompany_vehicle).

- **Refers to:** [E-F9-01 Employee record](../../../02-functional/f09-hr-and-projects/data/e-f09-01-employee-record.md)
  (optional)
- **Lists it holds:** cost
- **Referred to by:** [E-SC07-10 Fuel and toll line](e-sc07-10-fuel-and-toll-line.md),
  [E-SC07-18 Passenger trip](e-sc07-18-passenger-trip.md), [E-SC07-08 Tachograph file](e-sc07-08-tachograph-file.md),
  [E-SC07-02 Trip](e-sc07-02-trip.md), [E-SC07-11 Vehicle repair](e-sc07-11-vehicle-repair.md),
  [E-SC12-21 Driving lesson](../../sc12-education-and-training/data/e-sc12-21-driving-lesson.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Blocked : UC-SC07-03
  Blocked --> Overdue : UC-SC07-11
  Overdue --> Blocked : UC-SC07-11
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

- [UC-SC07-03](../use-cases/02-fleet-and-drivers/uc-sc07-03-manage-the-fleet-and-trailers.md)
- [UC-SC07-11](../use-cases/02-fleet-and-drivers/uc-sc07-11-maintain-vehicles-and-their-inspections.md)

## Open questions

None.

---

⬅️ [E-SC07-02 Trip](e-sc07-02-trip.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC07-04 Driver document](e-sc07-04-driver-document.md)
