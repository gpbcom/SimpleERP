🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🔧 [F2 No-code configuration](../README.md) › 📏 [Business rules](README.md) ›
📏 BR-F2-36 A file stays in the bucket of its company and opens by a short-lived link

# 📏 BR-F2-36 A file stays in the bucket of its company and opens by a short-lived link

**Status:** ✅ specified

## Statement

A file is stored in the object-storage bucket of its company and nowhere else, its address is never shown, and it is
opened only by a link that expires after 5 minutes, given once the person's rights are checked.

## Why

Companies must never see each other's files, and an address that does not expire can be passed on. The owner's answer of
10 December 2026 ([D597](../../../06-decisions/technical/d597-files-in-the-company-s-s3-bucket.md),
[D409](../../../06-decisions/technical/d409-storage-choices.md)).

## Examples

| Case | Result |
|---|---|
| Document of company A | its address is in the bucket of A; the database refuses any other bucket |
| Person without a right on the folder | document not listed, direct request answers "not found" |
| Link used after 6 minutes | refused, Open gives a new link |
| Copied or restored company | gets its own bucket, addresses rewritten in the same operation |
| File on a service disk | never: no file is kept on the disk of a service |

## Applies to

- [UC-F2-36 Add and open a file](../use-cases/07-benchmark-additions/uc-f02-36-add-and-open-a-file.md)
- [UC-F2-37 Delete a document and restore it from the
  bin](../use-cases/07-benchmark-additions/uc-f02-37-delete-a-document-and-restore-it-from-the-bin.md)
- [E-F2-13 Document](../data/e-f02-13-document.md)
- [E-T01-02 Company stores](../../../03-technical/t01-companies-and-data-isolation/data/e-t01-02-company-stores.md)

## Exceptions

The plugin packages, which companies share, are in a shared bucket. No document of a company is.

## Configurable

The link lifetime is a technical setting of the installation (5 minutes by default), not of the company.

## Open questions

None.

---

⬅️ [BR-F2-35 A deleted document stays 30 days in the bin](br-f02-35-a-deleted-document-stays-30-days-in-the-bin.md) ·
⬆️ [Up](README.md)
