🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
💸 [F22 Unified platform cost management](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F22-13 Usage invoice

# 🗃️ E-F22-13 Usage invoice

**Status:** ✅ specified

## Purpose

A hosted or re-billing invoice of usage.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| customer, period, units, amount excl. VAT | records | yes | BR-F22-09 | - | Acme, Nov, 0.4 M tokens, 2.40 | no | no |

## Relations

Its table is [`billing.usage_invoice`](../../../03-technical/data-model/tables/billing.md#billingusage_invoice).

- **Refers to:** [E-F6-01 Customer record](../../f06-customers-and-sales/data/e-f06-01-customer-record.md)
- **Referred to by:** [E-F22-18 Client usage statement](e-f22-18-client-usage-statement.md),
  [E-F19-15 Factory posting](../../f19-feature-factory/data/e-f19-15-factory-posting.md),
  [E-F19-12 Feature refund](../../f19-feature-factory/data/e-f19-12-feature-refund.md),
  [E-F19-18 Funding pledge](../../f19-feature-factory/data/e-f19-18-funding-pledge.md),
  [E-F20-16 Service credit](../../f20-hosted-support-assistant/data/e-f20-16-service-credit.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Recorded : UC-F22-15
```

## Indexes and search

By number, date, partner.

## Retention

As an accounting record:
[CR-FR-002 Accounting records kept 10 years](../../../10-country-packs/france/accounting/cr-fr-002-accounting-records-kept-ten-years.md).

## Audit

Every change.

## Import and export

CSV, FEC where relevant.

## Used by

- [UC-F22-15](../use-cases/05-billing/uc-f22-15-see-the-hosted-quota-and-units-billed.md)
- [UC-F22-16](../use-cases/05-billing/uc-f22-16-re-bill-clients-as-an-it-provider.md)

## Open questions

None.

---

⬅️ [E-F22-12 Invoice match](e-f22-12-invoice-match.md) · ⬆️ [Up](README.md) ·
➡️ [E-F22-14 Exchange rate](e-f22-14-exchange-rate.md)
