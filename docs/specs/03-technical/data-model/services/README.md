🏠 [Specs](../../../README.md) › ⚙️ [Technical capabilities](../../README.md) › 🗃️ [Data model](../README.md) ›
🗃️ Tables by service

# 🗃️ Tables by service

**Status:** ✅ specified

Every entity of the specifications, but those of the sectors, under the service that owns its table. The sectors are in
[Tables by sector](../sectors/README.md).

## How to read a page

| Column | Says |
|---|---|
| Entity | The page of the entity, with its fields and its life |
| Table | Its table. For `same`, the table of the entity it repeats |
| Kind | What the rows are, which sets the [rules of the table](../README.md#kinds) |
| Database | Where the table is: [one of the four databases](../README.md#databases) |
| Part of | For a `line`, its parent, deleted with it |
| Refers to | The tables it points to. `customer` alone is in the same schema: a foreign key. `sales.customer` is in another one: its id only |

## Contents

| | Service | Holds |
|---|---|---|
| 📚 | [Accounting](accounting.md) | Accounts, entries, banks, taxes and closings |
| 🛠️ | [Administration](admin.md) | The rules an administrator sets: reviews, retention, sharing |
| 🤖 | [AI](ai.md) | The AI assistants, their models, prompts and evaluations |
| 🧾 | [Audit](audit.md) | The audit trail |
| 💶 | [Billing](billing.md) | What the paid services cost, and who pays |
| 🔭 | [Competition](competition.md) | What is known of the competitors |
| 🧩 | [Configuration](config.md) | Custom fields, record types, forms, workflows and translations |
| 🕸️ | [Connectors](connectors.md) | The connectors and their runs |
| ⚙️ | [DevOps](devops.md) | Customer requests, agent runs and vulnerability cases |
| 🏗️ | [Factory](factory.md) | The feature factory |
| 🔗 | [Gateway](gateway.md) | API clients, webhooks and the calls of outside agents |
| 👥 | [HR](hr.md) | Employees, contracts, time and leave |
| 🔐 | [Identity](identity.md) | Users, roles, sign-in and sessions |
| 🔄 | [Integrations](integrations.md) | The tools a company connects and what is exchanged |
| ⚖️ | [Legal](legal.md) | Law, contracts, duties and corporate life |
| 🏭 | [Manufacturing](manufacturing.md) | Bills of materials, work orders and quality |
| 🗺️ | [Maps](maps.md) | Places, layers and routes |
| 📣 | [Marketing](marketing.md) | Contacts, campaigns and events |
| 🎙️ | [Meetings](meetings.md) | Meetings, recordings and their follow-up |
| 🔔 | [Notifications](notifications.md) | Notifications and how each user wants them |
| 🚀 | [Onboarding](onboarding.md) | The start of a company and its migration |
| 💰 | [Payroll](payroll.md) | Payslips, pay runs and declarations |
| 🏢 | [Platform](platform.md) | The companies, where their data is, their copies and the installation |
| 🔌 | [Plugins](plugins.md) | The modules and plugins a company uses |
| 🧾 | [Till](pos.md) | Tills, receipts and cards |
| 📐 | [Projects](projects.md) | Projects, tasks and their resources |
| 📥 | [Purchasing](purchasing.md) | Suppliers, purchase orders and their invoices |
| 🔎 | [RAG](rag.md) | The indexing jobs; the index itself is in the vector store |
| 🛒 | [Sales](sales.md) | Customers, quotes, orders, invoices and payments |
| 🛍️ | [Shop](shop.md) | The online shop |
| 🔮 | [Simulation](simulation.md) | Forecasts, scenarios and valuations |
| 📦 | [Stock](stock.md) | Items, locations, lots and movements |
| 🏬 | [Plugin store](store.md) | The plugin store: listings, versions, licences and payouts |
| 🎧 | [Support](support.md) | Tickets, knowledge and service levels |
| 💬 | [Support assistant](support-assistant.md) | The support assistant |
| 🌐 | [Websites](websites.md) | The hosted websites |

---

⬅️ [The DevOps database](../devops-database.md) · ⬆️ [Up](../README.md) · ➡️ [Tables by sector](../sectors/README.md)
