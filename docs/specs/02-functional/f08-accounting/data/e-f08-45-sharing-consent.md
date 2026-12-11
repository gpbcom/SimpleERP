🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 📒 [F8 Accounting](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-F8-45 Sharing consent

# 🗃️ E-F8-45 Sharing consent

**Status:** ✅ specified

## Purpose

The consent of a subsidiary to share the balances of its accounts with its parent company, kept in the subsidiary's own
database ([D19](../../../06-decisions/foundations/d19-one-database-per-company.md)). It is given once by a person of the
subsidiary and can be stopped at any time; it covers balances only, never entries
([BR-F8-33](../business-rules/br-f08-33-only-balances-are-shared-with-the-parent-with-consent.md),
[D599](../../../06-decisions/foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md), point 4). The parent's
side is the member row of [E-F8-11 Consolidation group](e-f08-11-consolidation-group.md), and what it receives is
[E-F8-46 Received balance](e-f08-46-received-balance.md).

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| parent company | company id | yes | a company of the installation, not this one | - | acme-holding | no | no |
| group name | text | yes | as the parent named its consolidation group | - | Acme group | no | no |
| scope | choice: account balances | yes | the only value; entries, partners and documents are never in the scope (BR-F8-33) | account balances | account balances | no | no |
| invited on | date and time | yes | set when the parent invites | now | 2026-12-02 09:14 | no | no |
| decided by | user | when Active, Declined or Stopped | a user of this company with the administrator role | - | Claire P. | yes | no |
| decided on | date and time | when Active, Declined or Stopped | not before the invitation | - | 2026-12-03 10:02 | no | no |
| stop reason | text | no | free text, kept in the audit | - | Sold to another group | no | no |
| send automatically | yes or no | yes | when yes, each closed period is sent at its closing | yes | yes | no | no |
| credential | vault handle | when Active | created at acceptance, never shown | - | vault:consent-acme-holding | no | no |
| last period sent | month | no | a closed period of this company | - | 2026-11 | no | no |
| last sent on | date and time | no | - | - | 2026-12-01 18:30 | no | no |
| state | Invited, Active, Declined, Stopped | yes | the lifecycle below | Invited | Active | no | no |


## Relations

Its table is
[`accounting.sharing_consent`](../../../03-technical/data-model/tables/accounting.md#accountingsharing_consent).

```mermaid
erDiagram
  SHARING_CONSENT }o--|| COMPANY : given_to
  SHARING_CONSENT ||--o{ RECEIVED_BALANCE : allows
```

- [E-F8-11 Consolidation group](e-f08-11-consolidation-group.md): the parent's group, which holds the member row.
- [E-F8-46 Received balance](e-f08-46-received-balance.md): what the parent receives while the consent is Active.
- [E-F1-01 Company](../../f01-administration/data/e-f01-01-company.md): the parent company.

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Invited : the parent company invites the subsidiary, UC-F8-41
  Invited --> Active : the subsidiary accepts to share its balances, UC-F8-41, BR-F8-33
  Invited --> Declined : the subsidiary declines, UC-F8-41
  Active --> Stopped : the subsidiary stops sharing, or the parent removes it from the group, UC-F8-41
  Declined --> [*] : UC-F8-41
  Stopped --> [*] : what was received stays at the parent, BR-F8-33
```

## Indexes and search

By parent company and state; one Active consent per parent company.

## Retention

Kept as long as the accounting records (10 years, Code de commerce L123-22), so that the audit shows who allowed what.
See [CR-FR-002 Accounting records kept 10
years](../../../10-country-packs/france/accounting/cr-fr-002-accounting-records-kept-ten-years.md).

## Audit

Every change: the invitation, the acceptance, the decline and the stop with who and when, and each sending with its
period and its count of accounts.

## Import and export

No import. Export as CSV with the other records of the list view.

## Used by

- [UC-F8-41 Share the balances with the parent
  company](../use-cases/05-close-report-and-consolidate/uc-f08-41-share-the-balances-with-the-parent-company.md)
- [UC-F8-13 Consolidate the group](../use-cases/05-close-report-and-consolidate/uc-f08-13-consolidate-the-group.md)

## Open questions

None.

---

⬅️ [E-F8-44 Bank account](e-f08-44-bank-account.md) · ⬆️ [Up](README.md) ·
➡️ [E-F8-46 Received balance](e-f08-46-received-balance.md)
