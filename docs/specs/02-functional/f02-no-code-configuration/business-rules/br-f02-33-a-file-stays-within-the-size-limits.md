🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🔧 [F2 No-code configuration](../README.md) › 📏 [Business rules](README.md) ›
📏 BR-F2-33 A file stays within the size limits

# 📏 BR-F2-33 A file stays within the size limits

**Status:** ✅ specified

## Statement

A document is at most 100 MB, and a media file (a meeting recording, a video, a CAD file or an import) is at most 5 GB,
sent in parts so that a cut connection resumes. The administrator can lower both limits, never raise them.

## Why

The limits protect the storage and the scan, and a large file must not be lost to a cut connection. The owner's answer
of 10 December 2026 ([D597](../../../06-decisions/technical/d597-files-in-the-company-s-s3-bucket.md)).

## Examples

| Case | Result |
|---|---|
| Invoice scan of 40 MB | accepted |
| Contract of 150 MB, limits at the defaults | refused before sending: limit 100 MB |
| Training video of 3 GB | accepted as media, sent in parts |
| Video of 6 GB | refused: limit 5 GB |
| Administrator lowers documents to 50 MB | a new 60 MB document is refused, the stored 80 MB one stays |
| Administrator enters 200 MB | refused: at most 100 MB |

## Applies to

- [UC-F2-36 Add and open a file](../use-cases/07-benchmark-additions/uc-f02-36-add-and-open-a-file.md)
- [UC-F2-38 Set the file limits and the
  scan](../use-cases/07-benchmark-additions/uc-f02-38-set-the-file-limits-and-the-scan.md)
- [E-F2-13 Document](../data/e-f02-13-document.md)
- [E-F2-36 File setting](../data/e-f02-36-file-setting.md)

## Exceptions

None: the check is made before sending and again by the service, so a script cannot skip it.

## Configurable

Yes, downwards only: the document limit between 1 MB and 100 MB, the media limit between 1 GB and 5 GB, per company
([UC-F2-38](../use-cases/07-benchmark-additions/uc-f02-38-set-the-file-limits-and-the-scan.md)).

## Open questions

None.

---

⬅️ [BR-F2-32 Merges keep every link and an undo window](br-f02-32-merges-keep-every-link-and-an-undo-window.md) ·
⬆️ [Up](README.md) ·
➡️ [BR-F2-34 No file is opened before it is scanned](br-f02-34-no-file-is-opened-before-it-is-scanned.md)
