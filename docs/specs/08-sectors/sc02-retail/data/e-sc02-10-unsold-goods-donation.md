🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🛍️ [SC02 Retail](../README.md) › 🗃️ [Data](README.md) ›
🗃️ E-SC02-10 Unsold goods donation

# 🗃️ E-SC02-10 Unsold goods donation

**Status:** ✅ specified

## Purpose

A donation or recycling of unsold goods.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| store, partner | records | yes | BR-SC02-10 | - | Lyon 2, Restos | no | no |
| lines | product, quantity | yes | - | - | 24 shampoos | no | no |
| slip | file | yes | - | - | slip-118.pdf | no | no |

## Relations

Its table is [`sc02.unsold_goods_donation`](../../../03-technical/data-model/tables/sc02.md#sc02unsold_goods_donation).

- **Refers to:** [E-F1-02 Company site](../../../02-functional/f01-administration/data/e-f01-02-company-site.md),
  [`sc02.donation_partner`](../../../03-technical/data-model/tables/sc02.md#sc02donation_partner),
  [E-F7-06 Item](../../../02-functional/f07-purchasing-and-stock/data/e-f07-06-item.md) (optional)
- **Lists it holds:** line

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : BR-SC02-10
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

- [UC-SC02-13](../use-cases/05-unsold-goods-and-performance/uc-sc02-13-handle-unsold-goods.md)

## Open questions

None.

---

⬅️ [E-SC02-09 Store target](e-sc02-09-store-target.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC02-11 Customer profile](e-sc02-11-customer-profile.md)
