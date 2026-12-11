🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 🧰 [F14 Plugin store](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-F14-04 Plugin price plan

# 🗃️ E-F14-04 Plugin price plan

**Status:** ✅ specified

## Purpose

A price plan of a plugin.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| plugin, plan, price | records | yes | - | - | Gate Booking, team, 9 a month | no | no |

## Relations

Its table is [`store.plugin_price_plan`](../../../03-technical/data-model/tables/store.md#storeplugin_price_plan).

- **Refers to:** [E-F14-01 Store listing](e-f14-01-store-listing.md)
- **Referred to by:** [E-F14-05 Plugin licence](e-f14-05-plugin-licence.md), [E-F14-25 Theme](e-f14-25-theme.md),
  [E-F14-23 Trial](e-f14-23-trial.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Published : UC-F14-12
  Published --> Paid : UC-F14-05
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

- [UC-F14-05](../use-cases/02-buy-and-licence/uc-f14-05-buy-a-paid-plugin-or-subscription.md)
- [UC-F14-12](../use-cases/04-money-and-taxes/uc-f14-12-set-prices-and-plans.md)
- [UC-F14-27 Set and honour support terms of a paid plan](../use-cases/02-buy-and-licence/uc-f14-27-set-and-honour-support-terms-of-a-paid-plan.md)

## Open questions

None.

---

⬅️ [E-F14-03 Plugin version](e-f14-03-plugin-version.md) · ⬆️ [Up](README.md) ·
➡️ [E-F14-05 Plugin licence](e-f14-05-plugin-licence.md)
