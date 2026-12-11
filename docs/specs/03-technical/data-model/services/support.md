🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [Tables by service](README.md) › 🎧 Support

# 🎧 Support

**Status:** ✅ specified

Tickets, knowledge and service levels. Schema `support`. How to read the columns:
[Tables by service](README.md#how-to-read-a-page).

## Entities

| Entity | Table | Kind | Database | Part of | Refers to | Note |
|---|---|---|---|---|---|---|
| [E-F16-01 Customer request](../../../02-functional/f16-customer-support-agents/data/e-f16-01-customer-request.md) | `customer_request` | record | company | - | `sales.customer`, `intent`, `service_level_policy`, `queue`, `outreach` | Not [E-F20-01](../../../02-functional/f20-hosted-support-assistant/data/e-f20-01-support-request.md), the support of SimpleERP itself |
| [E-F16-02 Intent](../../../02-functional/f16-customer-support-agents/data/e-f16-02-intent.md) | `intent` | setting | company | - | - | Procedure is versioned text. Accuracy is derived |
| [E-F16-03 Resolution review](../../../02-functional/f16-customer-support-agents/data/e-f16-03-resolution-review.md) | `resolution_review` | line | company | `customer_request` | - | - |
| [E-F16-04 Helpdesk connection](../../../02-functional/f16-customer-support-agents/data/e-f16-04-helpdesk-connection.md) | `helpdesk_connection` | setting | company | - | - | Credential is a vault handle. Close to [E-F24-02](../../../02-functional/f24-integrations-hub/data/e-f24-02-tool-connection.md) Tool connection, kept apart |
| [E-F16-05 Service-level policy](../../../02-functional/f16-customer-support-agents/data/e-f16-05-service-level-policy.md) | `service_level_policy` | setting | company | - | - | - |
| [E-F16-06 Queue](../../../02-functional/f16-customer-support-agents/data/e-f16-06-queue.md) | `queue` | setting | company | - | `identity.user_account` | Members are a join table |
| [E-F16-07 Macro](../../../02-functional/f16-customer-support-agents/data/e-f16-07-macro.md) | `macro` | record | company | - | `intent`, `identity.user_account` | Absorbs [E-F16-17](../../../02-functional/f16-customer-support-agents/data/e-f16-17-canned-reply.md) Canned reply. Intents are a join table |
| [E-F16-08 Satisfaction rating](../../../02-functional/f16-customer-support-agents/data/e-f16-08-satisfaction-rating.md) | `satisfaction_rating` | line | company | `customer_request` | - | - |
| [E-F16-09 Help-centre article](../../../02-functional/f16-customer-support-agents/data/e-f16-09-help-centre-article.md) | `help_article` | record | company | - | `intent` | Intents explained are a join table |
| [E-F16-10 Intent candidate](../../../02-functional/f16-customer-support-agents/data/e-f16-10-intent-candidate.md) | `intent_candidate` | record | company | - | `intent` | Intent is set once it becomes one |
| [E-F16-11 Fraud signal](../../../02-functional/f16-customer-support-agents/data/e-f16-11-fraud-signal.md) | `fraud_signal` | line | company | `customer_request` | - | Decision written when reviewed |
| [E-F16-12 Work request](../../../02-functional/f16-customer-support-agents/data/e-f16-12-work-request.md) | `work_request` | record | company | - | `sales.customer`, `config.request_type`, `maps.geocoded_place`, `customer_request`, `hr.employee` | Customer request turns into work requests. Employees assigned are a join table |
| [E-F16-13 Forum post](../../../02-functional/f16-customer-support-agents/data/e-f16-13-forum-post.md) | `forum_post` | record | company | - | `forum_post`, `help_article`, `identity.portal_account` | Self-reference is the parent post. Author is a portal account or staff |
| [E-F16-14 Chat session](../../../02-functional/f16-customer-support-agents/data/e-f16-14-chat-session.md) | `chat_session` | record | company | - | `sales.customer`, `customer_request` | Customer may be anonymous |
| [E-F16-15 Outreach](../../../02-functional/f16-customer-support-agents/data/e-f16-15-outreach.md) | `outreach` | document | company | - | `sales.customer` | Customers reached are a join table. Requests it triggers point to it |
| [E-F16-16 Support contract](../../../02-functional/f16-customer-support-agents/data/e-f16-16-support-contract.md) | `support_contract` | record | company | - | `sales.customer`, `sales.invoice` | Timesheet lines point to it |
| [E-F16-17 Canned reply](../../../02-functional/f16-customer-support-agents/data/e-f16-17-canned-reply.md) | `support.macro` | same | company | - | - | Merged into Macro by the page |

---

⬅️ [Plugin store](store.md) · ⬆️ [Up](README.md) · ➡️ [Support assistant](support-assistant.md)
