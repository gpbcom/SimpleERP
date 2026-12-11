🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 🛒 [F6 Customers and sales](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-F6-29 Direct debit mandate

# 🗃️ E-F6-29 Direct debit mandate

**Status:** ✅ specified

## Purpose

The authorisation of a customer for the company to debit their bank account by SEPA direct debit: its reference,
signature, account, scheme and state. It is the legal basis of every debit; the payments it produces are customer
payments ([E-F6-06](e-f06-06-customer-payment.md)). One mandate serves every use that needs a debit: a subscription
contract ([E-F6-07](e-f06-07-subscription-contract.md)), a club membership
([E-SC18-02 Dues mandate](../../../08-sectors/sc18-sports-and-fitness/data/e-sc18-02-dues-mandate.md)) or a regular gift
([E-SC08-07 Debit mandate](../../../08-sectors/sc08-non-profit/data/e-sc08-07-debit-mandate.md)). Those two sector pages
hold only what is special to them and link to this entity, so that a mandate has one page
([UC-F6-32](../use-cases/08-collect-and-settle/uc-f06-32-take-and-keep-direct-debit-mandates.md)).

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| reference | text | yes | unique in the company | generated | RUM-2026-0881 | no | no |
| customer | customer record (E-F6-01) | yes | a customer of the company | - | Brasserie du Parc | no | no |
| debtor account | masked IBAN | yes | a valid IBAN, checked as BR-F8-08 checks new IBANs | - | FR76 **** **** 1234 | yes | no |
| creditor account | bank account (E-F8-44) | yes | an account of the company that is not Closed | - | Main account | no | no |
| scheme | core, business to business | yes | business to business only for a business customer | core | core | no | no |
| sequence | first, recurrent, one-off, final | yes | one of the four | first | first | no | no |
| used for | record type and id | yes | a subscription contract, a club membership or a regular gift of the same customer | - | subscription contract SUB-2026-014 | no | no |
| signed on | date and time | when Active | before the first debit | - | 2026-11-21 10:09 | no | no |
| signature | file in the company's bucket | when Active | the proof of BR-F6-01: click data or a signature file (D597) | - | mandate-0881.pdf | yes | no |
| revoked on | date | when Revoked | not before the signature | - | - | no | no |
| state | Pending, Active, Suspended, Revoked, Expired | yes | the lifecycle below | Pending | Active | no | no |
| owner | user | yes | a user of the company | the creator | Claire P. | yes | no |


## Relations

Its table is [`sales.direct_debit_mandate`](../../../03-technical/data-model/tables/sales.md#salesdirect_debit_mandate).

```mermaid
erDiagram
  DIRECT_DEBIT_MANDATE }o--|| CUSTOMER_RECORD : signed_by
  DIRECT_DEBIT_MANDATE }o--|| BANK_ACCOUNT : debits_to
  SUBSCRIPTION_CONTRACT }o--o| DIRECT_DEBIT_MANDATE : paid_by
  CUSTOMER_PAYMENT }o--o| DIRECT_DEBIT_MANDATE : debited_under
```

- [E-F6-01 Customer record](e-f06-01-customer-record.md): the signer.
- [E-F6-07 Subscription contract](e-f06-07-subscription-contract.md): the usual use.
- [E-F6-06 Customer payment](e-f06-06-customer-payment.md): each debit is a payment.
- [E-F8-44 Bank account](../../f08-accounting/data/e-f08-44-bank-account.md): where the debits are paid.
- [E-SC18-02 Dues mandate](../../../08-sectors/sc18-sports-and-fitness/data/e-sc18-02-dues-mandate.md) and
  [E-SC08-07 Debit mandate](../../../08-sectors/sc08-non-profit/data/e-sc08-07-debit-mandate.md): the sector uses.

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Pending : the customer is sent the mandate, UC-F6-32
  Pending --> Active : the customer signs, BR-F6-25
  Pending --> Expired : the customer does not sign in time, UC-F6-32
  Active --> Suspended : repeated rejected debits, UC-F6-32
  Suspended --> Active : the customer settles and accounting resumes it, UC-F6-32
  Active --> Revoked : the customer or the company revokes it, UC-F6-32
  Suspended --> Revoked : the customer or the company revokes it, UC-F6-32
  Revoked --> [*] : no debit is sent again, BR-F6-25
  Expired --> [*] : a new mandate is sent if needed, UC-F6-32
```

## Indexes and search

By reference, customer, used for and state; the reference is unique.

## Retention

Kept as long as the debits it covers and the legal period after its end; the debtor account is personal data and follows
[CR-FR-052](../../../10-country-packs/france/data-protection/cr-fr-052-storage-limitation.md).

## Audit

Every change, each signature, suspension and revocation with who and when, and each debit sent under it.

## Import and export

CSV export without the account number beyond its last four digits; the debit file is the SEPA file of
[UC-F8-05](../../f08-accounting/use-cases/03-bank-and-collect/uc-f08-05-collect-customer-payments.md).

## Used by

- [UC-F6-32 Take and keep direct debit
  mandates](../use-cases/08-collect-and-settle/uc-f06-32-take-and-keep-direct-debit-mandates.md)
- [UC-F6-10 Manage subscriptions](../use-cases/04-subscriptions/uc-f06-10-manage-subscriptions.md)
- [UC-F8-05 Collect customer
  payments](../../f08-accounting/use-cases/03-bank-and-collect/uc-f08-05-collect-customer-payments.md)

## Open questions

None.

---

⬅️ [E-F6-28 Reminder profile](e-f06-28-reminder-profile.md) · ⬆️ [Up](README.md)
