🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [Tables by service](README.md) › 🔄 Integrations

# 🔄 Integrations

**Status:** ✅ specified

The tools a company connects and what is exchanged. Schema `integrations`. How to read the columns:
[Tables by service](README.md#how-to-read-a-page).

## Entities

| Entity | Table | Kind | Database | Part of | Refers to | Note |
|---|---|---|---|---|---|---|
| [E-F21-08 Connection](../../../02-functional/f21-onboarding-and-modules/data/e-f21-08-connection.md) | `integrations.tool_connection` | same | company | - | - | Merged into [E-F24-02](../../../02-functional/f24-integrations-hub/data/e-f24-02-tool-connection.md) by the pages |
| [E-F24-02 Tool connection](../../../02-functional/f24-integrations-hub/data/e-f24-02-tool-connection.md) | `tool_connection` | record | company | - | `connectors.connector`, `connectors.credential` | Owns the table over [E-T12-05](../../t12-connectors-and-scrapers/data/e-t12-05-tool-connection.md) and [E-F21-08](../../../02-functional/f21-onboarding-and-modules/data/e-f21-08-connection.md) (fuller fields) |
| [E-F24-03 Suite component](../../../02-functional/f24-integrations-hub/data/e-f24-03-suite-component.md) | `suite_component` | record | company | - | `tool_connection` | - |
| [E-F24-04 Linked document](../../../02-functional/f24-integrations-hub/data/e-f24-04-linked-document.md) | `linked_document` | record | company | - | - | Linked ERP record is polymorphic |
| [E-F24-06 Sync job](../../../02-functional/f24-integrations-hub/data/e-f24-06-sync-job.md) | `sync_job` | record | company | - | `tool_connection`, `export_pipeline`, `firm_sync` | - |
| [E-F24-07 Field mapping](../../../02-functional/f24-integrations-hub/data/e-f24-07-field-mapping.md) | `field_mapping` | line | company | `tool_connection` | `connectors.connector_draft` | A connector draft maps fields too |
| [E-F24-08 Sync log entry](../../../02-functional/f24-integrations-hub/data/e-f24-08-sync-log-entry.md) | `sync_log_entry` | entry | company | - | `sync_job` | - |
| [E-F24-14 E-invoicing registration](../../../02-functional/f24-integrations-hub/data/e-f24-14-e-invoicing-registration.md) | `einvoicing_registration` | record | company | - | `tool_connection`, `sales.invoice` | - |
| [E-F24-18 Export pipeline](../../../02-functional/f24-integrations-hub/data/e-f24-18-export-pipeline.md) | `export_pipeline` | record | company | - | `connectors.credential` | Destination is a stored access in the vault |
| [E-F24-19 Firm sync](../../../02-functional/f24-integrations-hub/data/e-f24-19-firm-sync.md) | `firm_sync` | record | company | - | `tool_connection`, `accounting.fiscal_period` | Period masters are child rows |
| [E-T12-05 Tool connection](../../t12-connectors-and-scrapers/data/e-t12-05-tool-connection.md) | `integrations.tool_connection` | same | company | - | - | F24-02 has the fuller fields |

---

⬅️ [Identity](identity.md) · ⬆️ [Up](README.md) · ➡️ [Legal](legal.md)
