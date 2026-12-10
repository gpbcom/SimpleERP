🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [The tables, schema by schema](README.md) › 🔔 Notifications

# 🔔 Notifications: the tables of `notifications`

**Status:** ✅ specified

The 2 tables of the schema `notifications`, with their columns, keys and indexes. The entities they hold are on
[Notifications](../services/notifications.md). How to read a table: [The tables, schema by schema](README.md#how-to-read-a-table).

## Tables

### `notifications.notification`

A message and its deliveries.

- **Entities:** [E-T10-02](../../t10-translations-and-notifications/data/e-t10-02-notification.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `user_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `event` | `text` | no | 1 to 200 characters; personal data |
| `channels` | `text[]` | no | 200 values at most; default `{}`; REQ-T10-04; personal data; proposed |
| `sent_at` | `timestamptz` | no | REQ-T10-04; personal data |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `notifications.user_preference`

How a user wants to be told.

- **Entities:** [E-T10-03](../../t10-translations-and-notifications/data/e-t10-03-user-preferences.md)
- **Kind:** `setting`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `user_id` | `uuid` | no | the id of [`identity.user_account`](identity.md#identityuser_account); personal data |
| `channel_per_kind` | `text` | no | 1 to 200 characters; REQ-T10-04; personal data; proposed |
| `daily_digest` | `boolean` | no | default `false`; personal data |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `user_id` | The user preference of one user: never two |

---

⬅️ [Meetings](meetings.md) · ⬆️ [Up](README.md) · ➡️ [Onboarding](onboarding.md)
