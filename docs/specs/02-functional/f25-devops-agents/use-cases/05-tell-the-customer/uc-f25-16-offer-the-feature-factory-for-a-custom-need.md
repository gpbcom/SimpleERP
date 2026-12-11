🏠 [Specs](../../../../README.md) › 🧩 [Functional capabilities](../../../README.md) ›
🤖 [F25 DevOps agents (hosted edition)](../../README.md) › 📝 [Use cases](../README.md) ›
📝 [Use cases: FL-F25-05 Tell the customer](README.md) › 📝 UC-F25-16 Offer the feature factory for a custom need

# 📝 UC-F25-16 Offer the feature factory for a custom need

**Status:** ✅ specified

## Summary

A request that passes the factory test of BR-F25-10 (one company, a plugin on the public API can deliver it, that
company's own way of working) is offered as a feature-factory feature, with its price and the test that sent it there;
a maintainer confirms the route first, and every other request stays a product request
([D604](../../../../06-decisions/f25-devops-agents/d604-a-customer-need-goes-to-the-product-or-to-the-factory.md)).

## Personas

- [U47 SimpleERP maintainer](../../../../01-users/personas/u47-simpleerp-maintainer.md)
- [U13 Owner](../../../../01-users/personas/u13-owner.md)

## Goal

A need only one company has is met by the factory, and every other need stays with the open product.

## Trigger

The study of a feature request (UC-F25-05) finds that it passes the factory test.

## Frequency

Occasional.

## Preconditions

- A feature request of a hosted company, studied (UC-F25-05).

## Postconditions

- Success: the factory is offered, with the test that decided it; the owner orders it (F19) or refuses it.
- Failure: the maintainer changes the route; the request stays a product request.

## Main flow

1. The agents propose the factory route with the test that decided it (S-F25-16, BR-F25-10).
2. A maintainer confirms the route.
3. The owner is told in plain words why the need goes to the factory, with the price of 300 EUR a month excluding
   VAT and the similar features already in the stores (BR-F19-20).
4. The owner chooses.
5. A request the owner does not order stays public as declined, where other companies vote for it (UC-F25-24).

## Alternative flows

- 2a. The maintainer routes it to the product instead: the request goes on as a product request (FL-F25-02).
- 4a. The owner orders it: the factory takes the request (UC-F19-01), with its specification and quote.
- 4b. The owner proposes to share it: co-funding opens (UC-F19-29).

## Error flows

- 4e. The owner refuses: the request stays public as declined (step 5).
- Any step: a service does not answer; the call is retried first (BR-F3-32), then the message follows the error pattern
  (D122) and what was typed stays on the screen.

## Business rules

- [BR-F25-10 Custom needs go to the feature factory](../../business-rules/br-f25-10-custom-needs-go-to-the-factory.md)
- [BR-F25-17 Declined requests stay public as votes](../../business-rules/br-f25-17-declined-requests-stay-public-as-votes.md)
- [BR-F19-20 Similar features are shown before any quote](../../../f19-feature-factory/business-rules/br-f19-20-similar-features-are-shown-before-any-quote.md)

## Entities

- [E-F25-01 Bug or feature request](../../data/e-f25-01-bug-or-feature-request.md)

## Permissions

Maintainer; owner.

## Notifications

- Owner.

## Audit events

Offers.

## AI involvement

Proposes the route and the test that decided it; a maintainer confirms.

## API, MCP and A2A exposure

Through T5 and T6 with the caller's rights (BR-F3-34).

## Screens

- [S-F25-16 Custom offer](../../screens/05-tell-the-customer/s-f25-16-custom-offer.md)

## Flowchart

See [FL-F25-05 Tell the customer](../../flows/fl-f25-05-tell-the-customer.md#flowchart).

## Sequence diagram

```mermaid
sequenceDiagram
  participant AG as Agents
  actor M as Maintainer
  actor O as Owner
  AG->>M: Factory route, test: one company, plugin on the API
  M-->>AG: Confirmed
  AG-->>O: Only you need it: feature factory, 300 EUR a month
```

## Acceptance criteria

1. **Given** a request of one company that a plugin can deliver **when** a maintainer confirms the route **then** the
   factory is offered with the test that decided it.
2. **Given** a request that needs a change to the core, or asked by two companies **when** studied **then** it is
   never offered to the factory.
3. **Given** the offer refused **when** the owner answers **then** the request is public as declined, open to votes.
4. **Given** no maintainer's confirmation **when** the agents propose the factory **then** nothing is offered yet.

## Non-functional notes

D408's targets ([Performance](../../../../05-non-functional/performance.md)): 95 % of screens within 1 second; lists
paged on the server, the first page within 1 second; reports within 5 seconds or in the background.

## Regulatory references

Rules of the France country pack the agents follow:
[CR-FR-049 Processors and transfers outside the EU](../../../../10-country-packs/france/data-protection/cr-fr-049-processors-and-transfers.md),
[CR-FR-199 Notifying a personal data breach](../../../../10-country-packs/france/data-protection/cr-fr-199-personal-data-breach-notification.md),
[CR-FR-056 People know they deal with an AI](../../../../10-country-packs/france/ai-and-recording/cr-fr-056-people-know-they-deal-with-an-ai.md),
[CR-FR-057 A person confirms what the AI does](../../../../10-country-packs/france/ai-and-recording/cr-fr-057-human-oversight.md),
[CR-FR-168 Cyber Resilience Act reporting](../../../../10-country-packs/france/digital/cr-fr-168-cyber-resilience-reporting.md),
[CR-FR-052 Personal data kept no longer than needed](../../../../10-country-packs/france/data-protection/cr-fr-052-storage-limitation.md).

## Related use cases

- [UC-F25-24 Vote on declined requests](uc-f25-24-vote-on-declined-requests.md)
- [UC-F25-05 Study the code and the specs for a feature](../02-feature-requests/uc-f25-05-study-the-code-and-the-specs-for-a-feature.md)
- [UC-F19-01 Describe a feature in plain words](../../../f19-feature-factory/use-cases/01-describe-and-order/uc-f19-01-describe-a-feature-in-plain-words.md)
- [UC-F19-29 Co-fund a feature](../../../f19-feature-factory/use-cases/07-catalogue-and-co-funding/uc-f19-29-co-fund-a-feature.md)

## Open questions

None.

---

⬅️ [UC-F25-15 Be told when it ships](uc-f25-15-be-told-when-it-ships.md) · ⬆️ [Up](README.md) ·
➡️ [UC-F25-17](../04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md)
