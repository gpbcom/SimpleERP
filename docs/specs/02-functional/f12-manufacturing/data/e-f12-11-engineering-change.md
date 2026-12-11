🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🏭 [F12 Manufacturing (plugin)](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F12-11 Engineering change

# 🗃️ E-F12-11 Engineering change

**Status:** ✅ specified

## Purpose

A reviewed change to a product, BoM or routing.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| reference | text | yes | unique | auto | ECO-19 | no | no |
| object | product, BoM, routing | yes | - | - | BoM Kettle K2 | no | no |
| versions | from, to | yes | BR-F12-02 | - | v3 to v4 | no | no |
| approvals | people, dates | yes | - | - | 2 of 2 | no | no |

## Relations

Its table is
[`manufacturing.engineering_change`](../../../03-technical/data-model/tables/manufacturing.md#manufacturingengineering_change).

- **Refers to:** [E-F1-03 User](../../f01-administration/data/e-f01-03-user.md) (optional),
  [E-F12-01 Bill of materials](e-f12-01-bill-of-materials.md) (optional),
  [E-F12-03 Routing operation](e-f12-03-routing-operation.md) (optional),
  [E-F7-06 Item](../../f07-purchasing-and-stock/data/e-f07-06-item.md) (optional)
- **Lists it holds:** approval
- **Referred to by:** [E-F12-30 CAD document](e-f12-30-cad-document.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : UC-F12-10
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

- [UC-F12-10](../use-cases/01-define-the-products/uc-f12-10-manage-engineering-changes.md)

## Open questions

None.

---

⬅️ [E-F12-10 Maintenance request](e-f12-10-maintenance-request.md) · ⬆️ [Up](README.md) ·
➡️ [E-F12-12 Master plan line](e-f12-12-master-plan-line.md)
