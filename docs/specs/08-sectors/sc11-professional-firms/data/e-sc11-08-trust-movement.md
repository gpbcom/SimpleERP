🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › ⚖️ [SC11 Professional firms](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC11-08 Trust movement

# 🗃️ E-SC11-08 Trust movement

**Status:** ✅ specified

## Purpose

A movement of client money on a matter; the client ledger is the shared
[E-F8-17 Client money ledger](../../../02-functional/f08-accounting/data/e-f08-17-client-money-ledger.md),
[UC-F8-21](../../../02-functional/f08-accounting/use-cases/07-client-money-grants-and-non-profits/uc-f08-21-keep-third-party-client-money.md).

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| client, matter, amount | records | yes | BR-SC11-05 | - | Acme, M-221, 40 000 | yes | no |
| account | trust account | yes | - | - | CARPA | no | no |

## Relations

Its table is
[`accounting.journal_entry`](../../../03-technical/data-model/tables/accounting.md#accountingjournal_entry).

- **Refers to:** [E-F8-02 Journal](../../../02-functional/f08-accounting/data/e-f08-02-journal.md),
  [E-F8-01 Account](../../../02-functional/f08-accounting/data/e-f08-01-account.md) (optional),
  [E-F13-25 Analytic axis](../../../02-functional/f13-payroll/data/e-f13-25-analytic-axis.md) (optional),
  [E-F8-30 Analytic plan](../../../02-functional/f08-accounting/data/e-f08-30-analytic-plan.md) (optional),
  [E-F8-33 Tax rate](../../../02-functional/f08-accounting/data/e-f08-33-tax-rate.md) (optional),
  [E-F7-01 Supplier record](../../../02-functional/f07-purchasing-and-stock/data/e-f07-01-supplier-record.md)
  (optional), [E-F6-01 Customer record](../../../02-functional/f06-customers-and-sales/data/e-f06-01-customer-record.md)
  (optional)
- **Lists it holds:** line, line analytic
- **Referred to by:**
  [E-F8-26 Accountant request](../../../02-functional/f08-accounting/data/e-f08-26-accountant-request.md),
  [E-F8-13 Book](../../../02-functional/f08-accounting/data/e-f08-13-book.md),
  [E-F8-40 Audit request](../../../02-functional/f08-accounting/data/e-f08-40-audit-request.md),
  [E-F8-29 Entry annotation](../../../02-functional/f08-accounting/data/e-f08-29-entry-annotation.md),
  [E-F8-36 Revaluation run](../../../02-functional/f08-accounting/data/e-f08-36-revaluation-run.md),
  [E-F19-15 Factory posting](../../../02-functional/f19-feature-factory/data/e-f19-15-factory-posting.md),
  [E-F24-19 Firm sync](../../../02-functional/f24-integrations-hub/data/e-f24-19-firm-sync.md),
  [E-F15-21 Dispute](../../../02-functional/f15-legal-assistant/data/e-f15-21-dispute.md),
  [E-F12-21 Work-in-progress valuation](../../../02-functional/f12-manufacturing/data/e-f12-21-work-in-progress-valuation.md),
  [E-F7-24 Periodic count](../../../02-functional/f07-purchasing-and-stock/data/e-f07-24-periodic-count.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : BR-SC11-05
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

- [UC-SC11-07](../use-cases/03-time-and-billing/uc-sc11-07-hold-client-funds-on-trust-accounts.md)

## Open questions

None.

---

⬅️ [E-SC11-07 Fee bill](e-sc11-07-fee-bill.md) · ⬆️ [Up](README.md) · ➡️ [E-SC11-09 Deadline](e-sc11-09-deadline.md)
