🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 📒 [F8 Accounting](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-F8-44 Bank account

# 🗃️ E-F8-44 Bank account

**Status:** ✅ specified

## Purpose

An account of the company at a bank, or its cash, which the bank lines, the payment orders, the remittance
slips and the client money ledgers name ([E-F8-04](e-f08-04-bank-line.md), [E-F8-38](e-f08-38-payment-order.md),
[E-F8-35](e-f08-35-remittance-slip.md), [E-F8-17](e-f08-17-client-money-ledger.md)). It links the bank to a ledger
account and a journal, and says how its lines arrive: through the aggregator or by statement files
([UC-F8-06](../use-cases/03-bank-and-collect/uc-f08-06-connect-banks-and-reconcile.md)). A segregated account of client
money is a bank account of the kind client money
([BR-F8-13](../business-rules/br-f08-13-client-money-is-segregated-and-never-negative-per-client.md)).

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| name | text | yes | unique in the company | - | Main account | no | no |
| bank | text | yes | - | - | Crédit Agricole Centre-Est | no | no |
| IBAN | text, masked in lists | yes | a valid IBAN, checked as BR-F8-08 checks the new IBANs | - | FR76 **** **** 4521 | maybe | no |
| BIC | text | no | 8 or 11 characters | - | AGRIFRPP | no | no |
| currency | currency | yes | ISO 4217 | company currency | EUR | no | no |
| kind | current, savings, cash, client money | yes | one of the four | current | current | no | no |
| ledger account | account (E-F8-01) | yes | a bank or cash account of the chart | - | 512100 | no | no |
| journal | journal (E-F8-02) | yes | a bank or cash journal | - | BQ1 | no | no |
| source | aggregator, statement files | yes | one of the two (CAMT.053, OFX for files) | aggregator | aggregator | no | no |
| consent ends on | date | when the source is the aggregator | 90 or 180 days after the consent | - | 2027-02-15 | no | no |
| opening balance | amount with currency | no | at the connection | 0 | 12,400.00 EUR | no | no |
| state | Pending, Connected, Consent expired, Closed | yes | the lifecycle below | Pending | Connected | no | no |
| owner | user | yes | a user of the company | the creator | Claire P. | yes | no |


## Relations

Its table is [`accounting.bank_account`](../../../03-technical/data-model/tables/accounting.md#accountingbank_account).

```mermaid
erDiagram
  BANK_ACCOUNT ||--o{ BANK_LINE : receives
  BANK_ACCOUNT }o--|| ACCOUNT : posts_to
  BANK_ACCOUNT }o--|| JOURNAL : uses
  PAYMENT_ORDER }o--|| BANK_ACCOUNT : paid_from
  REMITTANCE_SLIP }o--|| BANK_ACCOUNT : deposited_in
  CLIENT_MONEY_LEDGER }o--o| BANK_ACCOUNT : held_in
```

- [E-F8-04 Bank line](e-f08-04-bank-line.md): the lines of the account.
- [E-F8-01 Account](e-f08-01-account.md) and [E-F8-02 Journal](e-f08-02-journal.md): where its movements are posted.
- [E-F8-38 Payment order](e-f08-38-payment-order.md) and [E-F8-35 Remittance slip](e-f08-35-remittance-slip.md): paid
  from or deposited in the account.
- [E-F8-17 Client money ledger](e-f08-17-client-money-ledger.md): held in a segregated account.

## Lifecycle

```mermaid
stateDiagram-v2
  state "Consent expired" as ConsentExpired
  [*] --> Pending : the accountant adds the bank account, UC-F8-06
  Pending --> Connected : the aggregator link or the first statement file is accepted, UC-F8-06
  Connected --> ConsentExpired : the aggregator consent ends after 90 or 180 days, UC-F8-06
  ConsentExpired --> Connected : the user renews the consent, UC-F8-06
  Pending --> Closed : the account is never connected, UC-F8-06
  Connected --> Closed : the bank account is closed, UC-F8-06
  ConsentExpired --> Closed : the bank account is closed, UC-F8-06
  Closed --> [*] : its lines and entries stay, UC-F8-06
```

## Indexes and search

By name, bank, IBAN (last four digits), kind and state. The IBAN is unique in the company.

## Retention

Kept with the accounting records: 10 years (Code de commerce L123-22). A Closed account is kept with its lines. See
[CR-FR-002 Accounting records kept 10
years](../../../10-country-packs/france/accounting/cr-fr-002-accounting-records-kept-ten-years.md).

## Audit

Every change, the connection and its renewal, and each change of IBAN with who and when.

## Import and export

CSV import and export, without any credential. The aggregator's link is a vault handle, never a column.

## Used by

- [UC-F8-06 Connect banks and reconcile](../use-cases/03-bank-and-collect/uc-f08-06-connect-banks-and-reconcile.md)
- [UC-F8-21 Keep third-party client
  money](../use-cases/07-client-money-grants-and-non-profits/uc-f08-21-keep-third-party-client-money.md)
- [UC-F8-31 Issue LCR and deposit
  cheques](../use-cases/11-treasury-and-payment-means/uc-f08-31-issue-lcr-and-deposit-cheques.md)
- [UC-F8-33 Follow the daily cash
  position](../use-cases/11-treasury-and-payment-means/uc-f08-33-follow-the-daily-cash-position.md)
- [UC-F8-34 Pay suppliers from the
  ERP](../use-cases/11-treasury-and-payment-means/uc-f08-34-pay-suppliers-from-the-erp.md)

## Open questions

None.

---

⬅️ [E-F8-43 Trip](e-f08-43-trip.md) · ⬆️ [Up](README.md) · ➡️ [E-F8-45 Sharing consent](e-f08-45-sharing-consent.md)
