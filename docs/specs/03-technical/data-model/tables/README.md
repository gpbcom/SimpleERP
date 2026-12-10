🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ The tables, schema by schema

# 🗃️ The tables, schema by schema

**Status:** ✅ specified

Every table of SimpleERP but those of the DevOps database, with its columns, its rules, its keys and the query each index
serves ([D598](../../../06-decisions/technical/d598-every-table-with-its-columns-keys-and-indexes.md)). They follow the
[rules of the data model](../README.md#rules). The [interactive page](../data-model.html) shows the same tables with the
links between them. Download it and open it in a browser.

A ticket that builds or changes a table writes it here first, then in `common-storage-lib`.

## How to read a table

| Part | Says |
|---|---|
| Kind | What the rows are, which sets the [rules of the table](../README.md#kinds) |
| Database | Where the table is: [one of the four databases](../README.md#databases) |
| Frozen | The states in which a document still changes freely. Afterwards, only its state and the columns that say so can |
| Check | A constraint on several columns, as PostgreSQL has it |
| Filtered without an index | A filter of a list that reads the rows, because row-level security keeps PostgreSQL from using an index on it |
| Empty | Whether the value may be missing |
| Rule | A constraint of the database first, then what the value is |
| `proposed`, in a rule | No specification names the column. The ticket that builds the table confirms it |
| The id of a table | A link to another schema or another database: the id only, with no foreign key |

PostgreSQL reads an index in both directions, so one index serves oldest first and newest first. The table `outbox_event`
of each schema is described once, in [the data model](../README.md#the-outbox-in-every-schema).

## Contents

| | Page | Schema | Tables |
|---|---|---|---|
| 📚 | [Accounting](accounting.md) | `accounting` | 88 |
| 🛠️ | [Administration](admin.md) | `admin` | 9 |
| 🤖 | [AI](ai.md) | `ai` | 46 |
| 🧾 | [Audit](audit.md) | `audit` | 5 |
| 💶 | [Billing](billing.md) | `billing` | 23 |
| 🔭 | [Competition](competition.md) | `competition` | 32 |
| 🧩 | [Configuration](config.md) | `config` | 93 |
| 🕸️ | [Connectors](connectors.md) | `connectors` | 15 |
| 🏗️ | [Factory](factory.md) | `factory` | 22 |
| 🔗 | [Gateway](gateway.md) | `gateway` | 10 |
| 👥 | [HR](hr.md) | `hr` | 95 |
| 🔐 | [Identity](identity.md) | `identity` | 23 |
| 🔄 | [Integrations](integrations.md) | `integrations` | 13 |
| ⚖️ | [Legal](legal.md) | `legal` | 40 |
| 🏭 | [Manufacturing](manufacturing.md) | `manufacturing` | 50 |
| 🗺️ | [Maps](maps.md) | `maps` | 7 |
| 📣 | [Marketing](marketing.md) | `marketing` | 48 |
| 🎙️ | [Meetings](meetings.md) | `meetings` | 63 |
| 🔔 | [Notifications](notifications.md) | `notifications` | 2 |
| 🚀 | [Onboarding](onboarding.md) | `onboarding` | 26 |
| 💰 | [Payroll](payroll.md) | `payroll` | 43 |
| 🏢 | [Platform](platform.md) | `platform` | 15 |
| 🔌 | [Plugins](plugins.md) | `plugins` | 5 |
| 🧾 | [Till](pos.md) | `pos` | 38 |
| 📐 | [Projects](projects.md) | `projects` | 15 |
| 📥 | [Purchasing](purchasing.md) | `purchasing` | 23 |
| 🔎 | [RAG](rag.md) | `rag` | 1 |
| 🛒 | [Sales](sales.md) | `sales` | 62 |
| 🛍️ | [Shop](shop.md) | `shop` | 60 |
| 🔮 | [Simulation](simulation.md) | `simulation` | 24 |
| 📦 | [Stock](stock.md) | `stock` | 32 |
| 🏬 | [Plugin store](store.md) | `store` | 30 |
| 🎧 | [Support](support.md) | `support` | 28 |
| 💬 | [Support assistant](support-assistant.md) | `support_assistant` | 29 |
| 🌐 | [Websites](websites.md) | `websites` | 21 |
| 🏗️ | [SC01 Construction](sc01.md) | `sc01` | 30 |
| 🛍️ | [SC02 Retail](sc02.md) | `sc02` | 13 |
| 💼 | [SC03 Services](sc03.md) | `sc03` | 23 |
| 🏠 | [SC04 Home care](sc04.md) | `sc04` | 20 |
| 🏭 | [SC05 Manufacturing](sc05.md) | `sc05` | 18 |
| 🍽️ | [SC06 Restaurant and hospitality](sc06.md) | `sc06` | 20 |
| 🚛 | [SC07 Transport and logistics](sc07.md) | `sc07` | 27 |
| 🤲 | [SC08 Non-profit association](sc08.md) | `sc08` | 25 |
| 🩺 | [SC09 Health practices](sc09.md) | `sc09` | 32 |
| 🏘️ | [SC10 Real estate](sc10.md) | `sc10` | 24 |
| ⚖️ | [SC11 Professional firms](sc11.md) | `sc11` | 24 |
| 🎓 | [SC12 Education and training](sc12.md) | `sc12` | 28 |
| 🌾 | [SC13 Agriculture and food](sc13.md) | `sc13` | 23 |
| 💻 | [SC14 IT and software](sc14.md) | `sc14` | 21 |
| 📦 | [SC15 Wholesale and distribution](sc15.md) | `sc15` | 16 |
| 🎭 | [SC16 Events and culture](sc16.md) | `sc16` | 23 |
| 💇 | [SC17 Beauty and wellness](sc17.md) | `sc17` | 20 |
| 🏋️ | [SC18 Sports and fitness](sc18.md) | `sc18` | 25 |
| 🔧 | [SC19 Trades and home services](sc19.md) | `sc19` | 24 |
| 🏛️ | [SC20 Public bodies](sc20.md) | `sc20` | 29 |

---

⬅️ [Tables by sector](../sectors/README.md) · ⬆️ [Up](../README.md) · ➡️ [Accounting](accounting.md)
