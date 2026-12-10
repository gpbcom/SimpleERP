🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🏗️ [SC01 Construction](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC01-08 Equipment assignment

# 🗃️ E-SC01-08 Equipment assignment

**Status:** ✅ specified

## Purpose

Equipment on a site for a period: a booking of the shared booking engine
([E-F2-18 Resource booking](../../../02-functional/f02-no-code-configuration/data/e-f02-18-resource-booking.md)) on the
equipment as a bookable resource, with the site, lot and daily cost construction adds.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| equipment, site | records | yes | no overlap | - | digger D2, S-14 | no | no |
| dates | start, end | yes | - | - | 2 to 6 Dec | no | no |
| owned or rented | kind, cost | yes | - | owned | rented, 320/day | no | no |

## Relations

Its table is [`config.resource_booking`](../../../03-technical/data-model/tables/config.md#configresource_booking).

- **Refers to:**
  [E-F2-17 Bookable resource setting](../../../02-functional/f02-no-code-configuration/data/e-f02-17-bookable-resource-setting.md)
  (optional), [E-F2-05 Record type](../../../02-functional/f02-no-code-configuration/data/e-f02-05-record-type.md)
  (optional), [E-F1-03 User](../../../02-functional/f01-administration/data/e-f01-03-user.md) (optional),
  [E-F5-18 Contact](../../../02-functional/f05-social-media/data/e-f05-18-contact.md) (optional)
- **Lists it holds:** resource
- **Referred to by:** [E-SC01-03 Site phase](e-sc01-03-site-phase.md),
  [E-SC17-02 Salon booking](../../sc17-beauty-and-wellness/data/e-sc17-02-salon-booking.md),
  [E-SC18-13 Court booking](../../sc18-sports-and-fitness/data/e-sc18-13-court-booking.md),
  [E-SC20-09 Hall booking](../../sc20-public-bodies/data/e-sc20-09-hall-booking.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : UC-SC01-03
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

- [UC-SC01-08](../use-cases/02-prepare-the-site/uc-sc01-08-rent-and-track-equipment-on-sites.md)

## Open questions

None.

---

⬅️ [E-SC01-07 Subcontract](e-sc01-07-subcontract.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC01-09 Works declaration](e-sc01-09-works-declaration.md)
