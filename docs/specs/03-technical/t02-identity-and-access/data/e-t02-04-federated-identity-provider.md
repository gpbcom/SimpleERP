🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) ›
🔐 [T2 Identity and access engine](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-T02-04 Federated identity provider

# 🗃️ E-T02-04 Federated identity provider

**Status:** ✅ specified

## Purpose

An outside identity provider.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| name, protocol, group mapping | records | yes | REQ-T02-07 | - | openDesk Nubus, OIDC, sales to Sales | no | no |

The main fields only; the rest is generated from the code (D406).

## Relations

Its table is [`identity.single_sign_on_setting`](../../data-model/tables/identity.md#identitysingle_sign_on_setting).

- **Refers to:** [E-F1-06 Role](../../../02-functional/f01-administration/data/e-f01-06-role.md),
  [E-F1-02 Company site](../../../02-functional/f01-administration/data/e-f01-02-company-site.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : REQ-T02-01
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

- [T2 requirements](../requirements/README.md)

## Open questions

None.

---

⬅️ [E-T02-03 Service account](e-t02-03-service-account.md) · ⬆️ [Up](README.md)
