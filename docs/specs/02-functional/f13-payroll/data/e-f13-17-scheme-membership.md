🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 💶 [F13 Payroll (plugin)](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-F13-17 Scheme membership

# 🗃️ E-F13-17 Scheme membership

**Status:** ✅ specified

## Purpose

An employee's membership of a health or provident scheme, or the exemption from it, with its proof and dates.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| employee | link | yes | an employee with a pay profile | - | Sophie Bernard | yes | no |
| scheme | link | yes | an [E-F13-32 Health or provident scheme](e-f13-32-health-or-provident-scheme.md) of the establishment, not stopped on the start date | - | Health scheme, all staff | no | no |
| kind | choice | yes | health, provident; read from the scheme | the scheme's kind | health | no | no |
| status | choice | yes | enrolled, exempted, ended | enrolled | exempted | no | no |
| exemption reason | choice | if exempted | the country pack's list | - | covered by a spouse's scheme | yes | no |
| proof | file | if exempted | PDF or image, 10 MB at most | - | attestation.pdf | yes | no |
| from, to | dates | from yes | to after from | contract start | 2026-03-01 | no | no |
| employee share, employer share | amounts | yes | sum is the scheme's price | the scheme's employee and employer shares | 24.00, 36.00 EUR | no | no |

## Relations

Its table is [`payroll.scheme_membership`](../../../03-technical/data-model/tables/payroll.md#payrollscheme_membership).

```mermaid
erDiagram
  EMPLOYEE_PAY_PROFILE ||--o{ SCHEME_MEMBERSHIP : has
  PAYROLL_ESTABLISHMENT ||--o{ HEALTH_OR_PROVIDENT_SCHEME : offers
  HEALTH_OR_PROVIDENT_SCHEME ||--o{ SCHEME_MEMBERSHIP : "has members through"
  SCHEME_MEMBERSHIP ||--o{ PAYSLIP_LINE : produces
```

- [E-F13-32 Health or provident scheme](e-f13-32-health-or-provident-scheme.md): the scheme the employee joins, with its
  insurer and shares

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Enrolled : UC-F13-21
  [*] --> Exempted : UC-F13-21
  Exempted --> Enrolled : proof lapses or employee asks, UC-F13-21
  Enrolled --> Ended : contract ends, UC-F13-21
  Exempted --> Ended : contract ends, UC-F13-21
  Ended --> [*] : UC-F13-21
```

## Indexes and search

By employee, scheme, status; unique on employee, scheme and start date; filter "exemption proof lapsing".

## Retention

As payroll records: CR-FR-047 HR records retention; the proof is kept as long as the exemption plus the same period.

## Audit

Every creation and change, with who, when, the old and the new value.

## Import and export

CSV export of memberships per insurer; import of an insurer's member list (CSV).

## Used by

- [UC-F13-21 Enrol employees in health and provident schemes](../use-cases/07-schemes-and-special-contracts/uc-f13-21-enrol-employees-in-health-and-provident-schemes.md)

## Open questions

None.

---

⬅️ [E-F13-16 Rate set](e-f13-16-rate-set.md) · ⬆️ [Up](README.md) ·
➡️ [E-F13-18 Special pay regime](e-f13-18-special-pay-regime.md)
