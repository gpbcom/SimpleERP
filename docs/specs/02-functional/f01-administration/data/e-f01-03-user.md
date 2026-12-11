🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 🛡️ [F1 Administration](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-F1-03 User

# 🗃️ E-F1-03 User

**Status:** ✅ specified

## Purpose

A person who signs in to a company: an employee, or an outside user (accountant, portal, provider).

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| name | text | yes | - | from the HR record | Marie Dupont | yes | - |
| email | email | yes until the account is reduced | unique in the company (BR-F1-07); erased by the reduction (BR-F1-37) | - | marie@acme.fr | yes | - |
| roles | list of roles | yes | at least one | - | Sales | no | - |
| site | site | yes for employees | an open site | - | Lyon yard | no | - |
| manager | user | no | an active user | - | P. Martin | yes | - |
| language | list | yes until the account is reduced | French or English; erased by the reduction | the invitation's | Français | yes | - |
| HR record | link to F9 | no | - | - | Marie Dupont (F9) | yes | - |
| status | list | yes | invited, active, deactivated or reduced | invited | active | no | - |
| density | list | yes until the account is reduced | comfortable or compact; erased by the reduction | the role's (D42) | compact | yes | - |
| deactivated on | date | when deactivated | the day the deactivation took effect (D73) | - | 2026-11-30 | no | - |
| reduced on | date | when reduced | one year after deactivated on, set by the nightly job (BR-F1-37) | - | 2027-11-30 | no | - |
| sign-in history | list of dates, places and devices | yes until the account is reduced | kept by [E-F1-23 User session](e-f01-23-user-session.md); erased by the reduction | empty | 2026-11-02 08:14, Lyon, laptop | yes | - |

## Relations

Its table is [`identity.user_account`](../../../03-technical/data-model/tables/identity.md#identityuser_account).

See [E-F1-01 Company](e-f01-01-company.md#relations).

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Invited : invitation sent, UC-F1-03
  Invited --> Active : the person accepts within 48 h, UC-F1-03
  Invited --> [*] : the invitation expires, never accepted, UC-F1-03
  Active --> Deactivated : the administrator offboards the user, UC-F1-05
  Deactivated --> Active : the administrator reactivates the user within the year, UC-F1-05
  Deactivated --> Reduced : nightly job one year after the deactivation, BR-F1-37
  Reduced --> [*] : read-only for good, cannot be reactivated, UC-F1-05
```

## Indexes and search

By name and email, with filters on site, role and status.

## Retention

- **Active and deactivated:** the account is kept, never deleted (BR-F1-21), so that the history stays whole.
- **One year after the deactivation,** a nightly job reduces it
  ([BR-F1-37](../business-rules/br-f01-37-an-account-is-reduced-one-year-after-the-person-left.md),
  [UC-F1-05](../use-cases/03-user-lifecycle/uc-f01-05-deactivate-and-offboard-a-user.md)): the e-mail, the preferences
  (language, density) and the sign-in history are erased. The name stays, on the records the person signed, for as long
  as the law keeps them ([Data retention](../../../05-non-functional/data-retention.md)).
- **A reduced account** is read-only and cannot be reactivated.
- The private AI assistant history is deleted at deactivation (BR-F1-10).

## Audit

Every change of roles, site, manager, status and HR link, and the reduction (the date and the fields erased, never their
content).

## Import and export

No import of users (D55).

## Used by

- [UC-F1-03 Invite a user](../use-cases/03-user-lifecycle/uc-f01-03-invite-a-user.md)
- [UC-F1-04 Change a user's role or site](../use-cases/03-user-lifecycle/uc-f01-04-change-a-users-role-or-site.md)
- [UC-F1-05 Deactivate and offboard a user](../use-cases/03-user-lifecycle/uc-f01-05-deactivate-and-offboard-a-user.md),
  which also describes the reduction one year later
- [UC-F1-13 Provision users from the identity provider](../use-cases/10-bring-users-in-at-scale/uc-f01-13-provision-users-from-the-identity-provider.md)
- [UC-F1-14 Invite users in bulk](../use-cases/10-bring-users-in-at-scale/uc-f01-14-invite-users-in-bulk.md)
- [UC-F1-15 Administer the users of one's own site](../use-cases/10-bring-users-in-at-scale/uc-f01-15-administer-the-users-of-ones-own-site.md)
- [UC-F1-16 Delegate approvals during an absence](../use-cases/11-team-delegation-and-access-review/uc-f01-16-delegate-approvals-during-an-absence.md)
- [UC-F1-17 See my team's accounts and pending requests](../use-cases/11-team-delegation-and-access-review/uc-f01-17-see-my-teams-accounts-and-pending-requests.md)
- [UC-F1-18 Run an access review campaign](../use-cases/11-team-delegation-and-access-review/uc-f01-18-run-an-access-review-campaign.md)

## Open questions

None.

---

⬅️ [E-F1-02 Company site](e-f01-02-company-site.md) · ⬆️ [Up](README.md) ·
➡️ [E-F1-04 Invitation](e-f01-04-invitation.md)
