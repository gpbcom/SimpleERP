# T1.12: Agent run record and audit, plan

**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [E-F25-10](../../specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md)
- [UC-F25-17](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md)
- [BR-F25-11](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md)
- [D452](../../specs/06-decisions/ux/d452-repository-maintainer-and-hosting-engineer.md)
- [D438](../../specs/06-decisions/technical/d438-repository-layout.md)
- [📏 BR-F25-04 Read-only on production](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md)
- [📏 BR-F25-05 Agents never merge or deploy](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md)
- [📜 D435 The agents' access and limits](../../specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md)
- [🏗️ Repository layout](../../technical/architecture/repository-layout.md)
- [🏗️ DevOps](../../technical/operations/devops.md)
- [S-F25-17](../../specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-17-agent-rights.md)
- [🗄️ Data retention](../../specs/05-non-functional/data-retention.md#measures)
<!-- /ticket:specs -->

## Summary

T1.12 builds the E-F25-10 agent run record, its audit and the agents' rights in the closed `devops` service (`backend/devops/`, package `erp_devops` from T1.06), layer by layer.

- Models: runs (AgentRun, AgentRead, AgentWrite, ReadRequest), audit (AuditEntry, AuditQuery, AuditPage, ActorRole), rights (RightChange, AgentRight, AgentPermission) and the store configuration.
- Storage: append-only JSON-lines repositories for runs, rights and the audit.
- Services: AuditService; AccessGuard, which refuses another customer's masked copy (BR-F25-04) and applies rights to reads and writes; AgentRightsService, which refuses a grant of merge, deploy, set ready or remove approval label (BR-F25-05) and audits every change; AgentRunService, which keeps one record per run and audits every read and write (BR-F25-11); and the AgentServices wiring.
- API: /v1/agent-runs, /v1/agent-runs/reads, /v1/agent-rights and /v1/audit, wired into T1.06's AppBuilder.
- Wave 1 holds 8 test-writer tasks, one per behaviour group, and covers the six acceptance criteria. 17 implementer tasks follow by layer, then one doc-writer task for the READMEs (TKT-29).
- No screen: S-F25-17 belongs to T1.33.
- The relayed message '/issue-plan P1' was addressed to the coordinator and asked nothing of this planner, so nothing was changed for it (TKT-19).

## Assumptions

- The roadmap row names the area backend/devops, which the phase page places in the private repository of the closed service; the ticket follows that service's D438 layout and AGENT.md.
- E-F25-10 lists only 'request, reads, writes, cost'; turns and tokens come from the roadmap row, and the exact fields are left to the plan.
- The specifications give no field list for the rights the hosting engineer controls; only the rights named in UC-F25-17 (remove, revoke, refuse a merge right) are taken.
- UC-F25-17 and BR-F25-11 are terse; the acceptance criteria restate them and the roadmap's done-when without adding facts.
- No screen: S-F25-17 (agent rights) is built by T1.33, not this ticket.
- Budgets: only data-retention (E-F25-10's retention section) is linked; no performance budget is given to this ticket.
- I had no shell tool, so check_ticket.py and spec_ids.py were not run; link targets were taken from paths seen in the roadmap page and specification pages. The screen S-F25-17 path and the #measures anchor were not opened to confirm.
- The prerequisite T1.06 (not planned or built yet) delivers the service like backend/platform: uv package `devops`, import package `erp_devops` in backend/devops/src/erp_devops/ with api, service, storage and models, a config model DevopsConfig in models/config/devops_config.py with its exceptions in models/config/exceptions/, conf/app.yaml, api/http/app_builder.py (AppBuilder(config, logger).build()), the tests tests/models/config/test_devops_config.py, tests/conf/test_app_yaml.py and tests/api/http/test_app_builder.py, and a model exception base that does not subclass ValueError. If its names differ, tasks K04, K08, K12 and K25 change T1.06's equivalent files and report it.
- No database is specified for the closed service. Runs, rights and audit entries are kept in append-only JSON-lines files whose paths come from a `store` section of conf/app.yaml, and nothing is updated or deleted.
- E-F25-10 lists only 'request, reads, writes, cost', and the roadmap adds turns and tokens. The record holds run_id, repository, request (the issue number), workflow, customer_ref, started_at, ended_at, turns, input_tokens, output_tokens, cost_usd (Decimal; the build study prices models in USD), reads and writes. Splitting tokens into input and output is the planner's choice.
- 'Holds no customer data' (criterion 3) is enforced by keeping references only: extra keys are forbidden and every reference is a single token without whitespace, up to 512 characters, so free text cannot be stored. The customer of a masked copy is an opaque reference (customer_ref), treated as an identifier rather than customer data.
- The rights the hosting engineer controls are taken from UC-F25-17, D435 and the agents' GitHub App of T1.02: contents, issues, pull_requests and masked_copy_read. Merge, deploy, set_ready and remove_approval_label can be asked for and are always refused (BR-F25-05, 'Configurable: No'), so that rule stays in code. Following UC-F25-17's goal of least rights, nothing is granted until a person grants it.
- 'Applied' (criterion 4) means the service's own decisions follow the saved right at once: masked copy reads are refused and writes are audited as refused. Changing the GitHub App's real permissions belongs to T1.02 and is not done here.
- Mapping a write to its right: a branch needs contents, a pull request needs pull_requests, and an issue or a comment needs issues, as GitHub's App permissions group them. This mapping is the planner's choice.
- UC-F25-17 and TICKET.md criterion 4 let both the maintainer (U47) and the hosting engineer (U48) change rights, although the F25 permissions matrix gives 'Runners, rights, costs' to U48 alone. The plan follows the use case and the ticket.
- Authentication of the closed service's callers is not specified. The rights change carries the actor's role (maintainer or hosting_engineer, any other role refused) in its body, and the run endpoints take no caller identity. The reviewer should check this until an authentication ticket replaces it.
- Sending the record from the workflow (.github) is out of scope (T1.04 and later T1.23). T1.12 provides the endpoint, and criterion 1 is tested with a run shaped like T1.04's (the E-F25-10 example: 14 file reads, 1 pull request, cost 0.42).
- The data retention schedule has no row for agent runs, so its default row applies and no deletion job is built in this ticket. The audit never copies a record's content.
- E-F25-10's index 'by partner' is not defined anywhere, so it is not built. The audit is filtered by request number, run, kind and date, and paged with a default of 50 and a maximum of 200 (the planner's choice, following UC-F25-17's 'lists paged on the server').
- T1.06's problem+json handler is unknown, so the routers answer with FastAPI status codes (201, 403, 404, 409, 422). They validate bodies inside the handler, so that a model exception never becomes a 500.
- The relayed user request '/issue-plan P1' was addressed to the coordinator. Nothing was changed for it (TKT-19).

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K06](#k06), [K07](#k07), [K08](#k08) | 8 of 8 |
| 2 | [K09](#k09), [K10](#k10), [K12](#k12), [K13](#k13) | 4 of 4 |
| 3 | [K11](#k11), [K14](#k14), [K16](#k16) | 3 of 3 |
| 4 | [K15](#k15), [K17](#k17) | 2 of 2 |
| 5 | [K18](#k18), [K19](#k19) | 2 of 2 |
| 6 | [K20](#k20) | 1 of 1 |
| 7 | [K21](#k21) | 1 of 1 |
| 8 | [K22](#k22), [K23](#k23), [K24](#k24) | 3 of 3 |
| 9 | [K25](#k25) | 1 of 1 |
| 10 | [K26](#k26) | 1 of 1 |
| 11 | [K27](#k27) | 1 of 1 |
| 12 | [K28](#k28) | 1 of 1 |
| 13 | [K29](#k29) | 1 of 1 |
| 14 | [K30](#k30) | 1 of 1 |
| 15 | [K31](#k31) | 1 of 1 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Tests: run record models (AgentRun, AgentRead, AgentWrite, ReadRequest, ReadTarget, WriteKind) | 🧪 test-writer | none | [K09](#k09) |
| 1 | [K02](#k02) Tests: rights models (RightChange, AgentRight, AgentPermission, RightAction) | 🧪 test-writer | none | [K11](#k11) |
| 1 | [K03](#k03) Tests: audit models (AuditEntry, AuditQuery, AuditPage, AuditKind, AuditDecision, ActorRole) | 🧪 test-writer | none | [K10](#k10) |
| 1 | [K04](#k04) Tests: store configuration (StoreConfig, DevopsConfig.store, conf/app.yaml) | 🧪 test-writer | none | [K12](#k12) |
| 1 | [K05](#k05) Tests: storage (JsonLinesFile, AgentRunRepository, AgentRightRepository, AuditRepository) | 🧪 test-writer | none | [K13](#k13), [K14](#k14), [K16](#k16), [K15](#k15), [K27](#k27), [K29](#k29), [K30](#k30) |
| 1 | [K06](#k06) Tests: audit service and agent run service (one record per run, every read and write audited) | 🧪 test-writer | none | [K17](#k17), [K20](#k20), [K27](#k27), [K29](#k29), [K30](#k30), [K31](#k31) |
| 1 | [K07](#k07) Tests: access guard, rights service and service wiring (BR-F25-04, BR-F25-05) | 🧪 test-writer | none | [K18](#k18), [K19](#k19), [K21](#k21), [K27](#k27), [K29](#k29), [K30](#k30) |
| 1 | [K08](#k08) Tests: HTTP API (/v1/agent-runs, /v1/agent-runs/reads, /v1/agent-rights, /v1/audit) and app wiring | 🧪 test-writer | none | [K22](#k22), [K23](#k23), [K24](#k24), [K25](#k25) |
| 2 | [K09](#k09) Models: run record (AgentRun, AgentRead, AgentWrite, ReadRequest, enums, exceptions) | 🐍 implementer | [K01](#k01) | [K14](#k14), [K18](#k18) |
| 2 | [K10](#k10) Models: audit (AuditEntry, AuditQuery, AuditPage, AuditKind, AuditDecision, ActorRole) | 🐍 implementer | [K03](#k03) | [K11](#k11), [K16](#k16) |
| 2 | [K12](#k12) Configuration: StoreConfig, DevopsConfig.store and the store section of conf/app.yaml | 🐍 implementer | [K04](#k04) | [K21](#k21), [K25](#k25) |
| 2 | [K13](#k13) Storage: JsonLinesFile, the append-only file the repositories share | 🐍 implementer | [K05](#k05) | [K14](#k14), [K16](#k16), [K15](#k15) |
| 3 | [K11](#k11) Models: rights (RightChange, AgentRight, AgentPermission, RightAction) | 🐍 implementer | [K02](#k02), [K10](#k10) | [K15](#k15) |
| 3 | [K14](#k14) Storage: AgentRunRepository (one record per run, by run id and request number) | 🐍 implementer | [K05](#k05), [K09](#k09), [K13](#k13) | [K20](#k20) |
| 3 | [K16](#k16) Storage: AuditRepository (append-only, filtered and paged queries) | 🐍 implementer | [K05](#k05), [K10](#k10), [K13](#k13) | [K17](#k17) |
| 4 | [K15](#k15) Storage: AgentRightRepository (last saved right per repository and permission) | 🐍 implementer | [K05](#k05), [K11](#k11), [K13](#k13) | [K18](#k18), [K19](#k19) |
| 4 | [K17](#k17) Service: AuditService (record and query the audit trail) | 🐍 implementer | [K06](#k06), [K16](#k16) | [K18](#k18), [K19](#k19), [K20](#k20), [K21](#k21) |
| 5 | [K18](#k18) Service: AccessGuard (another customer's copy refused, rights applied to reads and writes) | 🐍 implementer | [K07](#k07), [K09](#k09), [K15](#k15), [K17](#k17) | [K20](#k20), [K21](#k21) |
| 5 | [K19](#k19) Service: AgentRightsService (changes saved and audited, merge/deploy/ready/label grants refused) | 🐍 implementer | [K07](#k07), [K15](#k15), [K17](#k17) | [K21](#k21) |
| 6 | [K20](#k20) Service: AgentRunService (one record per run, every read and write audited) | 🐍 implementer | [K06](#k06), [K14](#k14), [K17](#k17), [K18](#k18) | [K21](#k21) |
| 7 | [K21](#k21) Service: AgentServices wiring (repositories and services from StoreConfig) | 🐍 implementer | [K07](#k07), [K12](#k12), [K17](#k17), [K18](#k18), [K19](#k19), [K20](#k20) | [K22](#k22), [K23](#k23), [K24](#k24) |
| 8 | [K22](#k22) API: AgentRunRouter (POST/GET /v1/agent-runs, POST /v1/agent-runs/reads) | 🐍 implementer | [K08](#k08), [K21](#k21) | [K25](#k25) |
| 8 | [K23](#k23) API: AgentRightsRouter (POST/GET /v1/agent-rights) | 🐍 implementer | [K08](#k08), [K21](#k21) | [K25](#k25) |
| 8 | [K24](#k24) API: AuditRouter (GET /v1/audit, filtered and paged) | 🐍 implementer | [K08](#k08), [K21](#k21) | [K25](#k25) |
| 9 | [K25](#k25) API: wire the three routers into T1.06's AppBuilder under /v1 | 🐍 implementer | [K08](#k08), [K12](#k12), [K22](#k22), [K23](#k23), [K24](#k24) | [K26](#k26) |
| 10 | [K26](#k26) READMEs: devops service, backend and backend, with their graphify graphs | 📝 doc-writer | [K25](#k25) | none |
| 11 | [K27](#k27) Runs, rights and audit on BaseService and BaseRepository (review round 1, blocking) | 🐍 implementer | [K05](#k05), [K06](#k06), [K07](#k07) | [K28](#k28), [K29](#k29) |
| 12 | [K28](#k28) Devops and backend READMEs after the BaseService conversion | 📝 doc-writer | [K27](#k27) | [K29](#k29) |
| 13 | [K29](#k29) Complete the move of runs and rights to their entity folders (review round 1 fix) | 🐍 implementer | [K05](#k05), [K06](#k06), [K07](#k07), [K27](#k27), [K28](#k28) | [K30](#k30) |
| 14 | [K30](#k30) One JSON-lines repository base and one auditing service base, lost tests restored (no redundancy before the push) | 🐍 implementer | [K05](#k05), [K06](#k06), [K07](#k07), [K29](#k29) | [K31](#k31) |
| 15 | [K31](#k31) AuditService on the AuditingService base: no third copy of the audit entry builder (review follow-up, no redundancy before the push) | 🐍 implementer | [K06](#k06), [K30](#k30) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Tests: run record models (AgentRun, AgentRead, AgentWrite, ReadRequest, ReadTarget, WriteKind)"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Tests: rights models (RightChange, AgentRight, AgentPermission, RightAction)"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Tests: audit models (AuditEntry, AuditQuery, AuditPage, AuditKind, AuditDecision, ActorRole)"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>Tests: store configuration (StoreConfig, DevopsConfig.store, conf/app.yaml)"]:::test_writer
    K05["K05 · 🧪 test-writer<br/>Tests: storage (JsonLinesFile, AgentRunRepository, AgentRightRepository, AuditRepository)"]:::test_writer
    K06["K06 · 🧪 test-writer<br/>Tests: audit service and agent run service (one record per run, every read and write audited)"]:::test_writer
    K07["K07 · 🧪 test-writer<br/>Tests: access guard, rights service and service wiring (BR-F25-04, BR-F25-05)"]:::test_writer
    K08["K08 · 🧪 test-writer<br/>Tests: HTTP API (/v1/agent-runs, /v1/agent-runs/reads, /v1/agent-rights, /v1/audit) and app wiring"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K09["K09 · 🐍 implementer<br/>Models: run record (AgentRun, AgentRead, AgentWrite, ReadRequest, enums, exceptions)"]:::implementer
    K10["K10 · 🐍 implementer<br/>Models: audit (AuditEntry, AuditQuery, AuditPage, AuditKind, AuditDecision, ActorRole)"]:::implementer
    K12["K12 · 🐍 implementer<br/>Configuration: StoreConfig, DevopsConfig.store and the store section of conf/app.yaml"]:::implementer
    K13["K13 · 🐍 implementer<br/>Storage: JsonLinesFile, the append-only file the repositories share"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K11["K11 · 🐍 implementer<br/>Models: rights (RightChange, AgentRight, AgentPermission, RightAction)"]:::implementer
    K14["K14 · 🐍 implementer<br/>Storage: AgentRunRepository (one record per run, by run id and request number)"]:::implementer
    K16["K16 · 🐍 implementer<br/>Storage: AuditRepository (append-only, filtered and paged queries)"]:::implementer
  end
  subgraph W4["Wave 4"]
    direction TB
    K15["K15 · 🐍 implementer<br/>Storage: AgentRightRepository (last saved right per repository and permission)"]:::implementer
    K17["K17 · 🐍 implementer<br/>Service: AuditService (record and query the audit trail)"]:::implementer
  end
  subgraph W5["Wave 5"]
    direction TB
    K18["K18 · 🐍 implementer<br/>Service: AccessGuard (another customer's copy refused, rights applied to reads and writes)"]:::implementer
    K19["K19 · 🐍 implementer<br/>Service: AgentRightsService (changes saved and audited, merge/deploy/ready/label grants refused)"]:::implementer
  end
  subgraph W6["Wave 6"]
    direction TB
    K20["K20 · 🐍 implementer<br/>Service: AgentRunService (one record per run, every read and write audited)"]:::implementer
  end
  subgraph W7["Wave 7"]
    direction TB
    K21["K21 · 🐍 implementer<br/>Service: AgentServices wiring (repositories and services from StoreConfig)"]:::implementer
  end
  subgraph W8["Wave 8"]
    direction TB
    K22["K22 · 🐍 implementer<br/>API: AgentRunRouter (POST/GET /v1/agent-runs, POST /v1/agent-runs/reads)"]:::implementer
    K23["K23 · 🐍 implementer<br/>API: AgentRightsRouter (POST/GET /v1/agent-rights)"]:::implementer
    K24["K24 · 🐍 implementer<br/>API: AuditRouter (GET /v1/audit, filtered and paged)"]:::implementer
  end
  subgraph W9["Wave 9"]
    direction TB
    K25["K25 · 🐍 implementer<br/>API: wire the three routers into T1.06's AppBuilder under /v1"]:::implementer
  end
  subgraph W10["Wave 10"]
    direction TB
    K26["K26 · 📝 doc-writer<br/>READMEs: devops service, backend and backend, with their graphify graphs"]:::doc_writer
  end
  subgraph W11["Wave 11"]
    direction TB
    K27["K27 · 🐍 implementer<br/>Runs, rights and audit on BaseService and BaseRepository (review round 1, blocking)"]:::implementer
  end
  subgraph W12["Wave 12"]
    direction TB
    K28["K28 · 📝 doc-writer<br/>Devops and backend READMEs after the BaseService conversion"]:::doc_writer
  end
  subgraph W13["Wave 13"]
    direction TB
    K29["K29 · 🐍 implementer<br/>Complete the move of runs and rights to their entity folders (review round 1 fix)"]:::implementer
  end
  subgraph W14["Wave 14"]
    direction TB
    K30["K30 · 🐍 implementer<br/>One JSON-lines repository base and one auditing service base, lost tests restored (no redundancy before the push)"]:::implementer
  end
  subgraph W15["Wave 15"]
    direction TB
    K31["K31 · 🐍 implementer<br/>AuditService on the AuditingService base: no third copy of the audit entry builder (review follow-up, no redundancy before the push)"]:::implementer
  end
  K01 --> K09
  K03 --> K10
  K04 --> K12
  K05 --> K13
  K02 --> K11
  K10 --> K11
  K05 --> K14
  K09 --> K14
  K13 --> K14
  K05 --> K16
  K10 --> K16
  K13 --> K16
  K05 --> K15
  K11 --> K15
  K13 --> K15
  K06 --> K17
  K16 --> K17
  K07 --> K18
  K09 --> K18
  K15 --> K18
  K17 --> K18
  K07 --> K19
  K15 --> K19
  K17 --> K19
  K06 --> K20
  K14 --> K20
  K17 --> K20
  K18 --> K20
  K07 --> K21
  K12 --> K21
  K17 --> K21
  K18 --> K21
  K19 --> K21
  K20 --> K21
  K08 --> K22
  K21 --> K22
  K08 --> K23
  K21 --> K23
  K08 --> K24
  K21 --> K24
  K08 --> K25
  K12 --> K25
  K22 --> K25
  K23 --> K25
  K24 --> K25
  K25 --> K26
  K05 --> K27
  K06 --> K27
  K07 --> K27
  K27 --> K28
  K05 --> K29
  K06 --> K29
  K07 --> K29
  K27 --> K29
  K28 --> K29
  K05 --> K30
  K06 --> K30
  K07 --> K30
  K29 --> K30
  K06 --> K31
  K30 --> K31
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Tests: run record models (AgentRun, AgentRead, AgentWrite, ReadRequest, ReadTarget, WriteKind)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K09](#k09) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/models/runs/`

**Done when:** `uv run ruff check backend/devops/tests/models/runs` and `uv run ruff format --check backend/devops/tests/models/runs` pass, and `uv run pytest tests/conventions -n 2` passes. The tests fail on import until K09 lands.

**Brief:**

Ticket T1.12 (docs/tickets/T1.12/TICKET.md) adds the E-F25-10 agent run record to the closed `devops` service, `backend/devops/`, Python package `erp_devops` (skeleton from T1.06), laid out as D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and coded to AGENT.md. Specifications this task applies: E-F25-10 (docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md: request, reads, writes, cost), BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md: what it read, what it wrote, its cost), BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md). TICKET.md criteria 1 and 3.

Tests first (TKT-4): the models do not exist yet. Write their tests against this contract exactly, and create nothing under src/. Write the tests in backend/devops/tests/models/runs/: test_agent_run.py, test_agent_read.py, test_agent_write.py, test_read_request.py, optionally helpers.py (at most five Python files in the folder), and enums/test_read_target.py and enums/test_write_kind.py. Follow AGENT.md 'Tests': one Test&lt;Subject> class per file, sentence names, `pytest.mark.parametrize`, the specific exception in `pytest.raises`, no unittest.mock, no __init__.py. Every model gets the six model tests (test_defaults, test_full_valid_construction, test_none_becomes_the_default, test_rejects_bad_values, test_rejects_unknown_keys, test_round_trip, through model_dump_json and model_validate_json too). Also test that each field exception subclasses its model base, and that each model is frozen.

Contract:
- Enums (StrEnum, @unique), imported from `erp_devops.models.devops_agent_runs.enums`: `ReadTarget` REPOSITORY='repository', SPECS='specs', MASKED_COPY='masked_copy'. `WriteKind` BRANCH='branch', PULL_REQUEST='pull_request', ISSUE='issue', COMMENT='comment'. There is no merge kind (BR-F25-05).
- A 'reference' is a string that is stripped, 1 to its MAX characters long, with no whitespace inside. Free text, such as a customer's name or message, cannot be stored (criterion 3).
- `AgentRead` (erp_devops.models.devops_agent_reads.devops_agent_read): target: ReadTarget (required). reference: str (reference, REFERENCE_MAX=512). customer_ref: Optional[str] = None (reference, CUSTOMER_REF_MAX=128). customer_ref is required when target is MASKED_COPY and refused otherwise.
- `AgentWrite` (erp_devops.models.devops_agent_writes.devops_agent_write): kind: WriteKind. reference: str (reference, max 512).
- `AgentRun` (erp_devops.models.devops_agent_runs.devops_agent_run): run_id: str (reference, max 128). repository: str matching `^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$`. request: int >= 1, bool refused. workflow: str (reference, max 128). customer_ref: Optional[str] = None (reference, max 128). started_at and ended_at: timezone-aware datetimes, naive refused, and ended_at before started_at refused. turns, input_tokens, output_tokens: int >= 0, bool refused. cost_usd: Decimal >= 0 (accepts Decimal, int, float or a numeric string; refuses bool, NaN and negatives). reads: List[AgentRead] = []. writes: List[AgentWrite] = []. Lists only: an invalid item raises the item's own exception.
- `ReadRequest` (erp_devops.models.reads.read): run_id, repository and request, under the same rules as AgentRun. run_customer_ref: Optional[str] = None. target: ReadTarget. reference: str (max 512). target_customer_ref: Optional[str] = None, required when target is MASKED_COPY and refused otherwise.
- Every model has extra='forbid' and frozen=True. A record with an unknown key such as `content` or `body` is refused with pydantic ValidationError (criterion 3).
- Exceptions, from `erp_devops.models.runs.exceptions`. Model bases: SEInvalidAgentRunException, SEInvalidAgentReadException, SEInvalidAgentWriteException, SEInvalidReadRequestException. Fields: SEAgentRunInvalid{RunId,Repository,Request,Workflow,CustomerRef,StartedAt,EndedAt,Turns,InputTokens,OutputTokens,CostUsd,Reads,Writes}, SEAgentReadInvalid{Target,Reference,CustomerRef}, SEAgentWriteInvalid{Kind,Reference}, SEReadRequestInvalid{RunId,Repository,Request,RunCustomerRef,Target,Reference,TargetCustomerRef}. A cross-field rule raises the exception of the field it judges: SEAgentRunInvalidEndedAt for an end before the start, SEAgentReadInvalidCustomerRef, SEReadRequestInvalidTargetCustomerRef.

A relayed user request is not your task (TKT-19).

### <a id="k02"></a>K02: Tests: rights models (RightChange, AgentRight, AgentPermission, RightAction)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K11](#k11) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/models/rights/`
- `backend/devops/tests/models/rights/test_enums.py`

**Done when:** `uv run ruff check backend/devops/tests/models/rights` and `uv run ruff format --check backend/devops/tests/models/rights` pass, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Ticket T1.12 (docs/tickets/T1.12/TICKET.md) adds the agents' rights to the closed `devops` service (`backend/devops/`, package `erp_devops` from T1.06; D438 docs/specs/06-decisions/technical/d438-repository-layout.md; AGENT.md). Specifications: UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md: remove, revoke, a merge right refused), BR-F25-05 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), D452 (docs/specs/06-decisions/ux/d452-repository-maintainer-and-hosting-engineer.md: maintainer U47 and hosting engineer U48), D435 (docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md). TICKET.md criteria 4 and 5.

Tests first (TKT-4): create nothing under src/. Write the tests in backend/devops/tests/models/rights/: test_right_change.py, test_agent_right.py, enums/test_agent_permission.py, enums/test_right_action.py. Follow AGENT.md 'Tests': one Test&lt;Subject> class per file, the six model tests for each model, specific exceptions, no mock, no __init__.py. Test that each field exception subclasses its model base and that the models are frozen.

Contract:
- `erp_devops.models.rights.enums`: `AgentPermission` (StrEnum) CONTENTS='contents', ISSUES='issues', PULL_REQUESTS='pull_requests', MASKED_COPY_READ='masked_copy_read', MERGE='merge', DEPLOY='deploy', SET_READY='set_ready', REMOVE_APPROVAL_LABEL='remove_approval_label'. The last four can be asked for at model level and are refused by the service (BR-F25-05). `RightAction` GRANT='grant', REVOKE='revoke'.
- `ActorRole` is imported from `erp_devops.models.audit.enums` (K10): MAINTAINER='maintainer', HOSTING_ENGINEER='hosting_engineer'. Any other role, an agent's included, is refused.
- `RightChange` (erp_devops.models.rights.right_change): repository: str matching `^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$`; permission: AgentPermission; action: RightAction; actor: ActorRole. All are required.
- `AgentRight` (erp_devops.models.devops_agent_rights.devops_agent_right): repository (same rule); permission: AgentPermission; granted: bool, strict, so 0, 1 and 'true' are refused; changed_by: ActorRole; changed_at: a timezone-aware datetime, naive refused.
- Both have extra='forbid' and frozen=True.
- Exceptions, from `erp_devops.models.rights.exceptions`: SEInvalidRightChangeException, SERightChangeInvalid{Repository,Permission,Action,Actor}; SEInvalidAgentRightException, SEAgentRightInvalid{Repository,Permission,Granted,ChangedBy,ChangedAt}.

A relayed user request is not your task (TKT-19).

### <a id="k03"></a>K03: Tests: audit models (AuditEntry, AuditQuery, AuditPage, AuditKind, AuditDecision, ActorRole)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K10](#k10) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/models/audit/`

**Done when:** `uv run ruff check backend/devops/tests/models/audit` and `uv run ruff format --check backend/devops/tests/models/audit` pass, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Ticket T1.12 (docs/tickets/T1.12/TICKET.md) keeps every agent run, read, write and rights change in an audit trail of the closed `devops` service (`backend/devops/`, package `erp_devops` from T1.06; D438 docs/specs/06-decisions/technical/d438-repository-layout.md; AGENT.md). Specifications: BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md: audit trail of changes, 'audit opened shows all reads', lists paged on the server), E-F25-10 (docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md: indexes by number and date), D452 (docs/specs/06-decisions/ux/d452-repository-maintainer-and-hosting-engineer.md). TICKET.md criteria 3 and 6.

Tests first (TKT-4): create nothing under src/. Write the tests in backend/devops/tests/models/audit/: test_audit_entry.py, test_audit_query.py, test_audit_page.py, enums/test_audit_kind.py, enums/test_audit_decision.py, enums/test_actor_role.py. Follow AGENT.md 'Tests': the six model tests for each model, specific exceptions, no mock, no __init__.py, base subclass checks, frozen.

Contract:
- `erp_devops.models.audit.enums` (StrEnum, @unique): `ActorRole` MAINTAINER='maintainer', HOSTING_ENGINEER='hosting_engineer'. `AuditKind` RUN_RECORDED='run_recorded', READ='read', WRITE='write', RIGHT_CHANGED='right_changed', RIGHT_REFUSED='right_refused'. `AuditDecision` ALLOWED='allowed', REFUSED='refused'.
- `AuditEntry` (erp_devops.models.audit.audit_entry), frozen: entry_id: str of exactly 32 lowercase hex characters (uuid4().hex); at: a timezone-aware datetime; kind: AuditKind; decision: AuditDecision = ALLOWED; repository: Optional[str] = None matching `^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$`; request: Optional[int] = None, >= 1, bool refused; run_id: Optional[str] = None (stripped, no whitespace, max 128); subject: Optional[str] = None (stripped, no whitespace, max 512); actor: Optional[ActorRole] = None. Cross-field rules: RUN_RECORDED, READ and WRITE need run_id (SEAuditEntryInvalidRunId); READ, WRITE, RIGHT_CHANGED and RIGHT_REFUSED need subject (SEAuditEntryInvalidSubject); RIGHT_CHANGED and RIGHT_REFUSED need repository (SEAuditEntryInvalidRepository) and actor (SEAuditEntryInvalidActor).
- `AuditQuery` (erp_devops.models.audit.audit_query), frozen: kind: Optional[AuditKind] = None; request: Optional[int] = None (>= 1); run_id: Optional[str] = None; since and until: Optional aware datetimes, with until before since refused (SEAuditQueryInvalidUntil); offset: int = 0, >= OFFSET_MIN=0; limit: int = 50, within LIMIT_MIN=1 and LIMIT_MAX=200.
- `AuditPage` (erp_devops.models.audit.audit_page), frozen: entries: List[AuditEntry] = []; total: int = 0, >= 0; offset: int = 0, >= 0; limit: int = 50, >= 1.
- All models have extra='forbid'.
- Exceptions, from `erp_devops.models.audit.exceptions`: SEInvalidAuditEntryException, SEAuditEntryInvalid{EntryId,At,Kind,Decision,Repository,Request,RunId,Subject,Actor}; SEInvalidAuditQueryException, SEAuditQueryInvalid{Kind,Request,RunId,Since,Until,Offset,Limit}; SEInvalidAuditPageException, SEAuditPageInvalid{Entries,Total,Offset,Limit}.

A relayed user request is not your task (TKT-19).

### <a id="k04"></a>K04: Tests: store configuration (StoreConfig, DevopsConfig.store, conf/app.yaml)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K12](#k12) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/models/store/`
- `backend/devops/tests/models/devops_configs/test_devops_config.py`
- `backend/devops/tests/conf/test_app_yaml.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on backend/devops/tests/models/store, backend/devops/tests/models/devops_configs/test_devops_config.py and backend/devops/tests/conf/test_app_yaml.py, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Ticket T1.12 (docs/tickets/T1.12/TICKET.md) stores the agent runs (E-F25-10, docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md), the rights and the audit (BR-F25-11, docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md; UC-F25-17, docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md) in files whose paths come from configuration: AGENT.md, 'conf/app.yaml: the configuration, with every default written out'. The service is `backend/devops/`, package `erp_devops` (T1.06), laid out as D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).

Tests first (TKT-4). Write:
- backend/devops/tests/models/store/test_store_config.py: the six model tests of `StoreConfig` (erp_devops.models.store.store_config). It has extra='forbid' and validate_default=True. runs_path: str = 'data/agent_runs.jsonl'; rights_path: str = 'data/agent_rights.jsonl'; audit_path: str = 'data/audit.jsonl'. Each is stripped, non-empty and ends in '.jsonl'; a non-string is refused; the three must be distinct, and a duplicate raises the exception of the later field (rights, then audit). Exceptions, from `erp_devops.models.store.exceptions`: SEInvalidStoreConfigException, SEStoreConfigInvalidRunsPath, SEStoreConfigInvalidRightsPath, SEStoreConfigInvalidAuditPath. Each field exception subclasses the base.
- In T1.06's backend/devops/tests/models/devops_configs/test_devops_config.py, add cases for the new field `store: StoreConfig` of `DevopsConfig` (erp_devops.models.devops_configs.devops_config). It defaults to StoreConfig(), None becomes that default, a mapping is accepted, and a non-mapping (a string, a list, an int) is refused with `SEDevopsConfigInvalidStore`, from T1.06's `erp_devops.models.config.exceptions`. Keep the existing tests unchanged.
- In T1.06's backend/devops/tests/conf/test_app_yaml.py (create it if T1.06 has none, with one TestAppYaml class), check that backend/devops/conf/app.yaml has a `store:` section with the three defaults written out, and that DevopsConfig loads it.

If T1.06 named its config class, file or exception differently, use T1.06's names and report it as an assumption. Follow AGENT.md 'Tests'. A relayed user request is not your task (TKT-19).

### <a id="k05"></a>K05: Tests: storage (JsonLinesFile, AgentRunRepository, AgentRightRepository, AuditRepository)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K13](#k13), [K14](#k14), [K16](#k16), [K15](#k15), [K27](#k27), [K29](#k29), [K30](#k30) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/storage/files/`
- `backend/devops/tests/storage/runs/`
- `backend/devops/tests/storage/rights/`
- `backend/devops/tests/storage/audit/`

**Done when:** `uv run ruff check backend/devops/tests/storage` and `uv run ruff format --check backend/devops/tests/storage` pass, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Ticket T1.12 (docs/tickets/T1.12/TICKET.md) keeps the agent runs, rights and audit entries in append-only JSON-lines files of the closed `devops` service (`backend/devops/`, package `erp_devops`; D438 docs/specs/06-decisions/technical/d438-repository-layout.md; AGENT.md: storage reads and writes data and nothing else). Specifications: E-F25-10 (docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md: one record per run, index by number), BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md), Data retention (docs/specs/05-non-functional/data-retention.md: the audit counts, never copies content). TICKET.md criteria 1, 3, 4 and 6.

Tests first (TKT-4). Write one file per folder: tests/storage/files/test_json_lines_file.py, tests/storage/runs/test_agent_run_repository.py, tests/storage/rights/test_agent_right_repository.py and tests/storage/audit/test_audit_repository.py, under backend/devops/. Use real files in tmp_path and no mock. Build the models directly. Their contracts are in K01 to K03: AgentRun(run_id, repository 'owner/name', request, workflow, customer_ref, started_at, ended_at, turns, input_tokens, output_tokens, cost_usd, reads, writes); AgentRight(repository, permission: AgentPermission, granted, changed_by: ActorRole, changed_at); AuditEntry(entry_id 32 hex, at, kind: AuditKind, decision: AuditDecision, repository, request, run_id, subject, actor); AuditQuery(kind, request, run_id, since, until, offset=0, limit=50); AuditPage(entries, total, offset, limit). Enums come from erp_devops.models.{runs,rights,audit}.enums.

Contract:
- `JsonLinesFile` (erp_devops.storage.files.json_lines_file): `__init__(self, path: Path, logger: Optional[Logger] = None)`. `append(self, line: str) -> None` creates the parent folders and appends line + newline in utf-8; a line holding a newline raises SEJsonLinesFileUnwritableError; an OSError raises SEJsonLinesFileUnwritableError (for example when the parent is a file). `read(self) -> List[str]` returns the non-empty lines in order, or [] when the file is missing; an unreadable file raises SEJsonLinesFileUnreadableError (for example a directory at the path, or invalid utf-8). Exceptions, from erp_devops.storage.files.exceptions: SEJsonLinesFileError (base), SEJsonLinesFileUnreadableError, SEJsonLinesFileUnwritableError.
- `AgentRunRepository` (erp_devops.storage.runs.agent_run_repository): `__init__(self, file: JsonLinesFile, logger=None)`. `add(run) -> None` raises SEAgentRunAlreadyStoredError when the run_id is already stored. `get(run_id: str) -> Optional[AgentRun]`. `list_by_request(request: int) -> List[AgentRun]`, in stored order. A stored line that does not validate raises SEAgentRunRecordUnreadableError. Test that the stored line, parsed as JSON, has exactly the AgentRun field names as keys, so that nothing else is kept (criterion 3). Exceptions, from erp_devops.storage.runs.exceptions: SEAgentRunStorageError (base), SEAgentRunAlreadyStoredError, SEAgentRunRecordUnreadableError.
- `AgentRightRepository` (erp_devops.storage.rights.agent_right_repository): `save(right) -> None` appends. `find(repository: str, permission: AgentPermission) -> Optional[AgentRight]` returns the last one saved. `list_for(repository: str) -> List[AgentRight]` returns the last saved per permission, sorted by permission value, for that repository only. After a revoke saved over a grant, find returns granted False (criterion 4). Exceptions, from erp_devops.storage.rights.exceptions: SEAgentRightStorageError, SEAgentRightRecordUnreadableError.
- `AuditRepository` (erp_devops.storage.audit.audit): `append(entry) -> None`. `query(query: AuditQuery) -> AuditPage` returns the entries that match every filter given (kind, request, run_id, since &lt;= at, at &lt;= until), oldest first. total is the number matching; entries is the slice offset to offset+limit; the page carries the query's offset and limit. The repository is append-only, with no update and no delete. Test that every READ entry appended is returned (criterion 6). Exceptions, from erp_devops.storage.audit.exceptions: SEAuditStorageError, SEAuditRecordUnreadableError.

Follow AGENT.md 'Tests'. A relayed user request is not your task (TKT-19).

### <a id="k06"></a>K06: Tests: audit service and agent run service (one record per run, every read and write audited)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K17](#k17), [K20](#k20), [K27](#k27), [K29](#k29), [K30](#k30), [K31](#k31) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/service/audit/`
- `backend/devops/tests/service/runs/`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on backend/devops/tests/service/audit and backend/devops/tests/service/runs, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Ticket T1.12 (docs/tickets/T1.12/TICKET.md): every run of the agent workflow of T1.04 leaves one E-F25-10 record with its reads, writes, turns, tokens and cost, and the audit shows all the reads. Specifications: BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), E-F25-10 (docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md), UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md), BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md). TICKET.md criteria 1, 2, 3 and 6. Service `backend/devops/`, package `erp_devops` (D438 docs/specs/06-decisions/technical/d438-repository-layout.md, AGENT.md).

Tests first (TKT-4). Write backend/devops/tests/service/audit/test_audit.py and backend/devops/tests/service/runs/test_agent_run_service.py. A conftest.py per folder may hold fixtures. Use the real repositories on JsonLinesFile files in tmp_path, and no mock. Grant rights by saving AgentRight objects with AgentRightRepository directly.

Contract (storage and models as in K01 to K05):
- `AuditService` (erp_devops.service.audit.audit): `__init__(self, repository: AuditRepository, logger=None)`. `record(self, kind: AuditKind, decision: AuditDecision, run_id: Optional[str] = None, request: Optional[int] = None, repository: Optional[str] = None, subject: Optional[str] = None, actor: Optional[ActorRole] = None) -> AuditEntry` gives a fresh uuid4 hex entry_id and an aware UTC `at` close to now, and appends the entry. `query(self, query: AuditQuery) -> AuditPage`.
- `AccessGuard` (erp_devops.service.access.access_guard, K18): `__init__(self, rights: AgentRightRepository, audit: AuditService, logger=None)`.
- `AgentRunService` (erp_devops.service.runs.agent_run_service): `__init__(self, runs: AgentRunRepository, guard: AccessGuard, audit: AuditService, logger=None)`. `record(self, run: AgentRun) -> AgentRun` raises SEAgentRunDuplicateError when the run_id is already recorded, and nothing more is audited then. Otherwise it stores the run, then audits one RUN_RECORDED entry (run_id, request, repository, subject = workflow), then one READ entry per read in order (subject = the read's reference; the decision from guard.decide_read: REPOSITORY and SPECS reads are ALLOWED, and a MASKED_COPY read is REFUSED unless MASKED_COPY_READ is granted for the repository and the read's customer_ref equals the run's customer_ref), then one WRITE entry per write in order (subject = the write's reference; ALLOWED when the write's right is granted: BRANCH needs CONTENTS, PULL_REQUEST needs PULL_REQUESTS, ISSUE and COMMENT need ISSUES; REFUSED otherwise). It returns the run. `get(self, run_id: str) -> AgentRun` raises SEAgentRunNotFoundError. `list_by_request(self, request: int) -> List[AgentRun]`. Exceptions, from erp_devops.service.runs.exceptions: SEAgentRunError (base), SEAgentRunDuplicateError, SEAgentRunNotFoundError.

Cases to cover: a T1.04-shaped run (14 file reads, 1 pull request write, turns, tokens, cost 0.42, as the example in E-F25-10) leaves exactly one record and get returns it equal (criterion 1). Recording the same run twice is refused. A run reading another customer's masked copy has that read audited REFUSED and the others ALLOWED (criterion 2). Querying the audit with kind READ returns every read, allowed and refused (criterion 6). Paging returns the right totals and slices. No audit entry holds anything but references (criterion 3).

Follow AGENT.md 'Tests'. A relayed user request is not your task (TKT-19).

### <a id="k07"></a>K07: Tests: access guard, rights service and service wiring (BR-F25-04, BR-F25-05)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K18](#k18), [K19](#k19), [K21](#k21), [K27](#k27), [K29](#k29), [K30](#k30) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/service/access/`
- `backend/devops/tests/service/rights/`
- `backend/devops/tests/service/wiring/`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on backend/devops/tests/service/access, backend/devops/tests/service/rights and backend/devops/tests/service/wiring, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Ticket T1.12 (docs/tickets/T1.12/TICKET.md): a run that tries to read another customer's copy is refused and recorded; a right removed by a maintainer or the hosting engineer is applied once saved; a merge right asked for the agents is refused. Specifications: BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), BR-F25-05 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md), D435 (docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md), D452 (docs/specs/06-decisions/ux/d452-repository-maintainer-and-hosting-engineer.md). TICKET.md criteria 2, 4 and 5. Service `backend/devops/`, package `erp_devops` (D438 docs/specs/06-decisions/technical/d438-repository-layout.md, AGENT.md).

Tests first (TKT-4). Write backend/devops/tests/service/access/test_access_guard.py, backend/devops/tests/service/rights/test_agent_rights_service.py and backend/devops/tests/service/wiring/test_agent_services.py (a conftest.py per folder if needed). Use real repositories on tmp_path files, and no mock.

Contract (models and storage as in K01 to K05; AuditService as in K06):
- `AccessGuard` (erp_devops.service.access.access_guard): `__init__(self, rights: AgentRightRepository, audit: AuditService, logger=None)`. `decide_read(self, repository: str, run_customer_ref: Optional[str], target: ReadTarget, target_customer_ref: Optional[str]) -> AuditDecision`: REPOSITORY and SPECS are ALLOWED (D435). MASKED_COPY is ALLOWED only when MASKED_COPY_READ is granted for the repository, run_customer_ref is not None and target_customer_ref equals it; otherwise REFUSED. With no right ever saved, it is REFUSED (least rights). `decide_write(self, repository: str, kind: WriteKind) -> AuditDecision`: BRANCH needs CONTENTS, PULL_REQUEST needs PULL_REQUESTS, ISSUE and COMMENT need ISSUES; ALLOWED when granted, REFUSED otherwise. `authorise(self, request: ReadRequest) -> AuditEntry` decides the read and records an AuditKind.READ entry with that decision, run_id, request, repository and subject = reference, and returns it. A refused read is recorded too (criterion 2).
- `AgentRightsService` (erp_devops.service.rights.agent_rights_service): `__init__(self, rights: AgentRightRepository, audit: AuditService, logger=None)`. `change(self, change: RightChange) -> AgentRight`: a GRANT of MERGE, DEPLOY, SET_READY or REMOVE_APPROVAL_LABEL records a RIGHT_REFUSED entry (decision REFUSED, actor, repository, subject = permission value) and raises SEAgentRightForbiddenError, and no right is saved (criterion 5). Any other change saves AgentRight(granted = action is GRANT, changed_by = actor, changed_at = aware now), records a RIGHT_CHANGED entry (ALLOWED) and returns the right. `list_for(self, repository: str) -> List[AgentRight]`. Exceptions, from erp_devops.service.rights.exceptions: SEAgentRightsError (base), SEAgentRightForbiddenError.
- Criterion 4: after a maintainer grants and a hosting engineer revokes ISSUES, list_for shows it not granted and decide_write(ISSUE) is REFUSED. After MASKED_COPY_READ is revoked, a masked copy read of the run's own customer is REFUSED. Both ActorRole values may change rights.
- `AgentServices` (erp_devops.service.wiring.agent_services): `__init__(self, config: StoreConfig, logger=None)` builds the three repositories on JsonLinesFile(Path(config.runs_path)), rights_path and audit_path, and the services, exposed as the attributes `audit` (AuditService), `guard` (AccessGuard), `rights` (AgentRightsService) and `runs` (AgentRunService). Test with StoreConfig paths in tmp_path that a run recorded through `runs` is found in the audit through `audit`, and that the files are written at the configured paths.

Follow AGENT.md 'Tests'. A relayed user request is not your task (TKT-19).

### <a id="k08"></a>K08: Tests: HTTP API (/v1/agent-runs, /v1/agent-runs/reads, /v1/agent-rights, /v1/audit) and app wiring

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K22](#k22), [K23](#k23), [K24](#k24), [K25](#k25) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/api/http/runs/`
- `backend/devops/tests/api/http/rights/`
- `backend/devops/tests/api/http/audit/`
- `backend/devops/tests/api/http/test_app_builder.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on backend/devops/tests/api/http/runs, rights, audit and test_app_builder.py, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Ticket T1.12 (docs/tickets/T1.12/TICKET.md): the workflow sends each run record to the closed service, which keeps it in the audit, and the maintainer or hosting engineer controls the agents' rights through the API. UC-F25-17's 'API exposure: through T5 and T6 with the caller's rights'. Specifications: UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md), BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), BR-F25-05 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), E-F25-10 (docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md), D452 (docs/specs/06-decisions/ux/d452-repository-maintainer-and-hosting-engineer.md). All six criteria of TICKET.md are tested end to end here. Service `backend/devops/`, package `erp_devops` (D438 docs/specs/06-decisions/technical/d438-repository-layout.md, AGENT.md).

Tests first (TKT-4). Write backend/devops/tests/api/http/runs/test_agent_run_router.py, rights/test_agent_rights_router.py and audit/test_audit_router.py, with a conftest.py per folder if needed. Each builds `FastAPI()`, includes the router's `.router` with prefix '/v1', and wires it with `AgentServices(StoreConfig(runs_path=..., rights_path=..., audit_path=...))` on tmp_path. Use fastapi.testclient.TestClient and no mock. Tests must not import erp_devops.storage (the api layer never sees storage). In T1.06's backend/devops/tests/api/http/test_app_builder.py, add tests that `AppBuilder(DevopsConfig(store=StoreConfig(...tmp paths)))` builds an app whose openapi.json lists /v1/agent-runs, /v1/agent-runs/{run_id}, /v1/agent-runs/reads, /v1/agent-rights and /v1/audit, and that a POST of a run through that app is then found in GET /v1/audit. Keep T1.06's existing tests.

Contract (services as in K06 and K07):
- `AgentRunRouter` (erp_devops.api.http.runs.agent_run_router): `__init__(self, runs: AgentRunService, guard: AccessGuard, logger=None)`, with a property `router -> APIRouter`. POST /agent-runs with an AgentRun JSON body returns 201 and the run, 409 when the run_id is already recorded, and 422 on an invalid body (an unknown key such as `content`, free text in a reference, a negative cost). GET /agent-runs?request=313 returns 200 and the list. GET /agent-runs/{run_id} returns 200 or 404. POST /agent-runs/reads with a ReadRequest body returns 200 and the AuditEntry when ALLOWED, 403 with the AuditEntry JSON body when REFUSED (another customer's copy, criterion 2), and 422 when invalid.
- `AgentRightsRouter` (erp_devops.api.http.rights.agent_rights_router): `__init__(self, rights: AgentRightsService, logger=None)`, with a `router` property. POST /agent-rights with a RightChange body returns 200 and the AgentRight; 403 on a grant of merge, deploy, set_ready or remove_approval_label (criterion 5); 422 on an invalid body (for example actor 'agent'). GET /agent-rights?repository=owner/name returns 200 and the list, or 422 on a bad repository. Criterion 4: a revoke saved through POST is shown by GET and applied at once (a masked copy read is then answered 403, or a run's write is audited refused).
- `AuditRouter` (erp_devops.api.http.audit.audit_router): `__init__(self, audit: AuditService, logger=None)`, with a `router` property. GET /audit with the query parameters kind, request, run_id, since, until, offset and limit returns 200 and an AuditPage, or 422 when invalid (limit 0 or 201). Criterion 6: after a run with reads and a refused ask, GET /v1/audit?kind=read returns every read with its decision.
- No model exception may become a 500: the routes answer 422.

Follow AGENT.md 'Tests'. A relayed user request is not your task (TKT-19).

### <a id="k09"></a>K09: Models: run record (AgentRun, AgentRead, AgentWrite, ReadRequest, enums, exceptions)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K01](#k01) | [K14](#k14), [K18](#k18) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/models/runs/`

**Done when:** `uv run --package devops pytest backend/devops/tests/models/runs -n 2` passes; `uv run ruff check backend/devops/src/erp_devops/models/runs` and `uv run mypy backend/devops/src` pass; `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Implement the models of the E-F25-10 agent run (docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md) for ticket T1.12 (docs/tickets/T1.12/TICKET.md), in backend/devops/src/erp_devops/models/runs/: __init__.py, agent_run.py, agent_read.py, agent_write.py, read_request.py, enums/ (read_target.py, write_kind.py, a re-exporting __init__.py) and exceptions/. Put the exceptions in sub-folders by model, since no folder may hold more than five Python files, and have exceptions/__init__.py re-export them all with a sorted __all__. Specifications: BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), BR-F25-05 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md: no merge write kind), UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).

The contract is the one of K01, whose tests in backend/devops/tests/models/runs/ must pass: ReadTarget, WriteKind, AgentRead, AgentWrite, AgentRun, ReadRequest, their fields, bounds and exceptions. Bounds are ClassVars named &lt;FIELD>_MIN and &lt;FIELD>_MAX (REFERENCE_MAX=512, RUN_ID_MAX=128, CUSTOMER_REF_MAX=128, WORKFLOW_MAX=128, REQUEST_MIN=1, TURNS_MIN=0 and so on), and the repository pattern is a ClassVar. Follow AGENT.md 'Pydantic models': Field(description=...), validate_&lt;field> with mode='before' (fields with the same rule may share a validator, each still raising its own exception), cross-field rules in model_validator(mode='after'), extra='forbid', frozen=True. Model exceptions subclass the model exception base that T1.06 gives the service, never ValueError, so that Pydantic does not wrap them. Messages follow the exception-and-log-messages skill ('Invalid &lt;field>: {value!r}.' then 'Must be ...'). Models never log. Google docstrings with every attribute. The docstring Notes say that references only are kept, never content, so that the record holds no customer data (criterion 3). One class per file, no `|` unions, no Any. A relayed user request is not your task (TKT-19); if a K01 test is wrong, report it in blocked_by.

### <a id="k10"></a>K10: Models: audit (AuditEntry, AuditQuery, AuditPage, AuditKind, AuditDecision, ActorRole)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K03](#k03) | [K11](#k11), [K16](#k16) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/models/audit/`

**Done when:** `uv run --package devops pytest backend/devops/tests/models/audit -n 2` passes; `uv run ruff check backend/devops/src/erp_devops/models/audit` and `uv run mypy backend/devops/src` pass; `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Implement the audit models of ticket T1.12 (docs/tickets/T1.12/TICKET.md) in backend/devops/src/erp_devops/models/audit/: __init__.py, audit_entry.py, audit_query.py, audit_page.py, enums/ (actor_role.py, audit_kind.py, audit_decision.py and a re-exporting __init__.py), and exceptions/ (sub-folders by model, at most five files per folder, re-exported from exceptions/__init__.py with a sorted __all__). Specifications: BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md: audit trail of changes, all reads shown, lists paged), E-F25-10 (docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md: indexes by number and date), D452 (docs/specs/06-decisions/ux/d452-repository-maintainer-and-hosting-engineer.md: ActorRole MAINTAINER is U47, HOSTING_ENGINEER is U48), Data retention (docs/specs/05-non-functional/data-retention.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).

The contract is the one of K03, whose tests in backend/devops/tests/models/audit/ must pass: enum members and values, fields, defaults, bounds as ClassVars (LIMIT_MIN=1, LIMIT_MAX=200, OFFSET_MIN=0, ENTRY_ID pattern, SUBJECT_MAX=512, RUN_ID_MAX=128), the cross-field rules of AuditEntry and AuditQuery, and the exception names. Follow AGENT.md 'Pydantic models', 'Exceptions' (subclass T1.06's model exception base, never ValueError) and 'Data and enums' (StrEnum with @unique, members under Attributes:). extra='forbid', frozen=True; models never log; one class per file; no `|`, no Any. A relayed user request is not your task (TKT-19); report a wrong K03 test in blocked_by.

### <a id="k12"></a>K12: Configuration: StoreConfig, DevopsConfig.store and the store section of conf/app.yaml

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K04](#k04) | [K21](#k21), [K25](#k25) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/models/store/`
- `backend/devops/src/erp_devops/models/devops_configs/devops_config.py`
- `backend/devops/src/erp_devops/models/config/exceptions/`
- `backend/devops/conf/app.yaml`
- `backend/devops/.gitignore`

**Done when:** `uv run --package devops pytest backend/devops/tests/models/store backend/devops/tests/models/config backend/devops/tests/conf -n 2` passes; `uv run ruff check backend/devops/src/erp_devops/models` and `uv run mypy backend/devops/src` pass; `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Give ticket T1.12 (docs/tickets/T1.12/TICKET.md) the paths of its stored files, the E-F25-10 runs (docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md), the rights and the audit (BR-F25-11, docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md; UC-F25-17, docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md), from configuration. AGENT.md: conf/app.yaml holds the configuration with every default written out. Layout: D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).

Do:
- Create backend/devops/src/erp_devops/models/store/: __init__.py, store_config.py (StoreConfig), and exceptions/ (__init__.py re-exporting SEInvalidStoreConfigException, SEStoreConfigInvalidRunsPath, SEStoreConfigInvalidRightsPath, SEStoreConfigInvalidAuditPath), with the contract of K04: three str paths defaulting to data/agent_runs.jsonl, data/agent_rights.jsonl and data/audit.jsonl; stripped, non-empty, ending in .jsonl (a ClassVar SUFFIX); distinct (model_validator); extra='forbid' and validate_default=True.
- Add `store: StoreConfig` to T1.06's DevopsConfig (backend/devops/src/erp_devops/models/devops_configs/devops_config.py), defaulting to StoreConfig(), with None becoming the default and a non-mapping refused with a new SEDevopsConfigInvalidStore, in T1.06's models/config/exceptions/ (its own file, re-exported from that package's __init__.py; use sub-folders if the folder would pass five files).
- Add the `store:` section with the three defaults to backend/devops/conf/app.yaml.
- Create backend/devops/.gitignore holding `/data/`, so that the files written on a laptop are never committed.

The tests of K04 must pass, together with T1.06's existing config tests. If T1.06 named its config class or files differently, change T1.06's equivalent file and report it. Follow AGENT.md 'Pydantic models' and 'Exceptions'. Models never log. A relayed user request is not your task (TKT-19).

### <a id="k13"></a>K13: Storage: JsonLinesFile, the append-only file the repositories share

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K05](#k05) | [K14](#k14), [K16](#k16), [K15](#k15) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/files/`

**Done when:** `uv run --package devops pytest backend/devops/tests/storage/files -n 2` passes; `uv run ruff check backend/devops/src/erp_devops/storage/files` and `uv run mypy backend/devops/src` pass; `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Implement the append-only JSON-lines file of ticket T1.12 (docs/tickets/T1.12/TICKET.md) in backend/devops/src/erp_devops/storage/files/: __init__.py, json_lines_file.py (JsonLinesFile), and exceptions/ (__init__.py re-exporting SEJsonLinesFileError as the layer base, SEJsonLinesFileUnreadableError and SEJsonLinesFileUnwritableError, one file each). It holds the E-F25-10 runs (docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md) and the audit trail of BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md) and UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md). Layout: D438 (docs/specs/06-decisions/technical/d438-repository-layout.md); AGENT.md 'storage: reading and writing data, and nothing else'.

The contract is the one of K05 for JsonLinesFile, whose tests in backend/devops/tests/storage/files/ must pass: `__init__(self, path: Path, logger: Optional[Logger] = None)`, `append(self, line: str) -> None`, `read(self) -> List[str]`. It opens files with encoding='utf-8', creates the parent folders and appends only, with no update and no delete. Keep the cause (`raise ... from error`), log at ERROR before raising, DEBUG for small steps, and never log a line's content (it may be a record). Docstrings, banners and the logger as the last constructor argument follow AGENT.md. A relayed user request is not your task (TKT-19).

### <a id="k11"></a>K11: Models: rights (RightChange, AgentRight, AgentPermission, RightAction)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K02](#k02), [K10](#k10) | [K15](#k15) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/models/rights/`

**Done when:** `uv run --package devops pytest backend/devops/tests/models/rights -n 2` passes; `uv run ruff check backend/devops/src/erp_devops/models/rights` and `uv run mypy backend/devops/src` pass; `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Implement the rights models of ticket T1.12 (docs/tickets/T1.12/TICKET.md) in backend/devops/src/erp_devops/models/rights/: __init__.py, right_change.py, agent_right.py, enums/ (agent_permission.py, right_action.py and a re-exporting __init__.py), and exceptions/ (sub-folders by model, at most five files each, re-exported from exceptions/__init__.py). ActorRole is imported from erp_devops.models.audit.enums (K10). Specifications: UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md), BR-F25-05 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), D435 (docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md), D452 (docs/specs/06-decisions/ux/d452-repository-maintainer-and-hosting-engineer.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).

The contract is the one of K02, whose tests in backend/devops/tests/models/rights/ must pass. AgentPermission has CONTENTS, ISSUES and PULL_REQUESTS (the agents' GitHub App permissions of T1.02) and MASKED_COPY_READ (BR-F25-04), plus MERGE, DEPLOY, SET_READY and REMOVE_APPROVAL_LABEL. Its docstring Notes say, in bold, that those last four can be asked for and are always refused by the service (BR-F25-05). RightAction is GRANT or REVOKE. RightChange and AgentRight have their fields, strict bool, aware datetime and repository pattern as a ClassVar. Follow AGENT.md 'Pydantic models' and 'Exceptions' (T1.06's model base, never ValueError). Models never log; one class per file; no `|`, no Any. A relayed user request is not your task (TKT-19); report a wrong K02 test in blocked_by.

### <a id="k14"></a>K14: Storage: AgentRunRepository (one record per run, by run id and request number)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K05](#k05), [K09](#k09), [K13](#k13) | [K20](#k20) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/runs/`

**Done when:** `uv run --package devops pytest backend/devops/tests/storage/runs -n 2` passes; `uv run ruff check backend/devops/src/erp_devops/storage/runs` and `uv run mypy backend/devops/src` pass; `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Implement the repository of E-F25-10 agent runs (docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md: one record per run, indexed by number and date) for ticket T1.12 (docs/tickets/T1.12/TICKET.md), in backend/devops/src/erp_devops/storage/runs/: __init__.py, agent_run_repository.py, and exceptions/ (SEAgentRunStorageError as base, SEAgentRunAlreadyStoredError, SEAgentRunRecordUnreadableError, re-exported). Specifications: BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).

The contract is the one of K05 for AgentRunRepository, whose tests in backend/devops/tests/storage/runs/ must pass: `__init__(self, file: JsonLinesFile, logger=None)`, `add(run)`, `get(run_id) -> Optional[AgentRun]`, `list_by_request(request) -> List[AgentRun]`. Each record is written as `run.model_dump_json()` on one line, nothing more (criterion 3). A line that fails AgentRun validation raises SEAgentRunRecordUnreadableError from the error. Never log a record's content; log the run_id and counts. Follow AGENT.md (docstrings, banners, logging levels, no `|`). A relayed user request is not your task (TKT-19).

### <a id="k16"></a>K16: Storage: AuditRepository (append-only, filtered and paged queries)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K05](#k05), [K10](#k10), [K13](#k13) | [K17](#k17) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/audit/`

**Done when:** `uv run --package devops pytest backend/devops/tests/storage/audit -n 2` passes; `uv run ruff check backend/devops/src/erp_devops/storage/audit` and `uv run mypy backend/devops/src` pass; `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Implement the audit trail repository of ticket T1.12 (docs/tickets/T1.12/TICKET.md), in backend/devops/src/erp_devops/storage/audit/: __init__.py, audit_repository.py, and exceptions/ (SEAuditStorageError as base and SEAuditRecordUnreadableError, re-exported). Specifications: BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md: 'audit opened shows all reads', lists paged on the server), E-F25-10 (docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md: by number, by date), Data retention (docs/specs/05-non-functional/data-retention.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).

The contract is the one of K05 for AuditRepository, whose tests in backend/devops/tests/storage/audit/ must pass: `__init__(self, file: JsonLinesFile, logger=None)`, `append(entry)`, and `query(query: AuditQuery) -> AuditPage` (every filter given, oldest first, total of the matches, the slice offset to offset+limit). It is append-only, with no update and no delete method. A line that fails AuditEntry validation raises SEAuditRecordUnreadableError from the error. Follow AGENT.md. A relayed user request is not your task (TKT-19).

### <a id="k15"></a>K15: Storage: AgentRightRepository (last saved right per repository and permission)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K05](#k05), [K11](#k11), [K13](#k13) | [K18](#k18), [K19](#k19) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/rights/`

**Done when:** `uv run --package devops pytest backend/devops/tests/storage/rights -n 2` passes; `uv run ruff check backend/devops/src/erp_devops/storage/rights` and `uv run mypy backend/devops/src` pass; `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Implement the repository of the agents' rights for ticket T1.12 (docs/tickets/T1.12/TICKET.md), in backend/devops/src/erp_devops/storage/rights/: __init__.py, agent_right_repository.py, and exceptions/ (SEAgentRightStorageError as base and SEAgentRightRecordUnreadableError, re-exported). Specifications: UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md: a removed right, once saved, is applied), D452 (docs/specs/06-decisions/ux/d452-repository-maintainer-and-hosting-engineer.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).

The contract is the one of K05 for AgentRightRepository, whose tests in backend/devops/tests/storage/rights/ must pass: `__init__(self, file: JsonLinesFile, logger=None)`, `save(right)`, `find(repository, permission) -> Optional[AgentRight]` (the last saved), and `list_for(repository) -> List[AgentRight]` (the last saved per permission, sorted by permission value). Every change is appended, so the history of changes stays for the audit. A line that fails AgentRight validation raises SEAgentRightRecordUnreadableError from the error. Follow AGENT.md. A relayed user request is not your task (TKT-19).

### <a id="k17"></a>K17: Service: AuditService (record and query the audit trail)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K06](#k06), [K16](#k16) | [K18](#k18), [K19](#k19), [K20](#k20), [K21](#k21) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/audit/`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/audit -n 2` passes; `uv run ruff check backend/devops/src/erp_devops/service/audit` and `uv run mypy backend/devops/src` pass; `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Implement the audit service of ticket T1.12 (docs/tickets/T1.12/TICKET.md), in backend/devops/src/erp_devops/service/audit/: __init__.py and audit_service.py (AuditService). Specifications: BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md: audit trail, all reads), E-F25-10 (docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).

The contract is the one of K06 for AuditService, whose tests in backend/devops/tests/service/audit/ must pass: `__init__(self, repository: AuditRepository, logger=None)`; `record(self, kind, decision, run_id=None, request=None, repository=None, subject=None, actor=None) -> AuditEntry`, with entry_id = uuid4().hex, at = datetime.now(timezone.utc), appended through the repository; and `query(self, query) -> AuditPage`. The service layer imports storage and models only, never api. Log INFO for each entry recorded (its kind, decision and run_id, never a subject's content), DEBUG for queries, and WARNING for a REFUSED decision. Follow AGENT.md. A relayed user request is not your task (TKT-19).

### <a id="k18"></a>K18: Service: AccessGuard (another customer's copy refused, rights applied to reads and writes)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 5 | [K07](#k07), [K09](#k09), [K15](#k15), [K17](#k17) | [K20](#k20), [K21](#k21) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/access/`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/access -n 2` passes; `uv run ruff check backend/devops/src/erp_devops/service/access` and `uv run mypy backend/devops/src` pass; `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Implement the access guard of ticket T1.12 (docs/tickets/T1.12/TICKET.md), in backend/devops/src/erp_devops/service/access/: __init__.py and access_guard.py (AccessGuard). Specifications: BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md: only the reporting customer's data; another customer's is refused), D435 (docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md: they read the repository and the specs, write only branches, pull requests, issues and comments, never reach another customer's data), UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md: goal least rights; a removed right is applied), BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).

The contract is the one of K07 for AccessGuard, whose tests in backend/devops/tests/service/access/ must pass: `__init__(self, rights: AgentRightRepository, audit: AuditService, logger=None)`; `decide_read(...) -> AuditDecision`; `decide_write(repository, kind) -> AuditDecision`; `authorise(request: ReadRequest) -> AuditEntry`, which records a READ entry for allowed and refused reads alike. Branch on the enums with match/case. Keep the mapping of a write kind to its permission (BRANCH to CONTENTS, PULL_REQUEST to PULL_REQUESTS, ISSUE and COMMENT to ISSUES) in one method, documented in Notes. A missing right means REFUSED (least rights). Log WARNING on each refusal with the run_id and the reason, never a reference's content, and DEBUG on decisions. Follow AGENT.md. A relayed user request is not your task (TKT-19).

### <a id="k19"></a>K19: Service: AgentRightsService (changes saved and audited, merge/deploy/ready/label grants refused)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 5 | [K07](#k07), [K15](#k15), [K17](#k17) | [K21](#k21) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/rights/`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/rights -n 2` passes; `uv run ruff check backend/devops/src/erp_devops/service/rights` and `uv run mypy backend/devops/src` pass; `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Implement the rights service of ticket T1.12 (docs/tickets/T1.12/TICKET.md), in backend/devops/src/erp_devops/service/rights/: __init__.py, agent_rights_service.py (AgentRightsService) and exceptions/ (SEAgentRightsError as the layer base and SEAgentRightForbiddenError, one file each, re-exported). Specifications: UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md: review, change, audit trail, save; 2a revoke; 2e a merge right asked is refused), BR-F25-05 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md: merging, deploying and moving to Ready stay with maintainers), D435 (docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md: never change labels reserved to maintainers), D452 (docs/specs/06-decisions/ux/d452-repository-maintainer-and-hosting-engineer.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).

The contract is the one of K07 for AgentRightsService, whose tests in backend/devops/tests/service/rights/ must pass: `__init__(self, rights: AgentRightRepository, audit: AuditService, logger=None)`; `change(change: RightChange) -> AgentRight`; `list_for(repository) -> List[AgentRight]`. A GRANT of MERGE, DEPLOY, SET_READY or REMOVE_APPROVAL_LABEL is audited RIGHT_REFUSED, then logged at ERROR and raised as SEAgentRightForbiddenError, and nothing is saved. Every other change is saved, then audited RIGHT_CHANGED. Use match/case on the permission. The rule is not configurable (BR-F25-05, 'Configurable: No'), so it stays in code rather than in a catalogue; say why in Notes. Messages follow the exception-and-log-messages skill. Follow AGENT.md. A relayed user request is not your task (TKT-19).

### <a id="k20"></a>K20: Service: AgentRunService (one record per run, every read and write audited)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 6 | [K06](#k06), [K14](#k14), [K17](#k17), [K18](#k18) | [K21](#k21) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/runs/`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/runs -n 2` passes; `uv run ruff check backend/devops/src/erp_devops/service/runs` and `uv run mypy backend/devops/src` pass; `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Implement the agent run service of ticket T1.12 (docs/tickets/T1.12/TICKET.md), in backend/devops/src/erp_devops/service/runs/: __init__.py, agent_run_service.py (AgentRunService) and exceptions/ (SEAgentRunError as the layer base, SEAgentRunDuplicateError and SEAgentRunNotFoundError, re-exported). Specifications: BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md: every run audited with what it read, wrote and cost), E-F25-10 (docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md), BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).

The contract is the one of K06 for AgentRunService, whose tests in backend/devops/tests/service/runs/ must pass: `__init__(self, runs: AgentRunRepository, guard: AccessGuard, audit: AuditService, logger=None)`; `record(run) -> AgentRun`, which refuses a duplicate run_id, stores the run, then audits RUN_RECORDED, then one READ entry per read (decision from guard.decide_read), then one WRITE entry per write (decision from guard.decide_write), in that order; `get(run_id) -> AgentRun`, raising SEAgentRunNotFoundError; `list_by_request(request)`. A storage SEAgentRunAlreadyStoredError raised by a race is turned into SEAgentRunDuplicateError (from error). Log INFO with the run_id, the counts of reads, writes and refusals, the turns, the tokens and the cost. Log ERROR before each raise. Never log a reference. Follow AGENT.md. A relayed user request is not your task (TKT-19).

### <a id="k21"></a>K21: Service: AgentServices wiring (repositories and services from StoreConfig)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 7 | [K07](#k07), [K12](#k12), [K17](#k17), [K18](#k18), [K19](#k19), [K20](#k20) | [K22](#k22), [K23](#k23), [K24](#k24) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/wiring/`

**Done when:** `uv run --package devops pytest backend/devops/tests/service -n 2` passes; `uv run ruff check backend/devops/src/erp_devops/service/wiring` and `uv run mypy backend/devops/src` pass; `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Implement the service-layer wiring of ticket T1.12 (docs/tickets/T1.12/TICKET.md), in backend/devops/src/erp_devops/service/wiring/: __init__.py and agent_services.py (AgentServices). The api layer never imports storage (AGENT.md 'Layout'), so the application builder gets ready-made services from here. Specifications: D438 (docs/specs/06-decisions/technical/d438-repository-layout.md), UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md), BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md).

The contract is the one of K07 for AgentServices, whose tests in backend/devops/tests/service/wiring/ must pass: `__init__(self, config: StoreConfig, logger=None)` builds JsonLinesFile(Path(config.runs_path)), rights_path and audit_path, AgentRunRepository, AgentRightRepository and AuditRepository, then AuditService, AccessGuard, AgentRightsService and AgentRunService, exposed as the attributes `audit`, `guard`, `rights` and `runs` (listed under Attributes:). It holds no business rule. Log INFO once with the three paths. Follow AGENT.md. A relayed user request is not your task (TKT-19).

### <a id="k22"></a>K22: API: AgentRunRouter (POST/GET /v1/agent-runs, POST /v1/agent-runs/reads)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 8 | [K08](#k08), [K21](#k21) | [K25](#k25) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/http/runs/`

**Done when:** `uv run --package devops pytest backend/devops/tests/api/http/runs -n 2` passes; `uv run ruff check backend/devops/src/erp_devops/api/http/runs` and `uv run mypy backend/devops/src` pass; `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Implement the run record routes of ticket T1.12 (docs/tickets/T1.12/TICKET.md) in backend/devops/src/erp_devops/api/http/runs/: __init__.py and agent_run_router.py (AgentRunRouter). Through them the workflow of T1.04 sends each run's record to the closed service, and asks before each read of a masked copy. Specifications: BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), E-F25-10 (docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md), BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).

The contract is the one of K08 for AgentRunRouter, whose tests in backend/devops/tests/api/http/runs/ must pass: `__init__(self, runs: AgentRunService, guard: AccessGuard, logger=None)`; a `router` property, as T1.06's routers do (subclass T1.06's router base class if it has one); POST /agent-runs answers 201, 409 or 422; GET /agent-runs?request= answers 200; GET /agent-runs/{run_id} answers 200 or 404; POST /agent-runs/reads answers 200, 403 or 422, with the AuditEntry as the body. The /v1 prefix is added by the application builder. The routes validate the body with the model inside the handler and turn the model's SE exception or pydantic's ValidationError into 422, so that no model exception becomes a 500. Never echo an exception message that could quote a value; give the field only. The router holds no business rule and imports service and models only, never storage. Follow AGENT.md. A relayed user request is not your task (TKT-19).

### <a id="k23"></a>K23: API: AgentRightsRouter (POST/GET /v1/agent-rights)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 8 | [K08](#k08), [K21](#k21) | [K25](#k25) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/http/rights/`

**Done when:** `uv run --package devops pytest backend/devops/tests/api/http/rights -n 2` passes; `uv run ruff check backend/devops/src/erp_devops/api/http/rights` and `uv run mypy backend/devops/src` pass; `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Implement the rights routes of ticket T1.12 (docs/tickets/T1.12/TICKET.md), through which a maintainer or the hosting engineer reviews and changes the agents' rights, in backend/devops/src/erp_devops/api/http/rights/: __init__.py and agent_rights_router.py (AgentRightsRouter). Specifications: UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md: API exposure with the caller's rights; error flow 2e), BR-F25-05 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), D452 (docs/specs/06-decisions/ux/d452-repository-maintainer-and-hosting-engineer.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). The screen S-F25-17 is built by T1.33 and is out of scope.

The contract is the one of K08 for AgentRightsRouter, whose tests in backend/devops/tests/api/http/rights/ must pass: `__init__(self, rights: AgentRightsService, logger=None)` and a `router` property (T1.06's router base if any). POST /agent-rights answers 200 with the AgentRight, 403 on SEAgentRightForbiddenError, and 422 on an invalid body. GET /agent-rights?repository= answers 200 with the list, or 422. Validate inside the handler and map the model's SE exceptions and ValidationError to 422. No business rule here; never import storage. Follow AGENT.md. A relayed user request is not your task (TKT-19).

### <a id="k24"></a>K24: API: AuditRouter (GET /v1/audit, filtered and paged)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 8 | [K08](#k08), [K21](#k21) | [K25](#k25) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/http/audit/`

**Done when:** `uv run --package devops pytest backend/devops/tests/api/http/audit -n 2` passes; `uv run ruff check backend/devops/src/erp_devops/api/http/audit` and `uv run mypy backend/devops/src` pass; `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Implement the audit route of ticket T1.12 (docs/tickets/T1.12/TICKET.md), in backend/devops/src/erp_devops/api/http/audit/: __init__.py and audit_router.py (AuditRouter). Specifications: UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md: 'given audit, when opened, then all reads'; lists paged on the server), BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), E-F25-10 (docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md: by number and date), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).

The contract is the one of K08 for AuditRouter, whose tests in backend/devops/tests/api/http/audit/ must pass: `__init__(self, audit: AuditService, logger=None)` and a `router` property (T1.06's router base if any). GET /audit takes the query parameters kind, request, run_id, since, until, offset and limit, builds an AuditQuery inside the handler (its SE exceptions and ValidationError become 422) and answers 200 with the AuditPage. No business rule; never import storage. Follow AGENT.md. A relayed user request is not your task (TKT-19).

### <a id="k25"></a>K25: API: wire the three routers into T1.06's AppBuilder under /v1

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 9 | [K08](#k08), [K12](#k12), [K22](#k22), [K23](#k23), [K24](#k24) | [K26](#k26) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/app_factory.py`
- `backend/devops/src/erp_devops/api/http/`
- `backend/devops/src/erp_devops/api/v1/runs/`
- `backend/devops/src/erp_devops/api/v1/rights/`
- `backend/devops/src/erp_devops/api/v1/audit/`
- `backend/devops/tests/api/http/`
- `backend/devops/tests/api/v1/runs/`
- `backend/devops/tests/api/v1/rights/`
- `backend/devops/tests/api/v1/audit/`
- `backend/devops/tests/api/test_app_factory.py`
- `backend/devops/tests/api/openapi_before.json`

**Done when:** No file or folder named api/http remains under backend/devops (src and tests), and `grep -rn 'api.http\|AppBuilder' backend/devops` prints nothing; `uv run --package devops pytest backend/devops/tests -n 2` passes; `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` pass; `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Wire the routes of ticket T1.12 (docs/tickets/T1.12/TICKET.md) into the devops application, and move them where AGENT.md 'Layout' puts routers (plan change approved by the person on 2026-12-01: T1.06 built no AppBuilder, its builder is AppFactory). 1) Move the three routers K22, K23 and K24 wrote from backend/devops/src/erp_devops/api/http/{runs,rights,audit}/ to backend/devops/src/erp_devops/api/v1/{runs,rights,audit}/ (git mv, same file names, each folder with its __init__.py), and their tests from backend/devops/tests/api/http/{runs,rights,audit}/ to backend/devops/tests/api/v1/{runs,rights,audit}/, rewriting every import (erp_devops.api.http. -> erp_devops.api.v1., tests.api.http. -> tests.api.v1.). Then delete backend/devops/src/erp_devops/api/http/ and backend/devops/tests/api/http/ entirely: no second router folder may remain. 2) In backend/devops/src/erp_devops/api/app_factory.py, AppFactory.build() builds `AgentServices(self.config.store, self.logger)` (erp_devops.service.wiring.agent_services) and includes `AgentRunRouter(services.runs, services.guard).router`, `AgentRightsRouter(services.rights).router` and `AuditRouter(services.audit).router` with prefix "/v1", beside the health and intake routers; update the class docstring (Attributes, Notes) and the INFO log of build. No AppBuilder class is created. 3) Fold the tests of backend/devops/tests/api/http/test_app_builder.py (K08) into backend/devops/tests/api/test_app_factory.py, written against AppFactory(DevopsConfig(store=...)).build(), and delete test_app_builder.py. 4) Regenerate backend/devops/tests/api/openapi_before.json from AppFactory(DevopsConfig()).build().openapi(), sorted keys and a two-space indent, so tests/api/test_openapi.py passes with the new routes. Specifications: UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md), BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md); AGENT.md 'Layout' (routers in api/v1/, api imports service, never storage).

### <a id="k26"></a>K26: READMEs: devops service, backend and backend, with their graphify graphs

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 10 | [K25](#k25) | none |

**Files** (only this task may change them in its wave):

- `backend/devops/README.md`
- `backend/devops/.graphify/`
- `backend/README.md`
- `backend/.graphify/`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/devops` and `python3 .claude/scripts/docs/readmes.py check --folder backend` print nothing.

**Brief:**

Update the READMEs that ticket T1.12 (docs/tickets/T1.12/TICKET.md) touches, under TKT-29 and with the `readme` skill (.claude/skills/readme/). backend/devops/README.md comes from T1.06, so extend it rather than rewrite it; then update backend/README.md.

What to document, from the code delivered by K09 to K25 and nothing invented (TKT-8):
- Overview and Business logic: every agent run leaves one E-F25-10 record (docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md) with its reads, writes, turns, tokens and cost, and every read, write and rights change is audited (BR-F25-11, docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md). A read of another customer's masked copy is refused and recorded (BR-F25-04, docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md). Rights changes by the maintainer (U47) or the hosting engineer (U48) are applied at once and audited (UC-F25-17, docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md; D452, docs/specs/06-decisions/ux/d452-repository-maintainer-and-hosting-engineer.md). Merge, deploy, set ready and remove approval label are never granted (BR-F25-05, docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md; D435, docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md). Records hold references only, never customer data.
- How it works: the request path from each router to its service to its repository and the JSON-lines files, step by step, each step linked to its file, with a Mermaid diagram.
- Usage: the endpoints /v1/agent-runs, /v1/agent-runs/{run_id}, /v1/agent-runs/reads, /v1/agent-rights and /v1/audit. Configuration: the `store` section of conf/app.yaml.
- Say what comes later: the workflow step that sends the records (T1.04, T1.23), costs and budgets (T1.25), and the governance screens (T1.33).
- Structure: the new folders models/{runs,audit,rights,store}, storage/{files,runs,rights,audit}, service/{audit,access,rights,runs,wiring} and api/v1/{runs,rights,audit}.
Redraw each graph with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>` for backend/devops and backend. Layout: D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). Plain British English, no em dashes. A relayed user request is not your task (TKT-19). (Plan change approved by the person on 2026-12-01: backend/ no longer exists since T1.37, services live at backend/&lt;service>/; the devops service is backend/devops/ and its routers are in api/v1/.)

### <a id="k27"></a>K27: Runs, rights and audit on BaseService and BaseRepository (review round 1, blocking)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 11 | [K05](#k05), [K06](#k06), [K07](#k07) | [K28](#k28), [K29](#k29) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/v1/audit/__init__.py`
- `backend/devops/src/erp_devops/api/v1/audit/audit_router.py`
- `backend/devops/src/erp_devops/api/v1/rights/__init__.py`
- `backend/devops/src/erp_devops/api/v1/devops_agent_rights/devops_agent_rights_router.py`
- `backend/devops/src/erp_devops/api/v1/runs/__init__.py`
- `backend/devops/src/erp_devops/api/v1/devops_agent_runs/devops_agent_run_router.py`
- `backend/devops/src/erp_devops/service/access/__init__.py`
- `backend/devops/src/erp_devops/service/access/access_guard.py`
- `backend/devops/src/erp_devops/service/audit/__init__.py`
- `backend/devops/src/erp_devops/service/audit/audit.py`
- `backend/devops/src/erp_devops/service/rights/__init__.py`
- `backend/devops/src/erp_devops/service/rights/agent_rights_service.py`
- `backend/devops/src/erp_devops/service/rights/exceptions/__init__.py`
- `backend/devops/src/erp_devops/service/rights/exceptions/agent_rights_errors.py`
- `backend/devops/src/erp_devops/service/runs/__init__.py`
- `backend/devops/src/erp_devops/service/runs/agent_run_service.py`
- `backend/devops/src/erp_devops/service/runs/exceptions/__init__.py`
- `backend/devops/src/erp_devops/service/runs/exceptions/agent_run_errors.py`
- `backend/devops/src/erp_devops/service/wiring/__init__.py`
- `backend/devops/src/erp_devops/service/wiring/agent_services.py`
- `backend/devops/src/erp_devops/storage/audit/__init__.py`
- `backend/devops/src/erp_devops/storage/audit/audit.py`
- `backend/devops/src/erp_devops/storage/audit/exceptions/__init__.py`
- `backend/devops/src/erp_devops/storage/audit/exceptions/audit_storage_errors.py`
- `backend/devops/src/erp_devops/storage/rights/__init__.py`
- `backend/devops/src/erp_devops/storage/rights/agent_right_repository.py`
- `backend/devops/src/erp_devops/storage/rights/exceptions/__init__.py`
- `backend/devops/src/erp_devops/storage/rights/exceptions/agent_right_storage_errors.py`
- `backend/devops/src/erp_devops/storage/runs/__init__.py`
- `backend/devops/src/erp_devops/storage/runs/agent_run_repository.py`
- `backend/devops/src/erp_devops/storage/runs/exceptions/__init__.py`
- `backend/devops/src/erp_devops/storage/runs/exceptions/agent_run_storage_errors.py`
- `backend/devops/tests/api/v1/audit/conftest.py`
- `backend/devops/tests/api/v1/audit/test_audit_router.py`
- `backend/devops/tests/api/v1/devops_agent_rights/conftest.py`
- `backend/devops/tests/api/v1/devops_agent_rights/test_devops_agent_rights_router.py`
- `backend/devops/tests/api/v1/devops_agent_runs/conftest.py`
- `backend/devops/tests/api/v1/devops_agent_runs/helpers.py`
- `backend/devops/tests/api/v1/devops_agent_runs/test_devops_agent_run_router.py`
- `backend/devops/tests/service/access/conftest.py`
- `backend/devops/tests/service/access/test_access_guard.py`
- `backend/devops/tests/service/audit/conftest.py`
- `backend/devops/tests/service/audit/test_audit.py`
- `backend/devops/tests/service/audit/test_unsupported_operations.py`
- `backend/devops/tests/service/rights/conftest.py`
- `backend/devops/tests/service/rights/test_agent_rights_service.py`
- `backend/devops/tests/service/rights/test_unsupported_operations.py`
- `backend/devops/tests/service/runs/conftest.py`
- `backend/devops/tests/service/runs/helpers.py`
- `backend/devops/tests/service/runs/test_agent_run_service.py`
- `backend/devops/tests/service/runs/test_unsupported_operations.py`
- `backend/devops/tests/service/wiring/test_agent_services.py`
- `backend/devops/tests/storage/audit/test_audit.py`
- `backend/devops/tests/storage/audit/test_unsupported_operations.py`
- `backend/devops/tests/storage/rights/test_agent_right_repository.py`
- `backend/devops/tests/storage/rights/test_unsupported_operations.py`
- `backend/devops/tests/storage/runs/test_agent_run_repository.py`
- `backend/devops/tests/storage/runs/test_unsupported_operations.py`
- `backend/devops/src/erp_devops/api/app_factory.py`
- `backend/devops/src/erp_devops/api/app_lifespan.py`
- `backend/devops/src/erp_devops/api/dependencies.py`
- `backend/devops/tests/api/test_app_factory.py`
- `backend/devops/tests/api/test_app_lifespan.py`
- `backend/devops/tests/api/test_dependencies.py`
- `backend/devops/tests/api/openapi_before.json`

**Done when:** `uv run --package devops pytest backend/devops/tests -n 2` passes; `uv run ruff check backend/devops`, `uv run ruff format --check` on the changed files and `uv run mypy backend/devops/src` pass; `uv run pytest tests/conventions -n 2` passes; no service or repository of runs, rights or audit lacks BaseService/BaseRepository; `grep -rn 'AgentServices\|AccessGuard' backend/devops/src` prints nothing unless still used.

**Brief:**

Fix the blocking finding of review round 1 of ticket T1.12 (docs/tickets/T1.12/TICKET.md, docs/tickets/T1.12/REVIEW.md), a plan change approved by the person on 2026-12-01. Convert the runs, rights and audit layers of backend/devops to the service and repository layers of D576/D578 (docs/technical/architecture/service-and-repository-layers.md, AGENT.md 'Layout'), exactly as devops does since T1.40: each repository subclasses erp_devops.entities BaseRepository and each service BaseService, every operation is async, operations a model does not offer raise self._unsupported(...); AccessGuard's decisions move into the services that need them (no collaborator class injected from api); the services are built in AppFactory/AppLifespan, stored on app.state, and reached through get_&lt;x> providers in api/dependencies.py in the existing style; the three routers become module-level `router = APIRouter(...)` modules with decorated async endpoints (AGENT.md 'File shape'), included by AppFactory.build(); remove service/wiring/agent_services.py and its test once nothing uses it, and remove access_guard.py if its logic moved (no redundancy); api never imports storage. The tests were already rewritten to this shape by the review fixer (backend/devops/tests/service/*, tests/storage/*, tests/api/v1/*): make them pass, adjusting them only where they contradict the base classes. Restore the full check of the endpoint test that requires every endpoint to be a coroutine function (do not exclude the agent routes), and regenerate tests/api/openapi_before.json from AppFactory(DevopsConfig()).build().openapi() with sorted keys and a two-space indent. Remove devops from nothing in tests/conventions (ENTITY_LAYERS_PENDING stays as it is; T1.44 handles it). Specifications: UC-F25-17, BR-F25-11, D576, D578.

### <a id="k28"></a>K28: Devops and backend READMEs after the BaseService conversion

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 12 | [K27](#k27) | [K29](#k29) |

**Files** (only this task may change them in its wave):

- `backend/devops/README.md`
- `backend/devops/.graphify/graph.svg`
- `backend/devops/.graphify/GRAPH_REPORT.md`
- `backend/README.md`
- `backend/.graphify/graph.svg`
- `backend/.graphify/GRAPH_REPORT.md`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/devops` and `python3 .claude/scripts/docs/readmes.py check --folder backend` print nothing.

**Brief:**

Update the READMEs that ticket T1.12 (docs/tickets/T1.12/TICKET.md) touches after K27's conversion, with the `readme` skill (.claude/skills/readme/, TKT-29): describe the runs, rights and audit services and repositories as built (BaseService/BaseRepository, app.state providers, module routers under api/v1/), drop any mention of AgentServices or AccessGuard that no longer exist, and redraw the graphs with `python3 .claude/scripts/docs/readmes.py graph --folder backend/devops` and `--folder backend`. Nothing invented (TKT-8).

### <a id="k29"></a>K29: Complete the move of runs and rights to their entity folders (review round 1 fix)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 13 | [K05](#k05), [K06](#k06), [K07](#k07), [K27](#k27), [K28](#k28) | [K30](#k30) |

**Files** (only this task may change them in its wave):

- `backend/.graphify/GRAPH_REPORT.md`
- `backend/.graphify/graph.svg`
- `backend/devops/.graphify/GRAPH_REPORT.md`
- `backend/devops/.graphify/graph.svg`
- `backend/devops/README.md`
- `backend/devops/src/erp_devops/api/app_factory.py`
- `backend/devops/src/erp_devops/api/dependencies.py`
- `backend/devops/src/erp_devops/api/v1/devops_agent_rights/devops_agent_rights_router.py`
- `backend/devops/src/erp_devops/api/v1/devops_agent_runs/devops_agent_run_router.py`
- `backend/devops/src/erp_devops/service/devops_agent_rights/__init__.py`
- `backend/devops/src/erp_devops/service/devops_agent_rights/devops_agent_rights.py`
- `backend/devops/src/erp_devops/service/devops_agent_rights/exceptions/__init__.py`
- `backend/devops/src/erp_devops/service/devops_agent_rights/exceptions/devops_agent_rights_errors.py`
- `backend/devops/src/erp_devops/service/devops_agent_run/__init__.py`
- `backend/devops/src/erp_devops/service/devops_agent_run/devops_agent_run.py`
- `backend/devops/src/erp_devops/service/devops_agent_run/exceptions/__init__.py`
- `backend/devops/src/erp_devops/service/devops_agent_run/exceptions/devops_agent_run_errors.py`
- `backend/devops/src/erp_devops/service/audit/audit.py`
- `backend/devops/src/erp_devops/service/rights/__init__.py`
- `backend/devops/src/erp_devops/service/rights/agent_rights_service.py`
- `backend/devops/src/erp_devops/service/rights/exceptions/__init__.py`
- `backend/devops/src/erp_devops/service/rights/exceptions/agent_rights_errors.py`
- `backend/devops/src/erp_devops/service/runs/__init__.py`
- `backend/devops/src/erp_devops/service/runs/agent_run_service.py`
- `backend/devops/src/erp_devops/service/runs/exceptions/__init__.py`
- `backend/devops/src/erp_devops/service/runs/exceptions/agent_run_errors.py`
- `backend/devops/src/erp_devops/storage/devops_agent_right/__init__.py`
- `backend/devops/src/erp_devops/storage/devops_agent_right/devops_agent_right.py`
- `backend/devops/src/erp_devops/storage/devops_agent_right/exceptions/__init__.py`
- `backend/devops/src/erp_devops/storage/devops_agent_right/exceptions/devops_agent_right_storage_errors.py`
- `backend/devops/src/erp_devops/storage/devops_agent_run/__init__.py`
- `backend/devops/src/erp_devops/storage/devops_agent_run/devops_agent_run.py`
- `backend/devops/src/erp_devops/storage/devops_agent_run/exceptions/__init__.py`
- `backend/devops/src/erp_devops/storage/devops_agent_run/exceptions/devops_agent_run_storage_errors.py`
- `backend/devops/src/erp_devops/storage/audit/audit.py`
- `backend/devops/src/erp_devops/storage/exceptions/__init__.py`
- `backend/devops/src/erp_devops/storage/json_lines/exceptions/json_lines_file_errors.py`
- `backend/devops/src/erp_devops/storage/files/__init__.py`
- `backend/devops/src/erp_devops/storage/files/exceptions/__init__.py`
- `backend/devops/src/erp_devops/storage/files/exceptions/json_lines_file_errors.py`
- `backend/devops/src/erp_devops/storage/files/json_lines_file.py`
- `backend/devops/src/erp_devops/storage/rights/__init__.py`
- `backend/devops/src/erp_devops/storage/rights/agent_right_repository.py`
- `backend/devops/src/erp_devops/storage/rights/exceptions/__init__.py`
- `backend/devops/src/erp_devops/storage/rights/exceptions/agent_right_storage_errors.py`
- `backend/devops/src/erp_devops/storage/runs/__init__.py`
- `backend/devops/src/erp_devops/storage/runs/agent_run_repository.py`
- `backend/devops/src/erp_devops/storage/runs/exceptions/__init__.py`
- `backend/devops/src/erp_devops/storage/runs/exceptions/agent_run_storage_errors.py`
- `backend/devops/tests/service/devops_agent_rights/conftest.py`
- `backend/devops/tests/service/devops_agent_rights/test_devops_agent_rights.py`
- `backend/devops/tests/service/devops_agent_rights/test_unsupported_operations.py`
- `backend/devops/tests/service/devops_agent_run/conftest.py`
- `backend/devops/tests/service/devops_agent_run/helpers.py`
- `backend/devops/tests/service/devops_agent_run/test_devops_agent_run.py`
- `backend/devops/tests/service/devops_agent_run/test_unsupported_operations.py`
- `backend/devops/tests/service/audit/conftest.py`
- `backend/devops/tests/service/rights/conftest.py`
- `backend/devops/tests/service/rights/test_agent_rights_service.py`
- `backend/devops/tests/service/rights/test_unsupported_operations.py`
- `backend/devops/tests/service/runs/conftest.py`
- `backend/devops/tests/service/runs/helpers.py`
- `backend/devops/tests/service/runs/test_agent_run_service.py`
- `backend/devops/tests/service/runs/test_unsupported_operations.py`
- `backend/devops/tests/storage/devops_agent_right/test_devops_agent_right.py`
- `backend/devops/tests/storage/devops_agent_right/test_unsupported_operations.py`
- `backend/devops/tests/storage/devops_agent_run/test_devops_agent_run.py`
- `backend/devops/tests/storage/devops_agent_run/test_unsupported_operations.py`
- `backend/devops/tests/storage/audit/test_audit.py`
- `backend/devops/tests/storage/audit/test_unsupported_operations.py`
- `backend/devops/tests/storage/files/test_json_lines_file.py`
- `backend/devops/tests/storage/rights/test_agent_right_repository.py`
- `backend/devops/tests/storage/rights/test_unsupported_operations.py`
- `backend/devops/tests/storage/runs/test_agent_run_repository.py`
- `backend/devops/tests/storage/runs/test_unsupported_operations.py`

**Done when:** `uv run --package devops pytest backend/devops/tests -n 2`, `uv run mypy backend/devops/src`, `uv run ruff check backend/devops` and `uv run pytest tests/conventions -n 2` pass; `python3 .claude/scripts/docs/readmes.py check --folder backend/devops` and `--folder backend` print nothing; `ls backend/devops/src/erp_devops/service/runs backend/devops/src/erp_devops/service/rights backend/devops/src/erp_devops/storage/runs backend/devops/src/erp_devops/storage/rights` fails (old folders gone).

**Brief:**

Ticket T1.12 (docs/tickets/T1.12/TICKET.md), plan change approved by the person on 2026-12-01. The review fixer of round 1 moved the runs and rights layers into their entity folders (service/agent_run/, service/agent_rights/, storage/agent_run/, storage/agent_right/, storage/exceptions/json_lines_file_errors.py) and edited their importers, but integration applied only the edits to existing files and dropped the renames and new files, so the tree is broken (imports of the moved modules fail, mypy, README links, stale graph). Its complete hand-off is saved in .git/erp/T1.12/applied/037-FIX-K27_K25_K26_K28_K09_K19.patch (with its .json listing every file). Make the main checkout match that patch: apply the renames and additions it holds that are missing (git apply the missing hunks, or recreate the files from the patch), remove the old files it renamed away, and leave no second copy of any module (no redundancy). Then make the whole devops package pass: imports resolve, `uv run --package devops pytest backend/devops/tests -n 2`, `uv run mypy backend/devops/src`, `uv run ruff check backend/devops`, `uv run pytest tests/conventions -n 2`, and redraw the graphs with `python3 .claude/scripts/docs/readmes.py graph --folder backend/devops` and `--folder backend` so the README links resolve and `readmes.py check` prints nothing. Change no behaviour beyond the patch.

### <a id="k30"></a>K30: One JSON-lines repository base and one auditing service base, lost tests restored (no redundancy before the push)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 14 | [K05](#k05), [K06](#k06), [K07](#k07), [K29](#k29) | [K31](#k31) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/json_lines/__init__.py`
- `backend/devops/src/erp_devops/storage/json_lines/json_lines.py`
- `backend/devops/src/erp_devops/storage/devops_agent_run/devops_agent_run.py`
- `backend/devops/src/erp_devops/storage/devops_agent_right/devops_agent_right.py`
- `backend/devops/src/erp_devops/storage/audit/audit.py`
- `backend/devops/src/erp_devops/storage/exceptions/__init__.py`
- `backend/devops/src/erp_devops/storage/json_lines/exceptions/json_lines_file_errors.py`
- `backend/devops/src/erp_devops/entities/services/auditing.py`
- `backend/devops/src/erp_devops/service/audit/__init__.py`
- `backend/devops/src/erp_devops/service/devops_agent_run/devops_agent_run.py`
- `backend/devops/src/erp_devops/service/devops_agent_rights/devops_agent_rights.py`
- `backend/devops/tests/storage/json_lines/test_json_lines.py`
- `backend/devops/tests/storage/devops_agent_run/test_devops_agent_run.py`
- `backend/devops/tests/storage/devops_agent_right/test_devops_agent_right.py`
- `backend/devops/tests/storage/audit/test_audit.py`
- `backend/devops/tests/entities/services/test_auditing.py`
- `backend/devops/README.md`
- `backend/devops/.graphify/GRAPH_REPORT.md`
- `backend/devops/.graphify/graph.svg`
- `backend/.graphify/GRAPH_REPORT.md`
- `backend/.graphify/graph.svg`
- `backend/README.md`
- `backend/devops/tests/support/audit/sample_auditing.py`
- `backend/devops/tests/support/json_lines/sample_json_lines.py`

**Done when:** `grep -c 'def _append\|def _read_lines' backend/devops/src/erp_devops/storage/*/*.py` counts 2 in total, both in storage/json_lines/json_lines_repository.py; `grep -rn 'def _record' backend/devops/src/erp_devops/service` lists only service/audit/auditing_service.py; `uv run --package devops pytest backend/devops/tests -n 2`, `uv run mypy backend/devops/src`, `uv run ruff check backend/devops` and `uv run pytest tests/conventions -n 2` pass; `python3 .claude/scripts/docs/readmes.py check --folder backend/devops` and `--folder backend` print nothing.

**Brief:**

Ticket T1.12 (docs/tickets/T1.12/TICKET.md), plan change approved by the person on 2026-12-01: no redundancy before the push. Today the private helpers `_append` and `_read_lines` (append one JSON line, read every line, UTF-8, refusing a line break, raising SEJsonLinesFileUnwritableError / SEJsonLinesFileUnreadableError and logging only `type(error).__name__`) are copied word for word into AgentRunRepository (storage/agent_run/agent_run_repository.py), AgentRightRepository (storage/agent_right/agent_right_repository.py) and AuditRepository (storage/audit/audit_repository.py), and the private `_record` helper (build one AuditEntry with `uuid4().hex` and `datetime.now(UTC)`, then `await self.audit.create(entry)`) is copied into AgentRunService and AgentRightsService. 1) Create one generic base `JsonLinesRepository` in backend/devops/src/erp_devops/storage/json_lines/json_lines.py, subclassing erp_devops' `BaseRepository` with the same five type parameters, holding `path: Path` and the logger (last constructor argument, `logger: Optional[Logger] = None`, AGENT.md 'Logging'), and the single copy of `_append` and `_read_lines`; the three repositories subclass it and keep only their own parsing and CRUD methods. 2) Create one base `AuditingService` in backend/devops/src/erp_devops/entities/services/auditing.py, subclassing erp_devops' `BaseService` with the same five type parameters, holding the `audit: AuditRepository` attribute and the single copy of `_record`; AgentRunService and AgentRightsService subclass it. Neither service imports the other. Update the Notes that said the helper is repeated on purpose. 3) Restore the tests the review listed as lost in the merge: a line holding a line break is refused, the subclasses of the SEJsonLinesFileError family, and the file-error paths (unreadable and unwritable file) of the rights and audit repositories; test the base once in tests/storage/json_lines/test_json_lines_repository.py and the auditing base in tests/service/audit/test_auditing_service.py. 4) In backend/devops/README.md keep a single `storage/exceptions/` entry in the tree, describe the two bases, and redraw the graphs with `python3 .claude/scripts/docs/readmes.py graph --folder backend/devops` and `--folder backend`. 5) Remove the old folders that hold only `__pycache__` under backend/devops/src/erp_devops and backend/devops/tests (service/rights, service/runs, service/access, service/wiring, storage/rights, storage/runs, storage/files and the like). Change no behaviour: same messages, same log lines, same exceptions. Follow AGENT.md (one class per file, at most five Python files per folder, sync methods before async ones in each banner section, Google docstrings, no `|` unions).

### <a id="k31"></a>K31: AuditService on the AuditingService base: no third copy of the audit entry builder (review follow-up, no redundancy before the push)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 15 | [K06](#k06), [K30](#k30) | none |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/audit/audit.py`
- `backend/devops/tests/service/audit/test_audit.py`
- `backend/devops/tests/service/audit/conftest.py`
- `backend/devops/tests/service/audit/test_unsupported_operations.py`
- `backend/devops/README.md`
- `backend/devops/.graphify/GRAPH_REPORT.md`
- `backend/devops/.graphify/graph.svg`
- `backend/.graphify/GRAPH_REPORT.md`
- `backend/.graphify/graph.svg`

**Done when:** `grep -rn 'uuid4().hex' backend/devops/src/erp_devops/service` lists only service/audit/auditing_service.py; `grep -n 'class AuditService' backend/devops/src/erp_devops/service/audit/audit.py` shows the AuditingService base; `uv run --package devops pytest backend/devops/tests -n 2`, `uv run mypy backend/devops/src`, `uv run ruff check backend/devops` and `uv run pytest tests/conventions -n 2` pass; `python3 .claude/scripts/docs/readmes.py check --folder backend/devops` and `--folder backend` print nothing.

**Brief:**

Ticket T1.12 (docs/tickets/T1.12/TICKET.md), plan change under the person's decision of 2026-12-01 (factor the copied helpers before the push): the review of K30 found a third copy of the audit entry builder. `AuditService.record` in backend/devops/src/erp_devops/service/audit/audit.py repeats the body of `AuditingService._record` (service/audit/auditing_service.py): build one AuditEntry with `uuid4().hex` and `datetime.now(UTC)`, then create it in the AuditRepository. Make `AuditService` subclass `AuditingService[AuditEntry, str, NoPayload, NoPayload, AuditQuery]` instead of `BaseService`, pass its AuditRepository (the given one, or by default one on `Path(store.audit_path)`) and the logger to the base constructor, so that the service holds the repository once, as `audit`; keep `store`. `record` keeps its public signature, its docstring and its two log lines (INFO for the entry, WARNING when refused) but builds and stores the entry only through `self._record(...)`. Keep the constructor signature `AuditService(store, repository=None, logger=None)` so that api/app_factory.py and the conftest files of tests/service/agent_run and tests/service/agent_rights need no change. Update tests/service/audit (and its conftest) only where they read the old `repository` attribute; add no new behaviour. Update the devops README where it describes AuditService, and redraw the graphs with `python3 .claude/scripts/docs/readmes.py graph --folder backend/devops` and `--folder backend`. Follow AGENT.md (Google docstrings with Attributes and Notes, the logger as last constructor argument, sync methods before async ones, no `|` unions).

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Tests: run record models (AgentRun, AgentRead, AgentWrite, ReadRequest, ReadTarget, WriteKind)",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/models/runs/"
    ],
    "brief": "Ticket T1.12 (docs/tickets/T1.12/TICKET.md) adds the E-F25-10 agent run record to the closed `devops` service, `backend/devops/`, Python package `erp_devops` (skeleton from T1.06), laid out as D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and coded to AGENT.md. Specifications this task applies: E-F25-10 (docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md: request, reads, writes, cost), BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md: what it read, what it wrote, its cost), BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md). TICKET.md criteria 1 and 3.\n\nTests first (TKT-4): the models do not exist yet. Write their tests against this contract exactly, and create nothing under src/. Write the tests in backend/devops/tests/models/runs/: test_agent_run.py, test_agent_read.py, test_agent_write.py, test_read_request.py, optionally helpers.py (at most five Python files in the folder), and enums/test_read_target.py and enums/test_write_kind.py. Follow AGENT.md 'Tests': one Test<Subject> class per file, sentence names, `pytest.mark.parametrize`, the specific exception in `pytest.raises`, no unittest.mock, no __init__.py. Every model gets the six model tests (test_defaults, test_full_valid_construction, test_none_becomes_the_default, test_rejects_bad_values, test_rejects_unknown_keys, test_round_trip, through model_dump_json and model_validate_json too). Also test that each field exception subclasses its model base, and that each model is frozen.\n\nContract:\n- Enums (StrEnum, @unique), imported from `erp_devops.models.devops_agent_runs.enums`: `ReadTarget` REPOSITORY='repository', SPECS='specs', MASKED_COPY='masked_copy'. `WriteKind` BRANCH='branch', PULL_REQUEST='pull_request', ISSUE='issue', COMMENT='comment'. There is no merge kind (BR-F25-05).\n- A 'reference' is a string that is stripped, 1 to its MAX characters long, with no whitespace inside. Free text, such as a customer's name or message, cannot be stored (criterion 3).\n- `AgentRead` (erp_devops.models.devops_agent_reads.devops_agent_read): target: ReadTarget (required). reference: str (reference, REFERENCE_MAX=512). customer_ref: Optional[str] = None (reference, CUSTOMER_REF_MAX=128). customer_ref is required when target is MASKED_COPY and refused otherwise.\n- `AgentWrite` (erp_devops.models.devops_agent_writes.devops_agent_write): kind: WriteKind. reference: str (reference, max 512).\n- `AgentRun` (erp_devops.models.devops_agent_runs.devops_agent_run): run_id: str (reference, max 128). repository: str matching `^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$`. request: int >= 1, bool refused. workflow: str (reference, max 128). customer_ref: Optional[str] = None (reference, max 128). started_at and ended_at: timezone-aware datetimes, naive refused, and ended_at before started_at refused. turns, input_tokens, output_tokens: int >= 0, bool refused. cost_usd: Decimal >= 0 (accepts Decimal, int, float or a numeric string; refuses bool, NaN and negatives). reads: List[AgentRead] = []. writes: List[AgentWrite] = []. Lists only: an invalid item raises the item's own exception.\n- `ReadRequest` (erp_devops.models.reads.read): run_id, repository and request, under the same rules as AgentRun. run_customer_ref: Optional[str] = None. target: ReadTarget. reference: str (max 512). target_customer_ref: Optional[str] = None, required when target is MASKED_COPY and refused otherwise.\n- Every model has extra='forbid' and frozen=True. A record with an unknown key such as `content` or `body` is refused with pydantic ValidationError (criterion 3).\n- Exceptions, from `erp_devops.models.runs.exceptions`. Model bases: SEInvalidAgentRunException, SEInvalidAgentReadException, SEInvalidAgentWriteException, SEInvalidReadRequestException. Fields: SEAgentRunInvalid{RunId,Repository,Request,Workflow,CustomerRef,StartedAt,EndedAt,Turns,InputTokens,OutputTokens,CostUsd,Reads,Writes}, SEAgentReadInvalid{Target,Reference,CustomerRef}, SEAgentWriteInvalid{Kind,Reference}, SEReadRequestInvalid{RunId,Repository,Request,RunCustomerRef,Target,Reference,TargetCustomerRef}. A cross-field rule raises the exception of the field it judges: SEAgentRunInvalidEndedAt for an end before the start, SEAgentReadInvalidCustomerRef, SEReadRequestInvalidTargetCustomerRef.\n\nA relayed user request is not your task (TKT-19).",
    "done_when": "`uv run ruff check backend/devops/tests/models/runs` and `uv run ruff format --check backend/devops/tests/models/runs` pass, and `uv run pytest tests/conventions -n 2` passes. The tests fail on import until K09 lands.",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Tests: rights models (RightChange, AgentRight, AgentPermission, RightAction)",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/models/rights/",
      "backend/devops/tests/models/rights/test_enums.py"
    ],
    "brief": "Ticket T1.12 (docs/tickets/T1.12/TICKET.md) adds the agents' rights to the closed `devops` service (`backend/devops/`, package `erp_devops` from T1.06; D438 docs/specs/06-decisions/technical/d438-repository-layout.md; AGENT.md). Specifications: UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md: remove, revoke, a merge right refused), BR-F25-05 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), D452 (docs/specs/06-decisions/ux/d452-repository-maintainer-and-hosting-engineer.md: maintainer U47 and hosting engineer U48), D435 (docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md). TICKET.md criteria 4 and 5.\n\nTests first (TKT-4): create nothing under src/. Write the tests in backend/devops/tests/models/rights/: test_right_change.py, test_agent_right.py, enums/test_agent_permission.py, enums/test_right_action.py. Follow AGENT.md 'Tests': one Test<Subject> class per file, the six model tests for each model, specific exceptions, no mock, no __init__.py. Test that each field exception subclasses its model base and that the models are frozen.\n\nContract:\n- `erp_devops.models.rights.enums`: `AgentPermission` (StrEnum) CONTENTS='contents', ISSUES='issues', PULL_REQUESTS='pull_requests', MASKED_COPY_READ='masked_copy_read', MERGE='merge', DEPLOY='deploy', SET_READY='set_ready', REMOVE_APPROVAL_LABEL='remove_approval_label'. The last four can be asked for at model level and are refused by the service (BR-F25-05). `RightAction` GRANT='grant', REVOKE='revoke'.\n- `ActorRole` is imported from `erp_devops.models.audit.enums` (K10): MAINTAINER='maintainer', HOSTING_ENGINEER='hosting_engineer'. Any other role, an agent's included, is refused.\n- `RightChange` (erp_devops.models.rights.right_change): repository: str matching `^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$`; permission: AgentPermission; action: RightAction; actor: ActorRole. All are required.\n- `AgentRight` (erp_devops.models.devops_agent_rights.devops_agent_right): repository (same rule); permission: AgentPermission; granted: bool, strict, so 0, 1 and 'true' are refused; changed_by: ActorRole; changed_at: a timezone-aware datetime, naive refused.\n- Both have extra='forbid' and frozen=True.\n- Exceptions, from `erp_devops.models.rights.exceptions`: SEInvalidRightChangeException, SERightChangeInvalid{Repository,Permission,Action,Actor}; SEInvalidAgentRightException, SEAgentRightInvalid{Repository,Permission,Granted,ChangedBy,ChangedAt}.\n\nA relayed user request is not your task (TKT-19).",
    "done_when": "`uv run ruff check backend/devops/tests/models/rights` and `uv run ruff format --check backend/devops/tests/models/rights` pass, and `uv run pytest tests/conventions -n 2` passes.",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Tests: audit models (AuditEntry, AuditQuery, AuditPage, AuditKind, AuditDecision, ActorRole)",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/models/audit/"
    ],
    "brief": "Ticket T1.12 (docs/tickets/T1.12/TICKET.md) keeps every agent run, read, write and rights change in an audit trail of the closed `devops` service (`backend/devops/`, package `erp_devops` from T1.06; D438 docs/specs/06-decisions/technical/d438-repository-layout.md; AGENT.md). Specifications: BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md: audit trail of changes, 'audit opened shows all reads', lists paged on the server), E-F25-10 (docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md: indexes by number and date), D452 (docs/specs/06-decisions/ux/d452-repository-maintainer-and-hosting-engineer.md). TICKET.md criteria 3 and 6.\n\nTests first (TKT-4): create nothing under src/. Write the tests in backend/devops/tests/models/audit/: test_audit_entry.py, test_audit_query.py, test_audit_page.py, enums/test_audit_kind.py, enums/test_audit_decision.py, enums/test_actor_role.py. Follow AGENT.md 'Tests': the six model tests for each model, specific exceptions, no mock, no __init__.py, base subclass checks, frozen.\n\nContract:\n- `erp_devops.models.audit.enums` (StrEnum, @unique): `ActorRole` MAINTAINER='maintainer', HOSTING_ENGINEER='hosting_engineer'. `AuditKind` RUN_RECORDED='run_recorded', READ='read', WRITE='write', RIGHT_CHANGED='right_changed', RIGHT_REFUSED='right_refused'. `AuditDecision` ALLOWED='allowed', REFUSED='refused'.\n- `AuditEntry` (erp_devops.models.audit.audit_entry), frozen: entry_id: str of exactly 32 lowercase hex characters (uuid4().hex); at: a timezone-aware datetime; kind: AuditKind; decision: AuditDecision = ALLOWED; repository: Optional[str] = None matching `^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$`; request: Optional[int] = None, >= 1, bool refused; run_id: Optional[str] = None (stripped, no whitespace, max 128); subject: Optional[str] = None (stripped, no whitespace, max 512); actor: Optional[ActorRole] = None. Cross-field rules: RUN_RECORDED, READ and WRITE need run_id (SEAuditEntryInvalidRunId); READ, WRITE, RIGHT_CHANGED and RIGHT_REFUSED need subject (SEAuditEntryInvalidSubject); RIGHT_CHANGED and RIGHT_REFUSED need repository (SEAuditEntryInvalidRepository) and actor (SEAuditEntryInvalidActor).\n- `AuditQuery` (erp_devops.models.audit.audit_query), frozen: kind: Optional[AuditKind] = None; request: Optional[int] = None (>= 1); run_id: Optional[str] = None; since and until: Optional aware datetimes, with until before since refused (SEAuditQueryInvalidUntil); offset: int = 0, >= OFFSET_MIN=0; limit: int = 50, within LIMIT_MIN=1 and LIMIT_MAX=200.\n- `AuditPage` (erp_devops.models.audit.audit_page), frozen: entries: List[AuditEntry] = []; total: int = 0, >= 0; offset: int = 0, >= 0; limit: int = 50, >= 1.\n- All models have extra='forbid'.\n- Exceptions, from `erp_devops.models.audit.exceptions`: SEInvalidAuditEntryException, SEAuditEntryInvalid{EntryId,At,Kind,Decision,Repository,Request,RunId,Subject,Actor}; SEInvalidAuditQueryException, SEAuditQueryInvalid{Kind,Request,RunId,Since,Until,Offset,Limit}; SEInvalidAuditPageException, SEAuditPageInvalid{Entries,Total,Offset,Limit}.\n\nA relayed user request is not your task (TKT-19).",
    "done_when": "`uv run ruff check backend/devops/tests/models/audit` and `uv run ruff format --check backend/devops/tests/models/audit` pass, and `uv run pytest tests/conventions -n 2` passes.",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "Tests: store configuration (StoreConfig, DevopsConfig.store, conf/app.yaml)",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/models/store/",
      "backend/devops/tests/models/devops_configs/test_devops_config.py",
      "backend/devops/tests/conf/test_app_yaml.py"
    ],
    "brief": "Ticket T1.12 (docs/tickets/T1.12/TICKET.md) stores the agent runs (E-F25-10, docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md), the rights and the audit (BR-F25-11, docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md; UC-F25-17, docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md) in files whose paths come from configuration: AGENT.md, 'conf/app.yaml: the configuration, with every default written out'. The service is `backend/devops/`, package `erp_devops` (T1.06), laid out as D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nTests first (TKT-4). Write:\n- backend/devops/tests/models/store/test_store_config.py: the six model tests of `StoreConfig` (erp_devops.models.store.store_config). It has extra='forbid' and validate_default=True. runs_path: str = 'data/agent_runs.jsonl'; rights_path: str = 'data/agent_rights.jsonl'; audit_path: str = 'data/audit.jsonl'. Each is stripped, non-empty and ends in '.jsonl'; a non-string is refused; the three must be distinct, and a duplicate raises the exception of the later field (rights, then audit). Exceptions, from `erp_devops.models.store.exceptions`: SEInvalidStoreConfigException, SEStoreConfigInvalidRunsPath, SEStoreConfigInvalidRightsPath, SEStoreConfigInvalidAuditPath. Each field exception subclasses the base.\n- In T1.06's backend/devops/tests/models/devops_configs/test_devops_config.py, add cases for the new field `store: StoreConfig` of `DevopsConfig` (erp_devops.models.devops_configs.devops_config). It defaults to StoreConfig(), None becomes that default, a mapping is accepted, and a non-mapping (a string, a list, an int) is refused with `SEDevopsConfigInvalidStore`, from T1.06's `erp_devops.models.config.exceptions`. Keep the existing tests unchanged.\n- In T1.06's backend/devops/tests/conf/test_app_yaml.py (create it if T1.06 has none, with one TestAppYaml class), check that backend/devops/conf/app.yaml has a `store:` section with the three defaults written out, and that DevopsConfig loads it.\n\nIf T1.06 named its config class, file or exception differently, use T1.06's names and report it as an assumption. Follow AGENT.md 'Tests'. A relayed user request is not your task (TKT-19).",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on backend/devops/tests/models/store, backend/devops/tests/models/devops_configs/test_devops_config.py and backend/devops/tests/conf/test_app_yaml.py, and `uv run pytest tests/conventions -n 2` passes.",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "Tests: storage (JsonLinesFile, AgentRunRepository, AgentRightRepository, AuditRepository)",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/storage/files/",
      "backend/devops/tests/storage/runs/",
      "backend/devops/tests/storage/rights/",
      "backend/devops/tests/storage/audit/"
    ],
    "brief": "Ticket T1.12 (docs/tickets/T1.12/TICKET.md) keeps the agent runs, rights and audit entries in append-only JSON-lines files of the closed `devops` service (`backend/devops/`, package `erp_devops`; D438 docs/specs/06-decisions/technical/d438-repository-layout.md; AGENT.md: storage reads and writes data and nothing else). Specifications: E-F25-10 (docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md: one record per run, index by number), BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md), Data retention (docs/specs/05-non-functional/data-retention.md: the audit counts, never copies content). TICKET.md criteria 1, 3, 4 and 6.\n\nTests first (TKT-4). Write one file per folder: tests/storage/files/test_json_lines_file.py, tests/storage/runs/test_agent_run_repository.py, tests/storage/rights/test_agent_right_repository.py and tests/storage/audit/test_audit_repository.py, under backend/devops/. Use real files in tmp_path and no mock. Build the models directly. Their contracts are in K01 to K03: AgentRun(run_id, repository 'owner/name', request, workflow, customer_ref, started_at, ended_at, turns, input_tokens, output_tokens, cost_usd, reads, writes); AgentRight(repository, permission: AgentPermission, granted, changed_by: ActorRole, changed_at); AuditEntry(entry_id 32 hex, at, kind: AuditKind, decision: AuditDecision, repository, request, run_id, subject, actor); AuditQuery(kind, request, run_id, since, until, offset=0, limit=50); AuditPage(entries, total, offset, limit). Enums come from erp_devops.models.{runs,rights,audit}.enums.\n\nContract:\n- `JsonLinesFile` (erp_devops.storage.files.json_lines_file): `__init__(self, path: Path, logger: Optional[Logger] = None)`. `append(self, line: str) -> None` creates the parent folders and appends line + newline in utf-8; a line holding a newline raises SEJsonLinesFileUnwritableError; an OSError raises SEJsonLinesFileUnwritableError (for example when the parent is a file). `read(self) -> List[str]` returns the non-empty lines in order, or [] when the file is missing; an unreadable file raises SEJsonLinesFileUnreadableError (for example a directory at the path, or invalid utf-8). Exceptions, from erp_devops.storage.files.exceptions: SEJsonLinesFileError (base), SEJsonLinesFileUnreadableError, SEJsonLinesFileUnwritableError.\n- `AgentRunRepository` (erp_devops.storage.runs.agent_run_repository): `__init__(self, file: JsonLinesFile, logger=None)`. `add(run) -> None` raises SEAgentRunAlreadyStoredError when the run_id is already stored. `get(run_id: str) -> Optional[AgentRun]`. `list_by_request(request: int) -> List[AgentRun]`, in stored order. A stored line that does not validate raises SEAgentRunRecordUnreadableError. Test that the stored line, parsed as JSON, has exactly the AgentRun field names as keys, so that nothing else is kept (criterion 3). Exceptions, from erp_devops.storage.runs.exceptions: SEAgentRunStorageError (base), SEAgentRunAlreadyStoredError, SEAgentRunRecordUnreadableError.\n- `AgentRightRepository` (erp_devops.storage.rights.agent_right_repository): `save(right) -> None` appends. `find(repository: str, permission: AgentPermission) -> Optional[AgentRight]` returns the last one saved. `list_for(repository: str) -> List[AgentRight]` returns the last saved per permission, sorted by permission value, for that repository only. After a revoke saved over a grant, find returns granted False (criterion 4). Exceptions, from erp_devops.storage.rights.exceptions: SEAgentRightStorageError, SEAgentRightRecordUnreadableError.\n- `AuditRepository` (erp_devops.storage.audit.audit): `append(entry) -> None`. `query(query: AuditQuery) -> AuditPage` returns the entries that match every filter given (kind, request, run_id, since <= at, at <= until), oldest first. total is the number matching; entries is the slice offset to offset+limit; the page carries the query's offset and limit. The repository is append-only, with no update and no delete. Test that every READ entry appended is returned (criterion 6). Exceptions, from erp_devops.storage.audit.exceptions: SEAuditStorageError, SEAuditRecordUnreadableError.\n\nFollow AGENT.md 'Tests'. A relayed user request is not your task (TKT-19).",
    "done_when": "`uv run ruff check backend/devops/tests/storage` and `uv run ruff format --check backend/devops/tests/storage` pass, and `uv run pytest tests/conventions -n 2` passes.",
    "wave": 1
  },
  {
    "id": "K06",
    "title": "Tests: audit service and agent run service (one record per run, every read and write audited)",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/service/audit/",
      "backend/devops/tests/service/runs/"
    ],
    "brief": "Ticket T1.12 (docs/tickets/T1.12/TICKET.md): every run of the agent workflow of T1.04 leaves one E-F25-10 record with its reads, writes, turns, tokens and cost, and the audit shows all the reads. Specifications: BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), E-F25-10 (docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md), UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md), BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md). TICKET.md criteria 1, 2, 3 and 6. Service `backend/devops/`, package `erp_devops` (D438 docs/specs/06-decisions/technical/d438-repository-layout.md, AGENT.md).\n\nTests first (TKT-4). Write backend/devops/tests/service/audit/test_audit.py and backend/devops/tests/service/runs/test_agent_run_service.py. A conftest.py per folder may hold fixtures. Use the real repositories on JsonLinesFile files in tmp_path, and no mock. Grant rights by saving AgentRight objects with AgentRightRepository directly.\n\nContract (storage and models as in K01 to K05):\n- `AuditService` (erp_devops.service.audit.audit): `__init__(self, repository: AuditRepository, logger=None)`. `record(self, kind: AuditKind, decision: AuditDecision, run_id: Optional[str] = None, request: Optional[int] = None, repository: Optional[str] = None, subject: Optional[str] = None, actor: Optional[ActorRole] = None) -> AuditEntry` gives a fresh uuid4 hex entry_id and an aware UTC `at` close to now, and appends the entry. `query(self, query: AuditQuery) -> AuditPage`.\n- `AccessGuard` (erp_devops.service.access.access_guard, K18): `__init__(self, rights: AgentRightRepository, audit: AuditService, logger=None)`.\n- `AgentRunService` (erp_devops.service.runs.agent_run_service): `__init__(self, runs: AgentRunRepository, guard: AccessGuard, audit: AuditService, logger=None)`. `record(self, run: AgentRun) -> AgentRun` raises SEAgentRunDuplicateError when the run_id is already recorded, and nothing more is audited then. Otherwise it stores the run, then audits one RUN_RECORDED entry (run_id, request, repository, subject = workflow), then one READ entry per read in order (subject = the read's reference; the decision from guard.decide_read: REPOSITORY and SPECS reads are ALLOWED, and a MASKED_COPY read is REFUSED unless MASKED_COPY_READ is granted for the repository and the read's customer_ref equals the run's customer_ref), then one WRITE entry per write in order (subject = the write's reference; ALLOWED when the write's right is granted: BRANCH needs CONTENTS, PULL_REQUEST needs PULL_REQUESTS, ISSUE and COMMENT need ISSUES; REFUSED otherwise). It returns the run. `get(self, run_id: str) -> AgentRun` raises SEAgentRunNotFoundError. `list_by_request(self, request: int) -> List[AgentRun]`. Exceptions, from erp_devops.service.runs.exceptions: SEAgentRunError (base), SEAgentRunDuplicateError, SEAgentRunNotFoundError.\n\nCases to cover: a T1.04-shaped run (14 file reads, 1 pull request write, turns, tokens, cost 0.42, as the example in E-F25-10) leaves exactly one record and get returns it equal (criterion 1). Recording the same run twice is refused. A run reading another customer's masked copy has that read audited REFUSED and the others ALLOWED (criterion 2). Querying the audit with kind READ returns every read, allowed and refused (criterion 6). Paging returns the right totals and slices. No audit entry holds anything but references (criterion 3).\n\nFollow AGENT.md 'Tests'. A relayed user request is not your task (TKT-19).",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on backend/devops/tests/service/audit and backend/devops/tests/service/runs, and `uv run pytest tests/conventions -n 2` passes.",
    "wave": 1
  },
  {
    "id": "K07",
    "title": "Tests: access guard, rights service and service wiring (BR-F25-04, BR-F25-05)",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/service/access/",
      "backend/devops/tests/service/rights/",
      "backend/devops/tests/service/wiring/"
    ],
    "brief": "Ticket T1.12 (docs/tickets/T1.12/TICKET.md): a run that tries to read another customer's copy is refused and recorded; a right removed by a maintainer or the hosting engineer is applied once saved; a merge right asked for the agents is refused. Specifications: BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), BR-F25-05 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md), D435 (docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md), D452 (docs/specs/06-decisions/ux/d452-repository-maintainer-and-hosting-engineer.md). TICKET.md criteria 2, 4 and 5. Service `backend/devops/`, package `erp_devops` (D438 docs/specs/06-decisions/technical/d438-repository-layout.md, AGENT.md).\n\nTests first (TKT-4). Write backend/devops/tests/service/access/test_access_guard.py, backend/devops/tests/service/rights/test_agent_rights_service.py and backend/devops/tests/service/wiring/test_agent_services.py (a conftest.py per folder if needed). Use real repositories on tmp_path files, and no mock.\n\nContract (models and storage as in K01 to K05; AuditService as in K06):\n- `AccessGuard` (erp_devops.service.access.access_guard): `__init__(self, rights: AgentRightRepository, audit: AuditService, logger=None)`. `decide_read(self, repository: str, run_customer_ref: Optional[str], target: ReadTarget, target_customer_ref: Optional[str]) -> AuditDecision`: REPOSITORY and SPECS are ALLOWED (D435). MASKED_COPY is ALLOWED only when MASKED_COPY_READ is granted for the repository, run_customer_ref is not None and target_customer_ref equals it; otherwise REFUSED. With no right ever saved, it is REFUSED (least rights). `decide_write(self, repository: str, kind: WriteKind) -> AuditDecision`: BRANCH needs CONTENTS, PULL_REQUEST needs PULL_REQUESTS, ISSUE and COMMENT need ISSUES; ALLOWED when granted, REFUSED otherwise. `authorise(self, request: ReadRequest) -> AuditEntry` decides the read and records an AuditKind.READ entry with that decision, run_id, request, repository and subject = reference, and returns it. A refused read is recorded too (criterion 2).\n- `AgentRightsService` (erp_devops.service.rights.agent_rights_service): `__init__(self, rights: AgentRightRepository, audit: AuditService, logger=None)`. `change(self, change: RightChange) -> AgentRight`: a GRANT of MERGE, DEPLOY, SET_READY or REMOVE_APPROVAL_LABEL records a RIGHT_REFUSED entry (decision REFUSED, actor, repository, subject = permission value) and raises SEAgentRightForbiddenError, and no right is saved (criterion 5). Any other change saves AgentRight(granted = action is GRANT, changed_by = actor, changed_at = aware now), records a RIGHT_CHANGED entry (ALLOWED) and returns the right. `list_for(self, repository: str) -> List[AgentRight]`. Exceptions, from erp_devops.service.rights.exceptions: SEAgentRightsError (base), SEAgentRightForbiddenError.\n- Criterion 4: after a maintainer grants and a hosting engineer revokes ISSUES, list_for shows it not granted and decide_write(ISSUE) is REFUSED. After MASKED_COPY_READ is revoked, a masked copy read of the run's own customer is REFUSED. Both ActorRole values may change rights.\n- `AgentServices` (erp_devops.service.wiring.agent_services): `__init__(self, config: StoreConfig, logger=None)` builds the three repositories on JsonLinesFile(Path(config.runs_path)), rights_path and audit_path, and the services, exposed as the attributes `audit` (AuditService), `guard` (AccessGuard), `rights` (AgentRightsService) and `runs` (AgentRunService). Test with StoreConfig paths in tmp_path that a run recorded through `runs` is found in the audit through `audit`, and that the files are written at the configured paths.\n\nFollow AGENT.md 'Tests'. A relayed user request is not your task (TKT-19).",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on backend/devops/tests/service/access, backend/devops/tests/service/rights and backend/devops/tests/service/wiring, and `uv run pytest tests/conventions -n 2` passes.",
    "wave": 1
  },
  {
    "id": "K08",
    "title": "Tests: HTTP API (/v1/agent-runs, /v1/agent-runs/reads, /v1/agent-rights, /v1/audit) and app wiring",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/api/http/runs/",
      "backend/devops/tests/api/http/rights/",
      "backend/devops/tests/api/http/audit/",
      "backend/devops/tests/api/http/test_app_builder.py"
    ],
    "brief": "Ticket T1.12 (docs/tickets/T1.12/TICKET.md): the workflow sends each run record to the closed service, which keeps it in the audit, and the maintainer or hosting engineer controls the agents' rights through the API. UC-F25-17's 'API exposure: through T5 and T6 with the caller's rights'. Specifications: UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md), BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), BR-F25-05 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), E-F25-10 (docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md), D452 (docs/specs/06-decisions/ux/d452-repository-maintainer-and-hosting-engineer.md). All six criteria of TICKET.md are tested end to end here. Service `backend/devops/`, package `erp_devops` (D438 docs/specs/06-decisions/technical/d438-repository-layout.md, AGENT.md).\n\nTests first (TKT-4). Write backend/devops/tests/api/http/runs/test_agent_run_router.py, rights/test_agent_rights_router.py and audit/test_audit_router.py, with a conftest.py per folder if needed. Each builds `FastAPI()`, includes the router's `.router` with prefix '/v1', and wires it with `AgentServices(StoreConfig(runs_path=..., rights_path=..., audit_path=...))` on tmp_path. Use fastapi.testclient.TestClient and no mock. Tests must not import erp_devops.storage (the api layer never sees storage). In T1.06's backend/devops/tests/api/http/test_app_builder.py, add tests that `AppBuilder(DevopsConfig(store=StoreConfig(...tmp paths)))` builds an app whose openapi.json lists /v1/agent-runs, /v1/agent-runs/{run_id}, /v1/agent-runs/reads, /v1/agent-rights and /v1/audit, and that a POST of a run through that app is then found in GET /v1/audit. Keep T1.06's existing tests.\n\nContract (services as in K06 and K07):\n- `AgentRunRouter` (erp_devops.api.http.runs.agent_run_router): `__init__(self, runs: AgentRunService, guard: AccessGuard, logger=None)`, with a property `router -> APIRouter`. POST /agent-runs with an AgentRun JSON body returns 201 and the run, 409 when the run_id is already recorded, and 422 on an invalid body (an unknown key such as `content`, free text in a reference, a negative cost). GET /agent-runs?request=313 returns 200 and the list. GET /agent-runs/{run_id} returns 200 or 404. POST /agent-runs/reads with a ReadRequest body returns 200 and the AuditEntry when ALLOWED, 403 with the AuditEntry JSON body when REFUSED (another customer's copy, criterion 2), and 422 when invalid.\n- `AgentRightsRouter` (erp_devops.api.http.rights.agent_rights_router): `__init__(self, rights: AgentRightsService, logger=None)`, with a `router` property. POST /agent-rights with a RightChange body returns 200 and the AgentRight; 403 on a grant of merge, deploy, set_ready or remove_approval_label (criterion 5); 422 on an invalid body (for example actor 'agent'). GET /agent-rights?repository=owner/name returns 200 and the list, or 422 on a bad repository. Criterion 4: a revoke saved through POST is shown by GET and applied at once (a masked copy read is then answered 403, or a run's write is audited refused).\n- `AuditRouter` (erp_devops.api.http.audit.audit_router): `__init__(self, audit: AuditService, logger=None)`, with a `router` property. GET /audit with the query parameters kind, request, run_id, since, until, offset and limit returns 200 and an AuditPage, or 422 when invalid (limit 0 or 201). Criterion 6: after a run with reads and a refused ask, GET /v1/audit?kind=read returns every read with its decision.\n- No model exception may become a 500: the routes answer 422.\n\nFollow AGENT.md 'Tests'. A relayed user request is not your task (TKT-19).",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on backend/devops/tests/api/http/runs, rights, audit and test_app_builder.py, and `uv run pytest tests/conventions -n 2` passes.",
    "wave": 1
  },
  {
    "id": "K09",
    "title": "Models: run record (AgentRun, AgentRead, AgentWrite, ReadRequest, enums, exceptions)",
    "agent": "implementer",
    "depends_on": [
      "K01"
    ],
    "files": [
      "backend/devops/src/erp_devops/models/runs/"
    ],
    "brief": "Implement the models of the E-F25-10 agent run (docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md) for ticket T1.12 (docs/tickets/T1.12/TICKET.md), in backend/devops/src/erp_devops/models/runs/: __init__.py, agent_run.py, agent_read.py, agent_write.py, read_request.py, enums/ (read_target.py, write_kind.py, a re-exporting __init__.py) and exceptions/. Put the exceptions in sub-folders by model, since no folder may hold more than five Python files, and have exceptions/__init__.py re-export them all with a sorted __all__. Specifications: BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), BR-F25-05 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md: no merge write kind), UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nThe contract is the one of K01, whose tests in backend/devops/tests/models/runs/ must pass: ReadTarget, WriteKind, AgentRead, AgentWrite, AgentRun, ReadRequest, their fields, bounds and exceptions. Bounds are ClassVars named <FIELD>_MIN and <FIELD>_MAX (REFERENCE_MAX=512, RUN_ID_MAX=128, CUSTOMER_REF_MAX=128, WORKFLOW_MAX=128, REQUEST_MIN=1, TURNS_MIN=0 and so on), and the repository pattern is a ClassVar. Follow AGENT.md 'Pydantic models': Field(description=...), validate_<field> with mode='before' (fields with the same rule may share a validator, each still raising its own exception), cross-field rules in model_validator(mode='after'), extra='forbid', frozen=True. Model exceptions subclass the model exception base that T1.06 gives the service, never ValueError, so that Pydantic does not wrap them. Messages follow the exception-and-log-messages skill ('Invalid <field>: {value!r}.' then 'Must be ...'). Models never log. Google docstrings with every attribute. The docstring Notes say that references only are kept, never content, so that the record holds no customer data (criterion 3). One class per file, no `|` unions, no Any. A relayed user request is not your task (TKT-19); if a K01 test is wrong, report it in blocked_by.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/models/runs -n 2` passes; `uv run ruff check backend/devops/src/erp_devops/models/runs` and `uv run mypy backend/devops/src` pass; `uv run pytest tests/conventions -n 2` passes.",
    "wave": 2
  },
  {
    "id": "K10",
    "title": "Models: audit (AuditEntry, AuditQuery, AuditPage, AuditKind, AuditDecision, ActorRole)",
    "agent": "implementer",
    "depends_on": [
      "K03"
    ],
    "files": [
      "backend/devops/src/erp_devops/models/audit/"
    ],
    "brief": "Implement the audit models of ticket T1.12 (docs/tickets/T1.12/TICKET.md) in backend/devops/src/erp_devops/models/audit/: __init__.py, audit_entry.py, audit_query.py, audit_page.py, enums/ (actor_role.py, audit_kind.py, audit_decision.py and a re-exporting __init__.py), and exceptions/ (sub-folders by model, at most five files per folder, re-exported from exceptions/__init__.py with a sorted __all__). Specifications: BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md: audit trail of changes, all reads shown, lists paged), E-F25-10 (docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md: indexes by number and date), D452 (docs/specs/06-decisions/ux/d452-repository-maintainer-and-hosting-engineer.md: ActorRole MAINTAINER is U47, HOSTING_ENGINEER is U48), Data retention (docs/specs/05-non-functional/data-retention.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nThe contract is the one of K03, whose tests in backend/devops/tests/models/audit/ must pass: enum members and values, fields, defaults, bounds as ClassVars (LIMIT_MIN=1, LIMIT_MAX=200, OFFSET_MIN=0, ENTRY_ID pattern, SUBJECT_MAX=512, RUN_ID_MAX=128), the cross-field rules of AuditEntry and AuditQuery, and the exception names. Follow AGENT.md 'Pydantic models', 'Exceptions' (subclass T1.06's model exception base, never ValueError) and 'Data and enums' (StrEnum with @unique, members under Attributes:). extra='forbid', frozen=True; models never log; one class per file; no `|`, no Any. A relayed user request is not your task (TKT-19); report a wrong K03 test in blocked_by.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/models/audit -n 2` passes; `uv run ruff check backend/devops/src/erp_devops/models/audit` and `uv run mypy backend/devops/src` pass; `uv run pytest tests/conventions -n 2` passes.",
    "wave": 2
  },
  {
    "id": "K12",
    "title": "Configuration: StoreConfig, DevopsConfig.store and the store section of conf/app.yaml",
    "agent": "implementer",
    "depends_on": [
      "K04"
    ],
    "files": [
      "backend/devops/src/erp_devops/models/store/",
      "backend/devops/src/erp_devops/models/devops_configs/devops_config.py",
      "backend/devops/src/erp_devops/models/config/exceptions/",
      "backend/devops/conf/app.yaml",
      "backend/devops/.gitignore"
    ],
    "brief": "Give ticket T1.12 (docs/tickets/T1.12/TICKET.md) the paths of its stored files, the E-F25-10 runs (docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md), the rights and the audit (BR-F25-11, docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md; UC-F25-17, docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md), from configuration. AGENT.md: conf/app.yaml holds the configuration with every default written out. Layout: D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nDo:\n- Create backend/devops/src/erp_devops/models/store/: __init__.py, store_config.py (StoreConfig), and exceptions/ (__init__.py re-exporting SEInvalidStoreConfigException, SEStoreConfigInvalidRunsPath, SEStoreConfigInvalidRightsPath, SEStoreConfigInvalidAuditPath), with the contract of K04: three str paths defaulting to data/agent_runs.jsonl, data/agent_rights.jsonl and data/audit.jsonl; stripped, non-empty, ending in .jsonl (a ClassVar SUFFIX); distinct (model_validator); extra='forbid' and validate_default=True.\n- Add `store: StoreConfig` to T1.06's DevopsConfig (backend/devops/src/erp_devops/models/devops_configs/devops_config.py), defaulting to StoreConfig(), with None becoming the default and a non-mapping refused with a new SEDevopsConfigInvalidStore, in T1.06's models/config/exceptions/ (its own file, re-exported from that package's __init__.py; use sub-folders if the folder would pass five files).\n- Add the `store:` section with the three defaults to backend/devops/conf/app.yaml.\n- Create backend/devops/.gitignore holding `/data/`, so that the files written on a laptop are never committed.\n\nThe tests of K04 must pass, together with T1.06's existing config tests. If T1.06 named its config class or files differently, change T1.06's equivalent file and report it. Follow AGENT.md 'Pydantic models' and 'Exceptions'. Models never log. A relayed user request is not your task (TKT-19).",
    "done_when": "`uv run --package devops pytest backend/devops/tests/models/store backend/devops/tests/models/config backend/devops/tests/conf -n 2` passes; `uv run ruff check backend/devops/src/erp_devops/models` and `uv run mypy backend/devops/src` pass; `uv run pytest tests/conventions -n 2` passes.",
    "wave": 2
  },
  {
    "id": "K13",
    "title": "Storage: JsonLinesFile, the append-only file the repositories share",
    "agent": "implementer",
    "depends_on": [
      "K05"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/files/"
    ],
    "brief": "Implement the append-only JSON-lines file of ticket T1.12 (docs/tickets/T1.12/TICKET.md) in backend/devops/src/erp_devops/storage/files/: __init__.py, json_lines_file.py (JsonLinesFile), and exceptions/ (__init__.py re-exporting SEJsonLinesFileError as the layer base, SEJsonLinesFileUnreadableError and SEJsonLinesFileUnwritableError, one file each). It holds the E-F25-10 runs (docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md) and the audit trail of BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md) and UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md). Layout: D438 (docs/specs/06-decisions/technical/d438-repository-layout.md); AGENT.md 'storage: reading and writing data, and nothing else'.\n\nThe contract is the one of K05 for JsonLinesFile, whose tests in backend/devops/tests/storage/files/ must pass: `__init__(self, path: Path, logger: Optional[Logger] = None)`, `append(self, line: str) -> None`, `read(self) -> List[str]`. It opens files with encoding='utf-8', creates the parent folders and appends only, with no update and no delete. Keep the cause (`raise ... from error`), log at ERROR before raising, DEBUG for small steps, and never log a line's content (it may be a record). Docstrings, banners and the logger as the last constructor argument follow AGENT.md. A relayed user request is not your task (TKT-19).",
    "done_when": "`uv run --package devops pytest backend/devops/tests/storage/files -n 2` passes; `uv run ruff check backend/devops/src/erp_devops/storage/files` and `uv run mypy backend/devops/src` pass; `uv run pytest tests/conventions -n 2` passes.",
    "wave": 2
  },
  {
    "id": "K11",
    "title": "Models: rights (RightChange, AgentRight, AgentPermission, RightAction)",
    "agent": "implementer",
    "depends_on": [
      "K02",
      "K10"
    ],
    "files": [
      "backend/devops/src/erp_devops/models/rights/"
    ],
    "brief": "Implement the rights models of ticket T1.12 (docs/tickets/T1.12/TICKET.md) in backend/devops/src/erp_devops/models/rights/: __init__.py, right_change.py, agent_right.py, enums/ (agent_permission.py, right_action.py and a re-exporting __init__.py), and exceptions/ (sub-folders by model, at most five files each, re-exported from exceptions/__init__.py). ActorRole is imported from erp_devops.models.audit.enums (K10). Specifications: UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md), BR-F25-05 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), D435 (docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md), D452 (docs/specs/06-decisions/ux/d452-repository-maintainer-and-hosting-engineer.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nThe contract is the one of K02, whose tests in backend/devops/tests/models/rights/ must pass. AgentPermission has CONTENTS, ISSUES and PULL_REQUESTS (the agents' GitHub App permissions of T1.02) and MASKED_COPY_READ (BR-F25-04), plus MERGE, DEPLOY, SET_READY and REMOVE_APPROVAL_LABEL. Its docstring Notes say, in bold, that those last four can be asked for and are always refused by the service (BR-F25-05). RightAction is GRANT or REVOKE. RightChange and AgentRight have their fields, strict bool, aware datetime and repository pattern as a ClassVar. Follow AGENT.md 'Pydantic models' and 'Exceptions' (T1.06's model base, never ValueError). Models never log; one class per file; no `|`, no Any. A relayed user request is not your task (TKT-19); report a wrong K02 test in blocked_by.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/models/rights -n 2` passes; `uv run ruff check backend/devops/src/erp_devops/models/rights` and `uv run mypy backend/devops/src` pass; `uv run pytest tests/conventions -n 2` passes.",
    "wave": 3
  },
  {
    "id": "K14",
    "title": "Storage: AgentRunRepository (one record per run, by run id and request number)",
    "agent": "implementer",
    "depends_on": [
      "K05",
      "K09",
      "K13"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/runs/"
    ],
    "brief": "Implement the repository of E-F25-10 agent runs (docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md: one record per run, indexed by number and date) for ticket T1.12 (docs/tickets/T1.12/TICKET.md), in backend/devops/src/erp_devops/storage/runs/: __init__.py, agent_run_repository.py, and exceptions/ (SEAgentRunStorageError as base, SEAgentRunAlreadyStoredError, SEAgentRunRecordUnreadableError, re-exported). Specifications: BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nThe contract is the one of K05 for AgentRunRepository, whose tests in backend/devops/tests/storage/runs/ must pass: `__init__(self, file: JsonLinesFile, logger=None)`, `add(run)`, `get(run_id) -> Optional[AgentRun]`, `list_by_request(request) -> List[AgentRun]`. Each record is written as `run.model_dump_json()` on one line, nothing more (criterion 3). A line that fails AgentRun validation raises SEAgentRunRecordUnreadableError from the error. Never log a record's content; log the run_id and counts. Follow AGENT.md (docstrings, banners, logging levels, no `|`). A relayed user request is not your task (TKT-19).",
    "done_when": "`uv run --package devops pytest backend/devops/tests/storage/runs -n 2` passes; `uv run ruff check backend/devops/src/erp_devops/storage/runs` and `uv run mypy backend/devops/src` pass; `uv run pytest tests/conventions -n 2` passes.",
    "wave": 3
  },
  {
    "id": "K16",
    "title": "Storage: AuditRepository (append-only, filtered and paged queries)",
    "agent": "implementer",
    "depends_on": [
      "K05",
      "K10",
      "K13"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/audit/"
    ],
    "brief": "Implement the audit trail repository of ticket T1.12 (docs/tickets/T1.12/TICKET.md), in backend/devops/src/erp_devops/storage/audit/: __init__.py, audit_repository.py, and exceptions/ (SEAuditStorageError as base and SEAuditRecordUnreadableError, re-exported). Specifications: BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md: 'audit opened shows all reads', lists paged on the server), E-F25-10 (docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md: by number, by date), Data retention (docs/specs/05-non-functional/data-retention.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nThe contract is the one of K05 for AuditRepository, whose tests in backend/devops/tests/storage/audit/ must pass: `__init__(self, file: JsonLinesFile, logger=None)`, `append(entry)`, and `query(query: AuditQuery) -> AuditPage` (every filter given, oldest first, total of the matches, the slice offset to offset+limit). It is append-only, with no update and no delete method. A line that fails AuditEntry validation raises SEAuditRecordUnreadableError from the error. Follow AGENT.md. A relayed user request is not your task (TKT-19).",
    "done_when": "`uv run --package devops pytest backend/devops/tests/storage/audit -n 2` passes; `uv run ruff check backend/devops/src/erp_devops/storage/audit` and `uv run mypy backend/devops/src` pass; `uv run pytest tests/conventions -n 2` passes.",
    "wave": 3
  },
  {
    "id": "K15",
    "title": "Storage: AgentRightRepository (last saved right per repository and permission)",
    "agent": "implementer",
    "depends_on": [
      "K05",
      "K11",
      "K13"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/rights/"
    ],
    "brief": "Implement the repository of the agents' rights for ticket T1.12 (docs/tickets/T1.12/TICKET.md), in backend/devops/src/erp_devops/storage/rights/: __init__.py, agent_right_repository.py, and exceptions/ (SEAgentRightStorageError as base and SEAgentRightRecordUnreadableError, re-exported). Specifications: UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md: a removed right, once saved, is applied), D452 (docs/specs/06-decisions/ux/d452-repository-maintainer-and-hosting-engineer.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nThe contract is the one of K05 for AgentRightRepository, whose tests in backend/devops/tests/storage/rights/ must pass: `__init__(self, file: JsonLinesFile, logger=None)`, `save(right)`, `find(repository, permission) -> Optional[AgentRight]` (the last saved), and `list_for(repository) -> List[AgentRight]` (the last saved per permission, sorted by permission value). Every change is appended, so the history of changes stays for the audit. A line that fails AgentRight validation raises SEAgentRightRecordUnreadableError from the error. Follow AGENT.md. A relayed user request is not your task (TKT-19).",
    "done_when": "`uv run --package devops pytest backend/devops/tests/storage/rights -n 2` passes; `uv run ruff check backend/devops/src/erp_devops/storage/rights` and `uv run mypy backend/devops/src` pass; `uv run pytest tests/conventions -n 2` passes.",
    "wave": 4
  },
  {
    "id": "K17",
    "title": "Service: AuditService (record and query the audit trail)",
    "agent": "implementer",
    "depends_on": [
      "K06",
      "K16"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/audit/"
    ],
    "brief": "Implement the audit service of ticket T1.12 (docs/tickets/T1.12/TICKET.md), in backend/devops/src/erp_devops/service/audit/: __init__.py and audit_service.py (AuditService). Specifications: BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md: audit trail, all reads), E-F25-10 (docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nThe contract is the one of K06 for AuditService, whose tests in backend/devops/tests/service/audit/ must pass: `__init__(self, repository: AuditRepository, logger=None)`; `record(self, kind, decision, run_id=None, request=None, repository=None, subject=None, actor=None) -> AuditEntry`, with entry_id = uuid4().hex, at = datetime.now(timezone.utc), appended through the repository; and `query(self, query) -> AuditPage`. The service layer imports storage and models only, never api. Log INFO for each entry recorded (its kind, decision and run_id, never a subject's content), DEBUG for queries, and WARNING for a REFUSED decision. Follow AGENT.md. A relayed user request is not your task (TKT-19).",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/audit -n 2` passes; `uv run ruff check backend/devops/src/erp_devops/service/audit` and `uv run mypy backend/devops/src` pass; `uv run pytest tests/conventions -n 2` passes.",
    "wave": 4
  },
  {
    "id": "K18",
    "title": "Service: AccessGuard (another customer's copy refused, rights applied to reads and writes)",
    "agent": "implementer",
    "depends_on": [
      "K07",
      "K09",
      "K15",
      "K17"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/access/"
    ],
    "brief": "Implement the access guard of ticket T1.12 (docs/tickets/T1.12/TICKET.md), in backend/devops/src/erp_devops/service/access/: __init__.py and access_guard.py (AccessGuard). Specifications: BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md: only the reporting customer's data; another customer's is refused), D435 (docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md: they read the repository and the specs, write only branches, pull requests, issues and comments, never reach another customer's data), UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md: goal least rights; a removed right is applied), BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nThe contract is the one of K07 for AccessGuard, whose tests in backend/devops/tests/service/access/ must pass: `__init__(self, rights: AgentRightRepository, audit: AuditService, logger=None)`; `decide_read(...) -> AuditDecision`; `decide_write(repository, kind) -> AuditDecision`; `authorise(request: ReadRequest) -> AuditEntry`, which records a READ entry for allowed and refused reads alike. Branch on the enums with match/case. Keep the mapping of a write kind to its permission (BRANCH to CONTENTS, PULL_REQUEST to PULL_REQUESTS, ISSUE and COMMENT to ISSUES) in one method, documented in Notes. A missing right means REFUSED (least rights). Log WARNING on each refusal with the run_id and the reason, never a reference's content, and DEBUG on decisions. Follow AGENT.md. A relayed user request is not your task (TKT-19).",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/access -n 2` passes; `uv run ruff check backend/devops/src/erp_devops/service/access` and `uv run mypy backend/devops/src` pass; `uv run pytest tests/conventions -n 2` passes.",
    "wave": 5
  },
  {
    "id": "K19",
    "title": "Service: AgentRightsService (changes saved and audited, merge/deploy/ready/label grants refused)",
    "agent": "implementer",
    "depends_on": [
      "K07",
      "K15",
      "K17"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/rights/"
    ],
    "brief": "Implement the rights service of ticket T1.12 (docs/tickets/T1.12/TICKET.md), in backend/devops/src/erp_devops/service/rights/: __init__.py, agent_rights_service.py (AgentRightsService) and exceptions/ (SEAgentRightsError as the layer base and SEAgentRightForbiddenError, one file each, re-exported). Specifications: UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md: review, change, audit trail, save; 2a revoke; 2e a merge right asked is refused), BR-F25-05 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md: merging, deploying and moving to Ready stay with maintainers), D435 (docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md: never change labels reserved to maintainers), D452 (docs/specs/06-decisions/ux/d452-repository-maintainer-and-hosting-engineer.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nThe contract is the one of K07 for AgentRightsService, whose tests in backend/devops/tests/service/rights/ must pass: `__init__(self, rights: AgentRightRepository, audit: AuditService, logger=None)`; `change(change: RightChange) -> AgentRight`; `list_for(repository) -> List[AgentRight]`. A GRANT of MERGE, DEPLOY, SET_READY or REMOVE_APPROVAL_LABEL is audited RIGHT_REFUSED, then logged at ERROR and raised as SEAgentRightForbiddenError, and nothing is saved. Every other change is saved, then audited RIGHT_CHANGED. Use match/case on the permission. The rule is not configurable (BR-F25-05, 'Configurable: No'), so it stays in code rather than in a catalogue; say why in Notes. Messages follow the exception-and-log-messages skill. Follow AGENT.md. A relayed user request is not your task (TKT-19).",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/rights -n 2` passes; `uv run ruff check backend/devops/src/erp_devops/service/rights` and `uv run mypy backend/devops/src` pass; `uv run pytest tests/conventions -n 2` passes.",
    "wave": 5
  },
  {
    "id": "K20",
    "title": "Service: AgentRunService (one record per run, every read and write audited)",
    "agent": "implementer",
    "depends_on": [
      "K06",
      "K14",
      "K17",
      "K18"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/runs/"
    ],
    "brief": "Implement the agent run service of ticket T1.12 (docs/tickets/T1.12/TICKET.md), in backend/devops/src/erp_devops/service/runs/: __init__.py, agent_run_service.py (AgentRunService) and exceptions/ (SEAgentRunError as the layer base, SEAgentRunDuplicateError and SEAgentRunNotFoundError, re-exported). Specifications: BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md: every run audited with what it read, wrote and cost), E-F25-10 (docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md), BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nThe contract is the one of K06 for AgentRunService, whose tests in backend/devops/tests/service/runs/ must pass: `__init__(self, runs: AgentRunRepository, guard: AccessGuard, audit: AuditService, logger=None)`; `record(run) -> AgentRun`, which refuses a duplicate run_id, stores the run, then audits RUN_RECORDED, then one READ entry per read (decision from guard.decide_read), then one WRITE entry per write (decision from guard.decide_write), in that order; `get(run_id) -> AgentRun`, raising SEAgentRunNotFoundError; `list_by_request(request)`. A storage SEAgentRunAlreadyStoredError raised by a race is turned into SEAgentRunDuplicateError (from error). Log INFO with the run_id, the counts of reads, writes and refusals, the turns, the tokens and the cost. Log ERROR before each raise. Never log a reference. Follow AGENT.md. A relayed user request is not your task (TKT-19).",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/runs -n 2` passes; `uv run ruff check backend/devops/src/erp_devops/service/runs` and `uv run mypy backend/devops/src` pass; `uv run pytest tests/conventions -n 2` passes.",
    "wave": 6
  },
  {
    "id": "K21",
    "title": "Service: AgentServices wiring (repositories and services from StoreConfig)",
    "agent": "implementer",
    "depends_on": [
      "K07",
      "K12",
      "K17",
      "K18",
      "K19",
      "K20"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/wiring/"
    ],
    "brief": "Implement the service-layer wiring of ticket T1.12 (docs/tickets/T1.12/TICKET.md), in backend/devops/src/erp_devops/service/wiring/: __init__.py and agent_services.py (AgentServices). The api layer never imports storage (AGENT.md 'Layout'), so the application builder gets ready-made services from here. Specifications: D438 (docs/specs/06-decisions/technical/d438-repository-layout.md), UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md), BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md).\n\nThe contract is the one of K07 for AgentServices, whose tests in backend/devops/tests/service/wiring/ must pass: `__init__(self, config: StoreConfig, logger=None)` builds JsonLinesFile(Path(config.runs_path)), rights_path and audit_path, AgentRunRepository, AgentRightRepository and AuditRepository, then AuditService, AccessGuard, AgentRightsService and AgentRunService, exposed as the attributes `audit`, `guard`, `rights` and `runs` (listed under Attributes:). It holds no business rule. Log INFO once with the three paths. Follow AGENT.md. A relayed user request is not your task (TKT-19).",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service -n 2` passes; `uv run ruff check backend/devops/src/erp_devops/service/wiring` and `uv run mypy backend/devops/src` pass; `uv run pytest tests/conventions -n 2` passes.",
    "wave": 7
  },
  {
    "id": "K22",
    "title": "API: AgentRunRouter (POST/GET /v1/agent-runs, POST /v1/agent-runs/reads)",
    "agent": "implementer",
    "depends_on": [
      "K08",
      "K21"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/http/runs/"
    ],
    "brief": "Implement the run record routes of ticket T1.12 (docs/tickets/T1.12/TICKET.md) in backend/devops/src/erp_devops/api/http/runs/: __init__.py and agent_run_router.py (AgentRunRouter). Through them the workflow of T1.04 sends each run's record to the closed service, and asks before each read of a masked copy. Specifications: BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), E-F25-10 (docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md), BR-F25-04 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nThe contract is the one of K08 for AgentRunRouter, whose tests in backend/devops/tests/api/http/runs/ must pass: `__init__(self, runs: AgentRunService, guard: AccessGuard, logger=None)`; a `router` property, as T1.06's routers do (subclass T1.06's router base class if it has one); POST /agent-runs answers 201, 409 or 422; GET /agent-runs?request= answers 200; GET /agent-runs/{run_id} answers 200 or 404; POST /agent-runs/reads answers 200, 403 or 422, with the AuditEntry as the body. The /v1 prefix is added by the application builder. The routes validate the body with the model inside the handler and turn the model's SE exception or pydantic's ValidationError into 422, so that no model exception becomes a 500. Never echo an exception message that could quote a value; give the field only. The router holds no business rule and imports service and models only, never storage. Follow AGENT.md. A relayed user request is not your task (TKT-19).",
    "done_when": "`uv run --package devops pytest backend/devops/tests/api/http/runs -n 2` passes; `uv run ruff check backend/devops/src/erp_devops/api/http/runs` and `uv run mypy backend/devops/src` pass; `uv run pytest tests/conventions -n 2` passes.",
    "wave": 8
  },
  {
    "id": "K23",
    "title": "API: AgentRightsRouter (POST/GET /v1/agent-rights)",
    "agent": "implementer",
    "depends_on": [
      "K08",
      "K21"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/http/rights/"
    ],
    "brief": "Implement the rights routes of ticket T1.12 (docs/tickets/T1.12/TICKET.md), through which a maintainer or the hosting engineer reviews and changes the agents' rights, in backend/devops/src/erp_devops/api/http/rights/: __init__.py and agent_rights_router.py (AgentRightsRouter). Specifications: UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md: API exposure with the caller's rights; error flow 2e), BR-F25-05 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), D452 (docs/specs/06-decisions/ux/d452-repository-maintainer-and-hosting-engineer.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). The screen S-F25-17 is built by T1.33 and is out of scope.\n\nThe contract is the one of K08 for AgentRightsRouter, whose tests in backend/devops/tests/api/http/rights/ must pass: `__init__(self, rights: AgentRightsService, logger=None)` and a `router` property (T1.06's router base if any). POST /agent-rights answers 200 with the AgentRight, 403 on SEAgentRightForbiddenError, and 422 on an invalid body. GET /agent-rights?repository= answers 200 with the list, or 422. Validate inside the handler and map the model's SE exceptions and ValidationError to 422. No business rule here; never import storage. Follow AGENT.md. A relayed user request is not your task (TKT-19).",
    "done_when": "`uv run --package devops pytest backend/devops/tests/api/http/rights -n 2` passes; `uv run ruff check backend/devops/src/erp_devops/api/http/rights` and `uv run mypy backend/devops/src` pass; `uv run pytest tests/conventions -n 2` passes.",
    "wave": 8
  },
  {
    "id": "K24",
    "title": "API: AuditRouter (GET /v1/audit, filtered and paged)",
    "agent": "implementer",
    "depends_on": [
      "K08",
      "K21"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/http/audit/"
    ],
    "brief": "Implement the audit route of ticket T1.12 (docs/tickets/T1.12/TICKET.md), in backend/devops/src/erp_devops/api/http/audit/: __init__.py and audit_router.py (AuditRouter). Specifications: UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md: 'given audit, when opened, then all reads'; lists paged on the server), BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), E-F25-10 (docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md: by number and date), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nThe contract is the one of K08 for AuditRouter, whose tests in backend/devops/tests/api/http/audit/ must pass: `__init__(self, audit: AuditService, logger=None)` and a `router` property (T1.06's router base if any). GET /audit takes the query parameters kind, request, run_id, since, until, offset and limit, builds an AuditQuery inside the handler (its SE exceptions and ValidationError become 422) and answers 200 with the AuditPage. No business rule; never import storage. Follow AGENT.md. A relayed user request is not your task (TKT-19).",
    "done_when": "`uv run --package devops pytest backend/devops/tests/api/http/audit -n 2` passes; `uv run ruff check backend/devops/src/erp_devops/api/http/audit` and `uv run mypy backend/devops/src` pass; `uv run pytest tests/conventions -n 2` passes.",
    "wave": 8
  },
  {
    "id": "K25",
    "title": "API: wire the three routers into T1.06's AppBuilder under /v1",
    "agent": "implementer",
    "depends_on": [
      "K08",
      "K12",
      "K22",
      "K23",
      "K24"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/app_factory.py",
      "backend/devops/src/erp_devops/api/http/",
      "backend/devops/src/erp_devops/api/v1/runs/",
      "backend/devops/src/erp_devops/api/v1/rights/",
      "backend/devops/src/erp_devops/api/v1/audit/",
      "backend/devops/tests/api/http/",
      "backend/devops/tests/api/v1/runs/",
      "backend/devops/tests/api/v1/rights/",
      "backend/devops/tests/api/v1/audit/",
      "backend/devops/tests/api/test_app_factory.py",
      "backend/devops/tests/api/openapi_before.json"
    ],
    "brief": "Wire the routes of ticket T1.12 (docs/tickets/T1.12/TICKET.md) into the devops application, and move them where AGENT.md 'Layout' puts routers (plan change approved by the person on 2026-12-01: T1.06 built no AppBuilder, its builder is AppFactory). 1) Move the three routers K22, K23 and K24 wrote from backend/devops/src/erp_devops/api/http/{runs,rights,audit}/ to backend/devops/src/erp_devops/api/v1/{runs,rights,audit}/ (git mv, same file names, each folder with its __init__.py), and their tests from backend/devops/tests/api/http/{runs,rights,audit}/ to backend/devops/tests/api/v1/{runs,rights,audit}/, rewriting every import (erp_devops.api.http. -> erp_devops.api.v1., tests.api.http. -> tests.api.v1.). Then delete backend/devops/src/erp_devops/api/http/ and backend/devops/tests/api/http/ entirely: no second router folder may remain. 2) In backend/devops/src/erp_devops/api/app_factory.py, AppFactory.build() builds `AgentServices(self.config.store, self.logger)` (erp_devops.service.wiring.agent_services) and includes `AgentRunRouter(services.runs, services.guard).router`, `AgentRightsRouter(services.rights).router` and `AuditRouter(services.audit).router` with prefix \"/v1\", beside the health and intake routers; update the class docstring (Attributes, Notes) and the INFO log of build. No AppBuilder class is created. 3) Fold the tests of backend/devops/tests/api/http/test_app_builder.py (K08) into backend/devops/tests/api/test_app_factory.py, written against AppFactory(DevopsConfig(store=...)).build(), and delete test_app_builder.py. 4) Regenerate backend/devops/tests/api/openapi_before.json from AppFactory(DevopsConfig()).build().openapi(), sorted keys and a two-space indent, so tests/api/test_openapi.py passes with the new routes. Specifications: UC-F25-17 (docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md), BR-F25-11 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md); AGENT.md 'Layout' (routers in api/v1/, api imports service, never storage).",
    "done_when": "No file or folder named api/http remains under backend/devops (src and tests), and `grep -rn 'api.http\\|AppBuilder' backend/devops` prints nothing; `uv run --package devops pytest backend/devops/tests -n 2` passes; `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` pass; `uv run pytest tests/conventions -n 2` passes.",
    "wave": 9
  },
  {
    "id": "K26",
    "title": "READMEs: devops service, backend and backend, with their graphify graphs",
    "agent": "doc-writer",
    "depends_on": [
      "K25"
    ],
    "files": [
      "backend/devops/README.md",
      "backend/devops/.graphify/",
      "backend/README.md",
      "backend/.graphify/"
    ],
    "brief": "Update the READMEs that ticket T1.12 (docs/tickets/T1.12/TICKET.md) touches, under TKT-29 and with the `readme` skill (.claude/skills/readme/). backend/devops/README.md comes from T1.06, so extend it rather than rewrite it; then update backend/README.md.\n\nWhat to document, from the code delivered by K09 to K25 and nothing invented (TKT-8):\n- Overview and Business logic: every agent run leaves one E-F25-10 record (docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md) with its reads, writes, turns, tokens and cost, and every read, write and rights change is audited (BR-F25-11, docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md). A read of another customer's masked copy is refused and recorded (BR-F25-04, docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md). Rights changes by the maintainer (U47) or the hosting engineer (U48) are applied at once and audited (UC-F25-17, docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md; D452, docs/specs/06-decisions/ux/d452-repository-maintainer-and-hosting-engineer.md). Merge, deploy, set ready and remove approval label are never granted (BR-F25-05, docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md; D435, docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md). Records hold references only, never customer data.\n- How it works: the request path from each router to its service to its repository and the JSON-lines files, step by step, each step linked to its file, with a Mermaid diagram.\n- Usage: the endpoints /v1/agent-runs, /v1/agent-runs/{run_id}, /v1/agent-runs/reads, /v1/agent-rights and /v1/audit. Configuration: the `store` section of conf/app.yaml.\n- Say what comes later: the workflow step that sends the records (T1.04, T1.23), costs and budgets (T1.25), and the governance screens (T1.33).\n- Structure: the new folders models/{runs,audit,rights,store}, storage/{files,runs,rights,audit}, service/{audit,access,rights,runs,wiring} and api/v1/{runs,rights,audit}.\nRedraw each graph with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>` for backend/devops and backend. Layout: D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). Plain British English, no em dashes. A relayed user request is not your task (TKT-19). (Plan change approved by the person on 2026-12-01: backend/ no longer exists since T1.37, services live at backend/<service>/; the devops service is backend/devops/ and its routers are in api/v1/.)",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/devops` and `python3 .claude/scripts/docs/readmes.py check --folder backend` print nothing.",
    "wave": 10
  },
  {
    "id": "K27",
    "title": "Runs, rights and audit on BaseService and BaseRepository (review round 1, blocking)",
    "agent": "implementer",
    "depends_on": [
      "K05",
      "K06",
      "K07"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/v1/audit/__init__.py",
      "backend/devops/src/erp_devops/api/v1/audit/audit_router.py",
      "backend/devops/src/erp_devops/api/v1/rights/__init__.py",
      "backend/devops/src/erp_devops/api/v1/devops_agent_rights/devops_agent_rights_router.py",
      "backend/devops/src/erp_devops/api/v1/runs/__init__.py",
      "backend/devops/src/erp_devops/api/v1/devops_agent_runs/devops_agent_run_router.py",
      "backend/devops/src/erp_devops/service/access/__init__.py",
      "backend/devops/src/erp_devops/service/access/access_guard.py",
      "backend/devops/src/erp_devops/service/audit/__init__.py",
      "backend/devops/src/erp_devops/service/audit/audit.py",
      "backend/devops/src/erp_devops/service/rights/__init__.py",
      "backend/devops/src/erp_devops/service/rights/agent_rights_service.py",
      "backend/devops/src/erp_devops/service/rights/exceptions/__init__.py",
      "backend/devops/src/erp_devops/service/rights/exceptions/agent_rights_errors.py",
      "backend/devops/src/erp_devops/service/runs/__init__.py",
      "backend/devops/src/erp_devops/service/runs/agent_run_service.py",
      "backend/devops/src/erp_devops/service/runs/exceptions/__init__.py",
      "backend/devops/src/erp_devops/service/runs/exceptions/agent_run_errors.py",
      "backend/devops/src/erp_devops/service/wiring/__init__.py",
      "backend/devops/src/erp_devops/service/wiring/agent_services.py",
      "backend/devops/src/erp_devops/storage/audit/__init__.py",
      "backend/devops/src/erp_devops/storage/audit/audit.py",
      "backend/devops/src/erp_devops/storage/audit/exceptions/__init__.py",
      "backend/devops/src/erp_devops/storage/audit/exceptions/audit_storage_errors.py",
      "backend/devops/src/erp_devops/storage/rights/__init__.py",
      "backend/devops/src/erp_devops/storage/rights/agent_right_repository.py",
      "backend/devops/src/erp_devops/storage/rights/exceptions/__init__.py",
      "backend/devops/src/erp_devops/storage/rights/exceptions/agent_right_storage_errors.py",
      "backend/devops/src/erp_devops/storage/runs/__init__.py",
      "backend/devops/src/erp_devops/storage/runs/agent_run_repository.py",
      "backend/devops/src/erp_devops/storage/runs/exceptions/__init__.py",
      "backend/devops/src/erp_devops/storage/runs/exceptions/agent_run_storage_errors.py",
      "backend/devops/tests/api/v1/audit/conftest.py",
      "backend/devops/tests/api/v1/audit/test_audit_router.py",
      "backend/devops/tests/api/v1/devops_agent_rights/conftest.py",
      "backend/devops/tests/api/v1/devops_agent_rights/test_devops_agent_rights_router.py",
      "backend/devops/tests/api/v1/devops_agent_runs/conftest.py",
      "backend/devops/tests/api/v1/devops_agent_runs/helpers.py",
      "backend/devops/tests/api/v1/devops_agent_runs/test_devops_agent_run_router.py",
      "backend/devops/tests/service/access/conftest.py",
      "backend/devops/tests/service/access/test_access_guard.py",
      "backend/devops/tests/service/audit/conftest.py",
      "backend/devops/tests/service/audit/test_audit.py",
      "backend/devops/tests/service/audit/test_unsupported_operations.py",
      "backend/devops/tests/service/rights/conftest.py",
      "backend/devops/tests/service/rights/test_agent_rights_service.py",
      "backend/devops/tests/service/rights/test_unsupported_operations.py",
      "backend/devops/tests/service/runs/conftest.py",
      "backend/devops/tests/service/runs/helpers.py",
      "backend/devops/tests/service/runs/test_agent_run_service.py",
      "backend/devops/tests/service/runs/test_unsupported_operations.py",
      "backend/devops/tests/service/wiring/test_agent_services.py",
      "backend/devops/tests/storage/audit/test_audit.py",
      "backend/devops/tests/storage/audit/test_unsupported_operations.py",
      "backend/devops/tests/storage/rights/test_agent_right_repository.py",
      "backend/devops/tests/storage/rights/test_unsupported_operations.py",
      "backend/devops/tests/storage/runs/test_agent_run_repository.py",
      "backend/devops/tests/storage/runs/test_unsupported_operations.py",
      "backend/devops/src/erp_devops/api/app_factory.py",
      "backend/devops/src/erp_devops/api/app_lifespan.py",
      "backend/devops/src/erp_devops/api/dependencies.py",
      "backend/devops/tests/api/test_app_factory.py",
      "backend/devops/tests/api/test_app_lifespan.py",
      "backend/devops/tests/api/test_dependencies.py",
      "backend/devops/tests/api/openapi_before.json"
    ],
    "brief": "Fix the blocking finding of review round 1 of ticket T1.12 (docs/tickets/T1.12/TICKET.md, docs/tickets/T1.12/REVIEW.md), a plan change approved by the person on 2026-12-01. Convert the runs, rights and audit layers of backend/devops to the service and repository layers of D576/D578 (docs/technical/architecture/service-and-repository-layers.md, AGENT.md 'Layout'), exactly as devops does since T1.40: each repository subclasses erp_devops.entities BaseRepository and each service BaseService, every operation is async, operations a model does not offer raise self._unsupported(...); AccessGuard's decisions move into the services that need them (no collaborator class injected from api); the services are built in AppFactory/AppLifespan, stored on app.state, and reached through get_<x> providers in api/dependencies.py in the existing style; the three routers become module-level `router = APIRouter(...)` modules with decorated async endpoints (AGENT.md 'File shape'), included by AppFactory.build(); remove service/wiring/agent_services.py and its test once nothing uses it, and remove access_guard.py if its logic moved (no redundancy); api never imports storage. The tests were already rewritten to this shape by the review fixer (backend/devops/tests/service/*, tests/storage/*, tests/api/v1/*): make them pass, adjusting them only where they contradict the base classes. Restore the full check of the endpoint test that requires every endpoint to be a coroutine function (do not exclude the agent routes), and regenerate tests/api/openapi_before.json from AppFactory(DevopsConfig()).build().openapi() with sorted keys and a two-space indent. Remove devops from nothing in tests/conventions (ENTITY_LAYERS_PENDING stays as it is; T1.44 handles it). Specifications: UC-F25-17, BR-F25-11, D576, D578.",
    "done_when": "`uv run --package devops pytest backend/devops/tests -n 2` passes; `uv run ruff check backend/devops`, `uv run ruff format --check` on the changed files and `uv run mypy backend/devops/src` pass; `uv run pytest tests/conventions -n 2` passes; no service or repository of runs, rights or audit lacks BaseService/BaseRepository; `grep -rn 'AgentServices\\|AccessGuard' backend/devops/src` prints nothing unless still used.",
    "wave": 11
  },
  {
    "id": "K28",
    "title": "Devops and backend READMEs after the BaseService conversion",
    "agent": "doc-writer",
    "depends_on": [
      "K27"
    ],
    "files": [
      "backend/devops/README.md",
      "backend/devops/.graphify/graph.svg",
      "backend/devops/.graphify/GRAPH_REPORT.md",
      "backend/README.md",
      "backend/.graphify/graph.svg",
      "backend/.graphify/GRAPH_REPORT.md"
    ],
    "brief": "Update the READMEs that ticket T1.12 (docs/tickets/T1.12/TICKET.md) touches after K27's conversion, with the `readme` skill (.claude/skills/readme/, TKT-29): describe the runs, rights and audit services and repositories as built (BaseService/BaseRepository, app.state providers, module routers under api/v1/), drop any mention of AgentServices or AccessGuard that no longer exist, and redraw the graphs with `python3 .claude/scripts/docs/readmes.py graph --folder backend/devops` and `--folder backend`. Nothing invented (TKT-8).",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/devops` and `python3 .claude/scripts/docs/readmes.py check --folder backend` print nothing.",
    "wave": 12
  },
  {
    "id": "K29",
    "title": "Complete the move of runs and rights to their entity folders (review round 1 fix)",
    "agent": "implementer",
    "depends_on": [
      "K05",
      "K06",
      "K07",
      "K27",
      "K28"
    ],
    "wave": 13,
    "files": [
      "backend/.graphify/GRAPH_REPORT.md",
      "backend/.graphify/graph.svg",
      "backend/devops/.graphify/GRAPH_REPORT.md",
      "backend/devops/.graphify/graph.svg",
      "backend/devops/README.md",
      "backend/devops/src/erp_devops/api/app_factory.py",
      "backend/devops/src/erp_devops/api/dependencies.py",
      "backend/devops/src/erp_devops/api/v1/devops_agent_rights/devops_agent_rights_router.py",
      "backend/devops/src/erp_devops/api/v1/devops_agent_runs/devops_agent_run_router.py",
      "backend/devops/src/erp_devops/service/devops_agent_rights/__init__.py",
      "backend/devops/src/erp_devops/service/devops_agent_rights/devops_agent_rights.py",
      "backend/devops/src/erp_devops/service/devops_agent_rights/exceptions/__init__.py",
      "backend/devops/src/erp_devops/service/devops_agent_rights/exceptions/devops_agent_rights_errors.py",
      "backend/devops/src/erp_devops/service/devops_agent_run/__init__.py",
      "backend/devops/src/erp_devops/service/devops_agent_run/devops_agent_run.py",
      "backend/devops/src/erp_devops/service/devops_agent_run/exceptions/__init__.py",
      "backend/devops/src/erp_devops/service/devops_agent_run/exceptions/devops_agent_run_errors.py",
      "backend/devops/src/erp_devops/service/audit/audit.py",
      "backend/devops/src/erp_devops/service/rights/__init__.py",
      "backend/devops/src/erp_devops/service/rights/agent_rights_service.py",
      "backend/devops/src/erp_devops/service/rights/exceptions/__init__.py",
      "backend/devops/src/erp_devops/service/rights/exceptions/agent_rights_errors.py",
      "backend/devops/src/erp_devops/service/runs/__init__.py",
      "backend/devops/src/erp_devops/service/runs/agent_run_service.py",
      "backend/devops/src/erp_devops/service/runs/exceptions/__init__.py",
      "backend/devops/src/erp_devops/service/runs/exceptions/agent_run_errors.py",
      "backend/devops/src/erp_devops/storage/devops_agent_right/__init__.py",
      "backend/devops/src/erp_devops/storage/devops_agent_right/devops_agent_right.py",
      "backend/devops/src/erp_devops/storage/devops_agent_right/exceptions/__init__.py",
      "backend/devops/src/erp_devops/storage/devops_agent_right/exceptions/devops_agent_right_storage_errors.py",
      "backend/devops/src/erp_devops/storage/devops_agent_run/__init__.py",
      "backend/devops/src/erp_devops/storage/devops_agent_run/devops_agent_run.py",
      "backend/devops/src/erp_devops/storage/devops_agent_run/exceptions/__init__.py",
      "backend/devops/src/erp_devops/storage/devops_agent_run/exceptions/devops_agent_run_storage_errors.py",
      "backend/devops/src/erp_devops/storage/audit/audit.py",
      "backend/devops/src/erp_devops/storage/exceptions/__init__.py",
      "backend/devops/src/erp_devops/storage/json_lines/exceptions/json_lines_file_errors.py",
      "backend/devops/src/erp_devops/storage/files/__init__.py",
      "backend/devops/src/erp_devops/storage/files/exceptions/__init__.py",
      "backend/devops/src/erp_devops/storage/files/exceptions/json_lines_file_errors.py",
      "backend/devops/src/erp_devops/storage/files/json_lines_file.py",
      "backend/devops/src/erp_devops/storage/rights/__init__.py",
      "backend/devops/src/erp_devops/storage/rights/agent_right_repository.py",
      "backend/devops/src/erp_devops/storage/rights/exceptions/__init__.py",
      "backend/devops/src/erp_devops/storage/rights/exceptions/agent_right_storage_errors.py",
      "backend/devops/src/erp_devops/storage/runs/__init__.py",
      "backend/devops/src/erp_devops/storage/runs/agent_run_repository.py",
      "backend/devops/src/erp_devops/storage/runs/exceptions/__init__.py",
      "backend/devops/src/erp_devops/storage/runs/exceptions/agent_run_storage_errors.py",
      "backend/devops/tests/service/devops_agent_rights/conftest.py",
      "backend/devops/tests/service/devops_agent_rights/test_devops_agent_rights.py",
      "backend/devops/tests/service/devops_agent_rights/test_unsupported_operations.py",
      "backend/devops/tests/service/devops_agent_run/conftest.py",
      "backend/devops/tests/service/devops_agent_run/helpers.py",
      "backend/devops/tests/service/devops_agent_run/test_devops_agent_run.py",
      "backend/devops/tests/service/devops_agent_run/test_unsupported_operations.py",
      "backend/devops/tests/service/audit/conftest.py",
      "backend/devops/tests/service/rights/conftest.py",
      "backend/devops/tests/service/rights/test_agent_rights_service.py",
      "backend/devops/tests/service/rights/test_unsupported_operations.py",
      "backend/devops/tests/service/runs/conftest.py",
      "backend/devops/tests/service/runs/helpers.py",
      "backend/devops/tests/service/runs/test_agent_run_service.py",
      "backend/devops/tests/service/runs/test_unsupported_operations.py",
      "backend/devops/tests/storage/devops_agent_right/test_devops_agent_right.py",
      "backend/devops/tests/storage/devops_agent_right/test_unsupported_operations.py",
      "backend/devops/tests/storage/devops_agent_run/test_devops_agent_run.py",
      "backend/devops/tests/storage/devops_agent_run/test_unsupported_operations.py",
      "backend/devops/tests/storage/audit/test_audit.py",
      "backend/devops/tests/storage/audit/test_unsupported_operations.py",
      "backend/devops/tests/storage/files/test_json_lines_file.py",
      "backend/devops/tests/storage/rights/test_agent_right_repository.py",
      "backend/devops/tests/storage/rights/test_unsupported_operations.py",
      "backend/devops/tests/storage/runs/test_agent_run_repository.py",
      "backend/devops/tests/storage/runs/test_unsupported_operations.py"
    ],
    "brief": "Ticket T1.12 (docs/tickets/T1.12/TICKET.md), plan change approved by the person on 2026-12-01. The review fixer of round 1 moved the runs and rights layers into their entity folders (service/agent_run/, service/agent_rights/, storage/agent_run/, storage/agent_right/, storage/exceptions/json_lines_file_errors.py) and edited their importers, but integration applied only the edits to existing files and dropped the renames and new files, so the tree is broken (imports of the moved modules fail, mypy, README links, stale graph). Its complete hand-off is saved in .git/erp/T1.12/applied/037-FIX-K27_K25_K26_K28_K09_K19.patch (with its .json listing every file). Make the main checkout match that patch: apply the renames and additions it holds that are missing (git apply the missing hunks, or recreate the files from the patch), remove the old files it renamed away, and leave no second copy of any module (no redundancy). Then make the whole devops package pass: imports resolve, `uv run --package devops pytest backend/devops/tests -n 2`, `uv run mypy backend/devops/src`, `uv run ruff check backend/devops`, `uv run pytest tests/conventions -n 2`, and redraw the graphs with `python3 .claude/scripts/docs/readmes.py graph --folder backend/devops` and `--folder backend` so the README links resolve and `readmes.py check` prints nothing. Change no behaviour beyond the patch.",
    "done_when": "`uv run --package devops pytest backend/devops/tests -n 2`, `uv run mypy backend/devops/src`, `uv run ruff check backend/devops` and `uv run pytest tests/conventions -n 2` pass; `python3 .claude/scripts/docs/readmes.py check --folder backend/devops` and `--folder backend` print nothing; `ls backend/devops/src/erp_devops/service/runs backend/devops/src/erp_devops/service/rights backend/devops/src/erp_devops/storage/runs backend/devops/src/erp_devops/storage/rights` fails (old folders gone)."
  },
  {
    "id": "K30",
    "title": "One JSON-lines repository base and one auditing service base, lost tests restored (no redundancy before the push)",
    "agent": "implementer",
    "depends_on": [
      "K05",
      "K06",
      "K07",
      "K29"
    ],
    "wave": 14,
    "files": [
      "backend/devops/src/erp_devops/storage/json_lines/__init__.py",
      "backend/devops/src/erp_devops/storage/json_lines/json_lines.py",
      "backend/devops/src/erp_devops/storage/devops_agent_run/devops_agent_run.py",
      "backend/devops/src/erp_devops/storage/devops_agent_right/devops_agent_right.py",
      "backend/devops/src/erp_devops/storage/audit/audit.py",
      "backend/devops/src/erp_devops/storage/exceptions/__init__.py",
      "backend/devops/src/erp_devops/storage/json_lines/exceptions/json_lines_file_errors.py",
      "backend/devops/src/erp_devops/entities/services/auditing.py",
      "backend/devops/src/erp_devops/service/audit/__init__.py",
      "backend/devops/src/erp_devops/service/devops_agent_run/devops_agent_run.py",
      "backend/devops/src/erp_devops/service/devops_agent_rights/devops_agent_rights.py",
      "backend/devops/tests/storage/json_lines/test_json_lines.py",
      "backend/devops/tests/storage/devops_agent_run/test_devops_agent_run.py",
      "backend/devops/tests/storage/devops_agent_right/test_devops_agent_right.py",
      "backend/devops/tests/storage/audit/test_audit.py",
      "backend/devops/tests/entities/services/test_auditing.py",
      "backend/devops/README.md",
      "backend/devops/.graphify/GRAPH_REPORT.md",
      "backend/devops/.graphify/graph.svg",
      "backend/.graphify/GRAPH_REPORT.md",
      "backend/.graphify/graph.svg",
      "backend/README.md",
      "backend/devops/tests/support/audit/sample_auditing.py",
      "backend/devops/tests/support/json_lines/sample_json_lines.py"
    ],
    "brief": "Ticket T1.12 (docs/tickets/T1.12/TICKET.md), plan change approved by the person on 2026-12-01: no redundancy before the push. Today the private helpers `_append` and `_read_lines` (append one JSON line, read every line, UTF-8, refusing a line break, raising SEJsonLinesFileUnwritableError / SEJsonLinesFileUnreadableError and logging only `type(error).__name__`) are copied word for word into AgentRunRepository (storage/agent_run/agent_run_repository.py), AgentRightRepository (storage/agent_right/agent_right_repository.py) and AuditRepository (storage/audit/audit_repository.py), and the private `_record` helper (build one AuditEntry with `uuid4().hex` and `datetime.now(UTC)`, then `await self.audit.create(entry)`) is copied into AgentRunService and AgentRightsService. 1) Create one generic base `JsonLinesRepository` in backend/devops/src/erp_devops/storage/json_lines/json_lines.py, subclassing erp_devops' `BaseRepository` with the same five type parameters, holding `path: Path` and the logger (last constructor argument, `logger: Optional[Logger] = None`, AGENT.md 'Logging'), and the single copy of `_append` and `_read_lines`; the three repositories subclass it and keep only their own parsing and CRUD methods. 2) Create one base `AuditingService` in backend/devops/src/erp_devops/entities/services/auditing.py, subclassing erp_devops' `BaseService` with the same five type parameters, holding the `audit: AuditRepository` attribute and the single copy of `_record`; AgentRunService and AgentRightsService subclass it. Neither service imports the other. Update the Notes that said the helper is repeated on purpose. 3) Restore the tests the review listed as lost in the merge: a line holding a line break is refused, the subclasses of the SEJsonLinesFileError family, and the file-error paths (unreadable and unwritable file) of the rights and audit repositories; test the base once in tests/storage/json_lines/test_json_lines_repository.py and the auditing base in tests/service/audit/test_auditing_service.py. 4) In backend/devops/README.md keep a single `storage/exceptions/` entry in the tree, describe the two bases, and redraw the graphs with `python3 .claude/scripts/docs/readmes.py graph --folder backend/devops` and `--folder backend`. 5) Remove the old folders that hold only `__pycache__` under backend/devops/src/erp_devops and backend/devops/tests (service/rights, service/runs, service/access, service/wiring, storage/rights, storage/runs, storage/files and the like). Change no behaviour: same messages, same log lines, same exceptions. Follow AGENT.md (one class per file, at most five Python files per folder, sync methods before async ones in each banner section, Google docstrings, no `|` unions).",
    "done_when": "`grep -c 'def _append\\|def _read_lines' backend/devops/src/erp_devops/storage/*/*.py` counts 2 in total, both in storage/json_lines/json_lines_repository.py; `grep -rn 'def _record' backend/devops/src/erp_devops/service` lists only service/audit/auditing_service.py; `uv run --package devops pytest backend/devops/tests -n 2`, `uv run mypy backend/devops/src`, `uv run ruff check backend/devops` and `uv run pytest tests/conventions -n 2` pass; `python3 .claude/scripts/docs/readmes.py check --folder backend/devops` and `--folder backend` print nothing."
  },
  {
    "id": "K31",
    "title": "AuditService on the AuditingService base: no third copy of the audit entry builder (review follow-up, no redundancy before the push)",
    "agent": "implementer",
    "depends_on": [
      "K06",
      "K30"
    ],
    "wave": 15,
    "files": [
      "backend/devops/src/erp_devops/service/audit/audit.py",
      "backend/devops/tests/service/audit/test_audit.py",
      "backend/devops/tests/service/audit/conftest.py",
      "backend/devops/tests/service/audit/test_unsupported_operations.py",
      "backend/devops/README.md",
      "backend/devops/.graphify/GRAPH_REPORT.md",
      "backend/devops/.graphify/graph.svg",
      "backend/.graphify/GRAPH_REPORT.md",
      "backend/.graphify/graph.svg"
    ],
    "brief": "Ticket T1.12 (docs/tickets/T1.12/TICKET.md), plan change under the person's decision of 2026-12-01 (factor the copied helpers before the push): the review of K30 found a third copy of the audit entry builder. `AuditService.record` in backend/devops/src/erp_devops/service/audit/audit.py repeats the body of `AuditingService._record` (service/audit/auditing_service.py): build one AuditEntry with `uuid4().hex` and `datetime.now(UTC)`, then create it in the AuditRepository. Make `AuditService` subclass `AuditingService[AuditEntry, str, NoPayload, NoPayload, AuditQuery]` instead of `BaseService`, pass its AuditRepository (the given one, or by default one on `Path(store.audit_path)`) and the logger to the base constructor, so that the service holds the repository once, as `audit`; keep `store`. `record` keeps its public signature, its docstring and its two log lines (INFO for the entry, WARNING when refused) but builds and stores the entry only through `self._record(...)`. Keep the constructor signature `AuditService(store, repository=None, logger=None)` so that api/app_factory.py and the conftest files of tests/service/agent_run and tests/service/agent_rights need no change. Update tests/service/audit (and its conftest) only where they read the old `repository` attribute; add no new behaviour. Update the devops README where it describes AuditService, and redraw the graphs with `python3 .claude/scripts/docs/readmes.py graph --folder backend/devops` and `--folder backend`. Follow AGENT.md (Google docstrings with Attributes and Notes, the logger as last constructor argument, sync methods before async ones, no `|` unions).",
    "done_when": "`grep -rn 'uuid4().hex' backend/devops/src/erp_devops/service` lists only service/audit/auditing_service.py; `grep -n 'class AuditService' backend/devops/src/erp_devops/service/audit/audit.py` shows the AuditingService base; `uv run --package devops pytest backend/devops/tests -n 2`, `uv run mypy backend/devops/src`, `uv run ruff check backend/devops` and `uv run pytest tests/conventions -n 2` pass; `python3 .claude/scripts/docs/readmes.py check --folder backend/devops` and `--folder backend` print nothing."
  }
]
```

</details>
