🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🔗 [T5 API and webhooks](../README.md) ›
🗃️ [Data](README.md) › 🗃️ E-T05-03 Webhook delivery

# 🗃️ E-T05-03 Webhook delivery

**Status:** ✅ specified

## Purpose

One delivery attempt.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| subscription, event, attempt, result | records | yes | REQ-T05-04 | - | S-3, E-77, 2, 200 | no | no |

The main fields only; the rest is generated from the code (D406).

## Relations

Its table is [`gateway.webhook_delivery`](../../data-model/tables/gateway.md#gatewaywebhook_delivery).

- **Refers to:**
  [E-F24-13 Webhook subscription](../../../02-functional/f24-integrations-hub/data/e-f24-13-webhook-subscription.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Recorded : REQ-T05-04
```

## Indexes and search

By company and id.

## Retention

Kept for the period of its kind of record in the country pack (D293), or else its kind's default in the
[retention schedule](../../../05-non-functional/data-retention.md).

## Audit

Every change (T3).

## Import and export

With the company's export (T1).

## Used by

- [T5 requirements](../requirements/README.md)

## Open questions

None.

---

⬅️ [E-T05-02 Webhook subscription](e-t05-02-webhook-subscription.md) · ⬆️ [Up](README.md) ·
➡️ [E-T05-04 Idempotency key](e-t05-04-idempotency-key.md)
