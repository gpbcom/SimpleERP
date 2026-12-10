🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [Tables by service](README.md) › 🚀 Onboarding

# 🚀 Onboarding

**Status:** ✅ specified

The start of a company and its migration. Schema `onboarding`. How to read the columns:
[Tables by service](README.md#how-to-read-a-page).

## Entities

| Entity | Table | Kind | Database | Part of | Refers to | Note |
|---|---|---|---|---|---|---|
| [E-F21-01 Onboarding progress](../../../02-functional/f21-onboarding-and-modules/data/e-f21-01-onboarding-progress.md) | `onboarding_progress` | record | company | - | `module_guide` | - |
| [E-F21-02 Company profile](../../../02-functional/f21-onboarding-and-modules/data/e-f21-02-company-profile.md) | `company_profile` | setting | company | - | - | Overlaps [E-F1-01](../../../02-functional/f01-administration/data/e-f01-01-company.md) (sector, country) |
| [E-F21-03 Set-up template](../../../02-functional/f21-onboarding-and-modules/data/e-f21-03-set-up-template.md) | `setup_template` | reference | installation | - | - | Overlaps [E-F1-11](../../../02-functional/f01-administration/data/e-f01-11-company-template.md) and [E-F21-12](../../../02-functional/f21-onboarding-and-modules/data/e-f21-12-provider-set-up.md) |
| [E-F21-07 Import job](../../../02-functional/f21-onboarding-and-modules/data/e-f21-07-import-job.md) | `import_job` | record | company | - | `migration_source` | - |
| [E-F21-09 Demo data set](../../../02-functional/f21-onboarding-and-modules/data/e-f21-09-demo-data-set.md) | `demo_data_set` | record | company | - | - | - |
| [E-F21-10 Tour](../../../02-functional/f21-onboarding-and-modules/data/e-f21-10-tour.md) | `tour` | reference | installation | - | - | Shipped by the product |
| [E-F21-11 Legal check item](../../../02-functional/f21-onboarding-and-modules/data/e-f21-11-legal-check-item.md) | `legal_check_item` | record | company | - | `legal.country_rule` | - |
| [E-F21-12 Provider set-up](../../../02-functional/f21-onboarding-and-modules/data/e-f21-12-provider-set-up.md) | `provider_setup` | record | installation | - | `setup_template`, `platform.company` | - |
| [E-F21-13 Onboarding figure](../../../02-functional/f21-onboarding-and-modules/data/e-f21-13-onboarding-figure.md) | `onboarding_figure` | computed | company | - | - | - |
| [E-F21-14 Migration source](../../../02-functional/f21-onboarding-and-modules/data/e-f21-14-migration-source.md) | `migration_source` | record | company | - | `onboarding.migration_guide` | - |
| [E-F21-15 Opening balance check](../../../02-functional/f21-onboarding-and-modules/data/e-f21-15-opening-balance-check.md) | `opening_balance_check` | record | company | - | - | Accountant explains differences, so not computed |
| [E-F21-16 Language setting](../../../02-functional/f21-onboarding-and-modules/data/e-f21-16-language-setting.md) | `language_setting` | setting | company | - | `identity.user_account` | Scope company or user |
| [E-F21-17 Migration guide](../../../02-functional/f21-onboarding-and-modules/data/e-f21-17-migration-guide.md) | `migration_guide` | reference | installation | - | - | - |
| [E-F21-18 Module guide](../../../02-functional/f21-onboarding-and-modules/data/e-f21-18-module-guide.md) | `module_guide` | record | company | - | `plugins.plugin_installation` | Questions are shipped, the done state is the company's |
| [E-F21-19 Expert session](../../../02-functional/f21-onboarding-and-modules/data/e-f21-19-expert-session.md) | `expert_session` | record | company | - | `onboarding_progress`, `store.partner_listing` | - |
| [E-F21-20 Cutover plan](../../../02-functional/f21-onboarding-and-modules/data/e-f21-20-cutover-plan.md) | `cutover_plan` | record | company | - | `onboarding_progress`, `migration_source`, `opening_balance_check` | Steps are child rows |
| [E-F21-21 Parallel run](../../../02-functional/f21-onboarding-and-modules/data/e-f21-21-parallel-run.md) | `parallel_run` | record | company | - | `migration_source`, `opening_balance_check` | Measures are child rows |

---

⬅️ [Notifications](notifications.md) · ⬆️ [Up](README.md) · ➡️ [Payroll](payroll.md)
