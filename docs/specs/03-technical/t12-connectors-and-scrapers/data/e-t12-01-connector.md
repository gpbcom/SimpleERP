🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) ›
🕸️ [T12 Connectors and scrapers](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-T12-01 Connector

# 🗃️ E-T12-01 Connector

**Status:** ✅ specified

## Purpose

A connection to one outside system (REQ-T12-01, REQ-T12-04).

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| name | text | yes | unique | - | Zendesk | no | no |
| category | catalogue category (I-T12-01) | yes | - | - | CRM | no | no |
| kind | API, browser, scraper, mail, voice, file | yes | - | - | API | no | no |
| actions | list of action contracts | yes | REQ-T12-04 | - | read ticket, reply, tag | no | no |
| origin | shipped, plugin, generated | yes | - | - | generated | no | no |
| version | text | yes | - | - | 3 | no | no |
| health | ok, degraded, failing, paused | yes | - | ok | ok | no | no |

## Relations

Its table is [`connectors.connector`](../../data-model/tables/connectors.md#connectorsconnector).

- **Refers to:**
  [E-F24-11 Connector category](../../../02-functional/f24-integrations-hub/data/e-f24-11-connector-category.md)
- **Referred to by:**
  [E-F22-06 Cost budget](../../../02-functional/f22-unified-cost-management/data/e-f22-06-cost-budget.md),
  [E-F24-15 Connector catalogue review](../../../02-functional/f24-integrations-hub/data/e-f24-15-connector-catalogue-review.md),
  [E-F24-10 Connector incident](../../../02-functional/f24-integrations-hub/data/e-f24-10-connector-incident.md),
  [E-F24-16 Connector request](../../../02-functional/f24-integrations-hub/data/e-f24-16-connector-request.md),
  [E-T12-02 Credential](e-t12-02-credential.md), [E-T12-03 Generated connector](e-t12-03-generated-connector.md),
  [E-F24-12 Integration icon](../../../02-functional/f24-integrations-hub/data/e-f24-12-integration-icon.md),
  [E-F24-02 Tool connection](../../../02-functional/f24-integrations-hub/data/e-f24-02-tool-connection.md),
  [E-SC02-12 Footfall count](../../../08-sectors/sc02-retail/data/e-sc02-12-footfall-count.md),
  [E-F11-13 Channel listing](../../../02-functional/f11-online-shop/data/e-f11-13-channel-listing.md)

The same item as [E-F24-01 Connector](../../../02-functional/f24-integrations-hub/data/e-f24-01-connector.md)
([D516](../../../06-decisions/foundations/d516-naming-rules-and-the-seven-classes-of-names.md), rule 4).

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> New : REQ-T12-04
  New --> Available : REQ-T12-01
```

## Indexes and search

By company and name.

## Retention

Runs 13 months; credentials until revoked, then destroyed.

## Audit

Every change and every use.

## Import and export

Never the secrets.

## Used by

- [F16 Customer support agents](../../../02-functional/f16-customer-support-agents/README.md)
- [T12 requirements](../requirements/README.md)

## Open questions

None.

---

⬆️ [Up](README.md) · ➡️ [E-T12-02 Credential](e-t12-02-credential.md)
