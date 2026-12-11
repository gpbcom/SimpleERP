🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🛒 [F6 Customers and sales](../README.md) › 📏 [Business rules](README.md) › 📏 BR-F6-24 A sector contract that bills over time is a subscription contract

# 📏 BR-F6-24 A sector contract that bills over time is a subscription contract

**Status:** ✅ specified

## Statement

A sector record that bills a customer over time, such as a coworking membership or a basket subscription, creates a
subscription contract (E-F6-07). The contract issues the invoices, sends the reminders and applies the renewals; the
sector record keeps only what is special to it and never issues an invoice itself.

## Why

The owner decided on 2026-12-10 that the general subscription contract does the invoicing, the reminders and the
renewals for every sector
([D599](../../../06-decisions/foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md), point 8). One invoicing
path means one set of numbers, one reminder sequence and one place to read what a customer owes.

## Examples

| Case | Result |
|---|---|
| A coworking membership Flexible at 120.00 EUR a month | The contract has one line of 120.00 EUR a month; the membership keeps the plan, the credit hours and the hours used |
| A member books 1 extra hour at 12.00 EUR | The membership sends the hour to the contract as metered usage; the next invoice shows it |
| A basket season of 24 weeks at 15.00 EUR | The contract has a fixed price of 360.00 EUR paid in dated instalments of 90.00 EUR; the subscription keeps the size, the pick-up point and the absences |
| A membership is paused | The contract is paused and no invoice is issued until it resumes |

## Applies to

- [UC-F6-10 Manage subscriptions](../use-cases/04-subscriptions/uc-f06-10-manage-subscriptions.md)
- [E-F6-07 Subscription contract](../data/e-f06-07-subscription-contract.md)
- [UC-SC10-24 Run a coworking
  space](../../../08-sectors/sc10-real-estate/use-cases/07-short-stays-commercial-and-coworking/uc-sc10-24-run-a-coworking-space.md)
  and [E-SC10-20 Membership](../../../08-sectors/sc10-real-estate/data/e-sc10-20-membership.md)
- [UC-SC13-24 Sell basket
  subscriptions](../../../08-sectors/sc13-agriculture-and-food/use-cases/06-vineyards-contractors-and-cooperatives/uc-sc13-24-sell-basket-subscriptions.md)
  and [E-SC13-20 Basket
  subscription](../../../08-sectors/sc13-agriculture-and-food/data/e-sc13-20-basket-subscription.md)

## Exceptions

None. A sector record that bills once, such as a lease deposit, is not a subscription and follows its own use case.

## Configurable

No.

## Open questions

None.

---

⬅️ [BR-F6-23 The legal conformity guarantee applies first](br-f06-23-the-legal-conformity-guarantee-applies-first.md) ·
⬆️ [Up](README.md) · ➡️ [BR-F6-25 A debit needs an active mandate](br-f06-25-a-debit-needs-an-active-mandate.md)
