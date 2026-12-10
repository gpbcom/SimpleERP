🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🏠 [SC04 Home care](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC04-09 Tax-credit certificate

# 🗃️ E-SC04-09 Tax-credit certificate

**Status:** ✅ specified

## Purpose

The yearly certificate of a client.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| client, year | records | yes | unique pair | - | M. Petit, 2026 | yes | no |
| amount paid, services | amount, list | yes | BR-SC04-12 | - | 3 120 EUR | no | no |
| sent | date | no | before 31 March | - | 2027-02-10 | no | no |

## Relations

Its table is
[`sc04.tax_credit_certificate`](../../../03-technical/data-model/tables/sc04.md#sc04tax_credit_certificate).

- **Refers to:** [E-SC04-01 Care recipient](e-sc04-01-care-recipient.md),
  [E-F9-01 Employee record](../../../02-functional/f09-hr-and-projects/data/e-f09-01-employee-record.md) (optional)
- **Lists it holds:** service

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Held : generated, or an address is missing, UC-SC04-09
  Held --> Sent : UC-SC04-09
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

- [UC-SC04-09](../use-cases/04-bill-and-fund/uc-sc04-09-issue-the-yearly-tax-credit-certificate.md)

## Open questions

None.

---

⬅️ [E-SC04-08 Care invoice](e-sc04-08-care-invoice.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC04-10 Complaint](e-sc04-10-complaint.md)
