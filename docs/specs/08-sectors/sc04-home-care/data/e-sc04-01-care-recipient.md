🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🏠 [SC04 Home care](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC04-01 Care recipient

# 🗃️ E-SC04-01 Care recipient

**Status:** ✅ specified

## Purpose

A person receiving care at home.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| name, address, access | text | yes | - | - | M. Petit, Lyon, code 4471 | yes | no |
| contacts | family, doctor | no | - | - | daughter | yes | no |
| consents | sharing, location | no | BR-SC04-10 | - | family access | yes | no |
| state | assessed, served, paused, left | yes | - | assessed | served | no | no |

## Relations

Its table is [`sc04.care_recipient`](../../../03-technical/data-model/tables/sc04.md#sc04care_recipient).

- **Lists it holds:** contact
- **Referred to by:** [E-SC04-18 Care act](e-sc04-18-care-act.md), [E-SC04-02 Care funding](e-sc04-02-care-funding.md),
  [E-SC04-03 Care plan](e-sc04-03-care-plan.md), [E-SC04-17 Childcare contract](e-sc04-17-childcare-contract.md),
  [E-SC04-13 Immediate advance claim](e-sc04-13-immediate-advance-claim.md),
  [E-SC04-14 Resident](e-sc04-14-resident.md), [E-SC04-09 Tax-credit certificate](e-sc04-09-tax-credit-certificate.md),
  [E-SC04-04 Visit](e-sc04-04-visit.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Assessed : UC-SC04-01
  Assessed --> Served : UC-SC04-01
  Served --> Left : BR-SC04-10
  Served --> Paused : BR-SC04-10
  Paused --> Left : BR-SC04-10
```

## Indexes and search

By number, date, partner.

## Retention

While the recipient is served, then deleted:
[CR-FR-052 Personal data kept no longer than needed](../../../10-country-packs/france/data-protection/cr-fr-052-storage-limitation.md);
health details on certified hosting:
[CR-FR-055 Health data hosting](../../../10-country-packs/france/data-protection/cr-fr-055-health-data-hosting.md).

## Audit

Every change.

## Import and export

CSV, FEC where relevant.

## Used by

- [UC-SC04-01](../use-cases/01-take-on-a-recipient/uc-sc04-01-register-a-care-recipient-and-their-funding.md)
- [UC-SC04-07](../use-cases/05-people-and-quality/uc-sc04-07-give-the-family-access.md)

## Open questions

None.

---

⬆️ [Up](README.md) · ➡️ [E-SC04-02 Care funding](e-sc04-02-care-funding.md)
