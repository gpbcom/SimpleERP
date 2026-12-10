🏠 [Specs](../../README.md) › 📜 [Decisions](../README.md) › 🧭 [Decisions: Foundations](README.md) ›
📜 D599 The owner's answers of 2026-12-10 on the remaining gaps

# 📜 D599 The owner's answers of 2026-12-10 on the remaining gaps

**Status:** ✅ decided

## Context

No question was open in the specifications, but writing the data model
([D598](../technical/d598-every-table-with-its-columns-keys-and-indexes.md)) and reading every page for empty sections
showed points that no page settled, and pages that contradicted each other. The owner asked for an interview on all of
them, with the use cases, business rules and screens they need.

## Options

- Leave each point to the ticket that meets it.
- Take the most conservative option for each, as an assumption (TKT-8).
- Ask the owner now.

## Choice

The owner answers each point on 2026-12-10. The answers on files are in
[D597](../technical/d597-files-in-the-company-s-s3-bucket.md).

| # | Point | The owner's answer |
|---|---|---|
| 1 | One hosted offer ([D374](../vision/d374-revenue-and-pricing.md)) or several plans ([D399](../f22-unified-cost-management/d399-hosted-usage-billing.md)) | **One offer**: one price, one quota of AI, connectors and scraping, then billed per unit. The pages that mention several plans are corrected |
| 2 | Two website editors, in F11 and in F18 | **One editor, in F11**, for everyone: pages, blocks, themes and menus. F18 reuses it and adds what hosting brings: domain, DNS, certificates, mailboxes, publication checks and backups |
| 3 | The storage of files in the hosted edition | **An amount of GB is included, then billed per GB and month** at the published price. Warnings at 80 % and 100 %. No file is ever refused or deleted for that reason |
| 4 | Where the accounts of a group are consolidated, when each company has its own database | **In the parent company.** Each subsidiary accepts once to share, then sends the balances of its accounts, never its entries, through the API. A subsidiary can stop sharing |
| 5 | Who reads the public roadmap | **Anyone, without signing in**: the roadmap, the changelog and the declined requests, which hold no customer data. Voting needs a signed-in account |
| 6 | Who manages the time-off types, approval types, appraisal templates and recruitment stages | **HR, on one HR settings screen.** Each list starts with the values of the country pack. A value already used can be hidden, not deleted |
| 7 | The steps of a project's tasks | **Steps per project**, starting with To do, In progress, Blocked and Done. The project's manager can rename, add and order them. Each step counts as open or as done, so that reports stay comparable |
| 8 | What invoices a coworking membership and a basket subscription | **The general subscription contract**, which the sector record creates. The sector record keeps only what is special to it |
| 9 | The numbers of quotes, sales orders and delivery notes | **One sequence per kind of document and per year**, numbered from the draft (D-2026-0001 for a quote). Gaps are allowed. Invoices and credit notes keep their sequence without gaps |
| 10 | The availability of the hosted edition | **99.5 % a month.** Planned maintenance is on Sunday from 2:00 to 6:00 (Paris time), announced 7 days before and not counted. A self-hosted company has no promise, only the tools to measure it |
| 11 | The browsers and phones | **The last two major versions of Chrome, Edge, Firefox and Safari, and Firefox ESR. On phones, the last two major versions of iOS, and Android 12 or later.** An older browser gets a clear message |
| 12 | The account of a person who has left | **Reduced after 1 year**: the e-mail, the preferences and the sign-in history are erased. Only the name stays, on the records the person signed, for as long as the law keeps them |

## Decided by

The owner, on 2026-12-10: "Run a new inerview for filling all the remain gaps. Update the specs accordingly. If it needs
to add use cases, buisness rules and/or screen do it."

## Consequences

- **Point 1** corrects the pages of F20 and F22 that name several plans, and D399 is read as "the hosted offer".
- **Point 2** replaces the sentence of F18 that the open product has no site builder.
- **Point 3** adds the storage to the metered usages of F22.
- **Point 5** is an exception to [D592](../technical/d592-caller-from-a-verified-token-never-a-header.md), which asks
  every route but health for a verified caller: the three read-only routes of point 5 need none.
- **Points 4, 6 and 7** add use cases, business rules, entities and screens to F8 and F9.
- **Points 10 to 12** fill the pages of [Non-functional requirements](../../05-non-functional/README.md).

## Related

- [D597 Every file is in the S3 bucket of its company](../technical/d597-files-in-the-company-s-s3-bucket.md)
- [D598 Every table with its columns, keys and
  indexes](../technical/d598-every-table-with-its-columns-keys-and-indexes.md)
- [D575 The owner's answers of 2026-11-27 on the last open
  points](d575-answers-of-2026-11-27-on-the-last-open-points.md)

---

⬅️ [D575 The owner's answers of 2026-11-27 on the last open points](d575-answers-of-2026-11-27-on-the-last-open-points.md) ·
⬆️ [Up](README.md)
