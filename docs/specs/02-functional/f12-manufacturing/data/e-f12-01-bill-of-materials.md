🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🏭 [F12 Manufacturing (plugin)](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F12-01 Bill of materials

# 🗃️ E-F12-01 Bill of materials

**Status:** ✅ specified

## Purpose

What a product is made of.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| product, version | product, number | yes | unique pair | 1 | Kettle K2, v3 | no | yes |
| kind | manufacture, kit, subcontract | yes | - | manufacture | manufacture | no | no |
| lines | component, quantity, unit | yes | no loop | - | 1 x base | no | no |
| by-products | product, quantity | no | - | - | - | no | no |
| state | draft, approved, retired | yes | BR-F12-02 | draft | approved | no | no |

## Relations

Its table is
[`manufacturing.bill_of_materials`](../../../03-technical/data-model/tables/manufacturing.md#manufacturingbill_of_materials).

- **Refers to:** [E-F7-06 Item](../../f07-purchasing-and-stock/data/e-f07-06-item.md),
  [E-F2-01 Custom field](../../f02-no-code-configuration/data/e-f02-01-custom-field.md) (optional)
- **Lists it holds:** line
- **Referred to by:** [E-F12-30 CAD document](e-f12-30-cad-document.md),
  [E-F12-11 Engineering change](e-f12-11-engineering-change.md), [E-F12-19 FMEA line](e-f12-19-fmea-line.md),
  [E-F12-04 Manufacturing order](e-f12-04-manufacturing-order.md),
  [E-SC05-04 Engineered design](../../../08-sectors/sc05-manufacturing/data/e-sc05-04-engineered-design.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Draft : UC-F12-01
  Draft --> Approved : UC-F12-01
  Approved --> Retired : BR-F12-02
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

- [UC-F12-01](../use-cases/01-define-the-products/uc-f12-01-define-bills-of-materials.md)
- [UC-F12-10](../use-cases/01-define-the-products/uc-f12-10-manage-engineering-changes.md)

## Open questions

None.

---

⬆️ [Up](README.md) · ➡️ [E-F12-02 Work centre](e-f12-02-work-centre.md)
