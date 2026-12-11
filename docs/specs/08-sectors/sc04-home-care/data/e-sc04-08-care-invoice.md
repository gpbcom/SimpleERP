🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🏠 [SC04 Home care](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC04-08 Care invoice

# 🗃️ E-SC04-08 Care invoice

**Status:** ✅ specified

## Purpose

A monthly invoice to one payer.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| payer, month | records | yes | BR-SC04-11 | - | M. Petit, Nov | yes | no |
| hours, amount | numbers | yes | - | - | 10 h, 260 EUR | no | no |
| advance request | state | no | BR-SC04-13 | - | validated | no | no |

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
  [E-SC04-15 CESU voucher](e-sc04-15-cesu-voucher.md) and 3 others, shown on the
  [interactive page](../../../03-technical/data-model/data-model.html)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Sent : UC-SC04-08
  Sent --> Issued : UC-SC04-08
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

- [UC-SC04-08](../use-cases/04-bill-and-fund/uc-sc04-08-bill-recipients-and-funders.md)
- [UC-SC04-10](../use-cases/04-bill-and-fund/uc-sc04-10-use-the-immediate-advance.md)

## Open questions

None.

---

⬅️ [E-SC04-07 Care incident](e-sc04-07-care-incident.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC04-09 Tax-credit certificate](e-sc04-09-tax-credit-certificate.md)
