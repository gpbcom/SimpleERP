🏠 [Specs](../../../../README.md) › 🧩 [Functional capabilities](../../../README.md) ›
🛒 [F6 Customers and sales](../../README.md) › 📝 [Use cases](../README.md) ›
📝 [Use cases: FL-F6-08 Collect and settle](README.md) › 📝 UC-F6-32 Take and keep direct debit mandates

# 📝 UC-F6-32 Take and keep direct debit mandates

**Status:** ✅ specified

## Summary

A customer signs a SEPA direct debit mandate, the company keeps it, and debits are sent only under an active mandate;
the customer or the company can revoke it.

## Personas

- [U05 Accounting](../../../../01-users/personas/u05-accounting.md)
- [U03 Sales](../../../../01-users/personas/u03-sales.md)
- [U09 Customer](../../../../01-users/personas/u09-customer.md)

## Goal

Recurring invoices are paid by direct debit without chasing, and no debit is ever sent without a valid mandate.

## Trigger

A customer chooses direct debit for a subscription, a membership or a regular gift; debits are rejected; a customer
revokes.

## Frequency

One mandate per customer and use; checked at each debit run.

## Preconditions

- The company has a bank account for debits ([E-F8-44](../../../f08-accounting/data/e-f08-44-bank-account.md)).
- The customer is a customer record ([E-F6-01](../../data/e-f06-01-customer-record.md)).

## Postconditions

- **Succeeded:** the mandate is Active ([E-F6-29](../../data/e-f06-29-direct-debit-mandate.md)) with its signature
  proof, and the debits follow it; or it is Revoked and nothing is debited.
- **Failed:** no mandate is Active; the invoices are paid another way and reminded.

## Main flow

1. Accounting or sales create the mandate from the customer or the subscription on the mandates screen
   ([S-F6-29](../../screens/08-collect-and-settle/s-f06-29-direct-debit-mandates.md)): the customer, the debtor
   account, the scheme and what it is used for. The mandate is Pending and the customer is sent it.
2. The customer signs on the portal ([UC-F6-11](../02-quote-to-order/uc-f06-11-use-the-customer-portal.md)) with the
   proof of [BR-F6-01](../../business-rules/br-f06-01-acceptance-is-proven.md); the mandate becomes Active.
3. The debits are sent under it on their due dates
   ([UC-F8-05](../../../f08-accounting/use-cases/03-bank-and-collect/uc-f08-05-collect-customer-payments.md)) and the
   sequence moves from first to recurrent
   ([BR-F6-25](../../business-rules/br-f06-25-a-debit-needs-an-active-mandate.md)).
4. The customer or the company revokes it: the mandate becomes Revoked and no debit is sent after that day.

## Alternative flows

- 1a. A mandate signed on paper: accounting scans it and records the signature file.
- 3a. Repeated rejected debits: the mandate is Suspended; when the customer settles, accounting resumes it.
- 4a. The company ends a subscription: its mandate for that use is revoked.

## Error flows

- 1e. The debtor account is not a valid IBAN: refused with the reason.
- 2e. The customer does not sign in time: the mandate becomes Expired.
- 3e. A debit is rejected by the bank: the payment is reversed and the customer is reminded
  ([UC-F6-08](../03-invoice-and-get-paid/uc-f06-08-remind-late-payers.md)).
- Any step: a service does not answer; the call is retried first, then the message follows the error pattern
  ([D122](../../../../06-decisions/ux/d122-error-message-standard.md)) and what the user typed stays on the screen.

## Business rules

- [BR-F6-25 A debit needs an active mandate](../../business-rules/br-f06-25-a-debit-needs-an-active-mandate.md)
- [BR-F6-01 Acceptance is proven](../../business-rules/br-f06-01-acceptance-is-proven.md)
- [BR-F8-08 New IBANs are checked](../../../f08-accounting/business-rules/br-f08-08-new-ibans-are-checked.md)

## Entities

- [E-F6-29 Direct debit mandate](../../data/e-f06-29-direct-debit-mandate.md): created, signed, suspended, revoked
- [E-F6-01 Customer record](../../data/e-f06-01-customer-record.md): read
- [E-F6-07 Subscription contract](../../data/e-f06-07-subscription-contract.md): read, the use of the mandate
- [E-F6-06 Customer payment](../../data/e-f06-06-customer-payment.md): created by each debit

## Permissions

Accounting and sales create and read mandates; accounting suspends, resumes and revokes; the customer signs and revokes
their own on the portal.

## Notifications

The customer: the mandate to sign, a debit to come, a rejected debit, a revocation confirmed. Accounting: a mandate
suspended.

## Audit events

Each mandate created, signed, suspended, resumed, revoked or expired, and each debit sent under it, with who and when.

## AI involvement

None. The AI assistant may prefill the mandate from the customer's words; a person sends it
([BR-F3-07](../../../f03-assistant/business-rules/br-f03-07-no-deletes-no-irreversible-acts.md)).

## API, MCP and A2A exposure

T5 operations of F6 with the caller's rights; the MCP tool of F6 may read and propose, never sign or revoke for the
customer. No A2A skill.

## Screens

- [S-F6-29](../../screens/08-collect-and-settle/s-f06-29-direct-debit-mandates.md)

## Flowchart

See [FL-F6-08 Collect and settle](../../flows/fl-f06-08-collect-and-settle.md#flowchart).

## Sequence diagram

```mermaid
sequenceDiagram
  actor A as Accounting
  actor C as Customer
  participant M as Mandates
  participant B as Bank
  A->>M: Mandate for Brasserie du Parc, subscription SUB-2026-014
  M-->>C: Mandate RUM-2026-0881 to sign
  C->>M: Sign
  M->>B: Debit 588.00 EUR, first
  B-->>M: Paid
  C->>M: Revoke on 2026-12-01
```

## Acceptance criteria

1. **Given** a mandate RUM-2026-0881 sent to Brasserie du Parc **when** the customer signs **then** it is Active with
   its signature proof.
2. **Given** an Active mandate and an invoice of 588.00 EUR due on 2026-12-05 **when** the debit run starts **then**
   588.00 EUR is debited and the sequence is recurrent.
3. **Given** a mandate revoked on 2026-12-01 **when** the invoice of 2026-12-05 is due **then** no debit is sent and the
   reminders start.
4. **Given** a debtor account that is not a valid IBAN **when** accounting saves the mandate **then** it is refused.

## Non-functional notes

The screen answers within 2 seconds for 10,000 records; every change is audited.

## Regulatory references

None beyond the SEPA scheme rules the bank applies; no legal value is written here.

## Related use cases

- [UC-F6-10 Manage subscriptions](../04-subscriptions/uc-f06-10-manage-subscriptions.md)
- [UC-F8-05 Collect customer
  payments](../../../f08-accounting/use-cases/03-bank-and-collect/uc-f08-05-collect-customer-payments.md)
- [UC-F6-08 Remind late payers](../03-invoice-and-get-paid/uc-f06-08-remind-late-payers.md)

## Open questions

None.

---

⬅️ [UC-F6-31 Handle a warranty claim](../10-partners-contracts-and-warranties/uc-f06-31-handle-a-warranty-claim.md) ·
⬆️ [Up](README.md)
