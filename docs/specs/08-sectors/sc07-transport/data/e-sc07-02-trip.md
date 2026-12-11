🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🚛 [SC07 Transport and logistics](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC07-02 Trip

# 🗃️ E-SC07-02 Trip

**Status:** ✅ specified

## Purpose

A vehicle's journey with stops.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| vehicle, driver, date | records | yes | BR-SC07-02, BR-SC07-03 | - | 19 t AB-123, M. D., 12 Nov | yes | no |
| stops | list | yes | - | - | 4 | no | no |
| distance, empty km | km | no | - | - | 610, 80 | no | no |

## Relations

Its table is [`sc07.trip`](../../../03-technical/data-model/tables/sc07.md#sc07trip).

- **Refers to:** [E-F9-13 Company vehicle](../../../02-functional/f09-hr-and-projects/data/e-f09-13-company-vehicle.md),
  [E-F9-01 Employee record](../../../02-functional/f09-hr-and-projects/data/e-f09-01-employee-record.md)
- **Referred to by:** [E-SC07-15 Cabotage operation](e-sc07-15-cabotage-operation.md),
  [E-SC07-10 Fuel and toll line](e-sc07-10-fuel-and-toll-line.md), [E-SC07-20 Parcel](e-sc07-20-parcel.md),
  [E-SC07-17 Transport CO2 statement](e-sc07-17-transport-co2-statement.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Planned : UC-SC07-19
  Planned --> Sent : UC-SC07-02
  Sent --> Assigned : BR-SC07-03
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

- [UC-SC07-02](../use-cases/01-orders-and-planning/uc-sc07-02-plan-trips-and-optimise-routes.md)
- [UC-SC07-18](../use-cases/05-billing-and-performance/uc-sc07-18-follow-cost-and-margin.md)
- [UC-SC07-19](../use-cases/04-compliance/uc-sc07-19-follow-cabotage-and-international-trips.md)
- [UC-SC07-20](../use-cases/01-orders-and-planning/uc-sc07-20-ask-the-assistant-about-the-fleet.md)

## Open questions

None.

---

⬅️ [E-SC07-01 Transport order](e-sc07-01-transport-order.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC07-03 Fleet vehicle](e-sc07-03-fleet-vehicle.md)
