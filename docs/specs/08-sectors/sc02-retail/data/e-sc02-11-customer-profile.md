🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🛍️ [SC02 Retail](../README.md) › 🗃️ [Data](README.md) ›
🗃️ E-SC02-11 Customer profile

# 🗃️ E-SC02-11 Customer profile

**Status:** ✅ specified

## Purpose

What the store knows of a customer.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| contact | contact | yes | - | - | J. Martin | yes | no |
| sizes, preferences | text | no | BR-SC02-14 | - | M, blue | yes | yes |
| consents | list | no | - | - | newsletter | yes | no |

## Relations

Its table is [`pos.clienteling_profile`](../../../03-technical/data-model/tables/pos.md#posclienteling_profile).

- **Refers to:**
  [E-F6-01 Customer record](../../../02-functional/f06-customers-and-sales/data/e-f06-01-customer-record.md),
  [E-F7-06 Item](../../../02-functional/f07-purchasing-and-stock/data/e-f07-06-item.md) (optional)
- **Lists it holds:** wish list

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : UC-SC02-10
```

## Indexes and search

By number, date, partner.

## Retention

While the customer is active and consents:
[CR-FR-052 Personal data kept no longer than needed](../../../10-country-packs/france/data-protection/cr-fr-052-storage-limitation.md).

## Audit

Every change.

## Import and export

CSV, FEC where relevant.

## Used by

- [UC-SC02-10](../use-cases/04-customers-and-staff/uc-sc02-10-know-the-customer.md)

## Open questions

None.

---

⬅️ [E-SC02-10 Unsold goods donation](e-sc02-10-unsold-goods-donation.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC02-12 Footfall count](e-sc02-12-footfall-count.md)
