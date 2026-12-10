🏠 [Specs](../README.md) › 📏 [Non-functional requirements](README.md) › 🇫🇷 Legal rules in France

# 🇫🇷 Legal rules in France

**Status:** ✅ specified

## Requirement

- **E-invoicing:** every company must be able to receive electronic invoices since 1 September 2026; large and mid-size
  companies issue them since then, small and micro companies from 1 September 2027; e-reporting follows the same
  timetable. SimpleERP must therefore receive supplier invoices through a registered platform from the start (F7), and
  issue them (F6). See [E-invoicing platforms](e-invoicing-platforms.md).

## Where the rules live

Every French rule SimpleERP enforces is a page of the [🇫🇷 France country pack](../10-country-packs/france/README.md)
(D292, D293).

## Measures

- **Each French rule is a page of the country pack with its date in force,** read by one rules library by the date of
  the fact ([REQ-T11-02](../03-technical/t11-legal-corpora/requirements/req-t11-02-rules-library.md)).
- **Each rule is tested per date in force**
  ([REQ-T11-06](../03-technical/t11-legal-corpora/requirements/req-t11-06-tests-per-date.md)).
- **A change of an article flags its rules,** and the fix ships as a pack update
  ([REQ-T11-04](../03-technical/t11-legal-corpora/requirements/req-t11-04-change-flags.md)).
- **E-invoicing:** the dates above are read in [Q8](../07-questions/q08-e-invoicing-dates.md) and the platforms in
  [E-invoicing platforms](e-invoicing-platforms.md); issued invoices never change (BR-F6-07).
- **SimpleERP states the limits of its legal help** in [Legal advice limits](legal-advice-limits.md).

## Country pack

The legal values this page relies on, from the France country pack (D293):

- [CR-FR-016 Electronic invoicing](../10-country-packs/france/invoicing/cr-fr-016-electronic-invoicing.md)
- [CR-FR-017 E-reporting of sales to consumers and abroad](../10-country-packs/france/invoicing/cr-fr-017-e-reporting.md)

## Open questions

- [Q2 NF525 certification](../07-questions/q02-nf525-certification.md)
- [Q8 e-invoicing dates](../07-questions/q08-e-invoicing-dates.md)
- [Q13 E-invoicing platforms](../07-questions/q13-e-invoicing-platforms.md)

---

⬅️ [Meeting recording](meeting-recording.md) · ⬆️ [Up](README.md) · ➡️ [Legal advice limits](legal-advice-limits.md)
