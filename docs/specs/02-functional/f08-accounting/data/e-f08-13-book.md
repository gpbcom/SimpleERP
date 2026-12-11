🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 📒 [F8 Accounting](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-F8-13 Book

# 🗃️ E-F8-13 Book

**Status:** ✅ specified

## Purpose

An accounting book of a company.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| framework | French GAAP, IFRS, management | yes | CR-FR-064 | French GAAP | IFRS | no | no |
| adjustments | entries | no | BR-F8-10 | - | IFRS 16 | no | no |
| state | Open, Closed | yes | the lifecycle below | Open | Open | no | no |
| state | Open, Closed | yes | the lifecycle below | Open | Open | no | no |
| state | Open, Closed | yes | the lifecycle below | Open | Open | no | no |
| state | Open, Closed | yes | the lifecycle below | Open | Open | no | no |
| state | Open, Closed | yes | the lifecycle below | Open | Open | no | no |

## Relations

Its table is
[`accounting.accounting_book`](../../../03-technical/data-model/tables/accounting.md#accountingaccounting_book).

- **Refers to:** [E-F8-03 Journal entry](e-f08-03-journal-entry.md) (optional)
- **Lists it holds:** adjustment
- **Referred to by:** [E-F8-41 Lease](e-f08-41-lease.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Open : accounting adds the book, UC-F8-15
  Open --> Closed : the book is closed and refuses entries, UC-F8-15
```

## Indexes and search

By name, date, owner.

## Retention

Kept for the period of its kind of record in the country pack (D293), or else its kind's default in the
[retention schedule](../../../05-non-functional/data-retention.md). See
[CR-FR-002 Accounting records kept 10 years](../../../10-country-packs/france/accounting/cr-fr-002-accounting-records-kept-ten-years.md).

## Audit

Every change.

## Import and export

CSV.

## Used by

- [UC-F8-15](../use-cases/06-benchmark-additions/uc-f08-15-keep-several-books.md)

## Open questions

None.

---

⬅️ [E-F8-12 Filing partner](e-f08-12-filing-partner.md) · ⬆️ [Up](README.md) ·
➡️ [E-F8-14 Revenue schedule](e-f08-14-revenue-schedule.md)
