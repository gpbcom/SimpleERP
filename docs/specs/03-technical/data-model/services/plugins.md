🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ [Tables by service](README.md) › 🔌 Plugins

# 🔌 Plugins

**Status:** ✅ specified

The modules and plugins a company uses. Schema `plugins`. How to read the columns:
[Tables by service](README.md#how-to-read-a-page).

## Entities

| Entity | Table | Kind | Database | Part of | Refers to | Note |
|---|---|---|---|---|---|---|
| [E-F14-02 Plugin installation](../../../02-functional/f14-plugin-store/data/e-f14-02-plugin-installation.md) | `plugin_installation` | record | company | - | `platform.company`, `store.store_listing`, `store.plugin_version`, `store.rollout`, `store.trial` | Modules too, with their state: what a company has on or off |
| [E-F14-20 Rollback point](../../../02-functional/f14-plugin-store/data/e-f14-20-rollback-point.md) | `rollback_point` | line | company | `plugin_installation` | - | Snapshot file is in object storage |
| [E-F21-04 Module activation](../../../02-functional/f21-onboarding-and-modules/data/e-f21-04-module-activation.md) | `plugins.plugin_installation` | same | company | - | - | A module on or off: same as plugin installation ([E-T04-03](../../t04-plugin-runtime/data/e-t04-03-plugin-installation.md) says module or plugin) |
| [E-F21-05 Module dependency](../../../02-functional/f21-onboarding-and-modules/data/e-f21-05-module-dependency.md) | `module_dependency` | line | installation | `module` | - | [E-T04-01](../../t04-plugin-runtime/data/e-t04-01-module.md) holds depends on |
| [E-T04-01 Module](../../t04-plugin-runtime/data/e-t04-01-module.md) | `module` | reference | installation | - | - | Functional modules shipped with the product |
| [E-T04-03 Plugin installation](../../t04-plugin-runtime/data/e-t04-03-plugin-installation.md) | `plugins.plugin_installation` | same | company | - | - | F14-02 has the fuller fields; its service (plugins or store) is for F14 to confirm |
| [E-T04-04 Plugin limits](../../t04-plugin-runtime/data/e-t04-04-plugin-limits.md) | `plugin_limit` | setting | company | - | `store.store_listing` | - |

---

⬅️ [Platform](platform.md) · ⬆️ [Up](README.md) · ➡️ [Till](pos.md)
