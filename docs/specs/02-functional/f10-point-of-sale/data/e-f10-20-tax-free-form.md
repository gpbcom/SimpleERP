🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🏪 [F10 Point of sale (plugin)](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F10-20 Tax-free form

# 🗃️ E-F10-20 Tax-free form

**Status:** ✅ specified

## Purpose

A tax-free form for an export sale.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| sale | receipt | yes | above the minimum | - | R-2026-11-0412 | no | - |
| visitor | name, passport, country | yes | outside the EU | - | J. Smith, US | yes | - |
| VAT | amount | yes | - | - | 40 EUR | no | - |
| status | issued, validated, refunded, expired | yes | - | issued | refunded | no | - |

## Relations

Its table is [`pos.tax_free_form`](../../../03-technical/data-model/tables/pos.md#postax_free_form).

On a Receipt (E-F10-05).

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Issued : UC-F10-27
  Issued --> Validated : UC-F10-27
  Validated --> Refunded : UC-F10-27
  Validated --> Expired : UC-F10-27
  Refunded --> Expired : UC-F10-27
```

Issued, validated, refunded.

## Indexes and search

By date and status.

## Retention

10 years from the end of the fiscal year, as a supporting document of the sale
([CR-FR-002 Accounting records kept 10 years](../../../10-country-packs/france/accounting/cr-fr-002-accounting-records-kept-ten-years.md)).

## Audit

Every status.

## Import and export

None.

## Used by

- [UC-F10-27 Sell tax-free to a visitor from outside the EU](../use-cases/10-clienteling-transfers-and-tax-free/uc-f10-27-sell-tax-free-to-a-visitor-from-outside-the-eu.md)

## Open questions

None.

---

⬅️ [E-F10-19 Clienteling profile](e-f10-19-clienteling-profile.md) · ⬆️ [Up](README.md) ·
➡️ [E-F10-21 Table QR code](e-f10-21-table-qr-code.md)
