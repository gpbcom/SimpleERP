🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 📦 [SC15 Wholesale and distribution](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC15-08 Supplier fund

# 🗃️ E-SC15-08 Supplier fund

**Status:** ✅ specified

## Purpose

A supplier promotion or fee.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| supplier, kind, amount | records | yes | BR-SC15-12 | - | Acme, listing fee, 3 000 | no | no |

## Relations

Its table is [`sc15.supplier_fund`](../../../03-technical/data-model/tables/sc15.md#sc15supplier_fund).

- **Refers to:**
  [E-F7-01 Supplier record](../../../02-functional/f07-purchasing-and-stock/data/e-f07-01-supplier-record.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : UC-SC15-11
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

- [UC-SC15-11](../use-cases/01-prices-and-agreements/uc-sc15-11-run-supplier-promotions-and-listing-fees.md)

## Open questions

None.

---

⬅️ [E-SC15-07 Return authorisation](e-sc15-07-return-authorisation.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC15-09 Import file](e-sc15-09-import-file.md)
