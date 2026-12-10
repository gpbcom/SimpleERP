🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [Tables by service](README.md) › 🏢 Platform

# 🏢 Platform

**Status:** ✅ specified

The companies, where their data is, their copies and the installation. Schema `platform`. How to read the columns:
[Tables by service](README.md#how-to-read-a-page).

## Entities

| Entity | Table | Kind | Database | Part of | Refers to | Note |
|---|---|---|---|---|---|---|
| [E-F1-01 Company](../../../02-functional/f01-administration/data/e-f01-01-company.md) | `company` | record | installation | - | - | Owns the table over [E-T01-01](../../t01-companies-and-data-isolation/data/e-t01-01-company.md): fuller fields. One row per company database |
| [E-F1-02 Company site](../../../02-functional/f01-administration/data/e-f01-02-company-site.md) | `company_site` | record | company | - | `platform.company`, `identity.user_account` | - |
| [E-F1-11 Company template](../../../02-functional/f01-administration/data/e-f01-11-company-template.md) | `company_template` | record | installation | - | `company` | Overlaps [E-F21-03](../../../02-functional/f21-onboarding-and-modules/data/e-f21-03-set-up-template.md) and [E-F21-12](../../../02-functional/f21-onboarding-and-modules/data/e-f21-12-provider-set-up.md) (provider templates) |
| [E-F1-12 Provider session](../../../02-functional/f01-administration/data/e-f01-12-provider-session.md) | `provider_session` | record | company | - | `platform.company` | Owns the table over [E-T01-03](../../t01-companies-and-data-isolation/data/e-t01-03-provider-session.md). The user is of the provider's company, so both ids are kept |
| [E-F1-21 Company closing](../../../02-functional/f01-administration/data/e-f01-21-company-closing.md) | `company_closing` | record | installation | - | `company` | - |
| [E-F2-15 Sandbox](../../../02-functional/f02-no-code-configuration/data/e-f02-15-sandbox.md) | `platform.company_copy` | same | installation | - | - | Sandbox is a copy of the company: [E-T01-04](../../t01-companies-and-data-isolation/data/e-t01-04-copy-or-overlay.md) (copy or overlay) owns it |
| [E-F19-06 Try-out copy](../../../02-functional/f19-feature-factory/data/e-f19-06-try-out-copy.md) | `platform.company_copy` | same | installation | - | - | A copy made to try a feature |
| [E-T01-01 Company](../../t01-companies-and-data-isolation/data/e-t01-01-company.md) | `platform.company` | same | installation | - | - | Same item by D516 |
| [E-T01-02 Company stores](../../t01-companies-and-data-isolation/data/e-t01-02-company-stores.md) | `company_store` | record | installation | - | `company` | Names the company's database, bucket, vector collection and keys |
| [E-T01-03 Provider session](../../t01-companies-and-data-isolation/data/e-t01-03-provider-session.md) | `platform.provider_session` | same | company | - | - | Same item by D516 |
| [E-T01-04 Copy or overlay](../../t01-companies-and-data-isolation/data/e-t01-04-copy-or-overlay.md) | `company_copy` | record | installation | - | `company` | Owns the table over [E-F2-15](../../../02-functional/f02-no-code-configuration/data/e-f02-15-sandbox.md) (sandbox) as copy or overlay |
| [E-T09-01 Server installation](../../t09-install-backups-and-updates/data/e-t09-01-server-installation.md) | `server_installation` | record | installation | - | - | - |
| [E-T09-02 Restore point](../../t09-install-backups-and-updates/data/e-t09-02-restore-point.md) | `restore_point` | entry | installation | - | `company` | Backup itself is in object storage |
| [E-T09-03 Upgrade run](../../t09-install-backups-and-updates/data/e-t09-03-upgrade-run.md) | `upgrade_run` | record | installation | - | - | - |
| [E-T09-04 Namespace access grant](../../t09-install-backups-and-updates/data/e-t09-04-namespace-access-grant.md) | `namespace_access_grant` | record | installation | - | `identity.service_account`, `company` | Read-only grant that expires |

---

⬅️ [Payroll](payroll.md) · ⬆️ [Up](README.md) · ➡️ [Plugins](plugins.md)
