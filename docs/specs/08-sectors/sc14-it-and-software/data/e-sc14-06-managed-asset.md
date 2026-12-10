🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 💻 [SC14 IT and software](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC14-06 Managed asset

# 🗃️ E-SC14-06 Managed asset

**Status:** ✅ specified

## Purpose

A customer's IT asset under contract.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| customer, asset, contract | records | yes | - | - | Acme, server S1, MSP-12 | no | no |

## Relations

Its table is [`sc14.managed_asset`](../../../03-technical/data-model/tables/sc14.md#sc14managed_asset).

- **Refers to:**
  [E-F6-01 Customer record](../../../02-functional/f06-customers-and-sales/data/e-f06-01-customer-record.md),
  [E-F6-07 Subscription contract](../../../02-functional/f06-customers-and-sales/data/e-f06-07-subscription-contract.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : UC-SC14-06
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

- [UC-SC14-06](../use-cases/03-support-and-services/uc-sc14-06-manage-managed-service-contracts-and-customers-assets.md)

## Open questions

None.

---

⬅️ [E-SC14-05 Service level](e-sc14-05-service-level.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC14-07 Sprint](e-sc14-07-sprint.md)
