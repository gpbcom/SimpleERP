🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🍽️ [SC06 Restaurant and hospitality](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC06-12 Meal voucher payment

# 🗃️ E-SC06-12 Meal voucher payment

**Status:** ✅ specified

## Purpose

A voucher taken at the till.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| order, amount | records | yes | BR-SC06-14 | - | 2026-000184, 12.00 | no | no |
| issuer | text | no | - | - | Issuer A | no | no |

## Relations

Its table is [`pos.till_payment`](../../../03-technical/data-model/tables/pos.md#postill_payment).

- **Refers to:** [E-F10-24 Layaway](../../../02-functional/f10-point-of-sale/data/e-f10-24-layaway.md) (optional),
  [E-F10-03 Point of sale order](../../../02-functional/f10-point-of-sale/data/e-f10-03-point-of-sale-order.md)
  (optional)
- **Referred to by:**
  [E-F10-18 Card settlement](../../../02-functional/f10-point-of-sale/data/e-f10-18-card-settlement.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : BR-SC06-14
```

## Indexes and search

By number, date, partner.

## Retention

As an accounting record:
[CR-FR-002 Accounting records kept 10 years](../../../10-country-packs/france/accounting/cr-fr-002-accounting-records-kept-ten-years.md).

## Audit

Every change.

## Import and export

CSV, FEC where relevant.

## Used by

- [UC-SC06-13](../use-cases/05-taxes-and-performance/uc-sc06-13-accept-meal-vouchers.md)

## Open questions

None.

---

⬅️ [E-SC06-11 Tourist tax line](e-sc06-11-tourist-tax-line.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC06-13 Pitch](e-sc06-13-pitch.md)
