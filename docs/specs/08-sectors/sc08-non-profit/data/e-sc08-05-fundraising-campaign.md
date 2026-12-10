🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🤲 [SC08 Non-profit association](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC08-05 Fundraising campaign

# 🗃️ E-SC08-05 Fundraising campaign

**Status:** ✅ specified

## Purpose

A fundraising campaign.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| name, dates | text, dates | yes | - | - | Winter 2026 | no | no |
| target, raised | amounts | no | - | - | 20 000, 12 400 | no | no |

## Relations

Its table is [`sc08.fundraising_campaign`](../../../03-technical/data-model/tables/sc08.md#sc08fundraising_campaign).

- **Referred to by:** [E-SC08-19 Fundraising page](e-sc08-19-fundraising-page.md), [E-SC08-04 Gift](e-sc08-04-gift.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : UC-SC08-05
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

- [UC-SC08-05](../use-cases/02-donations-and-receipts/uc-sc08-05-run-fundraising-campaigns.md)

## Open questions

None.

---

⬅️ [E-SC08-04 Gift](e-sc08-04-gift.md) · ⬆️ [Up](README.md) · ➡️ [E-SC08-06 Tax receipt](e-sc08-06-tax-receipt.md)
