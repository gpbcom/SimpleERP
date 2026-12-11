🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) ›
🔐 [T2 Identity and access engine](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-T02-02 Role and policy

# 🗃️ E-T02-02 Role and policy

**Status:** ✅ specified

## Purpose

A role and its policies.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| role, actions, record rules | records | yes | REQ-T02-02 | - | sales, quotes write, own customers | no | no |

The main fields only; the rest is generated from the code (D406).

## Relations

Its table is [`identity.role`](../../data-model/tables/identity.md#identityrole).

- **Refers to:** [E-F1-06 Role](../../../02-functional/f01-administration/data/e-f01-06-role.md) (optional)
- **Lists it holds:** right
- **Referred to by:**
  [E-F3-17 Evaluation question](../../../02-functional/f03-assistant/data/e-f03-17-evaluation-question.md),
  [E-F3-03 Suggested question](../../../02-functional/f03-assistant/data/e-f03-03-suggested-question.md),
  [E-F2-24 Approval chain](../../../02-functional/f02-no-code-configuration/data/e-f02-24-approval-chain.md),
  [E-F2-17 Bookable resource setting](../../../02-functional/f02-no-code-configuration/data/e-f02-17-bookable-resource-setting.md),
  [E-F2-01 Custom field](../../../02-functional/f02-no-code-configuration/data/e-f02-01-custom-field.md),
  [E-F2-35 Document folder](../../../02-functional/f02-no-code-configuration/data/e-f02-35-document-folder.md),
  [E-F2-22 Field rule](../../../02-functional/f02-no-code-configuration/data/e-f02-22-field-rule.md),
  [E-F2-03 Form layout](../../../02-functional/f02-no-code-configuration/data/e-f02-03-form-layout.md),
  [E-F2-04 List view](../../../02-functional/f02-no-code-configuration/data/e-f02-04-list-view.md),
  [E-F2-20 Offline form setting](../../../02-functional/f02-no-code-configuration/data/e-f02-20-offline-form-setting.md),
  [E-F2-02 Status and transition](../../../02-functional/f02-no-code-configuration/data/e-f02-02-status-and-transition.md),
  [E-F2-14 Signature request](../../../02-functional/f02-no-code-configuration/data/e-f02-14-signature-request.md) and
  14 others, shown on the [interactive page](../../data-model/data-model.html)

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

⬅️ [E-T02-01 User account](e-t02-01-user-account.md) · ⬆️ [Up](README.md) ·
➡️ [E-T02-03 Service account](e-t02-03-service-account.md)
