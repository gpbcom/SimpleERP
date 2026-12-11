🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › ⚖️ [SC11 Professional firms](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC11-07 Fee bill

# 🗃️ E-SC11-07 Fee bill

**Status:** ✅ specified

## Purpose

A bill or advance.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| matter, kind | records | yes | BR-SC11-09 | - | M-221, advance | no | no |
| amount, write-off | amounts | yes | - | - | 3 000, 0 | no | no |

## Relations

Its table is [`sales.invoice`](../../../03-technical/data-model/tables/sales.md#salesinvoice).

- **Refers to:**
  [E-F6-01 Customer record](../../../02-functional/f06-customers-and-sales/data/e-f06-01-customer-record.md),
  [E-F2-01 Custom field](../../../02-functional/f02-no-code-configuration/data/e-f02-01-custom-field.md) (optional),
  [E-F6-05 Invoice](../../../02-functional/f06-customers-and-sales/data/e-f06-05-invoice.md) (optional),
  [E-F6-04 Order](../../../02-functional/f06-customers-and-sales/data/e-f06-04-order.md) (optional),
  [E-F7-06 Item](../../../02-functional/f07-purchasing-and-stock/data/e-f07-06-item.md) (optional)
- **Lists it holds:** line, tax
- **Referred to by:**
  [E-F8-23 Doubtful debt provision](../../../02-functional/f08-accounting/data/e-f08-23-doubtful-debt-provision.md),
  [E-F24-14 E-invoicing registration](../../../02-functional/f24-integrations-hub/data/e-f24-14-e-invoicing-registration.md),
  [E-F12-04 Manufacturing order](../../../02-functional/f12-manufacturing/data/e-f12-04-manufacturing-order.md),
  [E-F9-37 Field worksheet](../../../02-functional/f09-hr-and-projects/data/e-f09-37-field-worksheet.md),
  [E-F6-19 Commission line](../../../02-functional/f06-customers-and-sales/data/e-f06-19-commission-line.md),
  [E-F6-06 Customer payment](../../../02-functional/f06-customers-and-sales/data/e-f06-06-customer-payment.md),
  [E-F6-22 Formal notice](../../../02-functional/f06-customers-and-sales/data/e-f06-22-formal-notice.md),
  [E-F6-16 Instalment plan](../../../02-functional/f06-customers-and-sales/data/e-f06-16-instalment-plan.md),
  [E-F6-17 Invoice dispute](../../../02-functional/f06-customers-and-sales/data/e-f06-17-invoice-dispute.md),
  [E-F6-21 Payment reminder](../../../02-functional/f06-customers-and-sales/data/e-f06-21-payment-reminder.md),
  [E-F6-27 Warranty](../../../02-functional/f06-customers-and-sales/data/e-f06-27-warranty.md),
  [E-SC04-15 CESU voucher](../../sc04-home-care/data/e-sc04-15-cesu-voucher.md) and 3 others, shown on the
  [interactive page](../../../03-technical/data-model/data-model.html)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : BR-SC11-09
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

- [UC-SC11-06](../use-cases/03-time-and-billing/uc-sc11-06-bill-fees-and-request-advances.md)
- [UC-SC11-13](../use-cases/02-matters-and-documents/uc-sc11-13-run-architects-and-engineers-projects-by-phase.md)
- [UC-SC11-14](../use-cases/06-firm-management/uc-sc11-14-follow-work-in-progress-and-the-recovery-rate.md)
- [UC-SC11-19](../use-cases/06-firm-management/uc-sc11-19-report-the-firm-s-performance.md)

## Open questions

None.

---

⬅️ [E-SC11-06 Time entry](e-sc11-06-time-entry.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC11-08 Trust movement](e-sc11-08-trust-movement.md)
