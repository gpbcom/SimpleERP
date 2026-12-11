🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🤲 [SC08 Non-profit association](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC08-07 Debit mandate

# 🗃️ E-SC08-07 Debit mandate

**Status:** ✅ specified

## Purpose

A donor's regular gift, paid by direct debit. The mandate itself, its reference, its account and its signature are the
general [E-F6-29 Direct debit
mandate](../../../02-functional/f06-customers-and-sales/data/e-f06-29-direct-debit-mandate.md), kept once.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| donor, mandate | customer record (E-F6-01), direct debit mandate (E-F6-29) | yes | BR-SC08-12 | - | J. Martin, M-77 | yes | no |
| amount, frequency | amount, monthly | yes | - | - | 15.00 | no | no |

## Relations

Its table is [`sc08.debit_mandate`](../../../03-technical/data-model/tables/sc08.md#sc08debit_mandate).

- [E-F6-29 Direct debit mandate](../../../02-functional/f06-customers-and-sales/data/e-f06-29-direct-debit-mandate.md):
  the mandate the gift is debited under.
- [E-F6-01 Customer record](../../../02-functional/f06-customers-and-sales/data/e-f06-01-customer-record.md): the donor.

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Signed : the donor signs the mandate, UC-SC08-07
  Signed --> Suspended : the gift is paused or the debits are rejected, UC-SC08-07
  Suspended --> Signed : the gift starts again, UC-SC08-07
  Signed --> Revoked : the donor revokes the mandate, BR-SC08-12
  Suspended --> Revoked : the donor revokes the mandate, BR-SC08-12
  Revoked --> [*] : BR-SC08-12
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

- [UC-SC08-07](../use-cases/02-donations-and-receipts/uc-sc08-07-manage-regular-donors.md)

## Open questions

None.

---

⬅️ [E-SC08-06 Tax receipt](e-sc08-06-tax-receipt.md) · ⬆️ [Up](README.md) · ➡️ [E-SC08-08 Grant](e-sc08-08-grant.md)
