🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 📦 [SC15 Wholesale and distribution](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC15-05 Pick wave

# 🗃️ E-SC15-05 Pick wave

**Status:** ✅ specified

## Purpose

A group of picks.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| date, orders, zone | records | yes | - | - | 12 Nov, 38, dry | no | no |

## Relations

Its table is [`sc15.pick_wave`](../../../03-technical/data-model/tables/sc15.md#sc15pick_wave).

- **Refers to:** [E-F6-04 Order](../../../02-functional/f06-customers-and-sales/data/e-f06-04-order.md) (optional),
  [E-F7-07 Location](../../../02-functional/f07-purchasing-and-stock/data/e-f07-07-location.md) (optional)
- **Lists it holds:** order
- **Referred to by:** [E-SC15-14 Pallet](e-sc15-14-pallet.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : UC-SC15-08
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

- [UC-SC15-08](../use-cases/03-warehouse/uc-sc15-08-pick-in-waves-and-cross-dock.md)
- [UC-SC15-09](../use-cases/03-warehouse/uc-sc15-09-build-pallets-and-gs1-labels.md)

## Open questions

None.

---

⬅️ [E-SC15-04 Sales order](e-sc15-04-sales-order.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC15-06 Purchase proposal](e-sc15-06-purchase-proposal.md)
