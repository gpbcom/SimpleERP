🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 👥 [F9 HR and projects](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-F9-13 Company vehicle

# 🗃️ E-F9-13 Company vehicle

**Status:** ✅ specified

## Purpose

A company vehicle.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| plate | text | yes | unique | - | GH-421-KL | no | no |
| driver | employee | no | - | - | Paul Martin | no | no |
| contracts | leasing, service | no | expiry alerts | - | Leasing to 2028 | no | no |
| costs | list | no | - | - | fuel, repairs | no | no |

## Relations

Its table is [`hr.company_vehicle`](../../../03-technical/data-model/tables/hr.md#hrcompany_vehicle).

- **Refers to:** [E-F9-01 Employee record](e-f09-01-employee-record.md) (optional)
- **Lists it holds:** cost
- **Referred to by:**
  [E-SC07-10 Fuel and toll line](../../../08-sectors/sc07-transport/data/e-sc07-10-fuel-and-toll-line.md),
  [E-SC07-18 Passenger trip](../../../08-sectors/sc07-transport/data/e-sc07-18-passenger-trip.md),
  [E-SC07-08 Tachograph file](../../../08-sectors/sc07-transport/data/e-sc07-08-tachograph-file.md),
  [E-SC07-02 Trip](../../../08-sectors/sc07-transport/data/e-sc07-02-trip.md),
  [E-SC07-11 Vehicle repair](../../../08-sectors/sc07-transport/data/e-sc07-11-vehicle-repair.md),
  [E-SC12-21 Driving lesson](../../../08-sectors/sc12-education-and-training/data/e-sc12-21-driving-lesson.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : UC-F9-12
```

## Indexes and search

By number, date, partner.

## Retention

Kept for the period of its kind of record in the France country pack, not the accounting one. See
[CR-FR-047 HR records retention](../../../10-country-packs/france/labour/cr-fr-047-hr-records-retention.md).

## Audit

Every change.

## Import and export

CSV, FEC where relevant.

## Used by

- [UC-F9-12](../use-cases/05-workplace-services/uc-f09-12-manage-the-fleet.md)

## Open questions

None.

---

⬅️ [E-F9-12 Qualification](e-f09-12-certification.md) · ⬆️ [Up](README.md) ·
➡️ [E-F9-14 Approval request](e-f09-14-approval-request.md)
