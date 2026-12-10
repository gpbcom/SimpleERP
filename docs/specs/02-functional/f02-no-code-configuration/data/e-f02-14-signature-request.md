🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🔧 [F2 No-code configuration](../README.md) › 🗃️ [Data](README.md) › 🗃️ E-F2-14 Signature request

# 🗃️ E-F2-14 Signature request

**Status:** ✅ specified

## Purpose

A document sent for signature.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| document | file | yes | - | - | Contract.pdf | no | no |
| signers | contacts, roles, order | yes | - | - | 1. Client, 2. CEO | yes | no |
| level | simple, advanced, qualified | yes | CR-FR-020 | simple | advanced | no | no |
| state | sent, signed, refused, expired | yes | - | sent | signed | no | no |

## Relations

Its table is [`config.signature_request`](../../../03-technical/data-model/tables/config.md#configsignature_request).

- **Refers to:** [E-F2-13 Document](e-f02-13-document.md) (optional),
  [E-F1-06 Role](../../f01-administration/data/e-f01-06-role.md) (optional),
  [E-F5-18 Contact](../../f05-social-media/data/e-f05-18-contact.md) (optional)
- **Lists it holds:** signer
- **Referred to by:** [E-F9-38 Job offer](../../f09-hr-and-projects/data/e-f09-38-job-offer.md),
  [E-SC05-17 Proof](../../../08-sectors/sc05-manufacturing/data/e-sc05-17-proof.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Sent : UC-F2-14
  Sent --> Signed : UC-F2-14
  Sent --> Refused : UC-F2-14
  Signed --> Expired : UC-F2-14
```

## Indexes and search

By name, date, owner.

## Retention

Kept for the period of its kind of record in the country pack (D293), or else its kind's default in the
[retention schedule](../../../05-non-functional/data-retention.md).

## Audit

Every change.

## Import and export

CSV.

## Used by

- [UC-F2-14](../use-cases/07-benchmark-additions/uc-f02-14-send-documents-for-e-signature.md)

## Open questions

None.

---

⬅️ [E-F2-13 Document](e-f02-13-document.md) · ⬆️ [Up](README.md) · ➡️ [E-F2-15 Sandbox](e-f02-15-sandbox.md)
