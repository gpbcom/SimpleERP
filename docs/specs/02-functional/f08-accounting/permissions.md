🏠 [Specs](../../README.md) › 🧩 [Functional capabilities](../README.md) › 📒 [Accounting](README.md) › 🔑 Permissions

# 🔑 Permissions

**Status:** ✅ specified

## Persona × action matrix

| Action | Accounting (U05) | External accountant (U08) | Owner (U13) | Manager (U02) | Employee (U01) | Administrator (U07) |
|---|---|---|---|---|---|---|
| Set up the books | ✅ | ✅ | - | - | - | ✅ company settings |
| Post entries | ✅ | ✅ | - | - | - | - |
| Review, annotate | ✅ | ✅ | ✅ read | - | - | - |
| Payments: prepare | ✅ | - | - | - | - | - |
| Payments: approve batches | - | - | ✅ | - | - | - |
| IBAN changes: second approval | ✅ | - | ✅ | - | - | - |
| VAT and filings: validate | - | ✅ | - | - | - | - |
| Lock periods | - | ✅ | - | - | - | - |
| Reports | ✅ | ✅ | ✅ | budgets of their plans | - | - |
| Expenses | approve above 500 EUR, reimburse | - | - | approve | submit | - |
| Group: invite a subsidiary, map accounts, consolidate | ✅ | ✅ | ✅ read | - | - | - |
| Group: accept, send and stop sharing balances (in the subsidiary) | send a closed month | - | ✅ read | - | - | ✅ accept and stop |
| Group: invite a subsidiary, map accounts, consolidate | ✅ | ✅ | ✅ read | - | - | - |
| Group: accept, send and stop sharing balances (in the subsidiary) | send a closed month | - | ✅ read | - | - | ✅ accept and stop |

## Record rules

- Posted entries never change (BR-F8-01); locked periods refuse entries (BR-F8-02).
- The external accountant sees only the client companies that granted access (D11).
- Employees see only their own expenses.
- A subsidiary's users never read the group accounts of the parent; the parent never reads the subsidiary's entries
  (BR-F8-33).
- A subsidiary's users never read the group accounts of the parent; the parent never reads the subsidiary's entries
  (BR-F8-33).

## Open questions

None.

---

⬅️ [Screens](screens/README.md) · ⬆️ [Up](README.md) · ➡️ [Notifications](notifications.md)
