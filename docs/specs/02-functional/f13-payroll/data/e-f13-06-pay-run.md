🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 💶 [F13 Payroll (plugin)](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-F13-06 Pay run

# 🗃️ E-F13-06 Pay run

**Status:** ✅ specified

## Purpose

A period's pay run.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| period, establishment | records | yes | - | - | Nov 2026, Lyon | no | no |
| anomalies, state | list, state | yes | BR-F13-07, BR-F13-10 | draft | paid | no | no |

## Relations

Its table is [`payroll.pay_run`](../../../03-technical/data-model/tables/payroll.md#payrollpay_run).

- **Refers to:** [E-F13-01 Payroll establishment](e-f13-01-payroll-establishment.md),
  [E-F9-01 Employee record](../../f09-hr-and-projects/data/e-f09-01-employee-record.md) (optional)
- **Lists it holds:** anomaly
- **Referred to by:** [E-F13-08 Pay transfer](e-f13-08-pay-transfer.md),
  [E-F13-24 Payroll cost allocation](e-f13-24-payroll-cost-allocation.md),
  [E-F13-12 Payroll entry](e-f13-12-payroll-entry.md), [E-F13-07 Payslip](e-f13-07-payslip.md)

## Lifecycle

```mermaid
stateDiagram-v2
  state "To approve" as ToApprove
  [*] --> Draft : the run is computed, UC-F13-04
  Draft --> ToApprove : the payroll officer clears the anomalies and approves, UC-F13-07
  ToApprove --> Approved : the owner approves as second approver, UC-F13-07
  ToApprove --> Draft : an anomaly is left open, UC-F13-07
  Approved --> Paid : the transfers are sent and the run is locked, BR-F13-10
```

## Indexes and search

By number, date, partner.

## Retention

Payslips and pay records: [CR-FR-182 The payslip](../../../10-country-packs/france/payroll/cr-fr-182-payslip.md);
[CR-FR-047 HR records retention](../../../10-country-packs/france/labour/cr-fr-047-hr-records-retention.md).

## Audit

Every change.

## Import and export

CSV, FEC where relevant.

## Used by

- [UC-F13-07](../use-cases/02-monthly-pay-run/uc-f13-07-check-and-approve-the-pay-run.md)
- [UC-F13-34 Analyse payroll cost by site, project and analytic axis](../use-cases/05-reports-and-rules/uc-f13-34-analyse-payroll-cost-by-site-project-and-analytic-axis.md)

## Open questions

None.

---

⬅️ [E-F13-05 Withholding rate](e-f13-05-withholding-rate.md) · ⬆️ [Up](README.md) ·
➡️ [E-F13-07 Payslip](e-f13-07-payslip.md)
