🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🏛️ [T11 Legal corpora](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-T11-02 Country rule

# 🗃️ E-T11-02 Country rule

**Status:** ✅ specified

## Purpose

A value with its validity dates.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| rule, value, valid from, valid to | records | yes | REQ-T11-02 | - | vat-rates, 20 %, 2014-01-01, - | no | no |

The main fields only; the rest is generated from the code (D406).

## Relations

Its table is [`legal.country_rule`](../../data-model/tables/legal.md#legalcountry_rule).

- **Refers to:** [E-T11-01 Country pack](e-t11-01-country-pack.md) (optional)
- **Lists it holds:** value
- **Referred to by:**
  [E-F2-27 Legal mention](../../../02-functional/f02-no-code-configuration/data/e-f02-27-legal-mention.md),
  [E-F9-30 Qualification type](../../../02-functional/f09-hr-and-projects/data/e-f09-30-qualification-type.md),
  [E-F15-05 Compliance duty](../../../02-functional/f15-legal-assistant/data/e-f15-05-compliance-duty.md),
  [E-F15-12 Legal source](../../../02-functional/f15-legal-assistant/data/e-f15-12-legal-source.md),
  [E-F15-02 Legal warning](../../../02-functional/f15-legal-assistant/data/e-f15-02-legal-warning.md),
  [E-T11-04 Rule flag](e-t11-04-rule-flag.md),
  [E-F15-11 Warning trigger](../../../02-functional/f15-legal-assistant/data/e-f15-11-warning-trigger.md),
  [E-F21-11 Legal check item](../../../02-functional/f21-onboarding-and-modules/data/e-f21-11-legal-check-item.md),
  [E-F13-23 Agreement family](../../../02-functional/f13-payroll/data/e-f13-23-agreement-family.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : REQ-T11-02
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

⬅️ [E-T11-01 Country pack](e-t11-01-country-pack.md) · ⬆️ [Up](README.md) ·
➡️ [E-T11-03 Article version](e-t11-03-article-version.md)
