🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🔌 [T4 Plugin runtime](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-T04-01 Module

# 🗃️ E-T04-01 Module

**Status:** ✅ specified

## Purpose

A functional module.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| code, name, depends on | records | yes | REQ-T04-03 | - | F10, Point of sale, F6 F7 | no | no |

The main fields only; the rest is generated from the code (D406).

## Relations

Its table is [`plugins.module`](../../data-model/tables/plugins.md#pluginsmodule).

- **Referred to by:** [E-F25-16 Roadmap item](../../../02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md),
  [E-T06-01 Tool](../../t06-mcp-and-a2a-gateway/data/e-t06-01-tool.md),
  [E-F21-20 Cutover plan](../../../02-functional/f21-onboarding-and-modules/data/e-f21-20-cutover-plan.md),
  [E-F21-05 Module dependency](../../../02-functional/f21-onboarding-and-modules/data/e-f21-05-module-dependency.md),
  [E-SC09-13 Certified module](../../../08-sectors/sc09-health-practices/data/e-sc09-13-certified-module.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : REQ-T04-01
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

- [T4 requirements](../requirements/README.md)

## Open questions

None.

---

⬆️ [Up](README.md) · ➡️ [E-T04-02 Plugin package](e-t04-02-plugin-package.md)
