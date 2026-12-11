🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 📒 [F8 Accounting](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-F8-03 Journal entry

# 🗃️ E-F8-03 Journal entry

**Status:** ✅ specified

## Purpose

A balanced accounting entry.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| number | text | yes | BR-F8-06 | sequence | VTE/2026/00412 | no | no |
| date | date | yes | not in a locked period (BR-F8-02) | - | 2026-11-10 | no | no |
| lines | list of account, partner, debit, credit, analytic, tax | yes | balanced | - | 411000 debit 58,567.20 | no | no |
| state | draft, posted, reversed | yes | BR-F8-01 | draft | posted | no | no |
| hash | text | when posted | chained | - | 3f9a... | no | no |

## Relations

Its table is
[`accounting.journal_entry`](../../../03-technical/data-model/tables/accounting.md#accountingjournal_entry).

- **Refers to:** [E-F8-02 Journal](e-f08-02-journal.md), [E-F8-01 Account](e-f08-01-account.md) (optional),
  [E-F13-25 Analytic axis](../../f13-payroll/data/e-f13-25-analytic-axis.md) (optional),
  [E-F8-30 Analytic plan](e-f08-30-analytic-plan.md) (optional), [E-F8-33 Tax rate](e-f08-33-tax-rate.md) (optional),
  [E-F7-01 Supplier record](../../f07-purchasing-and-stock/data/e-f07-01-supplier-record.md) (optional),
  [E-F6-01 Customer record](../../f06-customers-and-sales/data/e-f06-01-customer-record.md) (optional)
- **Lists it holds:** line, line analytic
- **Referred to by:** [E-F8-26 Accountant request](e-f08-26-accountant-request.md), [E-F8-13 Book](e-f08-13-book.md),
  [E-F8-40 Audit request](e-f08-40-audit-request.md), [E-F8-29 Entry annotation](e-f08-29-entry-annotation.md),
  [E-F8-36 Revaluation run](e-f08-36-revaluation-run.md),
  [E-F19-15 Factory posting](../../f19-feature-factory/data/e-f19-15-factory-posting.md),
  [E-F24-19 Firm sync](../../f24-integrations-hub/data/e-f24-19-firm-sync.md),
  [E-F15-21 Dispute](../../f15-legal-assistant/data/e-f15-21-dispute.md),
  [E-F12-21 Work-in-progress valuation](../../f12-manufacturing/data/e-f12-21-work-in-progress-valuation.md),
  [E-F7-24 Periodic count](../../f07-purchasing-and-stock/data/e-f07-24-periodic-count.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Draft : UC-F8-02
  Draft --> Posted : UC-F8-02
  Posted --> Reversed : UC-F8-02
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

- [UC-F8-02](../use-cases/01-set-up-and-post/uc-f08-02-post-and-review-entries.md)
- [UC-F8-03](../use-cases/02-purchase-to-pay/uc-f08-03-process-supplier-bills.md)
- [UC-F8-11](../use-cases/05-close-report-and-consolidate/uc-f08-11-read-financial-reports.md)
- [UC-F8-14](../use-cases/01-set-up-and-post/uc-f08-14-work-with-the-external-accountant.md)
- [UC-F8-26 Provision doubtful debts](../use-cases/08-year-end-duties/uc-f08-26-provision-doubtful-debts.md)
- [UC-F8-29 Answer the accountant's questions and requests](../use-cases/10-accountant-collaboration/uc-f08-29-answer-the-accountants-questions-and-requests.md)

## Open questions

None.

---

⬅️ [E-F8-02 Journal](e-f08-02-journal.md) · ⬆️ [Up](README.md) · ➡️ [E-F8-04 Bank line](e-f08-04-bank-line.md)
