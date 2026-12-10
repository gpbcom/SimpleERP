🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [The tables, schema by schema](README.md) › 🔐 Identity

# 🔐 Identity: the tables of `identity`

**Status:** ✅ specified

The 23 tables of the schema `identity`, with their columns, keys and indexes. The entities they hold are on
[Identity](../services/identity.md). How to read a table: [The tables, schema by schema](README.md#how-to-read-a-table).

## Tables

### `identity.act_as_session`

A request to act as a user and the short session it opens, with the consent of that user (D520).

- **Entities:** [E-F1-26](../../../02-functional/f01-administration/data/e-f01-26-act-as-session.md)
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
| `administrator_id` | `uuid` | no | personal data |
| `target_user_id` | `uuid` | no | personal data |
| `reason` | `text` | no | 1 to 300 characters; up to 300 characters |
| `duration_asked_minutes` | `integer` | no | 1 to 60; default `30` |
| `requested_at` | `timestamptz` | no | default `now()` |
| `answered_at` | `timestamptz` | yes | - |
| `ends_at` | `timestamptz` | yes | at most 60 minutes after the grant |
| `state` | `text` | no | one of `requested`, `granted`, `refused`, `active`, `ended`, `expired`; default `requested` |
| `ended_by` | `text` | yes | one of `administrator`, `user`, `time` |
| `actions_done` | `integer` | yes | default `0` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`identity.user_account`](#identityuser_account) (`id`) | `administrator_id` | - |
| foreign key to [`identity.user_account`](#identityuser_account) (`id`) | `target_user_id` | - |
| index | `administrator_id`, `requested_at`, `id` | The act as session rows of one administrator, by date, and the deletion of that record |
| index | `target_user_id`, `requested_at`, `id` | The act as session rows of one target user, by date, and the deletion of that record |
| index | `state`, `requested_at`, `id` | The act as session rows filtered by state, by date |
| index | `requested_at`, `id` | The act as session list by date, page by page |

### `identity.api_token`

A token of a service account or a user, with scopes and an end date.

- **Entities:** [E-F1-18](../../../02-functional/f01-administration/data/e-f01-18-api-token.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** owner

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `ends_on` | `date` | no | within 1 year |
| `allowed_ips` | `cidr[]` | yes | - |
| `last_use_at` | `timestamptz` | yes | - |
| `state` | `text` | no | one of `active`, `revoked`, `expired`; default `active` |
| `service_account_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`identity.service_account`](#identityservice_account) (`id`) | `service_account_id` | - |
| index, where `service_account_id is not null` | `service_account_id`, `id` | The api token rows of one service account, the newest first, and the deletion of that record |
| index | `state`, `id` | The api token rows filtered by state, the newest first |

### `identity.api_token_scope`

One record type the token reaches.

- **Entities:** [E-F1-18](../../../02-functional/f01-administration/data/e-f01-18-api-token.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `api_token_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `record_type` | `text` | no | 1 to 200 characters |
| `access` | `text` | no | one of `read`, `write` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`identity.api_token`](#identityapi_token) (`id`), deleted with it | `api_token_id` | - |
| unique | `api_token_id`, `position` | The api token scope rows of one api token, in order |

### `identity.bulk_invitation_batch`

A list of people invited together, with each line's check and result.

- **Entities:** [E-F1-15](../../../02-functional/f01-administration/data/e-f01-15-bulk-invitation-batch.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** creator, shown under Users

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `line_status` | `text` | no | one of `valid`, `in-error`, `skipped`, `sent`, `accepted`, `expired` |
| `sent_at` | `timestamptz` | yes | - |
| `state` | `text` | no | one of `draft`, `sent`, `done`; default `draft` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `sent_at`, `id` | The bulk invitation batch list by date, page by page |

### `identity.bulk_invitation_batch_line`

One person to invite.

- **Entities:** [E-F1-15](../../../02-functional/f01-administration/data/e-f01-15-bulk-invitation-batch.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `bulk_invitation_batch_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `email` | `text` | no | 1 to 320 characters |
| `name` | `text` | no | 1 to 200 characters |
| `role_id` | `uuid` | yes | - |
| `site` | `text` | yes | 1 to 200 characters |
| `manager_email` | `text` | yes | 1 to 320 characters |
| `language` | `text` | no | 1 to 10 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`identity.bulk_invitation_batch`](#identitybulk_invitation_batch) (`id`), deleted with it | `bulk_invitation_batch_id` | - |
| foreign key to [`identity.role`](#identityrole) (`id`) | `role_id` | - |
| unique | `bulk_invitation_batch_id`, `position` | The bulk invitation batch line rows of one bulk invitation batch, in order |
| index, where `role_id is not null` | `role_id`, `id` | The bulk invitation batch line rows of one role, the newest first, and the deletion of that record |

### `identity.former_employee_access`

A former employee's read-only access to their own payslips and HR papers (D74).

- **Entities:** [E-F1-05](../../../02-functional/f01-administration/data/e-f01-05-former-employee-access.md)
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
| `former_user_id` | `uuid` | no | personal data |
| `email` | `text` | no | 3 to 320 characters; personal data |
| `opened_at_on` | `date` | no | - |
| `ends_at_on` | `date` | no | Q12 |
| `state` | `text` | no | one of `open`, `closed`; default `open` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`identity.user_account`](#identityuser_account) (`id`) | `former_user_id` | - |
| index | `former_user_id`, `id` | The former employee access rows of one former user, the newest first, and the deletion of that record |

### `identity.invitation`

An invitation sent to an email, valid 48 hours, once (BR-F1-06).

- **Entities:** [E-F1-04](../../../02-functional/f01-administration/data/e-f01-04-invitation.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** Shown with the users, status invited

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `email` | `text` | no | 3 to 320 characters; no account in the company; personal data |
| `sent_at` | `timestamptz` | no | default `now()` |
| `expires_at` | `timestamptz` | no | sent at + 48 h |
| `status` | `text` | no | one of `sent`, `accepted`, `expired`, `cancelled`, `not-delivered`; default `sent` |
| `sent_on` | `date` | no | personal data |
| `manager_id` | `uuid` | yes | the id of [`hr.employee`](hr.md#hremployee) |
| `language` | `text` | no | 1 to 16 characters; default `fr` |
| `company_site_id` | `uuid` | yes | the id of [`platform.company_site`](platform.md#platformcompany_site) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |

### `identity.invitation_role`

The roles of one invitation, one row each.

- **Entities:** [E-F1-04](../../../02-functional/f01-administration/data/e-f01-04-invitation.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `invitation_id` | `uuid` | no | - |
| `role_id` | `uuid` | no | personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `invitation_id`, `role_id` | The role rows of one invitation, each once |
| foreign key to [`identity.invitation`](#identityinvitation) (`id`), deleted with it | `invitation_id` | - |
| foreign key to [`identity.role`](#identityrole) (`id`) | `role_id` | - |
| index | `role_id`, `invitation_id` | The invitation rows of one role: the same link, read from the other side |

### `identity.portal_account`

An outside person's account on a portal, linked to the records they may see.

- **Entities:** [E-F1-17](../../../02-functional/f01-administration/data/e-f01-17-portal-account.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** record

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `email` | `text` | no | 3 to 320 characters; one per portal account; personal data |
| `status` | `text` | no | one of `invited`, `active`, `blocked`, `deactivated`; default `invited` |
| `two_factor` | `boolean` | no | default `false`; as the portal's policy |
| `last_sign_in_at` | `timestamptz` | yes | personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| index | `email`, `id` | The portal account rows filtered by email, the newest first |
| index | `status`, `id` | The portal account rows filtered by status, the newest first |

### `identity.portal_account_linked_record`

One record the portal account may see.

- **Entities:** [E-F1-17](../../../02-functional/f01-administration/data/e-f01-17-portal-account.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `portal_account_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `record_type_id` | `uuid` | no | the id of [`config.record_type`](config.md#configrecord_type) |
| `record_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`identity.portal_account`](#identityportal_account) (`id`), deleted with it | `portal_account_id` | - |
| unique | `portal_account_id`, `position` | The portal account linked record rows of one portal account, in order |

### `identity.provisioning_setting`

The company's automatic provisioning (SCIM): token, group mappings and status.

- **Entities:** [E-F1-14](../../../02-functional/f01-administration/data/e-f01-14-provisioning-setting.md)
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
| `status` | `text` | no | one of `off`, `tested`, `on`; default `off` |
| `token_key` | `text` | no | 1 to 256 characters; the name of the entry in the vault, never the secret. shown once |
| `last_sync_at` | `timestamptz` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `(true)` | One provisioning setting for the whole company |

### `identity.provisioning_setting_group_mapping`

The group mappings of one provisioning setting, in order.

- **Entities:** [E-F1-14](../../../02-functional/f01-administration/data/e-f01-14-provisioning-setting.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `provisioning_setting_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `group` | `text` | yes | 1 to 200 characters |
| `role_id` | `uuid` | yes | - |
| `site_id` | `uuid` | yes | the id of [`platform.company_site`](platform.md#platformcompany_site) |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`identity.provisioning_setting`](#identityprovisioning_setting) (`id`), deleted with it | `provisioning_setting_id` | - |
| foreign key to [`identity.role`](#identityrole) (`id`) | `role_id` | - |
| unique | `provisioning_setting_id`, `position` | The provisioning setting group mapping rows of one provisioning setting, in order |
| index, where `role_id is not null` | `role_id`, `id` | The provisioning setting group mapping rows of one role, the newest first, and the deletion of that record |

### `identity.role`

A set of rights given to users: ready-made or the company's own (D12, D78). Among them, the map right shows records on a map (D502), and the planner mark says that the role's holders plan other people's work (D503).

- **Entities:** [E-F1-06](../../../02-functional/f01-administration/data/e-f01-06-role.md)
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
| `name` | `text` | no | 1 to 200 characters; unique in the company |
| `ready_made` | `boolean` | no | default `false` |
| `copied_from_id` | `uuid` | yes | - |
| `map_right` | `boolean` | no | default `false`; a warning when given to a role that is neither a planner nor a manager role (BR-F1-32) |
| `planner` | `boolean` | no | default `false`; marks the roles whose holders plan other people's work |
| `default_density` | `text` | no | one of `comfortable`, `compact` |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`identity.role`](#identityrole) (`id`) | `copied_from_id` | - |
| unique | `name` | One role by its name, and no second one with it |
| index, where `copied_from_id is not null` | `copied_from_id`, `id` | The role rows of one copied from, the newest first, and the deletion of that record |

### `identity.role_record_rule`

A limit on the records a role's row applies to (BR-F1-12).

- **Entities:** [E-F1-07](../../../02-functional/f01-administration/data/e-f01-07-record-rule.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** With its role

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `role_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `kind` | `text` | no | one of `own-records`, `own-site`, `own-team`, `amount-limit` |
| `amount` | `numeric(19,4)` | yes | positive |
| `currency` | `char(3)` | no | check `currency ~ '^[A-Z]{3}$'`; ISO 4217, of every amount of the row |
| `applies_to` | `text` | yes | 1 to 200 characters; Approve, Create |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`identity.role`](#identityrole) (`id`), deleted with it | `role_id` | - |
| unique | `role_id`, `position` | The role record rule rows of one role, in order |

### `identity.role_right`

What a role may do on one type of record.

- **Entities:** [E-F1-06](../../../02-functional/f01-administration/data/e-f01-06-role.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `role_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `record_type` | `text` | no | 1 to 64 characters; proposed |
| `may_see` | `boolean` | no | default `false`; proposed |
| `may_create` | `boolean` | no | default `false`; proposed |
| `may_change` | `boolean` | no | default `false`; proposed |
| `may_delete` | `boolean` | no | default `false`; proposed |
| `may_approve` | `boolean` | no | default `false`; proposed |
| `may_export` | `boolean` | no | default `false`; proposed |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`identity.role`](#identityrole) (`id`), deleted with it | `role_id` | - |
| unique | `role_id`, `position` | The role right rows of one role, in order |

### `identity.security_policy`

The company's password, session, two-factor, IP and device rules, per role.

- **Entities:** [E-F1-19](../../../02-functional/f01-administration/data/e-f01-19-security-policy.md)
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
| `password_length_min` | `smallint` | no | 12 or more; default `12` |
| `password_expiry_days` | `integer` | yes | more than 0 |
| `session_length_minutes` | `integer` | no | more than 0 |
| `session_idle_minutes` | `integer` | no | check `session_idle_minutes > 0 and session_idle_minutes <= session_length_minutes` |
| `state` | `text` | no | one of `active`; default `active` |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| unique | `(true)` | One security policy for the whole company |

### `identity.security_policy_ip_and_devices_role`

The allowed IP ranges of one role.

- **Entities:** [E-F1-19](../../../02-functional/f01-administration/data/e-f01-19-security-policy.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `security_policy_id` | `uuid` | no | - |
| `position` | `integer` | no | 0 or more; the place in its parent |
| `role_id` | `uuid` | no | - |
| `allowed_ranges` | `cidr[]` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key |
| foreign key to [`identity.security_policy`](#identitysecurity_policy) (`id`), deleted with it | `security_policy_id` | - |
| foreign key to [`identity.role`](#identityrole) (`id`) | `role_id` | - |
| unique | `security_policy_id`, `position` | The security policy ip and devices role rows of one security policy, in order |
| index | `role_id`, `id` | The security policy ip and devices role rows of one role, the newest first, and the deletion of that record |

### `identity.security_policy_two_factor_role`

One role that must use two-factor sign-in.

- **Entities:** [E-F1-19](../../../02-functional/f01-administration/data/e-f01-19-security-policy.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `security_policy_id` | `uuid` | no | - |
| `role_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `security_policy_id`, `role_id` | The role rows of one security policy, each once |
| foreign key to [`identity.security_policy`](#identitysecurity_policy) (`id`), deleted with it | `security_policy_id` | - |
| foreign key to [`identity.role`](#identityrole) (`id`) | `role_id` | - |
| index | `role_id`, `security_policy_id` | The security policy rows of one role: the same link, read from the other side |

### `identity.service_account`

A worker's or agent's identity.

- **Entities:** [E-T02-03](../../t02-identity-and-access/data/e-t02-03-service-account.md)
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
| `name` | `text` | no | 1 to 200 characters; REQ-T02-05; proposed |
| `rights` | `text[]` | no | 200 values at most; default `{}`; REQ-T02-05; proposed |
| `owner_id` | `uuid` | no | - |
| `state` | `text` | no | one of `active`; default `active` |
| `role_id` | `uuid` | yes | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`identity.user_account`](#identityuser_account) (`id`) | `owner_id` | - |
| foreign key to [`identity.role`](#identityrole) (`id`) | `role_id` | - |
| index | `owner_id`, `id` | The service account rows of one owner, the newest first, and the deletion of that record |
| index, where `role_id is not null` | `role_id`, `id` | The service account rows of one role, the newest first, and the deletion of that record |

### `identity.single_sign_on_setting`

How a company's users sign in through its identity provider (D85 to D87).

- **Entities:** [E-F1-10](../../../02-functional/f01-administration/data/e-f01-10-single-sign-on-setting.md)
- **Kind:** `setting`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** One per company

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `provider` | `text` | no | one of `google-workspace`, `microsoft-entra-id`, `openid-connect`, `saml-2-0` |
| `allowed_domains` | `text[]` | no | 1 to 200 values |
| `default_role_id` | `uuid` | no | - |
| `default_site_id` | `uuid` | no | the id of [`platform.company_site`](platform.md#platformcompany_site) |
| `tested_on` | `date` | yes | - |
| `status` | `text` | no | one of `off`, `tested`, `on`; default `off` |
| `client_id` | `text` | yes | 1 to 200 characters |
| `client_secret_key` | `text` | yes | 1 to 256 characters; the entry of the vault |
| `discovery_url` | `text` | yes | 1 to 2,048 characters |
| `saml_metadata` | `text` | yes | 1 to 100,000 characters |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`identity.role`](#identityrole) (`id`) | `default_role_id` | - |
| unique | `provider` | The single sign on setting of one provider: never two |
| index | `default_role_id` | The single sign on setting rows of one default role, and the deletion of that record |

### `identity.user_account`

A person who signs in to a company: an employee, or an outside user (accountant, portal, provider).

- **Entities:** [E-F1-03](../../../02-functional/f01-administration/data/e-f01-03-user.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** with, role

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `name` | `text` | no | 1 to 200 characters; personal data |
| `email` | `text` | yes | 3 to 320 characters; unique in the company (BR-F1-07); erased by the reduction (BR-F1-37); personal data |
| `site_id` | `uuid` | yes | the id of [`platform.company_site`](platform.md#platformcompany_site) |
| `manager_id` | `uuid` | yes | personal data |
| `language` | `text` | yes | check `language ~ '^[a-z]{2,3}(-[A-Za-z0-9]{2,8})*$'`; French or English; erased by the reduction; personal data |
| `hr_record_id` | `uuid` | yes | the id of [`hr.employee`](hr.md#hremployee); personal data |
| `status` | `text` | no | one of `invited`, `active`, `deactivated`, `reduced`; default `invited` |
| `deactivated_on` | `date` | yes | the day the deactivation took effect (D73) |
| `reduced_on` | `date` | yes | one year after deactivated on, set by the nightly job (BR-F1-37) |
| `density` | `text` | yes | one of `comfortable`, `compact`; emptied when the account is reduced |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`identity.user_account`](#identityuser_account) (`id`) | `manager_id` | - |
| unique | `email` | One user account by its email, and no second one with it |
| index, where `manager_id is not null` | `manager_id`, `id` | The user account rows of one manager, the newest first, and the deletion of that record |
| index | `name collate "und-x-icu"`, `id` | The user account list in the order of the name, accents and case as people expect |
| index, where `site_id is not null` | `site_id`, `id` | The user account rows of one site, the newest first |
| index | `status`, `id` | The user account rows filtered by status, the newest first |

### `identity.user_account_role`

The roles of one user account, one row each.

- **Entities:** [E-F1-03](../../../02-functional/f01-administration/data/e-f01-03-user.md)
- **Kind:** `line`
- **Database:** company
- **Service user may:** read, add, change, delete

| Column | Type | Empty | Rule |
|---|---|---|---|
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `user_account_id` | `uuid` | no | - |
| `role_id` | `uuid` | no | - |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `user_account_id`, `role_id` | The role rows of one user account, each once |
| foreign key to [`identity.user_account`](#identityuser_account) (`id`), deleted with it | `user_account_id` | - |
| foreign key to [`identity.role`](#identityrole) (`id`) | `role_id` | - |
| index | `role_id`, `user_account_id` | The user account rows of one role: the same link, read from the other side |

### `identity.user_session`

One signed-in browser, app or phone of a user, with what the user and the administrator need to recognise it and end it (D520).

- **Entities:** [E-F1-23](../../../02-functional/f01-administration/data/e-f01-23-user-session.md)
- **Kind:** `record`
- **Database:** company
- **Service user may:** read, add, change, delete
- **Filtered without an index:** last active

| Column | Type | Empty | Rule |
|---|---|---|---|
| `id` | `uuid` | no | default `uuidv7()`; version 7 |
| `company_id` | `text` | no | 1 to 128 characters; the company the row belongs to |
| `created_at` | `timestamptz` | no | default `now()` |
| `created_by` | `uuid` | no | the user, the key of identity.user_account |
| `changed_at` | `timestamptz` | no | default `now()` |
| `changed_by` | `uuid` | no | the user, the key of identity.user_account |
| `version` | `integer` | no | 1 or more; default `1`; goes up at each change: a change made on an old version is refused |
| `user_id` | `uuid` | no | personal data |
| `device_name` | `text` | no | 1 to 80 characters; up to 80 characters; personal data |
| `kind` | `text` | no | one of `browser`, `app`, `phone` |
| `application_and_version` | `text` | yes | 1 to 200 characters |
| `sign_in_method` | `text` | no | one of `password`, `single-sign-on`, `passkey` |
| `place_country` | `char(2)` | yes | check `place_country ~ '^[A-Z]{2}$'`; from the address, never exact; personal data; proposed |
| `place_town` | `text` | yes | 1 to 200 characters; from the address, never exact; personal data; proposed |
| `address` | `inet` | yes | personal data |
| `started_at` | `timestamptz` | no | default `now()` |
| `last_active_at` | `timestamptz` | no | default `now()` |
| `trusted_until` | `date` | yes | within the security policy's limit |
| `state` | `text` | no | one of `active`, `signed-out`, `revoked`, `ended-by-a-change`, `expired`; default `active` |
| `ended_by_id` | `uuid` | yes | personal data |
| `reason` | `text` | yes | 1 to 200 characters; personal data |

| Key or index | Columns | Serves |
|---|---|---|
| primary key | `id` | One row by its key, and the newest first: a version 7 key follows the order of creation |
| foreign key to [`identity.user_account`](#identityuser_account) (`id`) | `user_id` | - |
| foreign key to [`identity.user_account`](#identityuser_account) (`id`) | `ended_by_id` | - |
| index | `user_id`, `trusted_until`, `id` | The user session rows of one user, by date, and the deletion of that record |
| index, where `ended_by_id is not null` | `ended_by_id`, `trusted_until`, `id` | The user session rows of one ended by, by date, and the deletion of that record |
| index | `state`, `trusted_until`, `id` | The user session rows filtered by state, by date |
| index | `trusted_until`, `id` | The user session list by date, page by page |

---

⬅️ [HR](hr.md) · ⬆️ [Up](README.md) · ➡️ [Integrations](integrations.md)
