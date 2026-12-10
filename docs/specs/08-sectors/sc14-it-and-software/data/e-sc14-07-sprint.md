🏠 [Specs](../../../README.md) › 🏷️ [Sectors](../../README.md) › 💻 [SC14 IT and software](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-SC14-07 Sprint

# 🗃️ E-SC14-07 Sprint

**Status:** ✅ specified

## Purpose

A development sprint.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| project, dates, goal | records | yes | - | - | Portal, W47-48, export | no | no |

## Relations

Its table is [`sc14.sprint`](../../../03-technical/data-model/tables/sc14.md#sc14sprint).

- **Refers to:** [E-F9-18 Project](../../../02-functional/f09-hr-and-projects/data/e-f09-18-project-and-task.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : UC-SC14-07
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

- [UC-SC14-07](../use-cases/04-product-delivery/uc-sc14-07-plan-it-projects-in-sprints-with-time.md)

## Open questions

None.

---

⬅️ [E-SC14-06 Managed asset](e-sc14-06-managed-asset.md) · ⬆️ [Up](README.md) ·
➡️ [E-SC14-08 Software release note](e-sc14-08-software-release-note.md)
