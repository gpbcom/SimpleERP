🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [Tables by service](README.md) › 🕸️ Connectors

# 🕸️ Connectors

**Status:** ✅ specified

The connectors and their runs. Schema `connectors`. How to read the columns:
[Tables by service](README.md#how-to-read-a-page).

## Entities

| Entity | Table | Kind | Database | Part of | Refers to | Note |
|---|---|---|---|---|---|---|
| [E-F24-01 Connector](../../../02-functional/f24-integrations-hub/data/e-f24-01-connector.md) | `connectors.connector` | same | installation | - | - | Connector itself is the connectors service; [E-T12-01](../../t12-connectors-and-scrapers/data/e-t12-01-connector.md) has the fuller fields |
| [E-F24-09 Connector action](../../../02-functional/f24-integrations-hub/data/e-f24-09-connector-action.md) | `connector_action` | line | installation | `connector` | - | Actions of the connector, exposed as tools ([E-T06-01](../../t06-mcp-and-a2a-gateway/data/e-t06-01-tool.md)) |
| [E-F24-10 Connector incident](../../../02-functional/f24-integrations-hub/data/e-f24-10-connector-incident.md) | `connector_incident` | record | installation | - | `connector` | - |
| [E-F24-11 Connector category](../../../02-functional/f24-integrations-hub/data/e-f24-11-connector-category.md) | `connector_category` | reference | installation | - | - | - |
| [E-F24-12 Integration icon](../../../02-functional/f24-integrations-hub/data/e-f24-12-integration-icon.md) | `integration_icon` | reference | installation | - | `connector` | - |
| [E-F24-15 Connector catalogue review](../../../02-functional/f24-integrations-hub/data/e-f24-15-connector-catalogue-review.md) | `connector_catalogue_review` | record | installation | - | `connector`, `integration_icon` | Changes are child rows |
| [E-F24-16 Connector request](../../../02-functional/f24-integrations-hub/data/e-f24-16-connector-request.md) | `connector_request` | record | company | - | `connectors.connector`, `factory.feature_request` | - |
| [E-F24-17 Connector draft](../../../02-functional/f24-integrations-hub/data/e-f24-17-connector-draft.md) | `connector_draft` | record | company | - | `integrations.tool_connection` | Overlaps [E-T12-03](../../t12-connectors-and-scrapers/data/e-t12-03-generated-connector.md) (factory-generated connector) |
| [E-T12-01 Connector](../../t12-connectors-and-scrapers/data/e-t12-01-connector.md) | `connector` | record | installation | - | `connector_category` | Owns the table over [E-F24-01](../../../02-functional/f24-integrations-hub/data/e-f24-01-connector.md) |
| [E-T12-02 Credential](../../t12-connectors-and-scrapers/data/e-t12-02-credential.md) | `credential` | record | company | - | `connectors.connector` | Metadata only, the secret stays in the vault |
| [E-T12-03 Generated connector](../../t12-connectors-and-scrapers/data/e-t12-03-generated-connector.md) | `generated_connector` | record | company | - | `connectors.connector` | Owns the table over [E-T12-07](../../t12-connectors-and-scrapers/data/e-t12-07-generated-scraper-version.md) |
| [E-T12-04 Connector run](../../t12-connectors-and-scrapers/data/e-t12-04-connector-run.md) | `connector_run` | entry | company | - | `connectors.connector_action` | - |
| [E-T12-06 Sync state](../../t12-connectors-and-scrapers/data/e-t12-06-sync-state.md) | `sync_state` | record | company | - | `integrations.tool_connection` | - |
| [E-T12-07 Generated scraper version](../../t12-connectors-and-scrapers/data/e-t12-07-generated-scraper-version.md) | `connectors.generated_connector` | same | company | - | - | Generated scraper version is the generated connector |

---

⬅️ [Configuration](config.md) · ⬆️ [Up](README.md) · ➡️ [DevOps](devops.md)
