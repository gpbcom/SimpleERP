🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
💸 [F22 Unified platform cost management](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F22-09 Allocation rule

# 🗃️ E-F22-09 Allocation rule

**Status:** ✅ specified

## Purpose

How costs are charged.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| condition, target | records | yes | BR-F22-12 | - | project tag Durand, project Durand | no | no |

## Relations

Its table is [`billing.allocation_rule`](../../../03-technical/data-model/tables/billing.md#billingallocation_rule).

- **Refers to:** [E-F8-01 Account](../../f08-accounting/data/e-f08-01-account.md) (optional),
  [E-F9-03 Department](../../f09-hr-and-projects/data/e-f09-03-department.md) (optional),
  [E-F9-18 Project](../../f09-hr-and-projects/data/e-f09-18-project-and-task.md) (optional),
  [E-F6-01 Customer record](../../f06-customers-and-sales/data/e-f06-01-customer-record.md) (optional)
- **Referred to by:** [E-F22-20 SaaS subscription](e-f22-20-saas-subscription.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : BR-F22-12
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

- [UC-F22-03](../use-cases/04-accounting/uc-f22-03-see-costs-per-department-project-and-client.md)
- [UC-F22-14](../use-cases/04-accounting/uc-f22-14-allocate-costs-to-accounts-and-projects.md)
- [UC-F22-16](../use-cases/05-billing/uc-f22-16-re-bill-clients-as-an-it-provider.md)

## Open questions

None.

---

⬅️ [E-F22-08 Budget approval](e-f22-08-budget-approval.md) · ⬆️ [Up](README.md) ·
➡️ [E-F22-10 Run estimate](e-f22-10-run-estimate.md)
