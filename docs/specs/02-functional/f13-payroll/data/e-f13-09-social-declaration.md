🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 💶 [F13 Payroll (plugin)](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-F13-09 Social declaration

# 🗃️ E-F13-09 Social declaration

**Status:** ✅ specified

## Purpose

A monthly or event declaration.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| period, kind, due | records | yes | BR-F13-09 | - | Nov, monthly, 15 Dec | no | no |
| state, returns | state, list | yes | - | draft | accepted | no | no |

## Relations

Its table is
[`payroll.social_declaration`](../../../03-technical/data-model/tables/payroll.md#payrollsocial_declaration).

- **Lists it holds:** return

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Draft : built from the paid run, UC-F13-10
  Draft --> Filed : checked and filed through the connector, UC-F13-10
  Draft --> Late : the deadline passes before the filing, UC-F13-24
  Late --> Filed : filed after the deadline, UC-F13-24
  Filed --> Accepted : the body accepts it, UC-F13-10
  Filed --> Returned : the body returns an anomaly, UC-F13-10
  Returned --> Accepted : the anomaly is corrected, UC-F13-10
  Filed --> Rejected : rejected, a new filing replaces it, UC-F13-10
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

- [UC-F13-10](../use-cases/03-declarations-and-payments/uc-f13-10-file-the-monthly-social-declaration-and-handle-returns.md)
- [UC-F13-24 Pay intermittent performers](../use-cases/07-schemes-and-special-contracts/uc-f13-24-pay-intermittent-performers.md)

## Open questions

None.

---

⬅️ [E-F13-08 Pay transfer](e-f13-08-pay-transfer.md) · ⬆️ [Up](README.md) ·
➡️ [E-F13-10 Correction](e-f13-10-correction.md)
