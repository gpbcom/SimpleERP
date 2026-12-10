🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🚛 [SC07 Transport and logistics](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC07-09 Dangerous goods declaration

# 🗃️ E-SC07-09 Dangerous goods declaration

**Status:** ✅ specified

## Purpose

Dangerous goods in a load.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| order, class, quantity | records | yes | BR-SC07-09 | - | CN-4471, class 3, 800 l | no | no |

## Relations

Its table is
[`sc07.dangerous_goods_declaration`](../../../03-technical/data-model/tables/sc07.md#sc07dangerous_goods_declaration).

- **Refers to:** [E-SC07-01 Transport order](e-sc07-01-transport-order.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Draft : BR-SC07-09
  Draft --> Issued : the load is checked, BR-SC07-09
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

- [UC-SC07-09](../use-cases/04-compliance/uc-sc07-09-handle-dangerous-goods.md)

## Open questions

None.

---

⬅️ [E-SC07-08 Tachograph file](e-sc07-08-tachograph-file.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC07-10 Fuel and toll line](e-sc07-10-fuel-and-toll-line.md)
