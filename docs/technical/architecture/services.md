# The back-end services

What each back-end service of `backend/<service>/` holds, which roadmap tickets build it, and where its state lives.
Every service has the layers of [Architecture](architecture.md) (`api`, `service`, `storage`, `utils`), its models in
`erp_models`, and one image of its own ([Repository layout](repository-layout.md)). The services are cut by business
domain, about 29 of them ([D405](../../specs/06-decisions/technical/d405-architecture-and-scalability.md)), and
`planning` beside them ([D606](../../specs/06-decisions/technical/d606-a-planning-service-for-planning-calculation-and-scheduling.md)).

The tickets named here are the rows of the roadmap's phase pages and of its ticket graph,
`docs/specs/00-vision/roadmap/phases/gantt/ticket-graph.json`. A ticket that touches several folders is named under
each of them.

## Stateless services

**Every service is stateless and scales horizontally; workers scale on queue length**
([Architecture](architecture.md), "Reference sizes", [D405](../../specs/06-decisions/technical/d405-architecture-and-scalability.md)).
A service keeps nothing between two requests: any replica answers any request, and a pod that stops loses nothing.
The state lives in the stores beside the services:

| State | Where it lives |
| --- | --- |
| Business data, one database per company | PostgreSQL, through CloudNativePG ([D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md)) |
| Files, recordings and screenshots | The company's bucket, on an S3-compatible server |
| Vectors | Milvus, one collection per company |
| Sessions, rights, country-pack values and hot reads | The in-memory cache (for example Valkey), every key prefixed by the company and invalidated by events ([Performance and capacity](../infrastructure/performance-and-capacity.md), [D408](../../specs/06-decisions/technical/d408-performance-and-profiles.md)) |
| Customer credentials | OpenBao |
| Events | The event bus, fed by each service's outbox |
| Long runs (planning, the connector factory, imports) | The durable workflow engine, which resumes a run after a restart |
| Users and their sign-in | Keycloak, on its own database |

- The gateway, the MCP servers, the A2A agents and the AI gateway are pods behind Kubernetes Services, autoscaled by
  KEDA ([Infrastructure](../infrastructure/infrastructure.md), [D411](../../specs/06-decisions/technical/d411-mcp-server-and-client.md),
  [D412](../../specs/06-decisions/technical/d412-a2a-agents.md), [D417](../../specs/06-decisions/technical/d417-ai-operations-design.md)).
  MCP is served over Streamable HTTP without a session held by the server.
- `maps` and `ai` load read-only data when they start (the tiles and routing graphs built from OpenStreetMap, the
  local model weights). Their replicas start more slowly, but each one answers any request.
- The connector sandbox keeps nothing: each run starts clean and receives only the credential it needs
  ([REQ-T12-09](../../specs/03-technical/t12-connectors-and-scrapers/requirements/req-t12-09-sandbox-isolation.md)).
- The `devops` service still writes part of its data to files: T1.53 moves it to PostgreSQL and T1.56 its
  screenshots to the bucket.

## The services of P2, the platform core

P2 builds the thirteen technical capabilities T1 to T13
([P2 Platform core](../../specs/00-vision/roadmap/phases/03-p2-platform-core.md),
[D16](../../specs/06-decisions/foundations/d16-platform-first.md)): eleven services are new, and `platform` and
`devops` already exist.

| Service | State | Capability and epic | P2 tickets |
| --- | --- | --- | --- |
| [`connectors`](#connectors) | 🆕 new | [T12 Connectors and scrapers](../../specs/03-technical/t12-connectors-and-scrapers/README.md), E2.12 | 22 |
| [`platform`](#platform) | ✅ exists | [T1 Companies and data isolation](../../specs/03-technical/t01-companies-and-data-isolation/README.md), E2.1; part of [T9](../../specs/03-technical/t09-install-backups-and-updates/README.md), E2.9 | 11 |
| [`gateway`](#gateway) | 🆕 new | [T5 API and webhooks](../../specs/03-technical/t05-api-and-webhooks/README.md), E2.5; [T6 MCP and A2A gateway](../../specs/03-technical/t06-mcp-and-a2a-gateway/README.md), E2.6 | 10 |
| [`maps`](#maps) | 🆕 new | [T13 Maps and geodata](../../specs/03-technical/t13-maps-and-geodata/README.md), E2.13 | 7 |
| [`ai`](#ai) | 🆕 new | [T7 AI providers and models](../../specs/03-technical/t07-ai-providers-and-models/README.md), E2.7 | 6 |
| [`audit`](#audit) | 🆕 new | [T3 Audit trail](../../specs/03-technical/t03-audit-trail/README.md), E2.3 | 5 |
| [`plugins`](#plugins) | 🆕 new | [T4 Plugin runtime](../../specs/03-technical/t04-plugin-runtime/README.md), E2.4 | 5 |
| [`identity`](#identity) | 🆕 new | [T2 Identity and access](../../specs/03-technical/t02-identity-and-access/README.md), E2.2 | 4 |
| [`legal`](#legal) | 🆕 new | [T11 Legal corpora](../../specs/03-technical/t11-legal-corpora/README.md), E2.11 | 3 |
| [`notifications`](#notifications) | 🆕 new | [T10 Translations and notifications](../../specs/03-technical/t10-translations-and-notifications/README.md), E2.10 | 3 |
| [`rag`](#rag) | 🆕 new | [T8 RAG platform](../../specs/03-technical/t08-rag-platform/README.md), E2.8 | 3 |
| [`planning`](#planning) | 🆕 new | [T4 Plugin runtime](../../specs/03-technical/t04-plugin-runtime/README.md), E2.4; [T13 Maps and geodata](../../specs/03-technical/t13-maps-and-geodata/README.md), E2.13 | 2 |
| [`devops`](#devops) | ✅ exists | [T2 Identity and access](../../specs/03-technical/t02-identity-and-access/README.md), E2.2 | 1 |

### <a id="connectors"></a>`connectors`

The bridge to every outside tool: one action contract for every connector, each run in a sandbox with only the
credential it needs, in fixed steps or by an agent, and a factory that generates the connectors not written by hand.

- **The connector core.** T2.10 the action contract (name, read or write, schemas, idempotency key, dry-run,
  credential, rate limits, errors) and the catalogue; T2.21 the credential vault in OpenBao, through
  `backend/shared/vault`; T2.31 the sandbox for connectors and generated code; T2.43 connections in the fewest steps;
  T2.55 the audit, health and drift of every connector.
- **The run modes.** T2.42 the static workflow mode, in fixed steps with conditions and approvals; T2.65 the agentic
  mode, within a step cap and a cost budget; T2.66 browser automation for tools without an API; T2.56 the fetch ladder
  and lawful collection.
- **The factory.** T2.67 target discovery; T2.75 the scraper and connector factory, its resumable generation graph
  ending in a review.
- **The catalogue.** T2.68 helpdesks and mail channels; T2.76 payment, commerce, carriers and banks; T2.82
  e-signature, calendars, storage and messaging; T2.77 the two-way sync engine and the first five CRMs; T2.83 the
  other twenty CRMs; T2.84 the 25 ATS; T2.78 the office suites' full APIs; T2.79 e-invoicing through Super PDP and
  B2Brouter; T2.87 e-invoicing through AFNOR XP Z12-013 and Chorus Pro; T2.86 meeting capture; T2.85 the daily
  contract tests against each outside tool's sandbox.

### <a id="platform"></a>`platform`

The companies, and what keeps them apart, copies them, backs them up and moves them.

- T2.01 company stores and company events: creating a company provisions its database, its bucket and its vector
  collection.
- T2.12 the company context at every layer, with row-level security as the second guard, through
  `backend/shared/company-context`; T2.80 the isolation suite run on every pull request across every store.
- T2.30 copies and scenario overlays; T2.48 a company from a template in under a minute; T2.37 an IT provider's
  sessions shown to the client and audited.
- T2.58 backups and the restore of one company; T2.59 the export and deletion of a company and the analytics store;
  T2.64 upgrades on a copy with rollback.
- T2.70 a dedicated namespace or cluster; T2.73 read-only, audited and masked access to a namespace.

### <a id="gateway"></a>`gateway`

The one entry point in front of every service: the public API, MCP and A2A.

- T2.05 the API gateway and the OpenAPI registry; T2.12 its share of the company context check; T2.16 rate limits and
  the contract tests; T2.28 signed webhooks; T2.89 the removal of every caller header a client sends
  ([D592](../../specs/06-decisions/technical/d592-caller-from-a-verified-token-never-a-header.md)).
- T2.27 the MCP endpoint and one MCP server per business domain; T2.38 the MCP tools generated from each service's
  OpenAPI and the tool search; T2.49 write confirmations, audit and metering of every MCP and A2A call; T2.50 the A2A
  agents per domain; T2.62 outside MCP servers and agents, and the DevOps agents' GitHub tools.
- The API conventions every service follows are the shared library `backend/shared/api` (T2.06), and the server side
  of the offline sync protocol is `backend/shared/sync` (T2.41).

### <a id="maps"></a>`maps`

Maps, geodata and scheduling, all on the company's own servers.

- T2.11 self-hosted map tiles and the C-17 Map component; T2.23 the geocoding of every address; T2.34 routing and
  travel times; T2.46 areas, outlines, floor plans and the C-18 Plan component.
- T2.57 map queries within the user's permissions, through `backend/shared/policies`; T2.69 live positions within the
  law, with its device side in `frontend/mobile`.
- Travel times and distances for the scheduling engine of [`planning`](#planning) (T2.34), and no scheduling rule
  ([D606](../../specs/06-decisions/technical/d606-a-planning-service-for-planning-calculation-and-scheduling.md)).

### <a id="ai"></a>`ai`

The AI gateway that every model call goes through, local on CPU by default.

- T2.09 the AI gateway (llama.cpp on CPU, vLLM on GPU nodes, an outside provider per feature) and the model list;
  T2.18 metering, masking, tracing and fallback to local, through `backend/shared/metering`.
- T2.19 Claude's Messages API for the DevOps agents, with the provider-neutral client `backend/shared/ai-client`;
  T2.20 local speech, embeddings and reranker.
- T2.53 the evaluation runner that gates releases; T2.54 versioned prompts, with rights and budgets enforced outside
  the prompt.

### <a id="audit"></a>`audit`

The append-only trail of every action, hash-chained per company.

- T2.04 the audit writer fed by the event outbox, with the writing side every service uses in `backend/shared/audit`.
- T2.14 the hash chain and the chain check; T2.35 retention and erasure that leaves the chain whole.
- T2.36 AI and agent actions, search, and signed export within the auditor's and the external accountant's rights;
  T2.37 the trail's side of an IT provider's sessions.

### <a id="plugins"></a>`plugins`

The plugin runtime: modules switch on in one click, plugins run in a sandbox through the public API only.

- T2.26 the module registry; T2.40 signed plugin packages and their migrations, with the `sdk`; T2.51 the plugin
  sandbox and the public API only.
- T2.60 declared plugin screens, with `frontend/packages/ui`; T2.61 plugin limits and metering.

### <a id="identity"></a>`identity`

Sign-in, tokens, users and roles, on Keycloak.

- T2.02 Keycloak sign-in with two factors; T2.13 scoped tokens and service accounts; T2.24 the users and roles API,
  revocation and audited refusals; T2.47 federation with openDesk and La Suite numérique.
- The rights themselves are decided by the policy library `backend/shared/policies` (T2.03), loaded by every service.

### <a id="legal"></a>`legal`

Country packs and the law.

- T2.07 the country pack format and registry, with the first France pack in `packs/countries/fr`; T2.33 the law
  ingested and versioned by date in force; T2.45 rule change flags and community packs.
- The rules library that reads values by the date of the fact is `backend/shared/rules` (T2.15).

### <a id="notifications"></a>`notifications`

Languages and messages.

- T2.22 translation catalogues and exact legal documents, with `backend/shared/i18n`; T2.32 the notification service
  (in-app, email, Matrix chat, push); T2.44 digests and mail delivery records.
- Money as exact decimals is `backend/shared/money` (T2.25).

### <a id="rag"></a>`rag`

Search that follows changes and rights.

- T2.29 the Milvus collections and the indexer; T2.39 hybrid search with rights at query time; T2.63 index rebuilds
  and retrieval quality.

### <a id="planning"></a>`planning`

Planning, calculation and scheduling, the business rules that the shared libraries may not hold
([D606](../../specs/06-decisions/technical/d606-a-planning-service-for-planning-calculation-and-scheduling.md)).

- T2.71 the planning and calculation workers: plans on a constraint solver run on the durable workflow engine with a
  time limit, the best plan so far, progress and a Stop button; payroll, tax and surcharge calculations as versioned
  modules exact to the cent, explained line by line, reading their values from `backend/shared/rules`.
- T2.88 the scheduling engine: people missing a required attribute excluded, the others ranked by weights, the best
  proposed with its reasons, the automatic mode, re-planning after a change; travel times come from `maps`.

### <a id="devops"></a>`devops`

The DevOps agents of F25, built in P1, closed to the hosted edition. In P2, T2.89 makes it take the user, the company
and the role from the signed Keycloak token it verifies, on its HTTP routes, its MCP servers and its A2A agent, never
from a header ([D592](../../specs/06-decisions/technical/d592-caller-from-a-verified-token-never-a-header.md)).

### The shared libraries of P2

They hold no business rules and are loaded by the services (`AGENT.md`, "Mono-repo").

| Library | Tickets | Holds |
| --- | --- | --- |
| `backend/shared/policies` | T2.03, T2.13, T2.57 | The policy decision library: rights and record rules, the same decision from a screen, the API or MCP |
| `backend/shared/api` | T2.06 | Cursor paging, filters, sorting, idempotency keys, problem+json errors |
| `backend/shared/sync` | T2.41 | The server side of the offline sync protocol |
| `backend/shared/company-context` | T2.12, T2.30 | The company context and the isolation of the copies |
| `backend/shared/audit` | T2.04 | The audit writing side |
| `backend/shared/rules` | T2.15 | The rules library read by the date of the fact |
| `backend/shared/metering` | T2.18 | The metering of every paid call |
| `backend/shared/ai-client` | T2.19 | The provider-neutral model client |
| `backend/shared/vault` | T2.21 | The OpenBao client |
| `backend/shared/money` | T2.25 | Money as an exact decimal with its currency |
| `backend/shared/i18n` | T2.22 | The translation catalogues |

## The services of the later phases

The business services come after the platform. The roadmap's ticket graph names them, with the phase where each one
starts:

| Service | First phase | Tickets in the graph |
| --- | --- | --- |
| `admin`, `config`, `meetings`, `onboarding`, `billing`, `integrations` | P3 Platform features | 19, 19, 15, 9, 10, 14 |
| `sales`, `support` | P4 Customers and sales | 21, 13 |
| `stock`, `purchasing` | P5 Purchasing and stock | 16, 12 |
| `accounting` | P6 Accounting | 36 |
| `hr`, `projects` | P7 HR, projects and legal | 43, 19 |
| `store` | P8 Plugins and the plugin store | 12 |
| `marketing`, `competition`, `simulation` | P9 Growth and insight | 14, 10, 12 |

Each of them follows the same rules: stateless, its state in the stores above, its own image.

## <a id="open-questions"></a>Open questions

None. [Q22](../../specs/07-questions/q22-where-the-planning-and-calculation-workers-run.md), where the planning and
calculation workers run, is answered by [D606](../../specs/06-decisions/technical/d606-a-planning-service-for-planning-calculation-and-scheduling.md).

---

⬆️ [Architecture](README.md)

Last reviewed: 2026-12-10 (P2 roadmap, D405, D606)
