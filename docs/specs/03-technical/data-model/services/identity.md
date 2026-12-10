🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [Tables by service](README.md) › 🔐 Identity

# 🔐 Identity

**Status:** ✅ specified

Users, roles, sign-in and sessions. Schema `identity`. How to read the columns:
[Tables by service](README.md#how-to-read-a-page).

## Entities

| Entity | Table | Kind | Database | Part of | Refers to | Note |
|---|---|---|---|---|---|---|
| [E-F1-03 User](../../../02-functional/f01-administration/data/e-f01-03-user.md) | `user_account` | record | company | - | `role`, `platform.company_site`, `hr.employee` | Owns the table over [E-T02-01](../../t02-identity-and-access/data/e-t02-01-user-account.md) (sign-in subject, fuller fields); roles and factors are child rows |
| [E-F1-04 Invitation](../../../02-functional/f01-administration/data/e-f01-04-invitation.md) | `invitation` | record | company | - | `role`, `platform.company_site`, `hr.employee` | [E-F21-06](../../../02-functional/f21-onboarding-and-modules/data/e-f21-06-invitation.md) and [E-SC12-19](../../../08-sectors/sc12-education-and-training/data/e-sc12-19-session-invitation.md) are merged into it by the pages |
| [E-F1-05 Former-employee access](../../../02-functional/f01-administration/data/e-f01-05-former-employee-access.md) | `former_employee_access` | record | company | - | `user_account` | - |
| [E-F1-06 Role](../../../02-functional/f01-administration/data/e-f01-06-role.md) | `role` | record | company | - | - | Owns the table over [E-T02-02](../../t02-identity-and-access/data/e-t02-02-role-and-policy.md); the matrix rows are child rows |
| [E-F1-07 Record rule](../../../02-functional/f01-administration/data/e-f01-07-record-rule.md) | `role_record_rule` | line | company | `role` | - | - |
| [E-F1-10 Single sign-on setting](../../../02-functional/f01-administration/data/e-f01-10-single-sign-on-setting.md) | `single_sign_on_setting` | setting | company | - | `role`, `platform.company_site` | Owns the table over [E-T02-04](../../t02-identity-and-access/data/e-t02-04-federated-identity-provider.md) (group mapping is in [E-F1-14](../../../02-functional/f01-administration/data/e-f01-14-provisioning-setting.md) too) |
| [E-F1-14 Provisioning setting](../../../02-functional/f01-administration/data/e-f01-14-provisioning-setting.md) | `provisioning_setting` | setting | company | - | `role`, `platform.company_site` | Group mappings are child rows |
| [E-F1-15 Bulk invitation batch](../../../02-functional/f01-administration/data/e-f01-15-bulk-invitation-batch.md) | `bulk_invitation_batch` | record | company | - | - | Lines are child rows; each sent line makes an [E-F1-04](../../../02-functional/f01-administration/data/e-f01-04-invitation.md) invitation |
| [E-F1-17 Portal account](../../../02-functional/f01-administration/data/e-f01-17-portal-account.md) | `portal_account` | record | company | - | - | Linked records are polymorphic child rows (customer, supplier, sector types) |
| [E-F1-18 API token](../../../02-functional/f01-administration/data/e-f01-18-api-token.md) | `api_token` | record | company | - | `service_account` | Token of a service account |
| [E-F1-19 Security policy](../../../02-functional/f01-administration/data/e-f01-19-security-policy.md) | `security_policy` | setting | company | - | - | One row per company; per-role rules are child rows |
| [E-F1-23 User session](../../../02-functional/f01-administration/data/e-f01-23-user-session.md) | `user_session` | record | company | - | `user_account` | Pages say last active and state change, so not an entry |
| [E-F1-26 Act-as session](../../../02-functional/f01-administration/data/e-f01-26-act-as-session.md) | `act_as_session` | record | company | - | `user_account` | Administrator and target are both users |
| [E-F21-06 Invitation](../../../02-functional/f21-onboarding-and-modules/data/e-f21-06-invitation.md) | `identity.invitation` | same | company | - | - | Merged into [E-F1-04](../../../02-functional/f01-administration/data/e-f01-04-invitation.md) by the pages |
| [E-T02-01 User account](../../t02-identity-and-access/data/e-t02-01-user-account.md) | `identity.user_account` | same | company | - | - | Same person who signs in; factors are child rows |
| [E-T02-02 Role and policy](../../t02-identity-and-access/data/e-t02-02-role-and-policy.md) | `identity.role` | same | company | - | - | Role and its record rules |
| [E-T02-03 Service account](../../t02-identity-and-access/data/e-t02-03-service-account.md) | `service_account` | record | company | - | `user_account`, `role` | - |
| [E-T02-04 Federated identity provider](../../t02-identity-and-access/data/e-t02-04-federated-identity-provider.md) | `identity.single_sign_on_setting` | same | company | - | - | Outside identity provider is the single sign-on setting |

---

⬅️ [HR](hr.md) · ⬆️ [Up](README.md) · ➡️ [Integrations](integrations.md)
