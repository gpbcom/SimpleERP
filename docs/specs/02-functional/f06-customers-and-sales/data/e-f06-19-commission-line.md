🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🛒 [F6 Customers and sales](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F6-19 Commission line

# 🗃️ E-F6-19 Commission line

**Status:** ✅ specified

## Purpose

A commission earned or reversed on an invoice for a rep.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| rep | user | yes | - | - | Lea Roux | yes | - |
| invoice | invoice | yes | - | - | INV-2027-0042 | no | - |
| amount | amount | yes | - | - | 300 EUR | yes | - |
| statement month | month | yes | - | - | January | no | - |
| state | Computed, Approved, Paid | yes | the lifecycle below; a reversal is a new row | Computed | Approved | no | - |

## Relations

Its table is [`sales.commission_line`](../../../03-technical/data-model/tables/sales.md#salescommission_line).

From a Commission plan; approved statements become pay inputs (F13).

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Computed : a paid invoice earns the commission, BR-F6-18, UC-F6-25
  Computed --> Approved : the statement is approved, UC-F6-25
  Approved --> Paid : the pay input goes to F13, UC-F6-25
```

Computed, approved, paid.

## Indexes and search

By rep and month.

## Retention

5 years with pay records, as the employer's payslip copies
([CR-FR-047 HR records retention](../../../10-country-packs/france/labour/cr-fr-047-hr-records-retention.md)).

## Audit

Computed, reversed, approved.

## Import and export

None.

## Used by

- [UC-F6-25 Set sales targets and pay commissions](../use-cases/09-sell-on-the-road-and-steer-sales/uc-f06-25-set-sales-targets-and-pay-commissions.md)

## Open questions

None.

---

⬅️ [E-F6-18 Commission plan and target](e-f06-18-commission-plan-and-target.md) · ⬆️ [Up](README.md) ·
➡️ [E-F6-20 Lead](e-f06-20-lead.md)
