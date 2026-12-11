🏠 [Specs](../../README.md) › 📜 [Decisions](../README.md) ›
🏭 [Decisions: F19 Feature factory (hosted edition)](README.md) ›
📜 D605 The product's feature replaces the factory plugin

# 📜 D605 The product's feature replaces the factory plugin

**Status:** ✅ decided

## Context

A factory feature joins the open product only through a product request
([D604](../f25-devops-agents/d604-a-customer-need-goes-to-the-product-or-to-the-factory.md),
[BR-F19-24](../../02-functional/f19-feature-factory/business-rules/br-f19-24-a-factory-feature-joins-the-product-only-through-a-product-request.md)).
When it does, hosted customers may still pay 300 EUR a month for the plugin that gave it
([D390](d390-feature-price-and-promotion-credit.md)), and its promoter still earns a credit on what they pay.
[Q21](../../07-questions/q21-a-factory-feature-the-product-takes-up.md) asked what happens then.

## Options

- **A:** the product's feature replaces the plugin; the subscriptions end and the promoter's credit stops.
- **B:** the plugin stays, and its subscribers keep paying until they cancel; both features exist side by side.
- **C:** the product never takes up a need that a factory feature already serves.

## Choice

Option A, chosen by the owner on 2026-12-10:

1. Each subscriber of the plugin is told when the product request is planned, in plain words, with the release that will
   bring the product's feature.
2. Once the product's feature reaches a subscriber's installation, the plugin's data is moved into it, checked, and the
   plugin is removed: one copy of each feature.
3. The subscription ends at the end of the month in which the product's feature reached that installation; nothing is
   charged after it.
4. The promoter's credit stops with the last month that other customers paid for the plugin; credits already earned
   stay on the promoter's invoices ([BR-F19-12](../../02-functional/f19-feature-factory/business-rules/br-f19-12-credit-is-a-credit-note.md)).
5. Co-funded features follow the same rule: pledgers keep what they paid for, and nothing more is charged.

## Decided by

The owner, on 2026-12-10, answering Q21 ("Go for A").

## Consequences

- [BR-F19-24](../../02-functional/f19-feature-factory/business-rules/br-f19-24-a-factory-feature-joins-the-product-only-through-a-product-request.md)
  states the replacement; Q21 is answered.
- The subscription terms say so; the lawyer's review of D443 covers it before launch.
- Rules out keeping a paid plugin beside the same free feature, and rules out a product that never takes up a factory
  need.

## Related

- [D389 Generated features are plugins](d389-generated-features-are-plugins.md)
- [D390 Feature price and promotion credit](d390-feature-price-and-promotion-credit.md)
- [D604 A customer's need goes to the product or to the factory](../f25-devops-agents/d604-a-customer-need-goes-to-the-product-or-to-the-factory.md)
- [Q21 A factory feature the product takes up](../../07-questions/q21-a-factory-feature-the-product-takes-up.md)

---

⬅️ [D604 A customer's need goes to the product or to the factory](../f25-devops-agents/d604-a-customer-need-goes-to-the-product-or-to-the-factory.md) ·
⬆️ [Up](README.md) ·
➡️ [D606 A planning service for planning, calculation and scheduling](../technical/d606-a-planning-service-for-planning-calculation-and-scheduling.md)
