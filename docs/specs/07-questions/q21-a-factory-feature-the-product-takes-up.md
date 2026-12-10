🏠 [Specs](../README.md) › ❓ [Questions](README.md) › ❓ Q21 A factory feature the product takes up

# ❓ Q21 A factory feature the product takes up

**Status:** ✅ answered

## Question

When the open product gains, through a product request
([BR-F19-24](../02-functional/f19-feature-factory/business-rules/br-f19-24-a-factory-feature-joins-the-product-only-through-a-product-request.md)),
a feature that a factory plugin already gives, what happens to the plugin's subscribers, who pay 300 EUR a month for it,
and to the credit of the customer who promoted it?

## Why it matters

Without an answer, a hosted customer could pay for a plugin that the product now gives for free, the same feature would
exist twice, and the promoter's credit (D390) would rest on a feature nobody needs to buy. The routing of
[D604](../06-decisions/f25-devops-agents/d604-a-customer-need-goes-to-the-product-or-to-the-factory.md) makes this case
possible: a request offered to the factory can come back to the product through the votes (BR-F25-17).

## Options

- **A (proposed):** the product's feature replaces the plugin. Each subscriber is told when the product request is
  planned; once the product's feature reaches their installation, the plugin's data is moved into it and the
  subscription ends at the end of that month; the promoter's credit stops with the last month paid by others.
- **B:** the plugin stays as it is; its subscribers keep paying until they cancel, and both features exist side by side.
- **C:** the product never takes up a need that a factory feature already serves.

## Owner

The owner of SimpleERP, with the lawyer's review of D443 for the subscription terms.

## Answer

The owner, 2026-12-10: option A, the product's feature replaces the plugin; the subscriptions end at the end of
the month in which it reaches each installation, and the promoter's credit stops
([D605](../06-decisions/f19-feature-factory/d605-the-product-feature-replaces-the-factory-plugin.md)).

---

⬅️ [Q20 Which roadmap option orders V1](q20-which-roadmap-option-orders-v1.md) · ⬆️ [Up](README.md) · ➡️ [Q22 Where the planning and calculation workers run](q22-where-the-planning-and-calculation-workers-run.md)
