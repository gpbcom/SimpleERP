🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🏭 [F12 Manufacturing (plugin)](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F12-02 Work centre

# 🗃️ E-F12-02 Work centre

**Status:** ✅ specified

## Purpose

Where operations are done.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| name, site | text, site | yes | unique per site | - | Press 2, Lyon | no | yes |
| capacity | units per hour, hours | yes | > 0 | - | 2 x 8 h | no | no |
| cost per hour | amount | yes | >= 0 | - | 48.00 EUR | no | no |
| equipment | list | no | - | - | P2-press | no | no |

## Relations

Its table is
[`manufacturing.work_centre`](../../../03-technical/data-model/tables/manufacturing.md#manufacturingwork_centre).

- **Refers to:** [E-F1-02 Company site](../../f01-administration/data/e-f01-02-company-site.md),
  [E-F2-01 Custom field](../../f02-no-code-configuration/data/e-f02-01-custom-field.md) (optional)
- **Referred to by:** [E-F12-23 Energy reading](e-f12-23-energy-reading.md),
  [E-F12-09 Equipment](e-f12-09-equipment.md), [E-F12-13 Machine signal](e-f12-13-machine-signal.md),
  [E-F12-03 Routing operation](e-f12-03-routing-operation.md), [E-F12-18 Schedule slot](e-f12-18-schedule-slot.md),
  [E-F12-28 Shop-floor terminal](e-f12-28-shop-floor-terminal.md), [E-F12-33 Tool](e-f12-33-tool.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : UC-F12-02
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

- [UC-F12-02](../use-cases/01-define-the-products/uc-f12-02-define-work-centres-and-routings.md)
- [UC-F12-12](../use-cases/05-subcontracting-and-costs/uc-f12-12-cost-production.md)
- [UC-F12-14](../use-cases/06-machines-and-oee/uc-f12-14-connect-machines-and-sensors.md)

## Open questions

None.

---

⬅️ [E-F12-01 Bill of materials](e-f12-01-bill-of-materials.md) · ⬆️ [Up](README.md) ·
➡️ [E-F12-03 Routing operation](e-f12-03-routing-operation.md)
