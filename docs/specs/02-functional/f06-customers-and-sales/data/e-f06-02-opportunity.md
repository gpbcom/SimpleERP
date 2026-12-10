🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🛒 [F6 Customers and sales](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F6-02 Opportunity

# 🗃️ E-F6-02 Opportunity

**Status:** ✅ specified

## Purpose

A possible sale in the pipeline.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| customer | customer | yes | - | - | Durand SA | no | no |
| amount | money | no | - | - | 48,000 EUR | no | yes |
| stage | stage | yes | per company | first | Proposal | no | no |
| next activity | date | no | - | - | 2026-11-20 | no | no |
| lost reason | text | when lost | - | - | Price | no | no |

## Relations

Its table is [`sales.opportunity`](../../../03-technical/data-model/tables/sales.md#salesopportunity).

- **Refers to:** [E-F6-01 Customer record](e-f06-01-customer-record.md),
  [`sales.opportunity_stage`](../../../03-technical/data-model/tables/sales.md#salesopportunity_stage),
  [E-F2-01 Custom field](../../f02-no-code-configuration/data/e-f02-01-custom-field.md) (optional),
  [E-F6-23 Partner](e-f06-23-partner.md) (optional)
- **Referred to by:** [E-F17-12 Win-loss record](../../f17-competitive-analysis/data/e-f17-12-win-loss-record.md),
  [E-F6-20 Lead](e-f06-20-lead.md), [E-F6-03 Quote](e-f06-03-quote.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : UC-F6-01
```

## Indexes and search

By number, customer, date.

## Retention

Invoices and accounting documents 10 years (Code de commerce L123-22); leads 3 years after the last contact (CNIL). See
[CR-FR-002 Accounting records kept 10 years](../../../10-country-packs/france/accounting/cr-fr-002-accounting-records-kept-ten-years.md),
[CR-FR-052 Personal data kept no longer than needed](../../../10-country-packs/france/data-protection/cr-fr-052-storage-limitation.md).

## Audit

Every change.

## Import and export

CSV import and export.

## Used by

- [UC-F6-01](../use-cases/01-lead-to-quote/uc-f06-01-capture-and-qualify-a-lead.md)
- [UC-F6-02](../use-cases/01-lead-to-quote/uc-f06-02-manage-the-pipeline-and-forecast.md)

## Open questions

None.

---

⬅️ [E-F6-01 Customer record](e-f06-01-customer-record.md) · ⬆️ [Up](README.md) · ➡️ [E-F6-03 Quote](e-f06-03-quote.md)
