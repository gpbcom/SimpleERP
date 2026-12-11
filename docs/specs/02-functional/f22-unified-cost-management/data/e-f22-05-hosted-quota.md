🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
💸 [F22 Unified platform cost management](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F22-05 Hosted quota

# 🗃️ E-F22-05 Hosted quota

**Status:** ✅ specified

## Purpose

One company's allowance of one metered usage for one month in the hosted edition: how much the version of the hosted
offer in force includes, how much is used, and where it stands. The metered usages are the AI tokens, the connector
calls, the scraped pages and the GB of files stored
([D599](../../../06-decisions/foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md), points 1 and 3).

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| company | link to [E-F1-01 Company](../../f01-administration/data/e-f01-01-company.md) | yes | a hosted company | - | Acme | no | no |
| month | month | yes | one row per company, kind and month | the current month | 2026-11 | no | no |
| offer version | link to [E-F20-12 Hosted offer](../../f20-hosted-support-assistant/data/e-f20-12-support-plan.md) | yes | the version in force on the first day of the month | - | 3 | no | no |
| kind | choice: AI tokens, connector calls, scraped pages, storage in GB | yes | BR-F22-09 | - | AI tokens | no | no |
| included units | whole number | yes | copied from the offer version, 0 or more | - | 2 000 000 | no | no |
| used units | number | yes | 0 or more; for storage, the average of the month's daily readings in GB, with one decimal | 0 | 1 400 000 | no | no |
| level | choice: within, warned at 80 %, reached at 100 % | yes | follows used against included, see Lifecycle | within | within | no | no |
| units billed | number | yes | used minus included, 0 when within; for storage, GB beyond the included amount | 0 | 0 | no | no |
| unit price | amount in EUR excluding VAT | yes | the published price list on the first day of the month | - | the published price | no | no |

## Relations

Its table is [`billing.hosted_quota`](../../../03-technical/data-model/tables/billing.md#billinghosted_quota).

```mermaid
erDiagram
  COMPANY ||--o{ HOSTED_QUOTA : has
  HOSTED_OFFER ||--o{ HOSTED_QUOTA : "sets the included units of"
  HOSTED_QUOTA ||--o{ USAGE_INVOICE : "units billed on"
```

- [E-F22-02 Metered call record](e-f22-02-metered-call-record.md): the calls that add up to the used units of AI,
  connector and scraping.
- [E-F22-13 Usage invoice](e-f22-13-usage-invoice.md): bills the units beyond the quota, and the extra GB.
- A reading of storage is not a call: the daily size of the company's bucket is read from the object storage
  ([D597](../../../06-decisions/technical/d597-files-in-the-company-s-s3-bucket.md)) and added to the month.

## Lifecycle

Each row has one record state, Active, for its month. Its level moves with the usage.

```mermaid
stateDiagram-v2
  [*] --> Active : the month starts, BR-F22-09
  state Active {
    [*] --> Within
    Within --> Warned : 80 % of the included units is used, the owner is warned (UC-F22-15)
    Warned --> Reached : 100 % is used, the owner is warned again (UC-F22-15)
    Within --> Reached : a single run passes 100 % at once (UC-F22-15)
  }
  Active --> [*] : the month closes and the units beyond are billed, UC-F22-15
```

A storage quota that is reached refuses and deletes nothing: the level only changes the warning and the units billed.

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

- [UC-F22-05](../use-cases/01-see-and-set-up/uc-f22-05-bring-own-keys-or-use-the-hosted-quota.md)
- [UC-F20-33 Publish a new version of the hosted
  offer](../../f20-hosted-support-assistant/use-cases/04-govern-the-assistant/uc-f20-33-publish-a-new-version-of-the-hosted-offer.md)
- [UC-F22-15](../use-cases/05-billing/uc-f22-15-see-the-hosted-quota-and-units-billed.md)

## Open questions

None.

---

⬅️ [E-F22-04 Paid provider](e-f22-04-paid-provider.md) · ⬆️ [Up](README.md) ·
➡️ [E-F22-06 Cost budget](e-f22-06-cost-budget.md)
