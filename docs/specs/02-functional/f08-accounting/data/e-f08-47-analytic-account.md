🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 📒 [F8 Accounting](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-F8-47 Analytic account

# 🗃️ E-F8-47 Analytic account

**Status:** ✅ specified

## Purpose

One analytic account of an analytic plan ([E-F8-30](e-f08-30-analytic-plan.md)): a project, a site, a department or a
funding, with a code, a name and a parent, so that the accounts form a tree. Journal entry lines are distributed on
analytic accounts, and budgets are set on them
([UC-F8-09](../use-cases/04-tax-assets-and-analytics/uc-f08-09-track-analytics-and-budgets.md)).

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| code | text | yes | unique in its plan, 1 to 20 characters | - | VIL-40 | no | no |
| name | text | yes | - | - | Villeurbanne, 40 flats | no | no |
| plan | analytic plan (E-F8-30) | yes | a plan of the company | - | Projects | no | no |
| parent | analytic account (E-F8-47) | no | an account of the same plan, never itself or one of its children | - | LYON | no | no |
| state | Active, Archived | yes | the lifecycle below | Active | Active | no | no |


## Relations

Its table is
[`accounting.analytic_account`](../../../03-technical/data-model/tables/accounting.md#accountinganalytic_account).

```mermaid
erDiagram
  ANALYTIC_PLAN ||--o{ ANALYTIC_ACCOUNT : holds
  ANALYTIC_ACCOUNT }o--o| ANALYTIC_ACCOUNT : child_of
  JOURNAL_ENTRY }o--o{ ANALYTIC_ACCOUNT : distributed_on
  ACCOUNTING_BUDGET }o--|| ANALYTIC_ACCOUNT : set_on
```

- [E-F8-30 Analytic plan](e-f08-30-analytic-plan.md): the plan that holds the accounts.
- [E-F8-03 Journal entry](e-f08-03-journal-entry.md): its lines are distributed on analytic accounts.
- [E-F8-08 Accounting budget](e-f08-08-accounting-budget.md): a budget per plan and analytic account.

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : the accountant adds the analytic account, UC-F8-09
  Active --> Archived : the project, site or department ends, UC-F8-09
  Archived --> Active : the analytic account is used again, UC-F8-09
```

## Indexes and search

By plan, code, name, parent and state; the code is unique in the plan.

## Retention

Kept with the entries that use it: 10 years (Code de commerce L123-22). See [CR-FR-002 Accounting records kept 10
years](../../../10-country-packs/france/accounting/cr-fr-002-accounting-records-kept-ten-years.md).

## Audit

Every change, with the old and the new parent.

## Import and export

CSV import and export with the code, the name and the parent's code.

## Used by

- [UC-F8-09 Track analytics and
  budgets](../use-cases/04-tax-assets-and-analytics/uc-f08-09-track-analytics-and-budgets.md)
- [UC-F8-22 Account for a grant](../use-cases/07-client-money-grants-and-non-profits/uc-f08-22-account-for-a-grant.md)

## Open questions

None.

---

⬅️ [E-F8-46 Received balance](e-f08-46-received-balance.md) · ⬆️ [Up](README.md)
