🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🔧 [F2 No-code configuration](../README.md) › 📏 [Business rules](README.md) ›
📏 BR-F2-35 A deleted document stays 30 days in the bin

# 📏 BR-F2-35 A deleted document stays 30 days in the bin

**Status:** ✅ specified

## Statement

A deleted document stays 30 days in the bin, where its owner or an administrator can restore it, then it is erased with
its file. A document still within a legal period cannot be deleted, and an erasure asked under the GDPR skips the bin.

## Why

People delete by mistake, and the law makes some documents last. The owner's answer of 10 December 2026
([D597](../../../06-decisions/technical/d597-files-in-the-company-s-s3-bucket.md)). It completes
[BR-F2-01](br-f02-01-archive-never-delete.md), which is about configuration.

## Examples

| Case | Result |
|---|---|
| Quote PDF deleted on day 0 | in the bin, restorable until day 30 |
| Restore on day 12 | back in its folder with its tags |
| Day 30 | file and row erased; the audit keeps the fact, not the content |
| Issued invoice kept until 31 December 2035 | delete refused with that date |
| Payslip within its period | delete refused |
| GDPR erasure of a leaver | documents erased at once, those under a legal period kept and listed |

## Applies to

- [UC-F2-37 Delete a document and restore it from the
  bin](../use-cases/07-benchmark-additions/uc-f02-37-delete-a-document-and-restore-it-from-the-bin.md)
- [E-F2-13 Document](../data/e-f02-13-document.md)

## Exceptions

A GDPR erasure skips the bin. A document under a legal period or a legal hold is never deleted, by an administrator
either.

## Configurable

No: 30 days for every company.

## Open questions

None.

---

⬅️ [BR-F2-34 No file is opened before it is scanned](br-f02-34-no-file-is-opened-before-it-is-scanned.md) ·
⬆️ [Up](README.md) ·
➡️ [BR-F2-36 A file stays in the bucket of its company](br-f02-36-a-file-stays-in-the-bucket-of-its-company.md)
