🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [Tables by service](README.md) › 🤖 AI

# 🤖 AI

**Status:** ✅ specified

The AI assistants, their models, prompts and evaluations. Schema `ai`. How to read the columns:
[Tables by service](README.md#how-to-read-a-page).

## Entities

| Entity | Table | Kind | Database | Part of | Refers to | Note |
|---|---|---|---|---|---|---|
| [E-F1-09 AI feature setting](../../../02-functional/f01-administration/data/e-f01-09-ai-feature-setting.md) | `ai_feature_setting` | setting | company | - | - | Owns the table over [E-T07-02](../../t07-ai-providers-and-models/data/e-t07-02-ai-feature-setting.md) (fuller fields); one row per feature |
| [E-F3-01 Conversation](../../../02-functional/f03-assistant/data/e-f03-01-conversation.md) | `conversation` | record | company | - | `conversation_folder`, `identity.user_account`, `conversation` | Self-reference is the copied-from link; shared-with users become a join table |
| [E-F3-02 Assistant answer](../../../02-functional/f03-assistant/data/e-f03-02-assistant-answer.md) | `assistant_answer` | line | company | `conversation` | - | Sources are mixed links to records and documents, so no single reference |
| [E-F3-03 Suggested question](../../../02-functional/f03-assistant/data/e-f03-03-suggested-question.md) | `suggested_question` | setting | company | - | `config.record_type` | - |
| [E-F3-04 Assistant change batch](../../../02-functional/f03-assistant/data/e-f03-04-assistant-change-batch.md) | `change_batch` | document | company | - | `conversation`, `identity.user_account` | Frozen once confirmed. Undone is a later flag; the changes list becomes child rows |
| [E-F3-05 Company writing style](../../../02-functional/f03-assistant/data/e-f03-05-company-writing-style.md) | `writing_style` | setting | company | - | - | One row per company |
| [E-F3-06 Configuration request](../../../02-functional/f03-assistant/data/e-f03-06-configuration-request.md) | `configuration_request` | record | company | - | `config.record_type`, `config.configuration_version` | [E-F2-10](../../../02-functional/f02-no-code-configuration/data/e-f02-10-configuration-version.md) is the configuration change that answered it, as the page words it. Voters are a join table |
| [E-F3-07 Personal connection](../../../02-functional/f03-assistant/data/e-f03-07-personal-connection.md) | `personal_connection` | record | company | - | `identity.user_account` | Tokens are secrets: kept in the vault, the row holds a handle |
| [E-F3-08 Outside call](../../../02-functional/f03-assistant/data/e-f03-08-outside-call.md) | `outside_call` | entry | company | - | `personal_connection`, `gateway.outside_connection`, `conversation` | Connection is a personal connection or a company agent connection. [E-T06-04](../../t06-mcp-and-a2a-gateway/data/e-t06-04-tool-call-record.md) logs gateway calls apart |
| [E-F3-09 Knowledge item](../../../02-functional/f03-assistant/data/e-f03-09-knowledge-item.md) | `knowledge_item` | record | company | - | `knowledge_folder`, `identity.user_account` | Content and index entries are external (T8 vector store and object storage) |
| [E-F3-10 Knowledge folder](../../../02-functional/f03-assistant/data/e-f03-10-knowledge-folder.md) | `knowledge_folder` | record | company | - | `knowledge_folder`, `identity.user_account` | Self-reference is the parent folder; editors become a join table |
| [E-F3-11 Knowledge proposal](../../../02-functional/f03-assistant/data/e-f03-11-knowledge-proposal.md) | `knowledge_proposal` | record | company | - | `knowledge_item`, `knowledge_folder` | About an item (fix) or a folder (new item) |
| [E-F3-12 Conversation folder](../../../02-functional/f03-assistant/data/e-f03-12-conversation-folder.md) | `conversation_folder` | record | company | - | `conversation_folder`, `identity.user_account` | Self-reference is the parent folder |
| [E-F3-13 Queued question](../../../02-functional/f03-assistant/data/e-f03-13-queued-question.md) | `queued_question` | record | company | - | `conversation` | Conversation is set once sent. Context (task or visit) is a mixed link |
| [E-F3-14 Answer feedback](../../../02-functional/f03-assistant/data/e-f03-14-answer-feedback.md) | `answer_feedback` | entry | company | - | `assistant_answer`, `knowledge_item` | Kept as counts after its author link is removed, so not deleted with the answer |
| [E-F3-15 Agent](../../../02-functional/f03-assistant/data/e-f03-15-agent.md) | `agent` | record | company | - | `ai.agent_template` | Page gives few fields. Lifecycle states are named Paid and Paused |
| [E-F3-16 AI field](../../../02-functional/f03-assistant/data/e-f03-16-ai-field.md) | `ai_field` | setting | company | - | `config.record_type` | Page is thin. Probably a kind of custom field ([E-F2-01](../../../02-functional/f02-no-code-configuration/data/e-f02-01-custom-field.md)), not stated |
| [E-F3-17 Evaluation question](../../../02-functional/f03-assistant/data/e-f03-17-evaluation-question.md) | `evaluation_question` | record | company | - | - | Role in ask-as is a role of identity, kept as a code |
| [E-F3-18 Evaluation run](../../../02-functional/f03-assistant/data/e-f03-18-evaluation-run.md) | `evaluation_run` | record | company | - | `ai_feature_setting`, `evaluation_question` | Overlaps [E-T07-04](../../t07-ai-providers-and-models/data/e-t07-04-evaluation-result.md) (feature, set, score, threshold): this page is the fuller one. Override written once |
| [E-F3-19 Injection alert](../../../02-functional/f03-assistant/data/e-f03-19-injection-alert.md) | `injection_alert` | record | company | - | `assistant_answer` | Triaged by a person (new, harmless, confirmed) |
| [E-F3-20 Memory item](../../../02-functional/f03-assistant/data/e-f03-20-memory-item.md) | `memory_item` | record | company | - | `identity.user_account` | - |
| [E-F3-21 Unanswered topic](../../../02-functional/f03-assistant/data/e-f03-21-unanswered-topic.md) | `unanswered_topic` | record | company | - | `knowledge_proposal` | Page says it may lead to a proposal. Counts are derived, the topic and status are kept |
| [E-F3-22 AI assistant request](../../../02-functional/f03-assistant/data/e-f03-22-ai-assistant-request.md) | `assistant_request` | entry | company | - | `conversation`, `assistant_answer`, `change_batch`, `outside_call` | Result is one of three. Repeats the question text of [E-F3-02](../../../02-functional/f03-assistant/data/e-f03-02-assistant-answer.md) |
| [E-F3-24 Agent template](../../../02-functional/f03-assistant/data/e-f03-24-agent-template.md) | `agent_template` | reference | installation | - | - | Shipped by the product. Capability it works on has no entity page |
| [E-F3-25 Add-in connection](../../../02-functional/f03-assistant/data/e-f03-25-add-in-connection.md) | `addin_connection` | record | company | - | `identity.user_account`, `identity.api_token` | - |
| [E-F3-26 Briefing](../../../02-functional/f03-assistant/data/e-f03-26-briefing.md) | `briefing` | document | company | - | `identity.user_account` | Kept 30 days. Items and sections are child rows |
| [E-F3-27 To-do](../../../02-functional/f03-assistant/data/e-f03-27-to-do.md) | `to_do` | record | company | - | `identity.user_account`, `meetings.action_item` | Linked record is a mixed link. [E-F4-04](../../../02-functional/f04-meetings/data/e-f04-04-action-item.md) when it comes from a meeting action |
| [E-T07-01 Model](../../t07-ai-providers-and-models/data/e-t07-01-model.md) | `ai_model` | reference | installation | - | - | - |
| [E-T07-02 AI feature setting](../../t07-ai-providers-and-models/data/e-t07-02-ai-feature-setting.md) | `ai.ai_feature_setting` | same | company | - | - | Same item by D516 |
| [E-T07-03 Prompt template version](../../t07-ai-providers-and-models/data/e-t07-03-prompt-template-version.md) | `prompt_template_version` | reference | installation | - | - | Prompts shipped with the product |
| [E-T07-04 Evaluation result](../../t07-ai-providers-and-models/data/e-t07-04-evaluation-result.md) | `ai.evaluation_run` | same | company | - | - | The run holds the score and the threshold |

---

⬅️ [Administration](admin.md) · ⬆️ [Up](README.md) · ➡️ [Audit](audit.md)
