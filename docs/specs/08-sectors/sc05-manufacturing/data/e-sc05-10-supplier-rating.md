🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🏭 [SC05 Manufacturing](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC05-10 Supplier rating

# 🗃️ E-SC05-10 Supplier rating

**Status:** ✅ specified

## Purpose

A supplier's quality status.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| supplier | contact | yes | - | - | Metal SA | no | no |
| score, status | number, status | yes | BR-SC05-10 | - | 87, qualified | no | no |

## Relations

Its table is [`purchasing.supplier`](../../../03-technical/data-model/tables/purchasing.md#purchasingsupplier).

- **Refers to:** [E-F2-01 Custom field](../../../02-functional/f02-no-code-configuration/data/e-f02-01-custom-field.md)
  (optional), [E-F7-06 Item](../../../02-functional/f07-purchasing-and-stock/data/e-f07-06-item.md) (optional)
- **Lists it holds:** price
- **Referred to by:** [E-F8-03 Journal entry](../../../02-functional/f08-accounting/data/e-f08-03-journal-entry.md),
  [E-F8-41 Lease](../../../02-functional/f08-accounting/data/e-f08-41-lease.md),
  [E-F8-38 Payment order](../../../02-functional/f08-accounting/data/e-f08-38-payment-order.md),
  [E-F9-39 Lunch order](../../../02-functional/f09-hr-and-projects/data/e-f09-39-lunch-order.md),
  [E-F9-22 Training session](../../../02-functional/f09-hr-and-projects/data/e-f09-22-training-session.md),
  [E-F9-27 Subcontractor assignment](../../../02-functional/f09-hr-and-projects/data/e-f09-27-subcontractor-assignment.md),
  [E-F7-17 Approved catalogue](../../../02-functional/f07-purchasing-and-stock/data/e-f07-17-approved-catalogue.md),
  [E-F7-13 Call for tenders](../../../02-functional/f07-purchasing-and-stock/data/e-f07-13-call-for-tenders.md),
  [E-F7-26 EDI message](../../../02-functional/f07-purchasing-and-stock/data/e-f07-26-edi-message.md),
  [E-F7-03 Purchase order](../../../02-functional/f07-purchasing-and-stock/data/e-f07-03-purchase-order.md),
  [E-F7-02 Purchase request](../../../02-functional/f07-purchasing-and-stock/data/e-f07-02-purchase-request.md),
  [E-F7-15 Supplier contract](../../../02-functional/f07-purchasing-and-stock/data/e-f07-15-supplier-contract.md) and 20
  others, shown on the [interactive page](../../../03-technical/data-model/data-model.html)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Qualified : UC-SC05-10
  Qualified --> Blocked : UC-SC05-10
  Blocked --> Qualified : UC-SC05-10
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

- [UC-SC05-10](../use-cases/05-suppliers-and-customers/uc-sc05-10-evaluate-and-qualify-suppliers.md)

## Open questions

None.

---

⬅️ [E-SC05-09 Quality action](e-sc05-09-quality-action.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC05-11 8D report](e-sc05-11-8d-report.md)
