🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 📒 [F8 Accounting](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-F8-01 Account

# 🗃️ E-F8-01 Account

**Status:** ✅ specified

## Purpose

An account of the chart.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| code | text | yes | unique | - | 411000 | no | no |
| name | text | yes | - | - | Customers | no | no |
| type | asset, liability, equity, income, expense | yes | - | - | asset | no | no |
| reconcilable | yes or no | yes | - | no | yes | no | no |

## Relations

Its table is [`accounting.account`](../../../03-technical/data-model/tables/accounting.md#accountingaccount).

- **Referred to by:**
  [`accounting.account_balance`](../../../03-technical/data-model/tables/accounting.md#accountingaccount_balance),
  [E-F8-08 Accounting budget](e-f08-08-accounting-budget.md), [E-F8-44 Bank account](e-f08-44-bank-account.md),
  [E-F8-39 Entry template](e-f08-39-entry-template.md), [E-F8-27 FEC file](e-f08-27-fec-file.md),
  [E-F8-03 Journal entry](e-f08-03-journal-entry.md), [E-F8-34 Loan](e-f08-34-loan.md),
  [E-F8-05 Reconciliation model](e-f08-05-reconciliation-model.md), [E-F8-33 Tax rate](e-f08-33-tax-rate.md),
  [E-F8-24 Variance comment](e-f08-24-variance-comment.md),
  [E-F22-09 Allocation rule](../../f22-unified-cost-management/data/e-f22-09-allocation-rule.md),
  [E-F19-15 Factory posting](../../f19-feature-factory/data/e-f19-15-factory-posting.md) and 4 others, shown on the
  [interactive page](../../../03-technical/data-model/data-model.html)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : UC-F8-01
```

## Indexes and search

By number, date, partner.

## Retention

Accounting documents 10 years (Code de commerce L123-22). See
[CR-FR-002 Accounting records kept 10 years](../../../10-country-packs/france/accounting/cr-fr-002-accounting-records-kept-ten-years.md).

## Audit

Every change.

## Import and export

CSV, FEC where relevant.

## Used by

- [UC-F8-01](../use-cases/01-set-up-and-post/uc-f08-01-set-up-the-books.md)
- [UC-F8-11](../use-cases/05-close-report-and-consolidate/uc-f08-11-read-financial-reports.md)

## Open questions

None.

---

⬆️ [Up](README.md) · ➡️ [E-F8-02 Journal](e-f08-02-journal.md)
