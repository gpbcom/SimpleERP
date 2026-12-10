🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🏘️ [SC10 Real estate](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC10-04 Offer

# 🗃️ E-SC10-04 Offer

**Status:** ✅ specified

## Purpose

A purchase offer.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| listing, buyer, amount | records | yes | - | - | 2026-118, A. Bauer, 310 000 | yes | no |
| state | made, countered, accepted, refused | yes | - | made | accepted | no | no |

## Relations

Its table is [`sc10.offer`](../../../03-technical/data-model/tables/sc10.md#sc10offer).

- **Refers to:**
  [E-F6-01 Customer record](../../../02-functional/f06-customers-and-sales/data/e-f06-01-customer-record.md),
  [E-SC10-02 Property listing](e-sc10-02-property-listing.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Made : UC-SC10-04
  Made --> Countered : UC-SC10-04
  Countered --> Accepted : UC-SC10-04
  Made --> Refused : UC-SC10-04
  Countered --> Refused : UC-SC10-04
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

- [UC-SC10-04](../use-cases/02-sales/uc-sc10-04-receive-offers-and-prepare-the-sale-agreement.md)

## Open questions

None.

---

⬅️ [E-SC10-03 Viewing](e-sc10-03-viewing.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC10-05 Client fund](e-sc10-05-client-fund.md)
