🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🛒 [F6 Customers and sales](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F6-10 Rate plan and meter

# 🗃️ E-F6-10 Rate plan and meter

**Status:** ✅ specified

## Purpose

How usage is priced and measured.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| customer | customer record (E-F6-01) | yes | the customer billed | - | Nuvola Logiciels | no | no |
| contract | subscription contract (E-F6-07) | no | a contract of the same customer | - | SUB-2026-014 | no | no |
| customer | customer record (E-F6-01) | yes | the customer billed | - | Nuvola Logiciels | no | no |
| contract | subscription contract (E-F6-07) | no | a contract of the same customer | - | SUB-2026-014 | no | no |
| customer | customer record (E-F6-01) | yes | the customer billed | - | Nuvola Logiciels | no | no |
| contract | subscription contract (E-F6-07) | no | a contract of the same customer | - | SUB-2026-014 | no | no |
| customer | customer record (E-F6-01) | yes | the customer billed | - | Nuvola Logiciels | no | no |
| contract | subscription contract (E-F6-07) | no | a contract of the same customer | - | SUB-2026-014 | no | no |
| customer | customer record (E-F6-01) | yes | the customer billed | - | Nuvola Logiciels | no | no |
| contract | subscription contract (E-F6-07) | no | a contract of the same customer | - | SUB-2026-014 | no | no |
| customer | customer record (E-F6-01) | yes | the customer billed | - | Nuvola Logiciels | no | no |
| contract | subscription contract (E-F6-07) | no | a contract of the same customer | - | SUB-2026-014 | no | no |
| customer | customer record (E-F6-01) | yes | the customer billed | - | Nuvola Logiciels | no | no |
| contract | subscription contract (E-F6-07) | no | a contract of the same customer | - | SUB-2026-014 | no | no |
| customer | customer record (E-F6-01) | yes | the customer billed | - | Nuvola Logiciels | no | no |
| contract | subscription contract (E-F6-07) | no | a contract of the same customer | - | SUB-2026-014 | no | no |
| customer | customer record (E-F6-01) | yes | the customer billed | - | Nuvola Logiciels | no | no |
| contract | subscription contract (E-F6-07) | no | a contract of the same customer | - | SUB-2026-014 | no | no |
| plan | tiers, commitment, overage | yes | - | - | 10 000 units then 0.02 | no | no |
| readings | quantity, date, source | yes | BR-F6-10 | - | 12 400 | no | no |
| credits | prepaid balance | no | - | 0 | 500.00 | no | no |

## Relations

Its table is [`sales.rate_plan`](../../../03-technical/data-model/tables/sales.md#salesrate_plan).

- **Refers to:** [E-F6-01 Customer record](e-f06-01-customer-record.md),
  [E-F6-07 Subscription contract](e-f06-07-subscription-contract.md) (optional)
- **Lists it holds:** reading, tier
- **Referred to by:**
  [E-SC14-02 Customer usage record](../../../08-sectors/sc14-it-and-software/data/e-sc14-02-customer-usage-record.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : UC-F6-16
```

## Indexes and search

By name, date, owner.

## Retention

Kept for the period of its kind of record in the country pack (D293), or else its kind's default in the
[retention schedule](../../../05-non-functional/data-retention.md). See
[CR-FR-002 Accounting records kept 10 years](../../../10-country-packs/france/accounting/cr-fr-002-accounting-records-kept-ten-years.md),
[CR-FR-052 Personal data kept no longer than needed](../../../10-country-packs/france/data-protection/cr-fr-052-storage-limitation.md).

## Audit

Every change.

## Import and export

CSV.

## Used by

- [UC-F6-16](../use-cases/05-benchmark-additions/uc-f06-16-bill-usage-commitments-and-milestones.md)

## Open questions

None.

---

⬅️ [E-F6-09 Rental](e-f06-09-rental.md) · ⬆️ [Up](README.md) · ➡️ [E-F6-11 Timeline entry](e-f06-11-timeline-entry.md)
