🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🎭 [SC16 Events and culture](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC16-16 Membership

# 🗃️ E-SC16-16 Membership

**Status:** ✅ specified

## Purpose

A museum membership or pass.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| member, kind, valid to | records | yes | - | - | J. Martin, family, 2027-11 | yes | no |

## Relations

Its table is [`sc16.membership`](../../../03-technical/data-model/tables/sc16.md#sc16membership).

- **Refers to:**
  [E-F6-01 Customer record](../../../02-functional/f06-customers-and-sales/data/e-f06-01-customer-record.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : UC-SC16-16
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

- [UC-SC16-16](../use-cases/05-declarations-and-reports/uc-sc16-16-run-museum-memberships-and-passes.md)

## Open questions

None.

---

⬅️ [E-SC16-15 Show declaration](e-sc16-15-show-declaration.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC16-17 Attendee message](e-sc16-17-attendee-message.md)
