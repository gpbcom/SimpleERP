🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › ⚖️ [SC11 Professional firms](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC11-13 Access wall

# 🗃️ E-SC11-13 Access wall

**Status:** ✅ specified

## Purpose

A wall around a matter.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| matter, allowed people | records | yes | BR-SC11-06 | - | M-221, 3 | yes | no |
| access log | list | yes | - | - | 14 views | yes | no |

## Relations

Its table is [`sc11.access_wall`](../../../03-technical/data-model/tables/sc11.md#sc11access_wall).

- **Refers to:** [E-SC11-05 Matter](e-sc11-05-matter.md),
  [E-F1-03 User](../../../02-functional/f01-administration/data/e-f01-03-user.md) (optional)
- **Lists it holds:** allowed person, view

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : BR-SC11-06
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

- [UC-SC11-16](../use-cases/05-compliance-and-secrecy/uc-sc11-16-keep-secrecy-with-access-walls.md)

## Open questions

None.

---

⬅️ [E-SC11-12 Vigilance record](e-sc11-12-vigilance-record.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC11-14 Partner share](e-sc11-14-partner-share.md)
