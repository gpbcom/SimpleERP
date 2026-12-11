🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 📦 [SC15 Wholesale and distribution](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC15-11 Visit report

# 🗃️ E-SC15-11 Visit report

**Status:** ✅ specified

## Purpose

A rep's visit.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| rep, customer, date | records | yes | BR-SC15-13 | - | U42, Bistro Lyon 2, 12 Nov | yes | no |
| notes, order | text, order | no | - | - | new menu, SO-91 | no | no |

## Relations

Its table is [`sc15.visit_report`](../../../03-technical/data-model/tables/sc15.md#sc15visit_report).

- **Refers to:** [E-F1-03 User](../../../02-functional/f01-administration/data/e-f01-03-user.md),
  [E-F6-01 Customer record](../../../02-functional/f06-customers-and-sales/data/e-f06-01-customer-record.md),
  [E-F6-04 Order](../../../02-functional/f06-customers-and-sales/data/e-f06-04-order.md) (optional)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : BR-SC15-13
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

- [UC-SC15-14](../use-cases/05-sales-force-and-performance/uc-sc15-14-follow-sales-reps-visits-routes-and-targets.md)

## Open questions

None.

---

⬅️ [E-SC15-10 Statistics return](e-sc15-10-statistics-return.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC15-12 Credit limit](e-sc15-12-credit-limit.md)
