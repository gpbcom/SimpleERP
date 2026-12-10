🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🏗️ [SC01 Construction](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC01-07 Subcontract

# 🗃️ E-SC01-07 Subcontract

**Status:** ✅ specified

## Purpose

A subcontract on a site.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| site, subcontractor | records | yes | - | - | S-14, Elec Pro | no | no |
| amount, payment | amount, direct or not | yes | - | - | 24 000, direct | no | no |
| acceptance, vigilance date | date | no | BR-SC01-06 | - | 2026-11-02 | no | no |

## Relations

Its table is
[`projects.subcontractor_assignment`](../../../03-technical/data-model/tables/projects.md#projectssubcontractor_assignment).

- **Refers to:** [E-F9-18 Project](../../../02-functional/f09-hr-and-projects/data/e-f09-18-project-and-task.md),
  [E-F7-01 Supplier record](../../../02-functional/f07-purchasing-and-stock/data/e-f07-01-supplier-record.md)
- **Lists it holds:** document
- **Referred to by:** [E-SC01-03 Site phase](e-sc01-03-site-phase.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : UC-SC01-07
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

- [UC-SC01-07](../use-cases/04-bill-and-subcontract/uc-sc01-07-subcontract.md)

## Open questions

None.

---

⬅️ [E-SC01-06 Progress bill](e-sc01-06-progress-bill.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC01-08 Equipment assignment](e-sc01-08-equipment-assignment.md)
