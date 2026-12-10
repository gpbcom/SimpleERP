🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [Tables by service](README.md) › 🌐 Websites

# 🌐 Websites

**Status:** ✅ specified

What hosting adds around a website. Schema `websites`. The website, its pages, themes, menus and redirects are in
[Shop](shop.md), since D599 point 2. How to read the columns: [Tables by service](README.md#how-to-read-a-page).

## Entities

| Entity | Table | Kind | Database | Part of | Refers to | Note |
|---|---|---|---|---|---|---|
| [E-F18-01 Hosted website](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-01-hosted-website.md) | `shop.website` | same | company | - | - | Merged into [E-F11-01](../../../02-functional/f11-online-shop/data/e-f11-01-website.md) Website (D599) |
| [E-F18-02 Page](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-02-page.md) | `shop.web_page` | same | company | - | - | Merged into [E-F11-02](../../../02-functional/f11-online-shop/data/e-f11-02-web-page.md) Web page (D599) |
| [E-F18-03 Identity](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-03-identity.md) | `shop.theme` | same | company | - | - | Merged into [E-F11-28](../../../02-functional/f11-online-shop/data/e-f11-28-theme.md) Theme (D599) |
| [E-F18-04 Contact message](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-04-contact-message.md) | `contact_message` | record | closed service | - | `platform.company` | - |
| [E-F18-05 Job posting](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-05-job-posting.md) | `job_posting` | record | closed service | - | `hr.job_position`, `platform.company` | - |
| [E-F18-07 Domain](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-07-domain.md) | `domain` | record | closed service | - | `platform.company` | - |
| [E-F18-08 DNS record](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-08-dns-record.md) | `dns_record` | line | closed service | `domain` | - | - |
| [E-F18-09 TLS certificate](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-09-tls-certificate.md) | `tls_certificate` | record | closed service | - | `domain` | - |
| [E-F18-10 Publication check report](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-10-publication-check-report.md) | `publication_check` | entry | closed service | - | `shop.website`, `platform.company` | Site version is not an entity page; the site is referenced |
| [E-F18-11 Audience figure](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-11-audience-figure.md) | `audience_figure` | computed | closed service | - | `shop.website`, `platform.company` | Totals rebuilt from visits [E-F18-21](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-21-visit.md) |
| [E-F18-12 Uptime event](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-12-uptime-event.md) | `uptime_event` | entry | closed service | - | `shop.website`, `platform.company` | - |
| [E-F18-13 Blog article](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-13-blog-article.md) | `shop.web_page` | same | company | - | - | Merged into [E-F11-02](../../../02-functional/f11-online-shop/data/e-f11-02-web-page.md) Web page, kind article (D599) |
| [E-F18-14 Redirect](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-14-redirect.md) | `shop.redirect` | same | company | - | - | Merged into [E-F11-31](../../../02-functional/f11-online-shop/data/e-f11-31-redirect.md) Redirect (D599) |
| [E-F18-15 Mailbox](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-15-mailbox.md) | `mailbox` | record | closed service | - | `domain`, `identity.user_account`, `platform.company` | - |
| [E-F18-16 Spam hold](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-16-spam-hold.md) | `spam_hold` | record | closed service | - | `marketing.landing_page`, `platform.company` | Page says only "a site form"; closest entity is the F5 form |
| [E-F18-17 Sector template](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-17-sector-template.md) | `sector_template` | reference | closed service | - | - | Shipped with the sector pack |
| [E-F18-18 Search settings](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-18-search-settings.md) | `shop.website` | same | company | - | - | Merged into [E-F11-01](../../../02-functional/f11-online-shop/data/e-f11-01-website.md) Website (D599) |
| [E-F18-19 Site backup](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-19-site-backup.md) | - | external | - | - | `shop.website` | Daily site copy in object storage |
| [E-F18-20 Page test](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-20-page-test.md) | `page_test` | record | closed service | - | `shop.web_page`, `platform.company` | - |
| [E-F18-21 Visit](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-21-visit.md) | `site_visit` | record | closed service | - | `shop.website`, `marketing.contact`, `platform.company` | - |
| [E-F18-22 Accessibility statement](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-22-accessibility-statement.md) | `accessibility_statement` | document | closed service | - | `shop.website`, `platform.company` | - |
| [E-F18-23 Page audience](../../../02-functional/f18-hosted-websites-and-domains/data/e-f18-23-page-audience.md) | `page_audience` | record | closed service | - | `shop.web_page`, `identity.portal_account`, `platform.company` | One row per restricted page |

---

⬅️ [Support assistant](support-assistant.md) · ⬆️ [Up](README.md)
