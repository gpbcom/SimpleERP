🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [Tables by service](README.md) › 🛠️ Administration

# 🛠️ Administration

**Status:** ✅ specified

The rules an administrator sets: reviews, retention, sharing. Schema `admin`. How to read the columns:
[Tables by service](README.md#how-to-read-a-page).

## Entities

| Entity | Table | Kind | Database | Part of | Refers to | Note |
|---|---|---|---|---|---|---|
| [E-F1-13 Approval delegation](../../../02-functional/f01-administration/data/e-f01-13-approval-delegation.md) | `approval_delegation` | record | company | - | `identity.user_account` | - |
| [E-F1-16 Access review campaign](../../../02-functional/f01-administration/data/e-f01-16-access-review-campaign.md) | `access_review_campaign` | record | company | - | - | Lines (user, right, reviewer, decision) are child rows |
| [E-F1-22 Record of processing activities](../../../02-functional/f01-administration/data/e-f01-22-record-of-processing-activities.md) | `processing_activity` | record | company | - | `platform.company`, `retention_policy`, `gateway.outside_connection`, `ai.ai_feature_setting` | The GDPR register; recipients are child rows |
| [E-F1-24 Retention policy](../../../02-functional/f01-administration/data/e-f01-24-retention-policy.md) | `retention_policy` | setting | company | - | `config.record_type` | One active policy per record type |
| [E-F1-25 Sharing rule](../../../02-functional/f01-administration/data/e-f01-25-sharing-rule.md) | `sharing_rule` | setting | company | - | `platform.company`, `config.record_type` | Shared-with companies are child rows |

---

⬅️ [Accounting](accounting.md) · ⬆️ [Up](README.md) · ➡️ [AI](ai.md)
