🏠 [Specs](../../README.md) › 🧩 [Functional capabilities](../README.md) › 📒 [Accounting](README.md) › 🔔 Notifications

# 🔔 Notifications

**Status:** ✅ specified

## Notifications

| Event | To | When |
|---|---|---|
| Bills to post or approve | accounting, requester | at once |
| A payment batch to approve | owner | at once |
| An IBAN change to approve | second approver | at once |
| Bank consent to renew | accounting | 7 days before |
| A tax return to validate | accountant | when prepared |
| A return rejected by the EDI partner | accounting, accountant | at once |
| A question from the accountant | accounting | at once |
| An expense to approve | manager, accounting | at once |
| A budget overspent | budget owner | at once |
| A parent company invites a subsidiary to share its balances | the subsidiary's administrator | at once |
| A subsidiary accepted, declined or stopped sharing | accountant of the parent | at once |
| A subsidiary has not sent a closed month | accountant of the parent | 5 days after the closing |
| A sending of balances failed | the subsidiary's administrator | at once |
| A parent company invites a subsidiary to share its balances | the subsidiary's administrator | at once |
| A subsidiary accepted, declined or stopped sharing | accountant of the parent | at once |
| A subsidiary has not sent a closed month | accountant of the parent | 5 days after the closing |
| A sending of balances failed | the subsidiary's administrator | at once |

## Channels

In-app, email, phone push.

## Open questions

None.

---

⬅️ [Permissions](permissions.md) · ⬆️ [Up](README.md) · ➡️ [Reports](reports.md)
