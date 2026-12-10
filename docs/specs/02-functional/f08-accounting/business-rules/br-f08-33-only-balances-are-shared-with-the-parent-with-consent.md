🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
📒 [F8 Accounting](../README.md) › 📏 [Business rules](README.md) › 📏 BR-F8-33 Only balances are shared with the parent, with consent

# 📏 BR-F8-33 Only balances are shared with the parent, with consent

**Status:** ✅ specified

## Statement

A subsidiary shares with its parent company the balances of its accounts, never its entries, only after a person of the
subsidiary has accepted, and through the parent's API. The consent is given once, and the subsidiary can stop it at any
time. What the parent already received stays in its group accounts.

## Why

Each company has its own database ([D19](../../../06-decisions/foundations/d19-one-database-per-company.md)), so no
query can read two companies. The owner decided on 2026-12-10 that the group is consolidated in the parent company, from
the balances each subsidiary sends
([D599](../../../06-decisions/foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md), point 4). A balance is
enough to translate, map and eliminate; an entry would give the parent the subsidiary's customers, suppliers and
employees without a need.

## Examples

| Case | Result |
|---|---|
| Acme Services accepts the invitation of Acme Holding | The consent is Active; nothing is sent until a period is closed |
| November 2026 is closed in Acme Services | Its balances, for example account 411000 at 14,641.80 EUR, go to Acme Holding; its entries do not |
| A sending carries journal entry lines | The parent's API refuses it |
| Acme Services stops sharing on 2026-12-10 | The balances up to November 2026 stay in the group accounts; December is not sent |
| The parent removes Acme Services from the group | The consent is Stopped and nothing new is sent |

## Applies to

- [UC-F8-41 Share the balances with the parent
  company](../use-cases/05-close-report-and-consolidate/uc-f08-41-share-the-balances-with-the-parent-company.md)
- [UC-F8-13 Consolidate the group](../use-cases/05-close-report-and-consolidate/uc-f08-13-consolidate-the-group.md)
- [E-F8-45 Sharing consent](../data/e-f08-45-sharing-consent.md)
- [E-F8-46 Received balance](../data/e-f08-46-received-balance.md)

## Exceptions

None. A legal request to open a subsidiary's books goes to that subsidiary, never through this sharing.

## Configurable

No for the rule. The subsidiary's administrator chooses to accept and to stop; the parent's accountant chooses the
members of the group.

## Open questions

None.

---

⬅️ [BR-F8-32 Cash-basis books record receipts and payments only](br-f08-32-cash-basis-books-record-receipts-and-payments-only.md) ·
⬆️ [Up](README.md)
