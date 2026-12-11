🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🌐 [F18 Hosted websites and domains (hosted edition)](../README.md) › 🗃️ [Data](README.md) ›
🗃️ E-F18-22 Accessibility statement

# 🗃️ E-F18-22 Accessibility statement

**Status:** ✅ specified

## Purpose

The accessibility statement of a hosted site, the page that holds its accessibility information: the requirements that
apply and how the site meets them, which the law asks
([CR-FR-222](../../../10-country-packs/france/digital/cr-fr-222-accessibility-statement.md)), then the standard, the
level reached, the known gaps, the contact and the dates, which SimpleERP adds
[D537](../../../06-decisions/f18-hosted-websites-and-domains/d537-benchmark-gaps-f18-hosted-websites-and-domains.md). It
holds what the law asks in two fields of their own, as
[UC-F18-30](../use-cases/07-tests-visitors-and-accessibility/uc-f18-30-check-and-declare-accessibility.md) and
[BR-F18-24](../business-rules/br-f18-24-an-e-shop-publishes-its-accessibility-statement.md) say. It
differs from the publication check report ([E-F18-10 Publication check report](e-f18-10-publication-check-report.md)),
which is one run of checks, not the public statement.

## Fields

| Name | Type | Required | Validation | Default | Example | Personal data | Custom fields |
|---|---|---|---|---|---|---|---|
| site | hosted website (E-F18-01) | yes | a site of the company | - | atelier-nord.example | no | no |
| requirements that apply | list of text | yes | the accessibility requirements of the country pack for this service | from the country pack | perceivable, operable, understandable, robust | no | no |
| how the site meets them | text per requirement | yes | not empty for each requirement that applies | - | images described, keyboard navigation, contrast checked | no | no |
| standard | text | yes | the standard of the country pack | - | the web accessibility criteria | no | no |
| level | accessible, partly accessible, not accessible | yes | one of the three | - | partly accessible | no | no |
| gaps | list of text and reason | no | required when the level is not accessible | - | shop images without descriptions | no | no |
| checked on | date | yes | not in the future | - | 2026-11-10 | no | no |
| contact | email | yes | a monitored address | - | access@atelier-nord.example | no | no |
| text | text | yes | the statement as published | - | This site is partly accessible ... | no | no |
| address | link | no | set at publication | - | atelier-nord.example/accessibility | no | no |
| state | Draft, Published, Outdated, Replaced | yes | the lifecycle below | Draft | Published | no | no |
| owner | user | yes | a user of the company | the creator | Claire P. | yes | no |

## Relations

Its table is
[`websites.accessibility_statement`](../../../03-technical/data-model/tables/websites.md#websitesaccessibility_statement).

```mermaid
erDiagram
  ACCESSIBILITY_STATEMENT }o--|| HOSTED_WEBSITE : describes
  ACCESSIBILITY_STATEMENT }o--o{ PUBLICATION_CHECK_REPORT : based_on
```

- [E-F18-01 Hosted website](e-f18-01-hosted-website.md)
- [E-F18-10 Publication check report](e-f18-10-publication-check-report.md)
- [E-F11-14 Legal page](../../f11-online-shop/data/e-f11-14-legal-page.md)

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Draft : a check is run and a draft is written, UC-F18-30
  Draft --> Published : the owner approves it, BR-F18-24
  Published --> Outdated : a year passes or the site changes much, BR-F18-24
  Published --> Replaced : a newer statement is published, UC-F18-30
  Outdated --> Replaced : a new check leads to a newer statement, UC-F18-30
  Replaced --> [*] : UC-F18-30
```

## Indexes and search

By site, level, state and checked on.

## Retention

Every published statement is kept with its dates for as long as the site exists and five years after, to show
what was said and when.

## Audit

Every check, statement edit, approval, publication, replacement and reported barrier.

## Import and export

No import. A statement is exported as a page text and as a PDF.

## Used by

- [UC-F18-30](../use-cases/07-tests-visitors-and-accessibility/uc-f18-30-check-and-declare-accessibility.md)

## Open questions

None.

---

⬅️ [E-F18-21 Visit](e-f18-21-visit.md) · ⬆️ [Up](README.md) · ➡️ [E-F18-23 Page audience](e-f18-23-page-audience.md)
