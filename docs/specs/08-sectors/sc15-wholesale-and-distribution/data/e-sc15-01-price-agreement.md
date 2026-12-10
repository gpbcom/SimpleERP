🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 📦 [SC15 Wholesale and distribution](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC15-01 Price agreement

# 🗃️ E-SC15-01 Price agreement

**Status:** ✅ specified

## Purpose

A customer's agreed prices.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| customer, products, prices | records | yes | BR-SC15-02 | - | Bistro Group, 120 lines | no | no |
| valid from, to | dates | yes | - | - | 2027 | no | no |

## Relations

Its table is [`sales.price_list`](../../../03-technical/data-model/tables/sales.md#salesprice_list).

- **Refers to:** [E-F1-06 Role](../../../02-functional/f01-administration/data/e-f01-06-role.md) (optional),
  [E-F7-06 Item](../../../02-functional/f07-purchasing-and-stock/data/e-f07-06-item.md) (optional)
- **Lists it holds:** discount threshold, rule
- **Referred to by:**
  [E-F17-18 Price suggestion](../../../02-functional/f17-competitive-analysis/data/e-f17-18-price-suggestion.md),
  [E-F10-01 Point of sale](../../../02-functional/f10-point-of-sale/data/e-f10-01-point-of-sale.md),
  [E-F6-01 Customer record](../../../02-functional/f06-customers-and-sales/data/e-f06-01-customer-record.md),
  [E-F6-25 Frame contract](../../../02-functional/f06-customers-and-sales/data/e-f06-25-frame-contract.md),
  [E-F6-03 Quote](../../../02-functional/f06-customers-and-sales/data/e-f06-03-quote.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : UC-SC15-01
  Active --> Expired : BR-SC15-02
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

- [UC-SC15-01](../use-cases/01-prices-and-agreements/uc-sc15-01-agree-customer-prices-and-tiers.md)
- [UC-SC15-18](../use-cases/02-orders/uc-sc15-18-give-customers-a-b2b-portal-and-catalogue.md)
- [UC-SC15-20](../use-cases/05-sales-force-and-performance/uc-sc15-20-ask-the-assistant.md)

## Open questions

None.

---

⬆️ [Up](README.md) · ➡️ [E-SC15-02 Rebate rule](e-sc15-02-rebate-rule.md)
