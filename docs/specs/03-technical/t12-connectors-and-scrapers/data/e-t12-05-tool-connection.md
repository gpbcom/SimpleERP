🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) ›
🕸️ [T12 Connectors and scrapers](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-T12-05 Tool connection

# 🗃️ E-T12-05 Tool connection

**Status:** ✅ specified

## Purpose

A company's connection to a tool.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| company, connector, credentials name, state | records | yes | REQ-T12-08 | - | Acme, HubSpot, acme_hubspot, active | no | no |

The main fields only; the rest is generated from the code (D406).

## Relations

Its table is [`integrations.tool_connection`](../../data-model/tables/integrations.md#integrationstool_connection).

- **Refers to:** [E-T12-01 Connector](e-t12-01-connector.md), [E-T12-02 Credential](e-t12-02-credential.md) (optional),
  [E-F1-03 User](../../../02-functional/f01-administration/data/e-f01-03-user.md) (optional)
- **Referred to by:**
  [E-F1-22 Record of processing activities](../../../02-functional/f01-administration/data/e-f01-22-record-of-processing-activities.md),
  [E-F22-20 SaaS subscription](../../../02-functional/f22-unified-cost-management/data/e-f22-20-saas-subscription.md),
  [E-F24-17 Connector draft](../../../02-functional/f24-integrations-hub/data/e-f24-17-connector-draft.md),
  [E-T12-06 Sync state](e-t12-06-sync-state.md),
  [E-F24-13 Webhook subscription](../../../02-functional/f24-integrations-hub/data/e-f24-13-webhook-subscription.md),
  [E-F9-46 Outreach sequence](../../../02-functional/f09-hr-and-projects/data/e-f09-46-outreach-sequence.md),
  [E-F9-44 Sourcing search](../../../02-functional/f09-hr-and-projects/data/e-f09-44-sourcing-search.md),
  [E-F24-14 E-invoicing registration](../../../02-functional/f24-integrations-hub/data/e-f24-14-e-invoicing-registration.md),
  [E-F24-19 Firm sync](../../../02-functional/f24-integrations-hub/data/e-f24-19-firm-sync.md),
  [E-F24-03 Suite component](../../../02-functional/f24-integrations-hub/data/e-f24-03-suite-component.md),
  [E-F24-06 Sync job](../../../02-functional/f24-integrations-hub/data/e-f24-06-sync-job.md),
  [E-F13-30 Payroll handover](../../../02-functional/f13-payroll/data/e-f13-30-payroll-handover.md) and 3 others, shown
  on the [interactive page](../../data-model/data-model.html)

The same item as
[E-F24-02 Tool connection](../../../02-functional/f24-integrations-hub/data/e-f24-02-tool-connection.md)
([D516](../../../06-decisions/foundations/d516-naming-rules-and-the-seven-classes-of-names.md), rule 4).

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : REQ-T12-08
```

## Indexes and search

By company and id.

## Retention

Kept for the period of its kind of record in the country pack (D293), or else its kind's default in the
[retention schedule](../../../05-non-functional/data-retention.md).

## Audit

Every change (T3).

## Import and export

With the company's export (T1).

## Used by

- [T12 requirements](../requirements/README.md)

## Open questions

None.

---

⬅️ [E-T12-04 Connector run](e-t12-04-connector-run.md) · ⬆️ [Up](README.md) ·
➡️ [E-T12-06 Sync state](e-t12-06-sync-state.md)
