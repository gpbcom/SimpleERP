🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 💻 [SC14 IT and software](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC14-16 Tracked feature

# 🗃️ E-SC14-16 Tracked feature

**Status:** ✅ specified

## Purpose

A feature or issue from the development tool.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| tool, key, title | records | yes | BR-SC14-14 | - | GitHub, #412, CSV export | no | no |
| requests, state | links, state | yes | - | - | 7, in progress | no | no |

## Relations

Its table is [`sc14.tracked_feature`](../../../03-technical/data-model/tables/sc14.md#sc14tracked_feature).

- **Refers to:**
  [E-F24-02 Tool connection](../../../02-functional/f24-integrations-hub/data/e-f24-02-tool-connection.md),
  [E-F16-01 Customer request](../../../02-functional/f16-customer-support-agents/data/e-f16-01-customer-request.md)
  (optional)
- **Lists it holds:** request
- **Referred to by:** [E-SC14-08 Software release note](e-sc14-08-software-release-note.md)

## Lifecycle

```mermaid
stateDiagram-v2
  state "In progress" as InProgress
  [*] --> InProgress : BR-SC14-14
```

The state is the one the outside tool gives, kept as its text.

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

- [UC-SC14-20](../use-cases/06-portal-and-metrics/uc-sc14-20-ask-the-assistant.md)
- [UC-SC14-21](../use-cases/04-product-delivery/uc-sc14-21-follow-features-and-products-in-the-development-tool.md)

## Open questions

None.

---

⬅️ [E-SC14-15 Partner deal](e-sc14-15-partner-deal.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC14-17 Leased device](e-sc14-17-leased-device.md)
