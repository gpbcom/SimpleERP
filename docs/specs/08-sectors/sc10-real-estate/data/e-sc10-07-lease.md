🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🏘️ [SC10 Real estate](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC10-07 Lease

# 🗃️ E-SC10-07 Lease

**Status:** ✅ specified

## Purpose

A residential lease.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| property, tenant, start | records | yes | BR-SC10-07 | - | flat Lyon 3, S. Roux, 1 Dec | yes | no |
| rent, charges, index clause | amounts, yes or no | yes | BR-SC10-06 | - | 800, 90, yes | no | no |
| energy rating | A to G | yes | - | - | D | no | no |

## Relations

Its table is [`sc10.lease`](../../../03-technical/data-model/tables/sc10.md#sc10lease).

- **Refers to:**
  [E-F6-01 Customer record](../../../02-functional/f06-customers-and-sales/data/e-f06-01-customer-record.md),
  [E-SC10-02 Property listing](e-sc10-02-property-listing.md)
- **Referred to by:** [E-SC10-10 Charge settlement](e-sc10-10-charge-settlement.md),
  [E-SC10-08 Deposit](e-sc10-08-deposit.md), [E-SC10-09 Rent call](e-sc10-09-rent-call.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : BR-SC10-07
```

## Indexes and search

By number, date, partner.

## Retention

For the lease and its limitation periods, then deleted:
[CR-FR-052 Personal data kept no longer than needed](../../../10-country-packs/france/data-protection/cr-fr-052-storage-limitation.md).

## Audit

Every change.

## Import and export

CSV, FEC where relevant.

## Used by

- [UC-SC10-07](../use-cases/03-lettings/uc-sc10-07-let-a-property.md)
- [UC-SC10-09](../use-cases/04-rents-and-landlords/uc-sc10-09-index-rents-within-the-caps.md)
- [UC-SC10-20](../use-cases/06-portal-and-assistant/uc-sc10-20-ask-the-assistant-about-the-portfolio.md)

## Open questions

None.

---

⬅️ [E-SC10-06 Fee scale](e-sc10-06-fee-scale.md) · ⬆️ [Up](README.md) · ➡️ [E-SC10-08 Deposit](e-sc10-08-deposit.md)
