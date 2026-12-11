🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🛒 [F6 Customers and sales](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F6-08 Sales price list

# 🗃️ E-F6-08 Sales price list

**Status:** ✅ specified

## Purpose

Prices and discount rules for a group, currency or period.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| name | text | yes | unique | - | Trade | no | no |
| currency | currency | yes | - | EUR | EUR | no | no |
| valid | dates | no | - | - | 2026 | no | no |
| rules | list | no | - | - | -10 % over 100 units | no | no |
| discount thresholds | per role | no | BR-F6-04 | 15 % | Sales 15 %, Manager 30 % | no | no |

## Relations

Its table is [`sales.price_list`](../../../03-technical/data-model/tables/sales.md#salesprice_list).

- **Refers to:** [E-F1-06 Role](../../f01-administration/data/e-f01-06-role.md) (optional),
  [E-F7-06 Item](../../f07-purchasing-and-stock/data/e-f07-06-item.md) (optional)
- **Lists it holds:** discount threshold, rule
- **Referred to by:** [E-F17-18 Price suggestion](../../f17-competitive-analysis/data/e-f17-18-price-suggestion.md),
  [E-F10-01 Point of sale](../../f10-point-of-sale/data/e-f10-01-point-of-sale.md),
  [E-F6-01 Customer record](e-f06-01-customer-record.md), [E-F6-25 Frame contract](e-f06-25-frame-contract.md),
  [E-F6-03 Quote](e-f06-03-quote.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : UC-F6-12
```

## Indexes and search

By number, customer, date.

## Retention

Invoices and accounting documents 10 years (Code de commerce L123-22); leads 3 years after the last contact (CNIL). See
[CR-FR-002 Accounting records kept 10 years](../../../10-country-packs/france/accounting/cr-fr-002-accounting-records-kept-ten-years.md),
[CR-FR-052 Personal data kept no longer than needed](../../../10-country-packs/france/data-protection/cr-fr-052-storage-limitation.md).

## Audit

Every change.

## Import and export

CSV import and export.

## Used by

- [UC-F6-03](../use-cases/01-lead-to-quote/uc-f06-03-create-and-send-a-quote.md)
- [UC-F6-12](../use-cases/01-lead-to-quote/uc-f06-12-manage-price-lists-and-discounts.md)

## Open questions

None.

---

⬅️ [E-F6-07 Subscription contract](e-f06-07-subscription-contract.md) · ⬆️ [Up](README.md) ·
➡️ [E-F6-09 Rental](e-f06-09-rental.md)
