🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🤲 [SC08 Non-profit association](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC08-09 Grant report

# 🗃️ E-SC08-09 Grant report

**Status:** ✅ specified

## Purpose

A report to a funder.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| grant, period | records | yes | - | - | Town grant, 2026 | no | no |
| spent, state | amount, state | yes | - | - | 23 100, sent | no | no |

## Relations

Its table is [`sc08.grant_report`](../../../03-technical/data-model/tables/sc08.md#sc08grant_report).

- **Refers to:** [E-F8-18 Grant](../../../02-functional/f08-accounting/data/e-f08-18-grant.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Sent : UC-SC08-09
  Sent --> Late : UC-SC08-09
  Late --> Sent : UC-SC08-09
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

- [UC-SC08-09](../use-cases/03-grants/uc-sc08-09-report-to-funders-on-grants.md)
- [UC-SC08-14](../use-cases/06-accounts-and-data/uc-sc08-14-keep-association-accounts.md)
- [UC-SC08-15](../use-cases/06-accounts-and-data/uc-sc08-15-publish-the-yearly-accounts-above-the-thresholds.md)

## Open questions

None.

---

⬅️ [E-SC08-08 Grant](e-sc08-08-grant.md) · ⬆️ [Up](README.md) · ➡️ [E-SC08-10 Mission](e-sc08-10-mission.md)
