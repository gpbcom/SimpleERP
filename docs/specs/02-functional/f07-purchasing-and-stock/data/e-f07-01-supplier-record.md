🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
📦 [F7 Purchasing and stock](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F7-01 Supplier record

# 🗃️ E-F7-01 Supplier record

**Status:** ✅ specified

## Purpose

A supplier in purchasing and stock.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| name | text | yes | - | - | Rexel | no | yes |
| price lists | list with lead times | no | - | - | cable 3G2.5: 0.82 EUR/m, 3 days | no | no |
| portal access | link or account | no | D17 | link | account | no | no |

## Relations

Its table is [`purchasing.supplier`](../../../03-technical/data-model/tables/purchasing.md#purchasingsupplier).

- **Refers to:** [E-F2-01 Custom field](../../f02-no-code-configuration/data/e-f02-01-custom-field.md) (optional),
  [E-F7-06 Item](e-f07-06-item.md) (optional)
- **Lists it holds:** price
- **Referred to by:** [E-F8-03 Journal entry](../../f08-accounting/data/e-f08-03-journal-entry.md),
  [E-F8-41 Lease](../../f08-accounting/data/e-f08-41-lease.md),
  [E-F8-38 Payment order](../../f08-accounting/data/e-f08-38-payment-order.md),
  [E-F9-39 Lunch order](../../f09-hr-and-projects/data/e-f09-39-lunch-order.md),
  [E-F9-22 Training session](../../f09-hr-and-projects/data/e-f09-22-training-session.md),
  [E-F9-27 Subcontractor assignment](../../f09-hr-and-projects/data/e-f09-27-subcontractor-assignment.md),
  [E-F7-17 Approved catalogue](e-f07-17-approved-catalogue.md),
  [E-F7-13 Call for tenders](e-f07-13-call-for-tenders.md), [E-F7-26 EDI message](e-f07-26-edi-message.md),
  [E-F7-03 Purchase order](e-f07-03-purchase-order.md), [E-F7-02 Purchase request](e-f07-02-purchase-request.md),
  [E-F7-15 Supplier contract](e-f07-15-supplier-contract.md) and 20 others, shown on the
  [interactive page](../../../03-technical/data-model/data-model.html)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : UC-F7-18
```

## Indexes and search

By number, item, location, date.

## Retention

Accounting documents 10 years (Code de commerce L123-22); moves kept (BR-F7-05). See
[CR-FR-002 Accounting records kept 10 years](../../../10-country-packs/france/accounting/cr-fr-002-accounting-records-kept-ten-years.md).

## Audit

Every change.

## Import and export

CSV import and export.

## Used by

- [UC-F7-02](../use-cases/01-procure/uc-f07-02-order-from-a-supplier.md)
- [UC-F7-12](../use-cases/01-procure/uc-f07-12-use-the-supplier-portal.md)
- [UC-F7-18 Manage supplier contracts and price agreements](../use-cases/07-supplier-agreements-and-performance/uc-f07-18-manage-supplier-contracts-and-price-agreements.md)
- [UC-F7-19 Follow supplier performance](../use-cases/07-supplier-agreements-and-performance/uc-f07-19-follow-supplier-performance.md)

## Open questions

None.

---

⬆️ [Up](README.md) · ➡️ [E-F7-02 Purchase request](e-f07-02-purchase-request.md)
