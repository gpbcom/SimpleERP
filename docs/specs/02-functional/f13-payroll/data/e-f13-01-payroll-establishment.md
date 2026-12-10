🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 💶 [F13 Payroll (plugin)](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-F13-01 Payroll establishment

# 🗃️ E-F13-01 Payroll establishment

**Status:** ✅ specified

## Purpose

An establishment's payroll settings.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| establishment, SIRET | records | yes | - | - | Lyon, 123 456 789 00012 | no | no |
| agreements, accounts | lists | yes | BR-F13-05 | - | Syntec | no | no |

## Relations

Its table is
[`payroll.payroll_establishment`](../../../03-technical/data-model/tables/payroll.md#payrollpayroll_establishment).

- **Refers to:** [E-F1-02 Company site](../../f01-administration/data/e-f01-02-company-site.md),
  [E-F8-01 Account](../../f08-accounting/data/e-f08-01-account.md) (optional),
  [E-F13-23 Agreement family](e-f13-23-agreement-family.md) (optional)
- **Lists it holds:** account, agreement
- **Referred to by:** [E-F13-32 Health or provident scheme](e-f13-32-health-or-provident-scheme.md),
  [E-F13-06 Pay run](e-f13-06-pay-run.md), [E-F13-30 Payroll handover](e-f13-30-payroll-handover.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : UC-F13-01
```

## Indexes and search

By number, date, partner.

## Retention

Kept for the period of its kind of record in the country pack (D293), or else its kind's default in the
[retention schedule](../../../05-non-functional/data-retention.md).

## Audit

Every change.

## Import and export

CSV, FEC where relevant.

## Used by

- [UC-F13-01](../use-cases/01-set-up/uc-f13-01-set-up-the-company-s-payroll.md)

## Open questions

None.

---

⬆️ [Up](README.md) · ➡️ [E-F13-02 Employee pay profile](e-f13-02-employee-pay-profile.md)
