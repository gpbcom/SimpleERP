🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 📦 [SC15 Wholesale and distribution](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC15-07 Return authorisation

# 🗃️ E-SC15-07 Return authorisation

**Status:** ✅ specified

## Purpose

An authorised return.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| order, number, reason | records | yes | BR-SC15-14 | - | SO-88, RA-12, damaged | no | no |

## Relations

Its table is [`sc15.return_authorisation`](../../../03-technical/data-model/tables/sc15.md#sc15return_authorisation).

- **Refers to:** [E-F6-04 Order](../../../02-functional/f06-customers-and-sales/data/e-f06-04-order.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : BR-SC15-14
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

- [UC-SC15-10](../use-cases/03-warehouse/uc-sc15-10-manage-returns-and-credit-notes.md)

## Open questions

None.

---

⬅️ [E-SC15-06 Purchase proposal](e-sc15-06-purchase-proposal.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC15-08 Supplier fund](e-sc15-08-supplier-fund.md)
