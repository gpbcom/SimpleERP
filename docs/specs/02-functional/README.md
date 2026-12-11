🏠 [Specs](../README.md) › 🧩 Functional capabilities

# 🧩 Functional capabilities

**Status:** ✅ specified

What users do. One folder per capability.

## Business areas

Every area below is in the first version, built on the platform described in [Capabilities](#build-order). The
first four are built in this order, each one using the previous ones:

1. **Customers and sales:** customers and contacts, quotes, orders, invoices, payments received.
2. **Purchasing and stock:** suppliers, purchase orders, receipts, stock levels and movements.
3. **Accounting:** ledger, VAT, bank reconciliation, accounting exports.
4. **HR and projects:** employees, time off, timesheets, projects and their profitability.

Also in the first version, built last as plugins: **point of sale**, an **online shop**, **manufacturing** and
**payroll**.

## Extension

- **No-code configuration:** a business user adds custom fields, statuses, forms, document templates and simple
  workflows from the screens, without a developer.
- **Plugins:** developers write installable modules (entities, screens, business rules) against a stable API, without
  changing the core.
- **API and webhooks:** a documented REST API and webhooks for other tools, such as an online shop, a bank or BI.
- **Sector packs:** ready-made sets of configuration and plugins that adapt the ERP to one field, such as
  construction, retail, services or home care.
- **MCP and A2A, both ways:** the ERP calls external MCP servers and A2A agents (GitHub, Crunchbase…) set up by an
  administrator, and it is itself an MCP server and an A2A agent, so that external assistants can query it and act on
  it within the user's permissions.

## AI

- **Assistant:** a chatbot that answers questions from the knowledge held in the ERP, within the user's permissions.
- **Meetings:** transcripts and summaries of Google Meet, Microsoft Teams and Zoom meetings, with summaries each user
  can customise to their needs. A meeting comes in two ways:
  - imported from the transcript or recording the platform already made, through the user's linked account;
  - recorded by a self-hosted bot that joins the meeting as a participant.
- **Where the AI runs:** local open models by default, so that no data leaves the server. An administrator may switch
  a feature to an external provider (such as Claude, OpenAI or Mistral) with their own key.

## Build order

See the [roadmap](../00-vision/roadmap/roadmap.md) for the build steps of every capability.

**Plugins prove the platform:** X1 to X4 are built only on the public plugin API, like a third party would. Whatever
they need that the API lacks is added to the API, never reached around it. X1 to X4 are now F10 to F13. See
[D26](../06-decisions/foundations/d26-technical-and-functional-capabilities.md).

## Dependency graph

How the functional capabilities depend on the technical ones. An arrow says that a group of features uses a group of
technical capabilities, as the "Technical capabilities used" section of each feature page lists. The groups only keep
the graph readable: the table under it gives the exact list of each feature.

```mermaid
flowchart LR
  G1["Administration and configuration"]
  G2["Assistant and meetings"]
  G3["Business: social media, sales, purchasing, accounting, HR"]
  G4["Plugins: point of sale, online shop, manufacturing, payroll"]
  G5["Ecosystem and intelligence: store, legal, support, competitors, simulation, hub"]
  G6["Hosted edition: websites, factory, support, onboarding, costs, DevOps agents"]
  H1["Foundations<br/>T1, T2, T3"]
  H2["Platform runtime<br/>T4, T5, T6"]
  H3["AI<br/>T7, T8"]
  H4["Operations and rules<br/>T9, T10, T11"]
  H5["Outside world<br/>T12, T13"]
  G1 --> H1
  G1 --> H2
  G1 --> H3
  G1 --> H4
  G2 --> H1
  G2 --> H2
  G2 --> H3
  G3 --> H1
  G3 --> H2
  G3 --> H3
  G3 --> H5
  G4 --> H1
  G4 --> H3
  G4 --> H4
  G4 --> H5
  G5 --> H1
  G5 --> H2
  G5 --> H3
  G5 --> H4
  G5 --> H5
  G6 --> H1
  G6 --> H2
  G6 --> H3
  G6 --> H4
  G6 --> H5
```

| Group | Features |
|---|---|
| G1 | F1, F2 |
| G2 | F3, F4 |
| G3 | F5, F6, F7, F8, F9 |
| G4 | F10, F11, F12, F13 |
| G5 | F14, F15, F16, F17, F23, F24 |
| G6 | F18, F19, F20, F21, F22, F25 |

| Feature | Technical capabilities used |
|---|---|
| F1 Administration | T1, T2, T3, T6, T7, T10 |
| F2 No-code configuration | T2, T3, T4, T5 |
| F3 Assistant | T2, T3, T6, T7, T8 |
| F4 Meetings | T2, T3, T6, T7, T8 |
| F5 Social media and marketing | T5, T7, T12 |
| F6 Customers and sales | T2, T3, T12 |
| F7 Purchasing and stock | T3, T7, T12 |
| F8 Accounting | T3, T7, T12 |
| F9 HR and projects | T2, T7, T12 |
| F10 Point of sale (plugin) | T3, T11, T12 |
| F11 Online shop (plugin) | T7, T11, T12 |
| F12 Manufacturing (plugin) | T7, T11, T12 |
| F13 Payroll (plugin) | T11, T12 |
| F14 Plugin store | T4, T11, T12 |
| F15 Legal assistant | T2, T3, T7, T8, T11 |
| F16 Customer support agents | T3, T6, T7, T8, T12 |
| F17 Competitive analysis | T7, T8, T11, T12 |
| F18 Hosted websites and domains (hosted edition) | T5, T9, T10, T12 |
| F19 Feature factory (hosted edition) | T4, T5, T7, T9 |
| F20 Hosted support assistant (hosted edition) | T3, T7, T8, T9 |
| F21 Onboarding and module activation | T1, T4, T10, T11 |
| F22 Unified platform cost management | T3, T4, T7, T12 |
| F23 What-if simulation and impact | T1, T6, T7, T11 |
| F24 Integrations hub | T2, T6, T7, T12 |
| F25 DevOps agents (hosted edition) | T3, T6, T7, T9 |

The company context (T1) and the rights (T2) serve every feature, even where its page does not name them (REQ-T01-02);
the table lists only what each feature page names. The other direction is the
[technical dependency graph](../03-technical/README.md#dependency-graph).

## Contents

| | ID | Page | Status |
|---|---|---|---|
| 🛡️ | F1 | [Administration](f01-administration/README.md) | ✅ |
| 🔧 | F2 | [No-code configuration](f02-no-code-configuration/README.md) | ✅ |
| 🤖 | F3 | [Assistant](f03-assistant/README.md) | ✅ |
| 🎙️ | F4 | [Meetings](f04-meetings/README.md) | ✅ |
| 📣 | F5 | [Social media](f05-social-media/README.md) | ✅ |
| 🛒 | F6 | [Customers and sales](f06-customers-and-sales/README.md) | ✅ |
| 📦 | F7 | [Purchasing and stock](f07-purchasing-and-stock/README.md) | ✅ |
| 📒 | F8 | [Accounting](f08-accounting/README.md) | ✅ |
| 👥 | F9 | [HR and projects](f09-hr-and-projects/README.md) | ✅ |
| 🏪 | F10 | [Point of sale (plugin)](f10-point-of-sale/README.md) | ✅ |
| 🛍️ | F11 | [Online shop (plugin)](f11-online-shop/README.md) | ✅ |
| 🏭 | F12 | [Manufacturing (plugin)](f12-manufacturing/README.md) | ✅ |
| 💶 | F13 | [Payroll (plugin)](f13-payroll/README.md) | ✅ |
| 🧰 | F14 | [Plugin store](f14-plugin-store/README.md) | ✅ |
| ⚖️ | F15 | [Legal assistant](f15-legal-assistant/README.md) | ✅ |
| 🎧 | F16 | [Customer support agents](f16-customer-support-agents/README.md) | ✅ |
| 🔭 | F17 | [Competitive analysis](f17-competitive-analysis/README.md) | ✅ |
| 🌐 | F18 | [Hosted websites and domains (hosted edition)](f18-hosted-websites-and-domains/README.md) | ✅ |
| 🏭 | F19 | [Feature factory (hosted edition)](f19-feature-factory/README.md) | ✅ |
| 🛟 | F20 | [Hosted support assistant (hosted edition)](f20-hosted-support-assistant/README.md) | ✅ |
| 🧭 | F21 | [Onboarding and module activation](f21-onboarding-and-modules/README.md) | ✅ |
| 💸 | F22 | [Unified platform cost management](f22-unified-cost-management/README.md) | ✅ |
| 🔮 | F23 | [What-if simulation and impact](f23-what-if-simulation/README.md) | ✅ |
| 🔌 | F24 | [Integrations hub](f24-integrations-hub/README.md) | ✅ |
| 🤖 | F25 | [DevOps agents (hosted edition)](f25-devops-agents/README.md) | ✅ |

After F21: the [technical challenges](../03-technical/challenges/README.md) these capabilities bring to the platform.

---

⬅️ [Users](../01-users/README.md) · ⬆️ [Up](../README.md) · ➡️ [Technical capabilities](../03-technical/README.md)
