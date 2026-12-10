🏠 [Specs](../README.md) › 📏 [Non-functional requirements](README.md) › 🌐 Localisation

# 🌐 Localisation

**Status:** ✅ specified

## Requirement

- French and English when the first version ships.
- Every text lives in translation files, so that the community or a plugin can add a language.
- Each user chooses their language, and each document (quote, invoice) is written in its customer's language. See
  [D21](../06-decisions/foundations/d21-languages.md).

## Measures

- **Two languages at launch:** French and English; each screen, message, notification and e-mail exists in both
  ([REQ-T10-01](../03-technical/t10-translations-and-notifications/requirements/req-t10-01-translation-catalogues.md)).
- **No text in the code:** every text is a key of a translation catalogue; a new language is a catalogue, added by the
  community or a plugin, with a machine draft and a human review.
- **Each user chooses their language;** each document is written in its customer's language
  ([D21](../06-decisions/foundations/d21-languages.md)).
- **Legal documents are exact** in each language
  ([REQ-T10-02](../03-technical/t10-translations-and-notifications/requirements/req-t10-02-legal-documents-exact.md)).
- **Money is an exact decimal with its currency;** dates, numbers and rounding follow the country pack
  ([REQ-T10-03](../03-technical/t10-translations-and-notifications/requirements/req-t10-03-money-decimals.md)).

## Open questions

None.

---

⬅️ [Observability](observability.md) · ⬆️ [Up](README.md) · ➡️ [Accessibility](accessibility.md)
