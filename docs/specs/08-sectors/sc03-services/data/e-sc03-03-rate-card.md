🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 💼 [SC03 Services](../README.md) › 🗃️ [Data](README.md) ›
🗃️ E-SC03-03 Rate card

# 🗃️ E-SC03-03 Rate card

**Status:** ✅ specified

## Purpose

Rates by role.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| client or standard | record | yes | - | standard | Acme | no | no |
| role, day rate | text, amount | yes | > 0 | - | Senior, 950 | no | no |

## Relations

Its table is [`sc03.rate_card`](../../../03-technical/data-model/tables/sc03.md#sc03rate_card).

- **Refers to:**
  [E-F6-01 Customer record](../../../02-functional/f06-customers-and-sales/data/e-f06-01-customer-record.md) (optional)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : UC-SC03-02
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

- [UC-SC03-02](../use-cases/01-win-and-price/uc-sc03-02-set-rate-cards-and-pricing-models.md)

## Open questions

None.

---

⬅️ [E-SC03-02 Statement of work](e-sc03-02-statement-of-work.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC03-04 Staffing assignment](e-sc03-04-staffing-assignment.md)
