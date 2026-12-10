🏠 [Specs](../../README.md) › 📜 [Decisions](../README.md) ›
🤖 [Decisions: F25 DevOps agents (hosted edition)](README.md) ›
📜 D604 A customer's need goes to the product or to the factory

# 📜 D604 A customer's need goes to the product or to the factory

**Status:** ✅ decided

## Context

A hosted customer describes a need in one conversation, wherever it starts: the support assistant
([F20](../../02-functional/f20-hosted-support-assistant/README.md)), the request form of the DevOps agents or the AI
assistant ([F25](../../02-functional/f25-devops-agents/README.md),
[BR-F3-34](../../02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md)), or the
chatbot of the feature factory ([F19](../../02-functional/f19-feature-factory/README.md),
[UC-F19-01](../../02-functional/f19-feature-factory/use-cases/01-describe-and-order/uc-f19-01-describe-a-feature-in-plain-words.md)).
The customer never chooses a path: the need is routed. The specifications had one rule for it,
[BR-F25-10](../../02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md) ("a
request useful to one customer only is offered as a feature-factory feature"), with no test for "one customer only", no
outcome for the second study of a request that passes the vote threshold
([BR-F25-17](../../02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md)),
and no rule for a factory feature whose need becomes everyone's. The owner asked, on 2026-12-10, how a feature request to
the publisher differs from a feature built by the factory in practice, and for the routing rules to be well documented.

## Options

- **Leave the routing to the maintainer's judgement.** Quick, but two maintainers route the same need differently, the
  customer cannot see why, and the agents cannot prepare the route.
- **A written routing test, proposed by the agents and confirmed by a maintainer.** The agents give the route with its
  reason; the maintainer confirms or changes it; the customer sees the reason in plain words.
- **Send every new need to the factory first, and to the product only on votes.** More revenue, but the open product
  would grow only through votes, and self-hosted users would wait for features that hosted customers pay for.

## Choice

A written routing test, proposed by the DevOps agents and confirmed by a maintainer, chosen by the owner on 2026-12-10:

1. **The product (F25, free, for everyone).** A need goes to the open product when any of these holds: it is a defect,
   or a gap in what the specifications already promise; it needs a change that a plugin on the public API cannot make
   (the data model, the API, a screen or a rule of the core); it is a legal or regulatory obligation of a country pack
   ([D447](../vision/d447-country-pack-updates-free-hosted-only-named.md)); two companies or more asked for it (merged
   duplicates count each company, [BR-F25-03](../../02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md));
   or it passed the vote threshold of BR-F25-17. Maintainers then plan it or decline it, as for any request.
2. **The factory (F19, paid, for one company).** A need is offered to the factory only when all of these hold: one
   company asked for it, a plugin on the public API can deliver it, and it serves that company's own way of working (its
   own fields, documents, steps or tools). When several companies want it now and the maintainers declined it,
   co-funding is offered ([UC-F19-29](../../02-functional/f19-feature-factory/use-cases/07-catalogue-and-co-funding/uc-f19-29-co-fund-a-feature.md)).
3. **When in doubt, the product.** The request stays a product request until a maintainer has confirmed the factory
   route; a factory offer always names the test that sent it there.
4. **The way back.** A request offered to the factory and declined stays public with its votes (BR-F25-17); once it
   passes the threshold it is studied again as a product request and is never offered to the factory again.
5. **A factory feature joins the open product only through a product request.** A generated plugin never moves into
   the core by itself ([D389](../f19-feature-factory/d389-generated-features-are-plugins.md)); the same need reaches the
   product only through the product path above
   ([BR-F19-24](../../02-functional/f19-feature-factory/business-rules/br-f19-24-a-factory-feature-joins-the-product-only-through-a-product-request.md)).
   The product's feature then replaces the plugin: its subscriptions end and the promoter's credit stops
   ([D605](../f19-feature-factory/d605-the-product-feature-replaces-the-factory-plugin.md), answering
   [Q21](../../07-questions/q21-a-factory-feature-the-product-takes-up.md)).

## Decided by

The owner, on 2026-12-10, in the session where the routing was explained, asking for the routing rules to be documented.

## Consequences

- [BR-F25-10](../../02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md) holds
  the routing test, [BR-F25-17](../../02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md)
  the way back, and [BR-F19-24](../../02-functional/f19-feature-factory/business-rules/br-f19-24-a-factory-feature-joins-the-product-only-through-a-product-request.md)
  the factory side.
- [UC-F25-16](../../02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md)
  and [FL-F25-02](../../02-functional/f25-devops-agents/flows/fl-f25-02-feature-requests.md) show the route, its reason
  and the maintainer's confirmation.
- Self-hosted installations have no factory ([D388](../vision/d388-hosted-edition-open-core.md)): their requests are
  customer issues on GitHub and always take the product path.
- Rules out sending every new need to the factory first.

## Related

- [D388 Hosted edition: closed services around the open core](../vision/d388-hosted-edition-open-core.md)
- [D389 Generated features are plugins](../f19-feature-factory/d389-generated-features-are-plugins.md)
- [D390 Feature price and promotion credit](../f19-feature-factory/d390-feature-price-and-promotion-credit.md)
- [D432 DevOps agents](d432-devops-agents-coverage.md)
- [D482 F25 DevOps agents: gaps and improvements](d482-f25-gaps-and-improvements.md)
- [D605 The product's feature replaces the factory plugin](../f19-feature-factory/d605-the-product-feature-replaces-the-factory-plugin.md)
- [Q21 A factory feature the product takes up](../../07-questions/q21-a-factory-feature-the-product-takes-up.md)

---

⬅️ [D603 The tests run the same way locally and in the CI](../technical/d603-tests-run-the-same-way-locally-and-in-the-ci.md) ·
⬆️ [Up](README.md) ·
➡️ [D605 The product's feature replaces the factory plugin](../f19-feature-factory/d605-the-product-feature-replaces-the-factory-plugin.md)
