🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 📒 [F8 Accounting](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-F8-11 Consolidation group

# 🗃️ E-F8-11 Consolidation group

**Status:** ✅ specified

## Purpose

The group of companies the parent company consolidates, kept in the parent's database. Each company has its own
database ([D19](../../../06-decisions/foundations/d19-one-database-per-company.md)), so a subsidiary is a member only
by its company id: it shares the balances of its accounts, never its entries, once it has accepted
([BR-F8-33](../business-rules/br-f08-33-only-balances-are-shared-with-the-parent-with-consent.md),
[UC-F8-41](../use-cases/05-close-report-and-consolidate/uc-f08-41-share-the-balances-with-the-parent-company.md)). The
group accounts are built from what the members sent
([E-F8-46 Received balance](e-f08-46-received-balance.md),
[UC-F8-13](../use-cases/05-close-report-and-consolidate/uc-f08-13-consolidate-the-group.md)).

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| name | text | yes | unique in the parent company | - | Acme group | no | no |
| parent company | company id | yes | this company | this company | acme-holding | no | no |
| group currency | currency | yes | ISO 4217 | EUR | EUR | no | no |
| members | list of member rows | yes | at least one member to be Active; the fields below | - | Acme Bâtiment, Acme Services | no | no |
| mapping | list of mapping rows | yes | the fields below | - | 411000 to 411 | no | no |
| state | Draft, Active, Closed | yes | the lifecycle below | Draft | Active | no | no |

### Member fields

A member is a row of the group; the subsidiary's own consent is in its database
([E-F8-45](e-f08-45-sharing-consent.md)).

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| company | company id | yes | a company of the installation, once per group | - | acme-services | no | no |
| ownership | percent | yes | 0 to 100 | 100 | 100 % | no | no |
| method | full, proportional, equity | yes | one of the three | full | full | no | no |
| local currency | currency | yes | the member's, ISO 4217 | EUR | CHF | no | no |
| sharing | Invited, Sharing, Declined, Stopped | yes | follows the member's consent | Invited | Sharing | no | no |
| last period received | month | no | a month with received balances | - | 2026-11 | no | no |

### Mapping fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| member | member row | yes | a member of the group | - | Acme Services | no | no |
| account number | text | yes | a number the member sends | - | 411000 | no | no |
| group account | text | yes | a number of the group chart | - | 411 | no | no |
| intercompany | yes or no | yes | when yes, the balance carries its counterparty company | no | yes | no | no |


## Relations

Its table is
[`accounting.consolidation_group`](../../../03-technical/data-model/tables/accounting.md#accountingconsolidation_group).

```mermaid
erDiagram
  CONSOLIDATION_GROUP ||--|{ MEMBER : holds
  CONSOLIDATION_GROUP ||--o{ RECEIVED_BALANCE : receives
  MEMBER ||--o| SHARING_CONSENT : answered_by
```

- [E-F8-46 Received balance](e-f08-46-received-balance.md): what the members sent.
- [E-F8-45 Sharing consent](e-f08-45-sharing-consent.md): in each subsidiary's database; the member's sharing state
  follows it.
- [E-F1-01 Company](../../f01-administration/data/e-f01-01-company.md): the parent and the members.

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Draft : the accountant creates the group, UC-F8-13
  Draft --> Active : a first subsidiary shares its balances, UC-F8-41
  Active --> Closed : the group is dissolved, UC-F8-13
```

## Indexes and search

By name, parent company and state; each company is a member of a group once.

## Retention

Accounting documents 10 years (Code de commerce L123-22). See [CR-FR-002 Accounting records kept 10
years](../../../10-country-packs/france/accounting/cr-fr-002-accounting-records-kept-ten-years.md).

## Audit

Every change, with each member added, removed or stopped and each mapping change.

## Import and export

CSV import and export of the members and the mapping.

## Used by

- [UC-F8-13 Consolidate the group](../use-cases/05-close-report-and-consolidate/uc-f08-13-consolidate-the-group.md)
- [UC-F8-41 Share the balances with the parent
  company](../use-cases/05-close-report-and-consolidate/uc-f08-41-share-the-balances-with-the-parent-company.md)

## Open questions

None.

---

⬅️ [E-F8-10 Fiscal period](e-f08-10-fiscal-period.md) · ⬆️ [Up](README.md) ·
➡️ [E-F8-12 Filing partner](e-f08-12-filing-partner.md)
