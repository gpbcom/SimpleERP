🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🏛️ [T11 Legal corpora](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-T11-03 Article version

# 🗃️ E-T11-03 Article version

**Status:** ✅ specified

## Purpose

A law article in force at a date.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| source, article, valid from, text | records | yes | REQ-T11-03 | - | CGI, 278, 2014-01-01, ... | no | no |

The main fields only; the rest is generated from the code (D406).

## Relations

Its table is [`legal.article_version`](../../data-model/tables/legal.md#legalarticle_version).

- **Refers to:** [E-F15-12 Legal source](../../../02-functional/f15-legal-assistant/data/e-f15-12-legal-source.md)
- **Referred to by:**
  [E-F15-05 Compliance duty](../../../02-functional/f15-legal-assistant/data/e-f15-05-compliance-duty.md),
  [E-T11-04 Rule flag](e-t11-04-rule-flag.md),
  [E-F15-04 Standard register entry](../../../02-functional/f15-legal-assistant/data/e-f15-04-standard-register-entry.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Recorded : REQ-T11-03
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

- [T11 requirements](../requirements/README.md)

## Open questions

None.

---

⬅️ [E-T11-02 Country rule](e-t11-02-country-rule.md) · ⬆️ [Up](README.md) ·
➡️ [E-T11-04 Rule flag](e-t11-04-rule-flag.md)
