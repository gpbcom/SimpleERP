🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [Tables by service](README.md) › 🔔 Notifications

# 🔔 Notifications

**Status:** ✅ specified

Notifications and how each user wants them. Schema `notifications`. How to read the columns:
[Tables by service](README.md#how-to-read-a-page).

## Entities

| Entity | Table | Kind | Database | Part of | Refers to | Note |
|---|---|---|---|---|---|---|
| [E-T10-02 Notification](../../t10-translations-and-notifications/data/e-t10-02-notification.md) | `notification` | record | company | - | `identity.user_account` | Deliveries are child rows |
| [E-T10-03 User preferences](../../t10-translations-and-notifications/data/e-t10-03-user-preferences.md) | `user_preference` | setting | company | - | `identity.user_account` | - |

---

⬅️ [Meetings](meetings.md) · ⬆️ [Up](README.md) · ➡️ [Onboarding](onboarding.md)
