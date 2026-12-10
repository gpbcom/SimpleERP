🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🏭 [F19 Feature factory (hosted edition)](../README.md) › 📏 [Business rules](README.md) ›
📏 BR-F19-24 A factory feature joins the product only through a product request

# 📏 BR-F19-24 A factory feature joins the product only through a product request

**Status:** ✅ specified

## Statement

A factory feature, promoted or not, stays a plugin and never moves into the open product by itself; the same need joins
the open product only through a product request of the DevOps agents, routed to the product by the test of
[BR-F25-10](../../f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md) (two companies or more,
a change to the core, a legal obligation, or the vote threshold of
[BR-F25-17](../../f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md)) and approved
by the maintainers like any other
([D604](../../../06-decisions/f25-devops-agents/d604-a-customer-need-goes-to-the-product-or-to-the-factory.md)).

## Why

The core is never changed per customer, so upgrades stay safe
([D389](../../../06-decisions/f19-feature-factory/d389-generated-features-are-plugins.md)); a promotion makes a feature
available to every hosted customer as a plugin of the hosted store, not to the open product
([D390](../../../06-decisions/f19-feature-factory/d390-feature-price-and-promotion-credit.md)). Two paths reach "every
customer": a promoted plugin, paid and hosted only, and a product change, free and for every installation; this rule
says which one moves a need into the core.

## Examples

| Case | Result |
|---|---|
| A promoted feature installed by 40 hosted customers | stays a plugin of the hosted store |
| A maintainer copies a factory plugin's code into the core, with no product request | fails: never |
| A product request for the same need, voted past the threshold and approved | passes: built in the product, as any request |
| A co-funded feature (UC-F19-29) | stays a plugin; its pledgers have it as pledged |

## Applies to

- [UC-F19-12 Promote the feature to every hosted customer](../use-cases/04-promote/uc-f19-12-promote-the-feature-to-every-hosted-customer.md)
- [UC-F19-14 Publish it in the hosted store](../use-cases/04-promote/uc-f19-14-publish-it-in-the-hosted-store.md)
- [UC-F19-29 Co-fund a feature](../use-cases/07-catalogue-and-co-funding/uc-f19-29-co-fund-a-feature.md)
- [UC-F25-16 Offer the feature factory for a custom need](../../f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md)

## Exceptions

None.

## Configurable

No.

## Open questions

[Q21 A factory feature the product takes up](../../../07-questions/q21-a-factory-feature-the-product-takes-up.md): what
happens to the plugin's subscribers and to the promoter's credit once the product has the same feature.

---

⬅️ [BR-F19-23 Maintenance covers upgrades within the plan](br-f19-23-maintenance-covers-upgrades-within-the-plan.md) ·
⬆️ [Up](README.md)
