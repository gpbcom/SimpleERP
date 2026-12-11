🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) › 🛡️ [F1 Administration](../README.md) ›
📏 [Business rules](README.md) › 📏 BR-F1-05 Document numbering

# 📏 BR-F1-05 Document numbering

**Status:** ✅ specified

## Statement

A company numbers its invoices either with one company-wide sequence or with one series per site; each sequence is
continuous, with no gap and no duplicate.

## Why

French invoicing rules require unique, continuous numbering; series are allowed when each is continuous. See
[D66](../../../06-decisions/f01-administration/d66-site-documents-and-numbering.md).

Legal values from the France country pack:
[CR-FR-014 Invoice numbering](../../../10-country-packs/france/invoicing/cr-fr-014-invoice-numbering.md).

## Examples

| Setting | Invoices |
|---|---|
| Company-wide | INV-2026-0001, INV-2026-0002 whatever the site |
| Per site | LYO-2026-0001 and PAR-2026-0001, each series continuous |

## Applies to

- [UC-F1-02 Add or change a site](../use-cases/02-manage-sites/uc-f01-02-add-or-change-a-site.md); the invoices of F6.

## Exceptions

- **Credit notes** share the sequence of the invoices they correct, with no gap
  ([E-F6-05](../../f06-customers-and-sales/data/e-f06-05-invoice.md)); an invoice is numbered when it is issued, never
  as a draft.
- **Quotes** ([E-F6-03](../../f06-customers-and-sales/data/e-f06-03-quote.md)), **orders**
  ([E-F6-04](../../f06-customers-and-sales/data/e-f06-04-order.md)) and **delivery notes**
  ([E-F7-22](../../f07-purchasing-and-stock/data/e-f07-22-delivery-note.md)) each have one sequence per kind of
  document and per year, numbered from the draft. Gaps are allowed, because a draft may be deleted and no rule asks
  for continuity.
- A new version of a quote keeps the number of the quote. A pro-forma keeps its own range.
- Every sequence starts again each year. The per-site series apply to invoices and credit notes only: the other
  documents use the company-wide sequence of their kind.

Assumption: the sequences of quotes, orders and delivery notes are company-wide and per calendar year, as no
specification states another scope.

## Configurable

Yes: the company's choice, set by the administrator. It cannot change once an invoice exists in the fiscal
year.

## Open questions

None.

---

⬅️ [BR-F1-04 Empty a site before closing it](br-f01-04-empty-a-site-before-closing-it.md) · ⬆️ [Up](README.md) ·
➡️ [BR-F1-06 Invitation link valid 48 hours](br-f01-06-invitation-link-valid-48-hours.md)
