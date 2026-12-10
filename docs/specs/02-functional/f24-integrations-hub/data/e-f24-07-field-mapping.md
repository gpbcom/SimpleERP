🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 🔌 [F24 Integrations hub](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-F24-07 Field mapping

# 🗃️ E-F24-07 Field mapping

**Status:** ✅ specified

## Purpose

A field map with owners.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| connection, outside field, ERP field, owner | records | yes | BR-F24-07 | - | HubSpot, phone, contact phone, CRM | no | no |

## Relations

Its table is
[`integrations.field_mapping`](../../../03-technical/data-model/tables/integrations.md#integrationsfield_mapping).

- **Refers to:** [E-F1-03 User](../../f01-administration/data/e-f01-03-user.md),
  [E-F2-05 Record type](../../f02-no-code-configuration/data/e-f02-05-record-type.md) (optional),
  [E-F24-17 Connector draft](e-f24-17-connector-draft.md) (optional)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : BR-F24-07
```

## Indexes and search

By number, date, partner.

## Retention

Kept for the period of its kind of record in the country pack (D293), or else its kind's default in the
[retention schedule](../../../05-non-functional/data-retention.md).

## Audit

Every change.

## Import and export

CSV, FEC where relevant.

## Used by

- [UC-F24-10](../use-cases/03-crm-and-ats/uc-f24-10-sync-a-crm-both-ways.md)
- [UC-F24-11](../use-cases/03-crm-and-ats/uc-f24-11-sync-an-ats-both-ways.md)
- [UC-F24-12](../use-cases/03-crm-and-ats/uc-f24-12-map-fields-and-resolve-conflicts.md)

## Open questions

None.

---

⬅️ [E-F24-06 Sync job](e-f24-06-sync-job.md) · ⬆️ [Up](README.md) ·
➡️ [E-F24-08 Sync log entry](e-f24-08-sync-log-entry.md)
