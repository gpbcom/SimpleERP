🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🤲 [SC08 Non-profit association](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC08-06 Tax receipt

# 🗃️ E-SC08-06 Tax receipt

**Status:** ✅ specified

## Purpose

A receipt for a gift.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| number, donor, year | records | yes | BR-SC08-02 | auto | R-2026-0418 | yes | no |
| amount, form | amount, kind | yes | - | - | 100.00, individual | no | no |

## Relations

Its table is [`sc08.tax_receipt`](../../../03-technical/data-model/tables/sc08.md#sc08tax_receipt).

- **Refers to:** [E-F5-18 Contact](../../../02-functional/f05-social-media/data/e-f05-18-contact.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Draft : generated on the official model, UC-SC08-06
  Draft --> Issued : checked and numbered, UC-SC08-06
  Issued --> Sent : sent to the donor, UC-SC08-06
  Issued --> Cancelled : replaced by another receipt, UC-SC08-06
  Sent --> Cancelled : replaced by another receipt, UC-SC08-06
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

- [UC-SC08-06](../use-cases/02-donations-and-receipts/uc-sc08-06-issue-tax-receipts-for-gifts.md)

## Open questions

None.

---

⬅️ [E-SC08-05 Fundraising campaign](e-sc08-05-fundraising-campaign.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC08-07 Debit mandate](e-sc08-07-debit-mandate.md)
