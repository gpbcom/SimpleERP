🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 📒 [F8 Accounting](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-F8-46 Received balance

# 🗃️ E-F8-46 Received balance

**Status:** ✅ specified

## Purpose

The balance of one account of one subsidiary for one closed month, received by the parent company through its API
and kept in the parent's database. It is what the group accounts are built from: each subsidiary has its own database
([D19](../../../06-decisions/foundations/d19-one-database-per-company.md)), so the parent never reads its entries
([BR-F8-33](../business-rules/br-f08-33-only-balances-are-shared-with-the-parent-with-consent.md)). Once a consolidation
has used it, it stays in the group accounts even if the subsidiary stops sharing.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| group | consolidation group (E-F8-11) | yes | a group of this company | - | Acme group | no | no |
| member company | company id | yes | a member of the group whose consent is Active when it is received | - | acme-services | no | no |
| sending | id | yes | one id for all the accounts sent together | generated | 8f1c... | no | no |
| period | month | yes | a closed month of the member | - | 2026-11 | no | no |
| account number | text | yes | a number of the member's chart | - | 411000 | no | no |
| account label | text | yes | - | - | Customers | no | no |
| currency | currency | yes | ISO 4217, the member's | - | CHF | no | no |
| period debit | amount with currency | yes | 0 or more | - | 14,641.80 CHF | no | no |
| period credit | amount with currency | yes | 0 or more | - | 0.00 CHF | no | no |
| closing balance | amount with currency | yes | debit positive, credit negative | - | 14,641.80 CHF | no | no |
| counterparty company | company id | no | only on an account mapped as intercompany; a member of the group | - | acme-batiment | no | no |
| received on | date and time | yes | set by the parent's API | now | 2026-12-01 18:30 | no | no |
| state | Received, Superseded, Consolidated | yes | the lifecycle below | Received | Consolidated | no | no |


## Relations

Its table is
[`accounting.received_balance`](../../../03-technical/data-model/tables/accounting.md#accountingreceived_balance).

```mermaid
erDiagram
  CONSOLIDATION_GROUP ||--o{ RECEIVED_BALANCE : holds
  RECEIVED_BALANCE }o--|| SHARING_CONSENT : allowed_by
```

- [E-F8-11 Consolidation group](e-f08-11-consolidation-group.md): the group the balance belongs to, with its account
  mapping.
- [E-F8-45 Sharing consent](e-f08-45-sharing-consent.md): the consent in the member's database that allowed the sending.

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Received : the subsidiary sends the balances of a closed period, UC-F8-41
  Received --> Superseded : the subsidiary sends the same period again before it is used, UC-F8-41
  Received --> Consolidated : a consolidation uses it, UC-F8-13
  Superseded --> [*] : kept for the audit, UC-F8-41
  Consolidated --> [*] : frozen with the group accounts, UC-F8-13
```

## Indexes and search

By group, member company, period, account number and state; unique on group, member, period, account and sending.

## Retention

Accounting documents of the group: 10 years (Code de commerce L123-22). See [CR-FR-002 Accounting records kept 10
years](../../../10-country-packs/france/accounting/cr-fr-002-accounting-records-kept-ten-years.md).

## Audit

Every sending (member, period, number of accounts) and every use in a consolidation, with who and when. A balance never
changes after it is received.

## Import and export

Export as CSV. There is no import: balances come only through the API.

## Used by

- [UC-F8-41 Share the balances with the parent
  company](../use-cases/05-close-report-and-consolidate/uc-f08-41-share-the-balances-with-the-parent-company.md)
- [UC-F8-13 Consolidate the group](../use-cases/05-close-report-and-consolidate/uc-f08-13-consolidate-the-group.md)

## Open questions

None.

---

⬅️ [E-F8-45 Sharing consent](e-f08-45-sharing-consent.md) · ⬆️ [Up](README.md) ·
➡️ [E-F8-47 Analytic account](e-f08-47-analytic-account.md)
