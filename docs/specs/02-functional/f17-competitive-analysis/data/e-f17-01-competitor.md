🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🔭 [F17 Competitive analysis](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F17-01 Competitor

# 🗃️ E-F17-01 Competitor

**Status:** ✅ specified

## Purpose

A company the customer follows.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| name, identifiers, website | records | yes | BR-F17-02 | - | Rival SA, 552 100 554, rival.example | no | yes |
| followed signals | list | yes | - | all | prices, jobs | no | no |

## Relations

Its table is [`competition.competitor`](../../../03-technical/data-model/tables/competition.md#competitioncompetitor).

- **Refers to:** [E-F2-01 Custom field](../../f02-no-code-configuration/data/e-f02-01-custom-field.md) (optional)
- **Referred to by:** [E-F17-21 Ad record](e-f17-21-ad-record.md), [E-F17-13 Alert](e-f17-13-alert.md),
  [E-F17-10 Analysis](e-f17-10-analysis.md), [E-F17-11 Battle card](e-f17-11-battle-card.md),
  [E-F17-20 Call topic signal](e-f17-20-call-topic-signal.md), [E-F17-02 Company fact](e-f17-02-company-fact.md),
  [E-F17-06 IP filing](e-f17-06-ip-filing.md), [E-F17-04 Job signal](e-f17-04-job-signal.md),
  [E-F17-23 Keyword](e-f17-23-keyword.md), [E-F17-14 Market estimate](e-f17-14-market-estimate.md),
  [E-F17-08 Mention](e-f17-08-mention.md), [E-F17-03 Price point](e-f17-03-price-point.md) and 5 others, shown on the
  [interactive page](../../../03-technical/data-model/data-model.html)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : UC-F17-01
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

- [UC-F17-01](../use-cases/01-set-up-and-profiles/uc-f17-01-list-competitors.md)
- [UC-F17-02](../use-cases/01-set-up-and-profiles/uc-f17-02-build-a-profile-from-registers-and-filings.md)
- [UC-F17-20](../use-cases/03-analyse-and-arm-sales/uc-f17-20-ask-the-assistant-about-a-competitor.md)

## Open questions

None.

---

⬆️ [Up](README.md) · ➡️ [E-F17-02 Company fact](e-f17-02-company-fact.md)
