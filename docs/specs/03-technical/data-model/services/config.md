🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [Tables by service](README.md) › 🧩 Configuration

# 🧩 Configuration

**Status:** ✅ specified

Custom fields, record types, forms, workflows and translations. Schema `config`. How to read the columns:
[Tables by service](README.md#how-to-read-a-page).

## Entities

| Entity | Table | Kind | Database | Part of | Refers to | Note |
|---|---|---|---|---|---|---|
| [E-F2-01 Custom field](../../../02-functional/f02-no-code-configuration/data/e-f02-01-custom-field.md) | `custom_field` | line | company | `record_type` | - | Page says it belongs to one record type |
| [E-F2-02 Status and transition](../../../02-functional/f02-no-code-configuration/data/e-f02-02-status-and-transition.md) | `record_status` | line | company | `record_type` | - | Transitions are child rows |
| [E-F2-03 Form layout](../../../02-functional/f02-no-code-configuration/data/e-f02-03-form-layout.md) | `form_layout` | line | company | `record_type` | `identity.role` | One default per record type, one per role at most |
| [E-F2-04 List view](../../../02-functional/f02-no-code-configuration/data/e-f02-04-list-view.md) | `list_view` | record | company | - | `record_type` | Personal views have their own owner, so not a line |
| [E-F2-05 Record type](../../../02-functional/f02-no-code-configuration/data/e-f02-05-record-type.md) | `record_type` | record | company | - | - | - |
| [E-F2-06 Document template](../../../02-functional/f02-no-code-configuration/data/e-f02-06-document-template.md) | `document_template` | record | company | - | - | - |
| [E-F2-07 Email template](../../../02-functional/f02-no-code-configuration/data/e-f02-07-email-template.md) | `email_template` | record | company | - | - | - |
| [E-F2-08 Automation rule](../../../02-functional/f02-no-code-configuration/data/e-f02-08-automation-rule.md) | `automation_rule` | record | company | - | - | - |
| [E-F2-09 Workflow](../../../02-functional/f02-no-code-configuration/data/e-f02-09-workflow.md) | `workflow` | record | company | - | - | - |
| [E-F2-10 Configuration version](../../../02-functional/f02-no-code-configuration/data/e-f02-10-configuration-version.md) | `configuration_version` | entry | company | - | - | Every version is kept, only the superseded flag changes |
| [E-F2-11 Configuration pack](../../../02-functional/f02-no-code-configuration/data/e-f02-11-configuration-pack.md) | `configuration_pack` | record | company | - | - | Sector packs are packs |
| [E-F2-12 Spreadsheet](../../../02-functional/f02-no-code-configuration/data/e-f02-12-spreadsheet.md) | `spreadsheet` | record | company | - | - | - |
| [E-F2-13 Document](../../../02-functional/f02-no-code-configuration/data/e-f02-13-document.md) | `stored_document` | record | company | - | `document_folder`, `identity.user_account` | The file is in the company's bucket (`s3_url`, size, hash), the row holds folder, tags, state, scan result and deleted at: the bin is this row with `deleted_at` filled, not a table |
| [E-F2-14 Signature request](../../../02-functional/f02-no-code-configuration/data/e-f02-14-signature-request.md) | `signature_request` | document | company | - | `stored_document` | - |
| [E-F2-16 Visual view](../../../02-functional/f02-no-code-configuration/data/e-f02-16-visual-view.md) | `visual_view` | record | company | - | `record_type` | - |
| [E-F2-17 Bookable resource setting](../../../02-functional/f02-no-code-configuration/data/e-f02-17-bookable-resource-setting.md) | `bookable_resource_setting` | setting | company | - | `record_type` | - |
| [E-F2-18 Resource booking](../../../02-functional/f02-no-code-configuration/data/e-f02-18-resource-booking.md) | `resource_booking` | record | company | - | `bookable_resource_setting`, `identity.user_account` | Resources are records of a bookable type |
| [E-F2-19 Portal exposure](../../../02-functional/f02-no-code-configuration/data/e-f02-19-portal-exposure.md) | `portal_exposure` | setting | company | - | `record_type` | - |
| [E-F2-20 Offline form setting](../../../02-functional/f02-no-code-configuration/data/e-f02-20-offline-form-setting.md) | `offline_form_setting` | setting | company | - | `record_type` | - |
| [E-F2-21 Test case](../../../02-functional/f02-no-code-configuration/data/e-f02-21-test-case.md) | `test_case` | record | company | - | `automation_rule`, `workflow` | Two columns, exactly one filled |
| [E-F2-22 Field rule](../../../02-functional/f02-no-code-configuration/data/e-f02-22-field-rule.md) | `field_rule` | setting | company | - | `custom_field` | Core fields are polymorphic |
| [E-F2-23 Translation](../../../02-functional/f02-no-code-configuration/data/e-f02-23-translation.md) | `config.translation_entry` | same | company | - | - | Custom label in one language: same as translation entry |
| [E-F2-24 Approval chain](../../../02-functional/f02-no-code-configuration/data/e-f02-24-approval-chain.md) | `approval_chain` | setting | company | - | `record_type` | - |
| [E-F2-25 Request type](../../../02-functional/f02-no-code-configuration/data/e-f02-25-request-type.md) | `request_type` | record | company | - | `record_type`, `hr.qualification_type` | Work requests ([E-F16-12](../../../02-functional/f16-customer-support-agents/data/e-f16-12-work-request.md)) point to it |
| [E-F2-26 Configuration draft](../../../02-functional/f02-no-code-configuration/data/e-f02-26-configuration-draft.md) | `configuration_draft` | record | company | - | `configuration_version` | - |
| [E-F2-27 Legal mention](../../../02-functional/f02-no-code-configuration/data/e-f02-27-legal-mention.md) | `legal_mention` | reference | installation | - | `legal.country_rule` | Wording and values come from the country pack, locked |
| [E-F2-28 Offline change queue](../../../02-functional/f02-no-code-configuration/data/e-f02-28-offline-change-queue.md) | `offline_change_queue` | record | company | - | `identity.user_account`, `offline_form_setting` | Changes are child rows |
| [E-F2-29 Workflow template](../../../02-functional/f02-no-code-configuration/data/e-f02-29-workflow-template.md) | `workflow_template` | record | company | - | - | Same fields as a workflow; a template, not a workflow |
| [E-F2-30 Script step](../../../02-functional/f02-no-code-configuration/data/e-f02-30-script-step.md) | `script_step` | record | company | - | `workflow`, `automation_rule` | Two columns, exactly one filled |
| [E-F2-31 Bulk operation](../../../02-functional/f02-no-code-configuration/data/e-f02-31-bulk-operation.md) | `bulk_operation` | record | company | - | `record_type` | Old values are child rows |
| [E-F2-32 Scheduled trigger](../../../02-functional/f02-no-code-configuration/data/e-f02-32-scheduled-trigger.md) | `scheduled_trigger` | line | company | `automation_rule` | - | - |
| [E-F2-33 Translation entry](../../../02-functional/f02-no-code-configuration/data/e-f02-33-translation-entry.md) | `translation_entry` | record | company | - | `configuration_pack` | Owns the table over [E-T10-01](../../t10-translations-and-notifications/data/e-t10-01-translation-string.md) and [E-F2-23](../../../02-functional/f02-no-code-configuration/data/e-f02-23-translation.md) (fuller fields) |
| [E-F2-34 Cleaning rule](../../../02-functional/f02-no-code-configuration/data/e-f02-34-cleaning-rule.md) | `cleaning_rule` | record | company | - | `record_type` | - |
| [E-F2-35 Document folder](../../../02-functional/f02-no-code-configuration/data/e-f02-35-document-folder.md) | `document_folder` | record | company | - | `document_folder` | Parent is a self reference; access rights are child rows `document_folder_access` |
| [E-F2-36 File setting](../../../02-functional/f02-no-code-configuration/data/e-f02-36-file-setting.md) | `file_setting` | setting | company | - | - | One per company: the size limits and the virus scan |
| [E-T10-01 Translation string](../../t10-translations-and-notifications/data/e-t10-01-translation-string.md) | `config.translation_entry` | same | company | - | - | Same translated text per language |

---

⬅️ [Competition](competition.md) · ⬆️ [Up](README.md) · ➡️ [Connectors](connectors.md)
