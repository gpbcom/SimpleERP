🏠 [Specs](../README.md) › ⚙️ Technical capabilities

# ⚙️ Technical capabilities

**Status:** ✅ specified

What the platform provides, invisible to business users.

## Dependency graph

An arrow says "uses". T1, T2 and T3 are the foundations that every other technical capability uses: the company
context, who is signed in and the audit trail. The other arrows come from the interface and requirement pages of each
capability: the MCP and A2A gateway builds on the API; connectors act through the one action contract of the API and MCP
and read official sources from the legal corpora; the RAG platform and maps read documents through the AI providers;
events of companies, plugins and laws feed the notification service. T9 installs and runs every capability.

```mermaid
flowchart TD
  subgraph FOUND["Foundations: T4 to T13 all use them"]
    T1["T1 Companies and isolation"]
    T2["T2 Identity and access"]
    T3["T3 Audit trail"]
  end
  OTHERS["T4 to T13"] --> FOUND
  T4["T4 Plugin runtime"]
  T5["T5 API and webhooks"]
  T6["T6 MCP and A2A gateway"]
  T7["T7 AI providers and models"]
  T8["T8 RAG platform"]
  T10["T10 Translations and notifications"]
  T11["T11 Legal corpora"]
  T12["T12 Connectors and scrapers"]
  T13["T13 Maps and geodata"]
  T9["T9 Install, backups and updates"]
  T6 --> T5
  T12 --> T5
  T12 --> T6
  T12 --> T11
  T8 --> T7
  T13 --> T7
  T4 --> T10
  T11 --> T10
  FOUND --> T10
  T9 -. installs and runs .-> FOUND
```

The features that use each capability, from the "Technical capabilities used" section of each feature page (the
[functional dependency graph](../02-functional/README.md#dependency-graph) groups the other direction):

| Capability | Used by |
|---|---|
| T1 Companies and data isolation | F1, F21, F23 |
| T2 Identity and access engine | F1, F2, F3, F4, F6, F9, F15, F24 |
| T3 Audit trail | F1, F2, F3, F4, F6, F7, F8, F10, F15, F16, F20, F22, F25 |
| T4 Plugin runtime | F2, F14, F19, F21, F22 |
| T5 API and webhooks | F2, F5, F18, F19 |
| T6 MCP and A2A gateway | F1, F3, F4, F16, F23, F24, F25 |
| T7 AI providers and models | F1, F3, F4, F5, F7, F8, F9, F11, F12, F15, F16, F17, F19, F20, F22, F23, F24, F25 |
| T8 RAG platform (Milvus) | F3, F4, F15, F16, F17, F20 |
| T9 Install, backups and updates | F18, F19, F20, F25 |
| T10 Translations and notifications | F1, F18, F21 |
| T11 Legal corpora | F10, F11, F12, F13, F14, F15, F17, F21, F23 |
| T12 Connectors and scrapers | F5, F6, F7, F8, F9, F10, F11, F12, F13, F14, F16, F17, F18, F22, F24 |
| T13 Maps and geodata | no feature page names it; it serves the planning screens (D517) |

## Technical challenges

Read first: the [technical challenges](challenges/README.md) the functional side brings (TC-01 to TC-24), each mapped to
the interviews below.

## Technical design topics

Cross-cutting design, interviewed before T1 to T11 (D146 to D148; seven more rounds added on 2026-11-12, PLAN D35 and
D39). Each
topic is written in the
"Target design" section of its docs/technical chapter (D147).

| Step | Topic | Chapter | Status |
|---|---|---|---|
| 19a | Architecture and scalability | [docs/technical](../../technical/architecture/architecture.md) | ✅ |
| 19v | Back end | [docs/technical](../../technical/architecture/backend.md) | ✅ |
| 19w | Front end | [docs/technical](../../technical/architecture/frontend.md) | ✅ |
| 19b | Performance and capacity | [docs/technical](../../technical/infrastructure/performance-and-capacity.md) | ✅ |
| 19c | Storage: data model, database choice (SQL or NoSQL), database configuration and security, file and object storage (D189) | [docs/technical](../../technical/data/data-model.md) and [storage](../../technical/data/storage.md) | ✅ |
| 19d | API design and contracts | [docs/technical](../../technical/interfaces/api.md) | ✅ |
| 19x | MCP | [docs/technical](../../technical/interfaces/mcp.md) | ✅ |
| 19y | A2A | [docs/technical](../../technical/interfaces/a2a.md) | ✅ |
| 19e | Configuration | [docs/technical](../../technical/architecture/configuration.md) | ✅ |
| 19f | Security | [docs/technical](../../technical/security/security.md) | ✅ |
| 19g | Supply chain and licences | [docs/technical](../../technical/security/supply-chain-and-licences.md) | ✅ |
| 19h | Observability (Loki, Prometheus, Grafana) | [docs/technical](../../technical/operations/observability.md) | ✅ |
| 19i | AI operations | [docs/technical](../../technical/operations/ai-operations.md) | ✅ |
| 19j | CI/CD and deployment (OVHcloud, Scaleway, self-hosted; Terraform by default) | [docs/technical](../../technical/delivery/ci-cd-and-stages.md) and [deployment](../../technical/infrastructure/deployment.md) | ✅ |
| 19z | DevOps | [docs/technical](../../technical/operations/devops.md) | ✅ |
| 19za | Infrastructure deployment | [docs/technical](../../technical/infrastructure/infrastructure.md) | ✅ |
| 19zb | Repository layout | [docs/technical](../../technical/architecture/repository-layout.md) | ✅ |
| 19k | Backups, recovery and upgrades | [docs/technical](../../technical/operations/operations.md) | ✅ |
| 19l | Release and versioning | [docs/technical](../../technical/delivery/release-and-versioning.md) | ✅ |
| 19m | Data migration from other ERPs | [docs/technical](../../technical/data/data-migration.md) | ✅ |
| 19n | Plugin SDK and developer experience | [docs/technical](../../technical/interfaces/plugin-sdk.md) | ✅ |
| 19o | Tests: unit, GUI, E2E and load | [docs/technical](../../technical/delivery/tests-and-traceability.md) | ✅ |

## Contents

| | ID | Page | Status |
|---|---|---|---|
| 🧗 |  | [Technical challenges from the functional side](challenges/README.md) | ✅ |
| 🏢 | T1 | [Companies and data isolation](t01-companies-and-data-isolation/README.md) | ✅ |
| 🔐 | T2 | [Identity and access engine](t02-identity-and-access/README.md) | ✅ |
| 🧾 | T3 | [Audit trail](t03-audit-trail/README.md) | ✅ |
| 🔌 | T4 | [Plugin runtime](t04-plugin-runtime/README.md) | ✅ |
| 🔗 | T5 | [API and webhooks](t05-api-and-webhooks/README.md) | ✅ |
| 🛰️ | T6 | [MCP and A2A gateway](t06-mcp-and-a2a-gateway/README.md) | ✅ |
| 🧠 | T7 | [AI providers and models](t07-ai-providers-and-models/README.md) | ✅ |
| 📚 | T8 | [RAG platform (Milvus)](t08-rag-platform/README.md) | ✅ |
| 🚀 | T9 | [Install, backups and updates](t09-install-backups-and-updates/README.md) | ✅ |
| 🌐 | T10 | [Translations and notifications](t10-translations-and-notifications/README.md) | ✅ |
| 🏛️ | T11 | [Legal corpora](t11-legal-corpora/README.md) | ✅ |
| 🕸️ | T12 | [Connectors and scrapers](t12-connectors-and-scrapers/README.md) | ✅ |
| 🗺️ | T13 | [Maps and geodata](t13-maps-and-geodata/README.md) | ✅ |
| 🗃️ |  | [Data model](data-model/README.md) | ✅ |

---

⬅️ [Functional capabilities](../02-functional/README.md) · ⬆️ [Up](../README.md) · ➡️ [UX](../04-ux/README.md)
