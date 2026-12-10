🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) ›
🕸️ [T12 Connectors and scrapers](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-T12-02 Credential

# 🗃️ E-T12-02 Credential

**Status:** ✅ specified

## Purpose

The metadata of a secret held in the vault; the secret itself never leaves the vault (REQ-T12-08).

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| handle | text | yes | unique per company | - | zendesk-support | no | no |
| kind | password, API key, OAuth token, TOTP seed, certificate | yes | - | - | OAuth token | no | no |
| last four | text | no | - | - | ...7f2a | no | no |
| connector | connector | yes | - | - | Zendesk | no | no |
| owner | user | yes | - | - | Claire Martin | yes | no |
| rotate by | date | no | - | - | 2027-02-10 | no | no |
| key | customer-managed or platform | yes | - | platform | platform | no | no |

## Relations

Its table is [`connectors.credential`](../../data-model/tables/connectors.md#connectorscredential).

- **Refers to:** [E-T12-01 Connector](e-t12-01-connector.md),
  [E-F1-03 User](../../../02-functional/f01-administration/data/e-f01-03-user.md)
- **Referred to by:**
  [E-F24-18 Export pipeline](../../../02-functional/f24-integrations-hub/data/e-f24-18-export-pipeline.md),
  [E-F24-02 Tool connection](../../../02-functional/f24-integrations-hub/data/e-f24-02-tool-connection.md),
  [E-F11-06 Payment provider](../../../02-functional/f11-online-shop/data/e-f11-06-payment-provider.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : REQ-T12-13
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

## Open questions

None.

---

⬅️ [E-T12-01 Connector](e-t12-01-connector.md) · ⬆️ [Up](README.md) ·
➡️ [E-T12-03 Generated connector](e-t12-03-generated-connector.md)
