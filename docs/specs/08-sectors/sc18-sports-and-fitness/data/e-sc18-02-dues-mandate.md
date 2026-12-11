🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 🏋️ [SC18 Sports and fitness](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC18-02 Dues mandate

# 🗃️ E-SC18-02 Dues mandate

**Status:** ✅ specified

## Purpose

The use of a direct debit mandate for a club's dues: which membership the mandate pays
([D562](../../../06-decisions/sectors/d562-benchmark-gaps-sc18-sports-and-fitness.md)). The mandate itself, its
reference, its account, its signature and its sequence are the general [E-F6-29 Direct debit
mandate](../../../02-functional/f06-customers-and-sales/data/e-f06-29-direct-debit-mandate.md), kept once. The payments
it produces are customer payments
([E-F6-06](../../../02-functional/f06-customers-and-sales/data/e-f06-06-customer-payment.md)).

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| member | customer record (E-F6-01) | yes | a customer of the company | - | Mia L. | yes | no |
| mandate | direct debit mandate (E-F6-29) | yes | a mandate signed by the member | created with it | RUM-2026-0881 | no | no |
| membership | club membership (E-SC18-01) | yes | a membership of the member | - | M-2026-201 | no | no |
| state | Pending, Active, Suspended, Revoked, Expired | yes | the state of its mandate | Pending | Active | no | no |
| owner | user | yes | a user of the company | the creator | Claire P. | yes | no |

## Relations

Its table is [`sc18.dues_mandate`](../../../03-technical/data-model/tables/sc18.md#sc18dues_mandate).

```mermaid
erDiagram
  DUES_MANDATE }o--|| CLUB_MEMBERSHIP : pays
  DUES_MANDATE ||--|| DIRECT_DEBIT_MANDATE : uses
  DUES_MANDATE }o--|| CUSTOMER : signed by
```

- [E-SC18-01 Club membership](e-sc18-01-club-membership.md)
- [E-F6-29 Direct debit mandate](../../../02-functional/f06-customers-and-sales/data/e-f06-29-direct-debit-mandate.md)
- [E-F6-01](../../../02-functional/f06-customers-and-sales/data/e-f06-01-customer-record.md)
- [E-F6-06](../../../02-functional/f06-customers-and-sales/data/e-f06-06-customer-payment.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Pending : the member is sent the mandate, UC-SC18-02
  Pending --> Active : the member signs, BR-SC18-02
  Active --> Suspended : repeated rejections, UC-SC18-02
  Suspended --> Active : the member settles, UC-SC18-02
  Active --> Revoked : the member or the treasurer revokes it, UC-SC18-02
  Pending --> Expired : the member does not sign in time, UC-SC18-02
  Revoked --> [*] : UC-SC18-02
  Expired --> [*] : UC-SC18-02
```

## Indexes and search

By member, mandate, membership and state; the reference and the signature date are searched on the mandate.

## Retention

Kept for the period the scheme sets after the last debit
([CR-FR-052](../../../10-country-packs/france/data-protection/cr-fr-052-storage-limitation.md)).

## Audit

Every mandate, signature, debit, rejection, refund and revocation, with who and when.

## Import and export

Export of the debit file in the bank's format; no import.

## Used by

- [UC-SC18-02](../use-cases/01-memberships-and-access/uc-sc18-02-collect-dues-by-direct-debit.md)
- [UC-SC18-01](../use-cases/01-memberships-and-access/uc-sc18-01-sell-a-membership.md)

## Open questions

None.

---

⬅️ [E-SC18-01 Club membership](e-sc18-01-club-membership.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC18-03 Access event](e-sc18-03-access-event.md)
