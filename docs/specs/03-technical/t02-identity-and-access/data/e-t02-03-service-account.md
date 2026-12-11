🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) ›
🔐 [T2 Identity and access engine](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-T02-03 Service account

# 🗃️ E-T02-03 Service account

**Status:** ✅ specified

## Purpose

A worker's or agent's identity.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| name, rights, owner | records | yes | REQ-T02-05 | - | devops-agent, issues write, U47 | no | no |

The main fields only; the rest is generated from the code (D406).

## Relations

Its table is [`identity.service_account`](../../data-model/tables/identity.md#identityservice_account).

- **Refers to:** [E-F1-03 User](../../../02-functional/f01-administration/data/e-f01-03-user.md),
  [E-F1-06 Role](../../../02-functional/f01-administration/data/e-f01-06-role.md) (optional)
- **Referred to by:** [E-F1-18 API token](../../../02-functional/f01-administration/data/e-f01-18-api-token.md),
  [E-T09-04 Namespace access grant](../../t09-install-backups-and-updates/data/e-t09-04-namespace-access-grant.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Active : REQ-T02-03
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

⬅️ [E-T02-02 Role and policy](e-t02-02-role-and-policy.md) · ⬆️ [Up](README.md) ·
➡️ [E-T02-04 Federated identity provider](e-t02-04-federated-identity-provider.md)
