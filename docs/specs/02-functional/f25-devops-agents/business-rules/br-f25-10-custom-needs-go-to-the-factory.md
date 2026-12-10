🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🤖 [F25 DevOps agents (hosted edition)](../README.md) › 📏 [Business rules](README.md) ›
📏 BR-F25-10 Custom needs go to the feature factory

# 📏 BR-F25-10 Custom needs go to the feature factory

**Status:** ✅ specified

## Statement

A hosted customer's request goes to the open product unless it passes the factory test: it is offered as a
feature-factory feature (F19), with its price, only when one company asked for it, a plugin on the public API can
deliver it, and it serves that company's own way of working; the agents propose the route with the test that decided
it, a maintainer confirms it, and when in doubt the request stays a product request
([D604](../../../06-decisions/f25-devops-agents/d604-a-customer-need-goes-to-the-product-or-to-the-factory.md)).

## Why

The open product grows for everyone, free, and the factory serves what only one company needs, paid, without changing
the core per customer ([D389](../../../06-decisions/f19-feature-factory/d389-generated-features-are-plugins.md),
[D432](../../../06-decisions/f25-devops-agents/d432-devops-agents-coverage.md)). A written test lets two maintainers
route the same need the same way and tells the customer why (D604).

## Examples

| Case | Route | Test that decides |
|---|---|---|
| A field only Acme needs on its quotes, for its own approval step | factory, F19 quote offered | one company, a plugin can add it, Acme's own way of working |
| An export to Acme's own warehouse software, through the public API | factory | one company, a plugin can deliver it |
| A total wrong on an invoice | product, as a bug (FL-F25-03) | a defect |
| A change to the VAT return required by a new law | product | a legal obligation of a country pack (D447) |
| A new field on every customer record, stored in the core table | product | a plugin on the public API cannot change the core |
| The same need asked by two companies, merged as duplicates | product | two companies or more (BR-F25-03) |
| A declined request that passes the vote threshold | product, studied again | the votes (BR-F25-17) |
| A need the agents cannot place, the maintainer not yet asked | product | when in doubt, the product |
| A factory offer that does not say why | fails: every offer names its test | |
| A self-hosted user's request | product, as a customer issue on GitHub | no factory outside the hosted edition (D388) |

## Applies to

- [UC-F25-16 Offer the feature factory for a custom need](../use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md)
- [UC-F25-05 Study the code and the specs for a feature](../use-cases/02-feature-requests/uc-f25-05-study-the-code-and-the-specs-for-a-feature.md)
- [UC-F25-24 Vote on declined requests](../use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md)
- [FL-F25-02 Feature requests](../flows/fl-f25-02-feature-requests.md)
- [E-F25-01 Bug or feature request](../data/e-f25-01-bug-or-feature-request.md)

## Exceptions

A maintainer may route a request to the product even when it passes the factory test, for example a need the product
plans anyway; the reverse is not allowed: a request that fails the factory test is never offered to the factory.
Security reports never go to the factory (BR-F25-12).

## Configurable

No.

## Open questions

None. What happens to a factory plugin once the product takes up its need is
[D605](../../../06-decisions/f19-feature-factory/d605-the-product-feature-replaces-the-factory-plugin.md).

---

⬅️ [BR-F25-09 The customer is told in plain words](br-f25-09-customer-told-in-plain-words.md) · ⬆️ [Up](README.md) ·
➡️ [BR-F25-11 Agents are metered and audited](br-f25-11-agents-metered-and-audited.md)
