🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 📦 [SC15 Wholesale and distribution](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC15-10 Statistics return

# 🗃️ E-SC15-10 Statistics return

**Status:** ✅ specified

## Purpose

A monthly EU statistics return.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| month, lines | records | yes | BR-SC15-11 | - | Nov, 64 | no | no |

## Relations

Its table is [`sc15.statistics_return`](../../../03-technical/data-model/tables/sc15.md#sc15statistics_return).

It refers to no other entity.

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Draft : compiled at month end, UC-SC15-13
  Draft --> Checked : the missing data is completed, UC-SC15-13
  Checked --> Filed : UC-SC15-13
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

- [UC-SC15-13](../use-cases/04-import-and-suppliers/uc-sc15-13-declare-eu-trade-statistics.md)

## Open questions

None.

---

⬅️ [E-SC15-09 Import file](e-sc15-09-import-file.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC15-11 Visit report](e-sc15-11-visit-report.md)
