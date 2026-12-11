🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
💸 [F22 Unified platform cost management](../README.md) › 📏 [Business rules](README.md) ›
📏 BR-F22-09 Hosted: quota, then units

# 📏 BR-F22-09 Hosted: quota, then units

**Status:** ✅ specified

## Statement

The hosted edition has one offer ([E-F20-12 Hosted
offer](../../f20-hosted-support-assistant/data/e-f20-12-support-plan.md)), and its version in force includes a monthly
quota of each metered usage: AI tokens, connector calls, scraped pages and the GB of files stored. Usage beyond a quota
is billed per unit at the published price list excluding VAT. The GB of files are billed per GB and month: the amount of
GB included, then each GB beyond it at the published price of a GB for a month. The owner is warned at 80 % and at 100 %
of each quota. **No file is ever refused or deleted because a storage quota is reached**: the company keeps working and
the extra GB are billed ([D599](../../../06-decisions/foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md),
points 1 and 3, [D597](../../../06-decisions/technical/d597-files-in-the-company-s-s3-bucket.md)).

## Why

See [D399](../../../06-decisions/f22-unified-cost-management/d399-hosted-usage-billing.md), read as "the hosted offer"
([D599](../../../06-decisions/foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md)), and
[D374](../../../06-decisions/vision/d374-revenue-and-pricing.md): one price, one quota, then billed per unit. A customer
who stored more than its quota must never lose a document or be blocked from adding one.

## Examples

| Case | Result |
|---|---|
| 120 % of the AI quota | 20 % billed per unit |
| Storage at 80 % of the included GB | the owner is warned once that month, nothing else changes |
| Storage at 100 % of the included GB | the owner is warned again, files are still accepted |
| 12 GB stored in a month with 10 GB included | 2 GB billed at the published price of a GB for a month |
| A new version of the offer with a bigger quota | applies from its start date, after its 30 days of notice (BR-F20-24) |
| An upload that would pass the quota | accepted: never refused for that reason |

## Applies to

Every F22 use case concerned.

## Exceptions

Companies that bring their own provider keys pay those providers directly and use no hosted quota of AI, connectors or
scraping (BR-F22-10). The storage quota has no own-key mode: the files are in the company's bucket of the hosted
edition. A self-hosted company has no hosted quota and no storage billing.

## Configurable

The offer's versions and the price list, by the publisher
([UC-F20-33](../../f20-hosted-support-assistant/use-cases/04-govern-the-assistant/uc-f20-33-publish-a-new-version-of-the-hosted-offer.md)).

## Open questions

None.

---

⬅️ [BR-F22-08 Estimate before a large run](br-f22-08-estimate-before-a-run.md) · ⬆️ [Up](README.md) ·
➡️ [BR-F22-10 Own keys: billed by the provider](br-f22-10-own-keys-billed-by-the-provider.md)
