🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🛟 [F20 Hosted support assistant (hosted edition)](../README.md) › 📏 [Business rules](README.md) ›
📏 BR-F20-24 A new version of the offer applies after its notice

# 📏 BR-F20-24 A new version of the offer applies after its notice

**Status:** ✅ specified

## Statement

A new version of the hosted offer (its price, its included quotas, its support times or its promises) applies to a
customer only from the date it starts, and that date is at least 30 days after the day the publisher publishes it. On
that day the owner and the administrators of every hosted company are told, with what changes. The version in force
is never changed: a correction is a new version with its own notice. A change in the customer's favour (a lower price or
a bigger quota) may start at once.

## Why

A customer who pays a monthly fee must be able to plan around a price or a quota that changes, or leave before it
applies ([D599](../../../06-decisions/foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md), point 1;
[D374](../../../06-decisions/vision/d374-revenue-and-pricing.md)). No page of the specifications gave a notice for the
hosted offer, so 30 days is an assumption (TKT-8), the same order as the 30 days of the other notices of the hosted
edition; the owner can change it in the publisher's settings.

## Examples

| Case | Result |
|---|---|
| Version 4 published on 2026-12-15 to start on 2027-01-15 | passes: 31 days |
| Version 4 published on 2026-12-15 to start on 2026-12-30 | fails: refused, 15 days |
| Version 4 with a bigger storage quota, starting the day it is published | passes: in the customer's favour |
| A typo in the price of version 3, already in force | fails: version 3 is never changed, version 4 corrects it with its notice |
| An invoice of January 2027 | shows the version in force on the day the usage was made |

## Applies to

- [UC-F20-33 Publish a new version of the hosted
  offer](../use-cases/04-govern-the-assistant/uc-f20-33-publish-a-new-version-of-the-hosted-offer.md)
- [UC-F20-19 See the hosted offer and its
  times](../use-cases/04-govern-the-assistant/uc-f20-19-choose-a-support-plan-and-see-its-times.md)
- [E-F20-12 Hosted offer](../data/e-f20-12-support-plan.md)
- [BR-F22-09 Hosted: quota, then
  units](../../f22-unified-cost-management/business-rules/br-f22-09-hosted-quota-then-units.md)

## Exceptions

A change of VAT or of a published provider price that the law or the provider imposes follows its own rule: the price
list of [E-F22-03](../../f22-unified-cost-management/data/e-f22-03-provider-price-list.md) is not a version of the
offer.

## Configurable

The 30 days, by the publisher.

## Open questions

None. The 30 days are an assumption, listed in the report of the interview of 2026-12-10.

---

⬅️ [BR-F20-23 Service times are the same in every supported language](br-f20-23-service-times-are-the-same-in-every-supported-language.md) ·
⬆️ [Up](README.md)
