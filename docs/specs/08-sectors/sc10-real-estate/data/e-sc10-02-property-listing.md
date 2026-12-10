🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🏘️ [SC10 Real estate](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC10-02 Property listing

# 🗃️ E-SC10-02 Property listing

**Status:** ✅ specified

## Purpose

A property advertised.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| mandate, portals | records | yes | BR-SC10-08 | - | 2026-118, 3 portals | no | no |
| text, photos, energy rating | records | yes | - | - | C | no | no |

## Relations

Its table is [`sc10.property_listing`](../../../03-technical/data-model/tables/sc10.md#sc10property_listing).

- **Refers to:** [E-SC10-01 Mandate](e-sc10-01-mandate.md)
- **Lists it holds:** photo
- **Referred to by:** [E-SC10-18 Commercial lease](e-sc10-18-commercial-lease.md),
  [E-SC10-12 Diagnostic](e-sc10-12-diagnostic.md), [E-SC10-19 Furnished property](e-sc10-19-furnished-property.md),
  [E-SC10-07 Lease](e-sc10-07-lease.md), [E-SC10-04 Offer](e-sc10-04-offer.md), [E-SC10-17 Stay](e-sc10-17-stay.md),
  [E-SC10-03 Viewing](e-sc10-03-viewing.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Live : UC-SC10-02
  Live --> Blocked : BR-SC10-08
  Blocked --> Live : UC-SC10-02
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

- [UC-SC10-02](../use-cases/01-mandates-and-listings/uc-sc10-02-publish-listings-on-portals.md)

## Open questions

None.

---

⬅️ [E-SC10-01 Mandate](e-sc10-01-mandate.md) · ⬆️ [Up](README.md) · ➡️ [E-SC10-03 Viewing](e-sc10-03-viewing.md)
