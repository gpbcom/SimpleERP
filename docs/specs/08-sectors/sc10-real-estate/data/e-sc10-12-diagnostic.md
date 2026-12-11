🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🏘️ [SC10 Real estate](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC10-12 Diagnostic

# 🗃️ E-SC10-12 Diagnostic

**Status:** ✅ specified

## Purpose

A property diagnostic.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| property, kind | records | yes | BR-SC10-08 | - | flat Lyon 3, energy | no | no |
| result, valid to | text, date | yes | - | - | D, 2034 | no | no |

## Relations

Its table is [`sc10.diagnostic`](../../../03-technical/data-model/tables/sc10.md#sc10diagnostic).

- **Refers to:** [E-SC10-02 Property listing](e-sc10-02-property-listing.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : UC-SC10-13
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

- [UC-SC10-13](../use-cases/03-lettings/uc-sc10-13-track-diagnostics-and-works.md)

## Open questions

None.

---

⬅️ [E-SC10-11 Landlord statement](e-sc10-11-landlord-statement.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC10-13 Co-owners' assembly](e-sc10-13-co-owners-assembly.md)
