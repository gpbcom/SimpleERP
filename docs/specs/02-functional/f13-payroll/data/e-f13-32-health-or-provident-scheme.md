🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 💶 [F13 Payroll (plugin)](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-F13-32 Health or provident scheme

# 🗃️ E-F13-32 Health or provident scheme

**Status:** ✅ specified

## Purpose

A health or provident scheme the company offers, with its insurer and the shares of the employer and the employee. The
owner approved on 2026-12-10, in the interview of
[D599](../../../06-decisions/foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md), that a scheme is a record
of its own and no longer a name written on each membership. An employee joins it through
[E-F13-17 Scheme membership](e-f13-17-scheme-membership.md).

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| name | text | yes | up to 120 characters, unique among the establishment's schemes | - | Health scheme, all staff | no | no |
| kind | choice | yes | health, provident | - | health | no | no |
| insurer | text | yes | up to 120 characters | - | Mutuelle A | no | no |
| employer share | money per month | yes | 0 or above, in the company currency | - | 36.00 EUR | no | no |
| employee share | money per month | yes | 0 or above, in the company currency | - | 24.00 EUR | no | no |
| from | date | yes | - | - | 2026-01-01 | no | no |
| until | date | no | after from; set when the scheme is stopped | - | 2027-12-31 | no | no |
| establishment | link | yes | a payroll establishment ([E-F13-01](e-f13-01-payroll-establishment.md)) | the company's only one | Head office | no | no |

## Relations

Its table is
[`payroll.health_or_provident_scheme`](../../../03-technical/data-model/tables/payroll.md#payrollhealth_or_provident_scheme).

```mermaid
erDiagram
  PAYROLL_ESTABLISHMENT ||--o{ HEALTH_OR_PROVIDENT_SCHEME : offers
  HEALTH_OR_PROVIDENT_SCHEME ||--o{ SCHEME_MEMBERSHIP : "has members through"
```

- [E-F13-01 Payroll establishment](e-f13-01-payroll-establishment.md)
- [E-F13-17 Scheme membership](e-f13-17-scheme-membership.md): its `scheme` field links here, and its shares start from
  this record's shares

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : the payroll officer sets the scheme up, UC-F13-01
  Active --> Stopped : the payroll officer sets an until date and it passes, UC-F13-01
```

A scheme that has members is never deleted: it is stopped, and its memberships end on its until date
([UC-F13-21](../use-cases/07-schemes-and-special-contracts/uc-f13-21-enrol-employees-in-health-and-provident-schemes.md)).

## Indexes and search

By name, kind, insurer and from date; unique on establishment and name.

## Retention

As payroll records: [CR-FR-047 HR records
retention](../../../10-country-packs/france/labour/cr-fr-047-hr-records-retention.md).

## Audit

Every creation and change, with who, when, the old and the new value. A change of a share applies to the memberships
that start after it, never to a payslip already issued.

## Import and export

CSV export of the schemes with their members' counts.

## Used by

- [UC-F13-01 Set up the company's payroll](../use-cases/01-set-up/uc-f13-01-set-up-the-company-s-payroll.md)
- [UC-F13-21 Enrol employees in health and provident
  schemes](../use-cases/07-schemes-and-special-contracts/uc-f13-21-enrol-employees-in-health-and-provident-schemes.md)

## Open questions

None.

---

⬅️ [E-F13-31 Delegation hours](e-f13-31-delegation-hours.md) · ⬆️ [Up](README.md)
