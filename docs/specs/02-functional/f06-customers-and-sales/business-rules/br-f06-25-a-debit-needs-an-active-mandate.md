🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🛒 [F6 Customers and sales](../README.md) › 📏 [Business rules](README.md) › 📏 BR-F6-25 A debit needs an active mandate

# 📏 BR-F6-25 A debit needs an active mandate

**Status:** ✅ specified

## Statement

A SEPA direct debit is sent only under an Active mandate of the customer that covers the use. A Suspended, Revoked or
Expired mandate stops the debits at once, and the unpaid invoice follows the reminders.

## Why

The mandate is the legal basis of the debit. A debit without it, or after its revocation, is refused by the bank and can
be reclaimed by the customer. Card numbers never reach SimpleERP ([BR-F6-02](br-f06-02-no-card-number-in-simpleerp.md));
the mandate holds only the masked account.

## Examples

| Case | Result |
|---|---|
| Mandate RUM-2026-0881 is Active | The subscription's invoice of 588.00 EUR is debited on its due date |
| The customer revokes it on 2026-12-01 | No debit is sent after that day; the invoice of 2026-12-05 is reminded |
| A mandate is Pending | No debit is sent; the customer is asked to sign |
| Two debits in a row are rejected | The mandate is Suspended until accounting resumes it |

## Applies to

- [UC-F6-32 Take and keep direct debit
  mandates](../use-cases/08-collect-and-settle/uc-f06-32-take-and-keep-direct-debit-mandates.md)
- [UC-F8-05 Collect customer
  payments](../../f08-accounting/use-cases/03-bank-and-collect/uc-f08-05-collect-customer-payments.md)
- [E-F6-29 Direct debit mandate](../data/e-f06-29-direct-debit-mandate.md)

## Exceptions

None.

## Configurable

Yes: the number of rejected debits in a row that suspends a mandate, set by accounting.

## Open questions

None.

---

⬅️ [BR-F6-24 A sector contract that bills over time is a subscription contract](br-f06-24-a-sector-contract-that-bills-over-time-is-a-subscription-contract.md) ·
⬆️ [Up](README.md)
