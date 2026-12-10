🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 💻 [SC14 IT and software](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC14-01 Software subscription

# 🗃️ E-SC14-01 Software subscription

**Status:** ✅ specified

## Purpose

A customer's subscription.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| customer, plan, seats | records | yes | BR-SC14-02 | - | Acme, Business, 25 | no | no |
| term, renewal | dates | yes | BR-SC14-04 | - | 2026-2027 | no | no |
| state | trial, active, suspended, ended | yes | - | trial | active | no | no |

## Relations

Its table is
[`sales.subscription_contract`](../../../03-technical/data-model/tables/sales.md#salessubscription_contract).

- **Refers to:**
  [E-F6-01 Customer record](../../../02-functional/f06-customers-and-sales/data/e-f06-01-customer-record.md),
  [E-F2-01 Custom field](../../../02-functional/f02-no-code-configuration/data/e-f02-01-custom-field.md) (optional),
  [E-F6-29 Direct debit mandate](../../../02-functional/f06-customers-and-sales/data/e-f06-29-direct-debit-mandate.md)
  (optional), [E-F7-06 Item](../../../02-functional/f07-purchasing-and-stock/data/e-f07-06-item.md) (optional)
- **Lists it holds:** instalment, line
- **Referred to by:**
  [E-F8-14 Revenue schedule](../../../02-functional/f08-accounting/data/e-f08-14-revenue-schedule.md),
  [E-F6-10 Rate plan and meter](../../../02-functional/f06-customers-and-sales/data/e-f06-10-rate-plan-and-meter.md),
  [E-SC10-20 Membership](../../sc10-real-estate/data/e-sc10-20-membership.md),
  [E-SC13-20 Basket subscription](../../sc13-agriculture-and-food/data/e-sc13-20-basket-subscription.md),
  [E-SC14-06 Managed asset](e-sc14-06-managed-asset.md), [E-SC14-05 Service level](e-sc14-05-service-level.md),
  [E-SC14-20 Sponsorship](e-sc14-20-sponsorship.md),
  [E-SC14-02 Customer usage record](e-sc14-02-customer-usage-record.md),
  [E-SC17-11 Rental contract](../../sc17-beauty-and-wellness/data/e-sc17-11-rental-contract.md),
  [E-SC17-05 Salon membership](../../sc17-beauty-and-wellness/data/e-sc17-05-salon-membership.md),
  [E-SC18-01 Club membership](../../sc18-sports-and-fitness/data/e-sc18-01-club-membership.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Trial : BR-SC14-02
  Trial --> Active : UC-SC14-01
  Active --> Ended : BR-SC14-02
  Active --> Suspended : BR-SC14-02
  Suspended --> Ended : BR-SC14-02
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

- [UC-SC14-01](../use-cases/01-subscriptions-and-billing/uc-sc14-01-sell-subscriptions-with-plans-and-seats.md)
- [UC-SC14-10](../use-cases/02-licences-and-renewals/uc-sc14-10-run-renewals-and-expansion.md)
- [UC-SC14-17](../use-cases/06-portal-and-metrics/uc-sc14-17-give-customers-their-portal.md)
- [UC-SC14-18](../use-cases/06-portal-and-metrics/uc-sc14-18-follow-saas-metrics.md)

## Open questions

None.

---

⬆️ [Up](README.md) · ➡️ [E-SC14-02 Customer usage record](e-sc14-02-customer-usage-record.md)
