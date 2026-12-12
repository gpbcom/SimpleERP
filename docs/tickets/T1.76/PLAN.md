# T1.76: Only five operations in a repository, plan

**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [D602](../../specs/06-decisions/technical/d602-repositories-have-five-operations-only.md)
- [D578](../../specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md)
- [the service and repository layers](../../technical/architecture/service-and-repository-layers.md)
- [the conventions](../../technical/architecture/conventions.md)
- [📜 D581: A service package holds only its layers and `utils/`](../../specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md)
- [🏗️ Repository layout](../../technical/architecture/repository-layout.md)
<!-- /ticket:specs -->

## Summary

T1.76 applies D602. Every repository ends up with only `create`, `read`, `update`, `delete` and `list`, and its options are typed by `TypedDict`s in `internals/`. The plan has 47 tasks.

Wave 1 (21 test-writer tasks and 1 config task):
- K01 to K03, conventions: a new `RepositoryOptionScanner` with the four D602 rules, its fixtures, a real-tree test and a mypy test that refuses a missing, a wrong and an unknown option. Overload stubs are left out of the log and docstring scanners, and the `internals/` folders are accepted by the entity-folder scanners.
- K04 and K05, the two repository bases (devops and erp_entities).
- K06 to K13, one task per devops repository that gains options: agent, copy, vulnerability case, audit, request, status, vote, budget.
- K14 and K15, metering and country packs.
- K16 to K20, the service tests that call repositories.
- K21, the performance tests.
- K22, the erp-entities dependency of metering and country-rules, with `uv.lock`.

Then come 22 implementer tasks:
- The two bases, then the repositories that only change their `read`/`list` signatures (four in devops, two in platform).
- One task per repository with options. The request folder's three enums come first, in their own task, because the request, status and vote repositories all need that one `enums.py`.
- Metering and country packs, storage then service.
- Five devops service tasks that only change their calls to the repositories.

Three doc-writer tasks close the plan: `AGENT.md` with the three architecture pages, the devops README, and the READMEs of the shared libraries and platform.

Each test-writer task has the same pinned interface text as its implementer(s): modules, enums, `TypedDict` keys, `@overload` signatures and the mapping from each old named method to its new call.

The relayed request "Plan T1.76 in parallel" asks for nothing beyond this planning task.

## Assumptions

- OutboxStore and RequestContextStore are not repositories and keep their methods, as D602 assumes.
- The roadmap row names no use case, business rule, entity or flow, so the criteria cite D602 and D578 only.
- The roadmap folder backend/shared/country-rules is taken as the home of CountryPackRepository.
- The epic E1.10 row has no own anchor, so it is linked to the epics table (#epics).
- T1.57, T1.76's prerequisite, still holds most of the files this plan changes: the devops repositories and their tests, `AGENT.md`, the architecture pages, `tests/conventions/helpers.py`, `metering_server.py`, `uv.lock`, the devops and platform READMEs. TICKET.md and D602 say T1.76 starts only after T1.57 is merged, so the start rule releases those files first. The plan gives them to T1.76's tasks and to no other open ticket.
- The planner facts give no interface for T1.57 (not committed yet). The plan is built on the `feature/tickets` working tree, which already holds T1.57's changes. The repository classes, generic arguments and named methods are taken from there.
- Each storage folder's enum is named `<Entity>Record` (`AgentRecord`, `CopyRecord`, `VulnerabilityCaseRecord`, `AuditRecord`, `BudgetRecord`). The request folder's single `enums.py` holds `RequestRecord`, `RequestStatusRecord` and `RequestVoteRecord`. D602 names only `AgentRecord`.
- An option that carries a `ListingQuery` is named `listing`. In `list`, an option named `query` would clash with the positional `query` parameter. The audit count's `AuditQuery` keeps the name `query`, since `read` has no `query` parameter.
- D602 makes the key of `read` and the query of `list` optional but does not say what `None` means. The conservative choice: with no key or query and no `record`, `read` returns `None` and `list` returns `[]`, running no statement. Where the key type is `None` or the query type is `NoPayload`, `None` keeps its former meaning.
- `MeteringServerRepository`: its record type is `Union[BudgetCheck, Reservation, Settlement]`. `read` takes the paid call as a typed `paid_call` option; without it, `read` returns `None` and sends no request. `update` takes the reservation id as its key. The private `_unsupported(message, error)` is renamed `_failure`, so the base's `_unsupported(operation)` is kept.
- `CountryPackRepository.read(None)` raises `SECountryPackNotFoundError`, like an invalid country. Its four other operations are unsupported. `CountryRules.value` becomes `async` because the read is async; it keeps its name and arguments. Only the library's own tests call it.
- Only classes named `*Repository` in a `storage/` folder, and `BaseRepository`, are repositories. `OutboxStore` and `RequestContextStore` (as D602 assumes) and `UsageEventWriter` keep their methods.
- The D602 conventions tests scan only `src/` folders. Test helpers may import an options `TypedDict` from `internals/`.
- Acceptance criterion 2 (mypy refuses a missing, a wrong or an unknown option) is shown by one test: `tests/conventions/repository_options/test_option_typing.py` runs mypy on calls of `DevOpsAgentRepository.list(record=AgentRecord.RIGHT, ...)`.
- The two shared libraries take the `erp_entities` base (D602), so `erp-entities` becomes a dependency of `erp-metering` and `erp-country-rules`, and `uv.lock` changes, owned by one task (K22).
- Each options `TypedDict` gets a test of its totality, keys and types (`test_read.py` or `test_list.py`), mirroring its source file. Each `internals/enums.py` gets its `test_enums.py`.
- No Compose change: no `Dockerfile`, chart or configuration changes. The repositories' behaviour, SQL statements and HTTP contract stay the same (D602), so the Compose profiles run as before.
- The relayed user request 'Plan T1.76 in parallel' was addressed to the coordinator. It asks for nothing beyond this planning task, so nothing was changed for it.

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K06](#k06), [K07](#k07), [K08](#k08), [K09](#k09), [K10](#k10), [K11](#k11), [K12](#k12), [K13](#k13), [K14](#k14), [K15](#k15), [K16](#k16), [K17](#k17), [K18](#k18), [K19](#k19), [K20](#k20), [K21](#k21) | 8 of 21 |
| 2 | [K22](#k22), [K23](#k23), [K24](#k24), [K31](#k31) | 4 of 4 |
| 3 | [K25](#k25), [K26](#k26), [K27](#k27), [K28](#k28), [K29](#k29), [K30](#k30), [K32](#k32), [K33](#k33), [K34](#k34), [K35](#k35), [K36](#k36), [K38](#k38) | 8 of 12 |
| 4 | [K37](#k37), [K39](#k39), [K40](#k40), [K41](#k41), [K42](#k42), [K43](#k43), [K44](#k44) | 7 of 7 |
| 5 | [K45](#k45), [K46](#k46), [K47](#k47) | 3 of 3 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Conventions tests of D602: five operations, typed options, internals | 🧪 test-writer | none | [K45](#k45) |
| 1 | [K02](#k02) Conventions: overload stubs left out of the log and docstring tests | 🧪 test-writer | none | [K45](#k45) |
| 1 | [K03](#k03) Conventions: the internals/ folders of D602 accepted by the folder rules | 🧪 test-writer | none | [K45](#k45) |
| 1 | [K04](#k04) Tests of the devops repository base with options | 🧪 test-writer | none | [K23](#k23), [K25](#k25) |
| 1 | [K05](#k05) Tests of the erp_entities repository base with options | 🧪 test-writer | none | [K24](#k24), [K26](#k26) |
| 1 | [K06](#k06) Tests of DevOpsAgentRepository with typed options | 🧪 test-writer | none | [K27](#k27) |
| 1 | [K07](#k07) Tests of CopyRepository with typed options | 🧪 test-writer | none | [K28](#k28) |
| 1 | [K08](#k08) Tests of VulnerabilityCaseRepository with typed options | 🧪 test-writer | none | [K29](#k29) |
| 1 | [K09](#k09) Tests of AuditRepository with typed options | 🧪 test-writer | none | [K30](#k30) |
| 1 | [K10](#k10) Tests of RequestRepository and the request folder's enums | 🧪 test-writer | none | [K31](#k31), [K32](#k32) |
| 1 | [K11](#k11) Tests of RequestStatusRepository with typed options | 🧪 test-writer | none | [K33](#k33) |
| 1 | [K12](#k12) Tests of RequestVoteRepository with typed options | 🧪 test-writer | none | [K34](#k34) |
| 1 | [K13](#k13) Tests of BudgetRepository with typed options | 🧪 test-writer | none | [K35](#k35) |
| 1 | [K14](#k14) Tests of MeteringServerRepository on the erp_entities base | 🧪 test-writer | none | [K22](#k22), [K36](#k36), [K37](#k37) |
| 1 | [K15](#k15) Tests of CountryPackRepository.read, now async, and of CountryRules | 🧪 test-writer | none | [K22](#k22), [K38](#k38), [K39](#k39) |
| 1 | [K16](#k16) Service tests of agents, costs and audit calling the repositories' new form | 🧪 test-writer | none | [K40](#k40) |
| 1 | [K17](#k17) Service and MCP tests of copies calling the repository's new form | 🧪 test-writer | none | [K41](#k41) |
| 1 | [K18](#k18) Service tests of vulnerability cases calling the repository's new form | 🧪 test-writer | none | [K42](#k42) |
| 1 | [K19](#k19) Service tests of requests, statuses and votes calling the repositories' new form | 🧪 test-writer | none | [K43](#k43) |
| 1 | [K20](#k20) Service tests of budgets calling the repository's new form | 🧪 test-writer | none | [K44](#k44) |
| 1 | [K21](#k21) Performance tests calling the repositories' new form | 🧪 test-writer | none | none |
| 2 | [K22](#k22) erp-entities as a dependency of metering and country-rules | 🐍 implementer | [K14](#k14), [K15](#k15) | [K36](#k36), [K38](#k38) |
| 2 | [K23](#k23) The devops repository base takes typed options | 🐍 implementer | [K04](#k04) | [K25](#k25), [K27](#k27), [K28](#k28), [K29](#k29), [K30](#k30), [K32](#k32), [K33](#k33), [K34](#k34), [K35](#k35), [K45](#k45), [K46](#k46) |
| 2 | [K24](#k24) The erp_entities repository base takes typed options | 🐍 implementer | [K05](#k05) | [K26](#k26), [K36](#k36), [K38](#k38), [K45](#k45), [K47](#k47) |
| 2 | [K31](#k31) The enums of the request folder's internals | 🐍 implementer | [K10](#k10) | [K32](#k32), [K33](#k33), [K34](#k34), [K46](#k46) |
| 3 | [K25](#k25) The devops repositories without options follow their base | 🐍 implementer | [K04](#k04), [K23](#k23) | [K45](#k45), [K46](#k46) |
| 3 | [K26](#k26) The platform repositories follow their base | 🐍 implementer | [K05](#k05), [K24](#k24) | [K45](#k45), [K47](#k47) |
| 3 | [K27](#k27) DevOpsAgentRepository: its named methods become typed options | 🐍 implementer | [K06](#k06), [K23](#k23) | [K40](#k40), [K46](#k46) |
| 3 | [K28](#k28) CopyRepository: its named methods become typed options | 🐍 implementer | [K07](#k07), [K23](#k23) | [K41](#k41), [K46](#k46) |
| 3 | [K29](#k29) VulnerabilityCaseRepository: its named methods become typed options | 🐍 implementer | [K08](#k08), [K23](#k23) | [K42](#k42), [K46](#k46) |
| 3 | [K30](#k30) AuditRepository: its named methods become typed options | 🐍 implementer | [K09](#k09), [K23](#k23) | [K40](#k40), [K46](#k46) |
| 3 | [K32](#k32) RequestRepository: its named methods become typed options | 🐍 implementer | [K10](#k10), [K23](#k23), [K31](#k31) | [K42](#k42), [K43](#k43), [K46](#k46) |
| 3 | [K33](#k33) RequestStatusRepository: its 20 named methods become typed options | 🐍 implementer | [K11](#k11), [K23](#k23), [K31](#k31) | [K43](#k43), [K46](#k46) |
| 3 | [K34](#k34) RequestVoteRepository: its named methods become typed options | 🐍 implementer | [K12](#k12), [K23](#k23), [K31](#k31) | [K43](#k43), [K46](#k46) |
| 3 | [K35](#k35) BudgetRepository: its named methods become typed options | 🐍 implementer | [K13](#k13), [K23](#k23) | [K44](#k44), [K46](#k46) |
| 3 | [K36](#k36) MeteringServerRepository on the erp_entities base, with the five names | 🐍 implementer | [K14](#k14), [K22](#k22), [K24](#k24) | [K37](#k37), [K45](#k45), [K47](#k47) |
| 3 | [K38](#k38) CountryPackRepository on the erp_entities base, get becomes async read | 🐍 implementer | [K15](#k15), [K22](#k22), [K24](#k24) | [K39](#k39), [K45](#k45), [K47](#k47) |
| 4 | [K37](#k37) MeteringClient calls the repository's five operations | 🐍 implementer | [K14](#k14), [K36](#k36) | [K45](#k45), [K47](#k47) |
| 4 | [K39](#k39) CountryRules awaits the country pack read | 🐍 implementer | [K15](#k15), [K38](#k38) | [K45](#k45), [K47](#k47) |
| 4 | [K40](#k40) Agent, quality, cost and audit services call the repositories' new form | 🐍 implementer | [K16](#k16), [K27](#k27), [K30](#k30) | [K45](#k45), [K46](#k46) |
| 4 | [K41](#k41) Copy service and refresh job call the repository's new form | 🐍 implementer | [K17](#k17), [K28](#k28) | [K45](#k45), [K46](#k46) |
| 4 | [K42](#k42) GitHub services call the repositories' new form | 🐍 implementer | [K18](#k18), [K29](#k29), [K32](#k32) | [K45](#k45), [K46](#k46) |
| 4 | [K43](#k43) Request, status and vote services call the repositories' new form | 🐍 implementer | [K19](#k19), [K32](#k32), [K33](#k33), [K34](#k34) | [K45](#k45), [K46](#k46) |
| 4 | [K44](#k44) Budget service calls the repository's new form | 🐍 implementer | [K20](#k20), [K35](#k35) | [K45](#k45), [K46](#k46) |
| 5 | [K45](#k45) AGENT.md and the architecture pages state the five operations and their options | 📝 doc-writer | [K01](#k01), [K02](#k02), [K03](#k03), [K23](#k23), [K24](#k24), [K25](#k25), [K26](#k26), [K36](#k36), [K37](#k37), [K38](#k38), [K39](#k39), [K40](#k40), [K41](#k41), [K42](#k42), [K43](#k43), [K44](#k44) | none |
| 5 | [K46](#k46) The devops README and graph show the repositories' options | 📝 doc-writer | [K23](#k23), [K25](#k25), [K27](#k27), [K28](#k28), [K29](#k29), [K30](#k30), [K31](#k31), [K32](#k32), [K33](#k33), [K34](#k34), [K35](#k35), [K40](#k40), [K41](#k41), [K42](#k42), [K43](#k43), [K44](#k44) | none |
| 5 | [K47](#k47) READMEs and graphs of entities, metering, country-rules and platform | 📝 doc-writer | [K24](#k24), [K26](#k26), [K36](#k36), [K37](#k37), [K38](#k38), [K39](#k39) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Conventions tests of D602: five operations, typed options, internals"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Conventions: overload stubs left out of the log and docstring tests"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Conventions: the internals/ folders of D602 accepted by the folder rules"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>Tests of the devops repository base with options"]:::test_writer
    K05["K05 · 🧪 test-writer<br/>Tests of the erp_entities repository base with options"]:::test_writer
    K06["K06 · 🧪 test-writer<br/>Tests of DevOpsAgentRepository with typed options"]:::test_writer
    K07["K07 · 🧪 test-writer<br/>Tests of CopyRepository with typed options"]:::test_writer
    K08["K08 · 🧪 test-writer<br/>Tests of VulnerabilityCaseRepository with typed options"]:::test_writer
    K09["K09 · 🧪 test-writer<br/>Tests of AuditRepository with typed options"]:::test_writer
    K10["K10 · 🧪 test-writer<br/>Tests of RequestRepository and the request folder's enums"]:::test_writer
    K11["K11 · 🧪 test-writer<br/>Tests of RequestStatusRepository with typed options"]:::test_writer
    K12["K12 · 🧪 test-writer<br/>Tests of RequestVoteRepository with typed options"]:::test_writer
    K13["K13 · 🧪 test-writer<br/>Tests of BudgetRepository with typed options"]:::test_writer
    K14["K14 · 🧪 test-writer<br/>Tests of MeteringServerRepository on the erp_entities base"]:::test_writer
    K15["K15 · 🧪 test-writer<br/>Tests of CountryPackRepository.read, now async, and of CountryRules"]:::test_writer
    K16["K16 · 🧪 test-writer<br/>Service tests of agents, costs and audit calling the repositories' new form"]:::test_writer
    K17["K17 · 🧪 test-writer<br/>Service and MCP tests of copies calling the repository's new form"]:::test_writer
    K18["K18 · 🧪 test-writer<br/>Service tests of vulnerability cases calling the repository's new form"]:::test_writer
    K19["K19 · 🧪 test-writer<br/>Service tests of requests, statuses and votes calling the repositories' new form"]:::test_writer
    K20["K20 · 🧪 test-writer<br/>Service tests of budgets calling the repository's new form"]:::test_writer
    K21["K21 · 🧪 test-writer<br/>Performance tests calling the repositories' new form"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K22["K22 · 🐍 implementer<br/>erp-entities as a dependency of metering and country-rules"]:::implementer
    K23["K23 · 🐍 implementer<br/>The devops repository base takes typed options"]:::implementer
    K24["K24 · 🐍 implementer<br/>The erp_entities repository base takes typed options"]:::implementer
    K31["K31 · 🐍 implementer<br/>The enums of the request folder's internals"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K25["K25 · 🐍 implementer<br/>The devops repositories without options follow their base"]:::implementer
    K26["K26 · 🐍 implementer<br/>The platform repositories follow their base"]:::implementer
    K27["K27 · 🐍 implementer<br/>DevOpsAgentRepository: its named methods become typed options"]:::implementer
    K28["K28 · 🐍 implementer<br/>CopyRepository: its named methods become typed options"]:::implementer
    K29["K29 · 🐍 implementer<br/>VulnerabilityCaseRepository: its named methods become typed options"]:::implementer
    K30["K30 · 🐍 implementer<br/>AuditRepository: its named methods become typed options"]:::implementer
    K32["K32 · 🐍 implementer<br/>RequestRepository: its named methods become typed options"]:::implementer
    K33["K33 · 🐍 implementer<br/>RequestStatusRepository: its 20 named methods become typed options"]:::implementer
    K34["K34 · 🐍 implementer<br/>RequestVoteRepository: its named methods become typed options"]:::implementer
    K35["K35 · 🐍 implementer<br/>BudgetRepository: its named methods become typed options"]:::implementer
    K36["K36 · 🐍 implementer<br/>MeteringServerRepository on the erp_entities base, with the five names"]:::implementer
    K38["K38 · 🐍 implementer<br/>CountryPackRepository on the erp_entities base, get becomes async read"]:::implementer
  end
  subgraph W4["Wave 4"]
    direction TB
    K37["K37 · 🐍 implementer<br/>MeteringClient calls the repository's five operations"]:::implementer
    K39["K39 · 🐍 implementer<br/>CountryRules awaits the country pack read"]:::implementer
    K40["K40 · 🐍 implementer<br/>Agent, quality, cost and audit services call the repositories' new form"]:::implementer
    K41["K41 · 🐍 implementer<br/>Copy service and refresh job call the repository's new form"]:::implementer
    K42["K42 · 🐍 implementer<br/>GitHub services call the repositories' new form"]:::implementer
    K43["K43 · 🐍 implementer<br/>Request, status and vote services call the repositories' new form"]:::implementer
    K44["K44 · 🐍 implementer<br/>Budget service calls the repository's new form"]:::implementer
  end
  subgraph W5["Wave 5"]
    direction TB
    K45["K45 · 📝 doc-writer<br/>AGENT.md and the architecture pages state the five operations and their options"]:::doc_writer
    K46["K46 · 📝 doc-writer<br/>The devops README and graph show the repositories' options"]:::doc_writer
    K47["K47 · 📝 doc-writer<br/>READMEs and graphs of entities, metering, country-rules and platform"]:::doc_writer
  end
  K14 --> K22
  K15 --> K22
  K04 --> K23
  K05 --> K24
  K10 --> K31
  K04 --> K25
  K23 --> K25
  K05 --> K26
  K24 --> K26
  K06 --> K27
  K23 --> K27
  K07 --> K28
  K23 --> K28
  K08 --> K29
  K23 --> K29
  K09 --> K30
  K23 --> K30
  K10 --> K32
  K23 --> K32
  K31 --> K32
  K11 --> K33
  K23 --> K33
  K31 --> K33
  K12 --> K34
  K23 --> K34
  K31 --> K34
  K13 --> K35
  K23 --> K35
  K14 --> K36
  K22 --> K36
  K24 --> K36
  K15 --> K38
  K22 --> K38
  K24 --> K38
  K14 --> K37
  K36 --> K37
  K15 --> K39
  K38 --> K39
  K16 --> K40
  K27 --> K40
  K30 --> K40
  K17 --> K41
  K28 --> K41
  K18 --> K42
  K29 --> K42
  K32 --> K42
  K19 --> K43
  K32 --> K43
  K33 --> K43
  K34 --> K43
  K20 --> K44
  K35 --> K44
  K01 --> K45
  K02 --> K45
  K03 --> K45
  K23 --> K45
  K24 --> K45
  K25 --> K45
  K26 --> K45
  K36 --> K45
  K37 --> K45
  K38 --> K45
  K39 --> K45
  K40 --> K45
  K41 --> K45
  K42 --> K45
  K43 --> K45
  K44 --> K45
  K23 --> K46
  K25 --> K46
  K27 --> K46
  K28 --> K46
  K29 --> K46
  K30 --> K46
  K31 --> K46
  K32 --> K46
  K33 --> K46
  K34 --> K46
  K35 --> K46
  K40 --> K46
  K41 --> K46
  K42 --> K46
  K43 --> K46
  K44 --> K46
  K24 --> K47
  K26 --> K47
  K36 --> K47
  K37 --> K47
  K38 --> K47
  K39 --> K47
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Conventions tests of D602: five operations, typed options, internals

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K45](#k45) |

**Files** (only this task may change them in its wave):

- `tests/conventions/repository_options/repository_option_scanner.py`
- `tests/conventions/repository_options/test_repository_option_scanner.py`
- `tests/conventions/repository_options/test_repository_options.py`
- `tests/conventions/repository_options/test_option_typing.py`

**Done when:** `uv run --all-packages pytest --collect-only -q tests/conventions/repository_options` loads the four files, and `uv run pytest tests/conventions/repository_options/test_repository_option_scanner.py -n 2` passes. `test_repository_options.py` and `test_option_typing.py` pass once K23 to K39 have landed.

**Brief:**

Write the conventions tests that D602 asks for (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md, section Consequences), in a new folder `tests/conventions/repository_options/` (`tests/conventions/` already has five files). Follow the shape of `tests/conventions/entities/operations/entity_operation_scanner.py`: a scanner class that reads a tree with `ast`, and offenders returned as sorted `path:line reason` texts. Also follow the rules in docs/technical/architecture/conventions.md and docs/technical/architecture/service-and-repository-layers.md.

1. `repository_option_scanner.py`: `RepositoryOptionScanner`, as pinned in the interface.
2. `test_repository_option_scanner.py`: `TestRepositoryOptionScanner`. For each rule, one fixture tree in `tmp_path` that the rule reports and one compliant tree that passes. Acceptance criterion 3 of TICKET.md asks for this.
3. `test_repository_options.py`: `TestRepositoryOptions`, with one test per rule on the real repository root, each asserting an empty list. These tests fail until the repository tasks land, which is expected.
4. `test_option_typing.py`: `TestOptionTyping`, for acceptance criterion 2. Run mypy with `mypy.api.run` and the root `pyproject.toml` configuration on a snippet in `tmp_path` that calls `DevOpsAgentRepository.list`. Assert that the accepted call gets no error, and that the call with a missing option, the call with a wrong type and the call with an unknown option each get an error on their line.

Give every test a docstring starting with `Check that`. Do not use `unittest.mock`. The scanner reads only the `src/` folders that `tests.conventions.helpers.source_folders` lists.

Interface (the tests and the code meet on it): Module tests/conventions/repository_options/repository_option_scanner.py:
class RepositoryOptionScanner:
  OPERATIONS: ClassVar[Tuple[str, ...]] = ('create', 'read', 'update', 'delete', 'list')
  POSITIONAL: ClassVar[Dict[str, Tuple[str, ...]]] = {'create': ('payload',), 'read': ('key',), 'update': ('key', 'change'), 'delete': ('key',), 'list': ('query',)}
  INTERNALS: ClassVar[str] = 'internals'
  ENUMS: ClassVar[str] = 'enums'
  STORAGE_LAYER: ClassVar[str] = 'storage'
  REPOSITORY_BASE: ClassVar[str] = 'BaseRepository'
  def __init__(self, root: Path) -> None
  def extra_public_methods(self) -> List[str]: each method (sync, async or property) of a repository class whose name does not start with '_' and is not in OPERATIONS.
  def untyped_options(self) -> List[str]: in a repository class, each operation definition (overload stubs included) that has *args; a **kwargs not annotated Unpack[&lt;Name>]; a positional parameter other than POSITIONAL[operation]; or a keyword-only parameter (on an overload) that is not a key of the TypedDict the implementation's **kwargs unpacks (the class is found by its import in the module). It also reports any keyword-only parameter on the implementation itself.
  def stray_option_types(self) -> List[str]: each class based on TypedDict, defined below a storage/ folder or named *Options, that is not below a folder named internals.
  def internals_imports(self) -> List[str]: each import of a module whose dotted path holds an 'internals' part, other than '&lt;...>.internals.enums', made from a file outside the folder that holds that internals/ folder.
A repository class is a module-level class named BaseRepository, or a class named *Repository in a file below a storage/ folder, in the source folders of tests.conventions.helpers.source_folders(root). Each method returns sorted 'path:line reason' texts, with path relative to root in posix form, and returns [] when the tree complies.

Used by test_option_typing.py (written by K27): module erp_devops.storage.agent.internals.enums holds @unique class AgentRecord(StrEnum) with RIGHT = 'right'. Module erp_devops.storage.agent.devops_agent holds DevOpsAgentRepository, whose list has the overloads list(self, query: Optional[int] = None) -> List[DevOpsAgentRun] and list(self, query: None = None, *, record: Literal[AgentRecord.RIGHT], repository: str) -> List[DevOpsAgentRight], with the implementation list(self, query: Optional[int] = None, **kwargs: Unpack[AgentListOptions]). Accepted: await repository.list(record=AgentRecord.RIGHT, repository='gpbcom/SimpleERP'). Refused: list(record=AgentRecord.RIGHT) (missing), list(record=AgentRecord.RIGHT, repository=1) (wrong type), and list(record=AgentRecord.RIGHT, repository='x', colour='red') (unknown).

### <a id="k02"></a>K02: Conventions: overload stubs left out of the log and docstring tests

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K45](#k45) |

**Files** (only this task may change them in its wave):

- `tests/conventions/logs/entry_logs/entry_log_scanner.py`
- `tests/conventions/logs/entry_logs/test_entry_log_scanner.py`
- `tests/conventions/docstrings/completeness/docstring_completeness_scanner.py`
- `tests/conventions/docstrings/completeness/test_docstring_completeness_scanner.py`
- `tests/conventions/docstrings/backlog/docstring_backlog_scanner.py`
- `tests/conventions/docstrings/backlog/test_docstring_backlog_scanner.py`
- `pyproject.toml`

**Done when:** `uv run pytest tests/conventions/logs/entry_logs tests/conventions/docstrings -n 2` passes, including the new overload fixture tests.

**Brief:**

D602 (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md, Consequences) says: 'The tests on docstrings and logs leave out the `@overload` lines, which have no body'. The repositories now get `@overload` stubs (`async def`, body `...`, no docstring, no log) before the implementation of `create`, `read` or `list`.

Make the scanners above leave out every function decorated `@overload` or `@typing.overload`:
- the entry-log rule: an INFO `Start` line first in every public method of a repository, service or endpoint;
- the docstring completeness rule;
- the docstring presence rule of the backlog scanner.

The implementation that follows the stubs is still judged. For each scanner, add fixture tests showing that a stub is left alone and that the implementation is still reported when it lacks its docstring or its `Start` line. Keep the scanners' public names. The rules are in docs/technical/architecture/conventions.md. `tests/conventions/logs/silent_functions/silent_function_scanner.py` already handles overloads and can serve as a model.

Interface (the tests and the code meet on it): Scanner classes keep their names and public methods: tests/conventions/logs/entry_logs/entry_log_scanner.py, tests/conventions/docstrings/completeness/docstring_completeness_scanner.py and tests/conventions/docstrings/backlog/docstring_backlog_scanner.py. Each now skips any FunctionDef or AsyncFunctionDef whose decorator list holds the name 'overload' or the attribute 'typing.overload'. The undecorated implementation that follows the stubs is judged as before.

### <a id="k03"></a>K03: Conventions: the internals/ folders of D602 accepted by the folder rules

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K45](#k45) |

**Files** (only this task may change them in its wave):

- `tests/conventions/helpers.py`
- `tests/conventions/entity_folders/entity_folder_scanner.py`
- `tests/conventions/entity_folders/test_entity_folder_scanner.py`
- `tests/conventions/entities/entity_layer_scanner.py`
- `tests/conventions/entities/test_entity_layer_scanner.py`

**Done when:** `uv run pytest tests/conventions/entity_folders tests/conventions/entities -n 2` passes, including the new fixtures of the internals/ layout.

**Brief:**

D602 (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md, Choice, 'The layout') adds an `internals/` folder in each `storage/` folder whose repositories take options. It holds:
- `internals/enums.py`;
- `internals/<entity>/<operation>.py` (`read.py`, `list.py`);
- in devops, `storage/bases/internals/options.py`;
- in erp_entities, `storage/internals/options.py`;
- in erp_metering, `storage/metering_server/internals/metering_server/read.py`.

The tests mirror these folders under `tests/storage/.../internals/`. These folders are about no entity and are no domain (D580, D582, D581 as revised by D602: docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md).

First write fixture tests that build this layout in `tmp_path` and run the scanners of `entity_folders/` and `entities/` on it. Then change the scanners, and `helpers.py` if needed, only where a fixture is reported. Prefer one rule, 'a folder named `internals` inside a `storage/` folder, and every folder below it', to a list of paths: `NO_ENTITY_FOLDERS` fails on a path that names no folder, and these folders do not exist yet. Keep every public name, and the rules in docs/technical/architecture/conventions.md.

Interface (the tests and the code meet on it): Scanners keep their class names and public methods: tests/conventions/entity_folders/entity_folder_scanner.py and tests/conventions/entities/entity_layer_scanner.py. A folder named 'internals' directly inside a folder of a storage/ layer (in src/ and in tests/), and every folder below it, is about no entity and no domain. Its files are not judged by the D580 and D582 rules: enums.py, options.py, &lt;entity>/read.py, &lt;entity>/list.py, and their test_&lt;name>.py mirrors.

### <a id="k04"></a>K04: Tests of the devops repository base with options

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K23](#k23), [K25](#k25) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/storage/bases/test_base.py`
- `backend/devops/tests/storage/bases/sample.py`
- `backend/devops/tests/storage/bases/test_subclass_signatures.py`
- `backend/devops/tests/storage/bases/internals/test_options.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/devops/tests/storage/bases/test_base.py backend/devops/tests/storage/bases/test_subclass_signatures.py backend/devops/tests/storage/bases/internals/test_options.py` loads them; the only expected error is the import of `erp_devops.storage.bases.internals.options`, not written yet.

**Brief:**

Test the devops base of the repositories as D602 changes it (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md, 'The bases take options'; D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md).

What to cover:
- Each of the five abstract operations has a `**kwargs` parameter (VAR_KEYWORD) and no `*args`.
- `read`'s `key` and `list`'s `query` default to `None`.
- `RepositoryOptions` is a TypedDict with `__total__` False and no key.
- `sample.py`: update `SampleRepository` to the new signatures.
- `test_subclass_signatures.py`: one parametrized test, through `inspect.signature`, that `read`'s `key` and `list`'s `query` default to `None` on `CompanySourceRepository`, `UserTicketRepository`, `VulnerabilityRepository` and `ConfigurationRepository`, the devops repositories that take no option.

Use one `Test<Subject>` class per file. Each test is named as a sentence, with a docstring starting `Check that`. Do not use `unittest.mock`.

Interface (the tests and the code meet on it): Module backend/devops/src/erp_devops/storage/bases/internals/options.py (package backend/devops/src/erp_devops/storage/bases/internals/__init__.py):
- class RepositoryOptions(TypedDict, total=False): no key. It is the options of every operation of the devops repository base (D602).
Module backend/devops/src/erp_devops/storage/bases/base.py, class BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](EntityOperations[RecordT, KeyT, CreateT, ChangeT, QueryT, List[RecordT]]). The type parameters are unchanged, and EntityOperations and SqlRepository are unchanged.
- @abstractmethod async def create(self, payload: CreateT, **kwargs: Unpack[RepositoryOptions]) -> RecordT
- @abstractmethod async def read(self, key: Optional[KeyT] = None, **kwargs: Unpack[RepositoryOptions]) -> Optional[RecordT]
- @abstractmethod async def update(self, key: KeyT, change: ChangeT, **kwargs: Unpack[RepositoryOptions]) -> RecordT
- @abstractmethod async def delete(self, key: KeyT, **kwargs: Unpack[RepositoryOptions]) -> None
- @abstractmethod async def list(self, query: Optional[QueryT] = None, **kwargs: Unpack[RepositoryOptions]) -> List[RecordT]
The devops repositories without options keep their bodies and get only these signatures. A key or query of None reads nothing: read returns None and list returns [], with no statement. Where the key type is None or the query type is NoPayload, None keeps its former meaning.
- CompanySourceRepository (erp_devops/storage/copy/company_source.py): async def read(self, key: Optional[CompanyId] = None) -> Optional[CompanySource]; async def list(self, query: Optional[NoPayload] = None) -> List[CompanySource]
- UserTicketRepository (erp_devops/storage/github/user/ticket/ticket.py): async def read(self, key: Optional[int] = None) -> Optional[ReadIssue]; async def list(self, query: Optional[GithubIssueQuery] = None) -> List[ReadIssue]
- VulnerabilityRepository (erp_devops/storage/github/vulnerability/vulnerability.py): async def read(self, key: Optional[str] = None) -> Optional[GithubAdvisory]; async def list(self, query: Optional[NoPayload] = None) -> List[GithubAdvisory]
- ConfigurationRepository (erp_devops/storage/platform/configuration.py): async def read(self, key: None = None) -> Optional[RawConfiguration]; async def list(self, query: Optional[NoPayload] = None) -> List[RawConfiguration]
The create, update and delete of these four are unchanged. An unsupported operation is still an INFO line followed by raise self._unsupported('&lt;name>').

### <a id="k05"></a>K05: Tests of the erp_entities repository base with options

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K24](#k24), [K26](#k26) |

**Files** (only this task may change them in its wave):

- `backend/shared/entities/tests/storage/test_base.py`
- `backend/shared/entities/tests/storage/note.py`
- `backend/shared/entities/tests/storage/internals/test_options.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/shared/entities/tests/storage` loads them; the only expected error is the import of `erp_entities.storage.internals.options`, not written yet.

**Brief:**

Test the `erp_entities` base of the repositories as D602 changes it (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md, 'The bases take options': `erp_entities` has its own `RepositoryOptions`; D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md).

What to cover:
- Each of the five abstract operations has a `**kwargs` parameter and no `*args`.
- `read`'s `key` and `list`'s `query` default to `None`.
- `RepositoryOptions` is a TypedDict with `__total__` False and no key.
- `NoteRepository` in `note.py` follows the new signatures.

Keep the existing tests of `test_base.py`. The platform repositories are covered by their existing tests (backend/platform/tests) and by mypy.

Interface (the tests and the code meet on it): Module backend/shared/entities/src/erp_entities/storage/internals/options.py (package backend/shared/entities/src/erp_entities/storage/internals/__init__.py):
- class RepositoryOptions(TypedDict, total=False): no key.
Module backend/shared/entities/src/erp_entities/storage/base.py, class BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC). The type parameters, logger and _unsupported(self, operation: str) -> SEOperationNotSupportedError are unchanged.
- @abstractmethod async def create(self, payload: CreateT, **kwargs: Unpack[RepositoryOptions]) -> RecordT
- @abstractmethod async def read(self, key: Optional[KeyT] = None, **kwargs: Unpack[RepositoryOptions]) -> Optional[RecordT]
- @abstractmethod async def update(self, key: KeyT, change: ChangeT, **kwargs: Unpack[RepositoryOptions]) -> RecordT
- @abstractmethod async def delete(self, key: KeyT, **kwargs: Unpack[RepositoryOptions]) -> None
- @abstractmethod async def list(self, query: Optional[QueryT] = None, **kwargs: Unpack[RepositoryOptions]) -> List[RecordT]
Platform repositories (backend/platform/src/erp_platform/storage/), bodies unchanged:
- ContractRepository (contract/contract.py): async def read(self, key: Optional[Path] = None) -> Optional[OpenApiDocument], where None returns None and reads no file; async def list(self, query: Optional[NoPayload] = None) -> List[OpenApiDocument]
- ProblemRepository (problem/problem.py): async def read(self, key: None = None) -> Optional[ErrorCatalog]; async def list(self, query: Optional[NoPayload] = None) -> List[ErrorCatalog]
The create, update and delete of both are unchanged.

### <a id="k06"></a>K06: Tests of DevOpsAgentRepository with typed options

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K27](#k27) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/storage/agent/devops_agent/devops_agent/test_costs.py`
- `backend/devops/tests/storage/agent/devops_agent/devops_agent/test_repository_rights.py`
- `backend/devops/tests/storage/agent/devops_agent/devops_agent/test_statements.py`
- `backend/devops/tests/storage/agent/devops_agent/quality_totals/test_quality_totals.py`
- `backend/devops/tests/storage/agent/devops_agent/helpers.py`
- `backend/devops/tests/storage/agent/internals/test_enums.py`
- `backend/devops/tests/storage/agent/internals/devops_agent/test_read.py`
- `backend/devops/tests/storage/agent/internals/devops_agent/test_list.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/devops/tests/storage/agent` loads them; the only expected errors are imports of `erp_devops.storage.agent.internals.*`, not written yet.

**Brief:**

Rewrite the storage tests of `DevOpsAgentRepository` so they call the five operations with the typed options of D602 (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md: the `record` option, one `@overload` per kind of result).

1. Every call of a former named method becomes its new form, as the interface maps it. Keep each behaviour and each statement count (acceptance criterion 5: the number of SQL statements is unchanged).
2. Add a test that a call without `record` reads or lists the main record. Add a test that `read()` with no key returns `None`, and that `list()` with no query returns `[]`.
3. `internals/test_enums.py`: `TestEnums` for `AgentRecord`: its members, its kebab-case values, and `@unique`.
4. `internals/devops_agent/test_read.py` and `test_list.py`: the options are TypedDicts, `total=False`, with exactly the keys and types pinned. Check them with `typing.get_type_hints`.

The `devops_agent/devops_agent/` folder is at its limit of five files, so add no file there. Use real PostgreSQL as the existing tests do, and no mocks.

Interface (the tests and the code meet on it): Common form of D602 for the repository below:
- Each options class is class &lt;Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).
- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[&lt;Options>].
- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case &lt;Enum>.&lt;MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _&lt;former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.
- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_&lt;x>s did, and an empty list returns [] with no statement.
- With no key or query and no record, read returns None and list returns [], running no statement.
- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.
Folder backend/devops/src/erp_devops/storage/agent/:
- internals/__init__.py and internals/devops_agent/__init__.py (packages).
- internals/enums.py: @unique class AgentRecord(StrEnum): COST = 'cost', COST_TOTAL = 'cost-total', QUALITY_TOTALS = 'quality-totals', REQUEST_COUNT = 'request-count', REQUEST_NUMBER = 'request-number', RIGHT = 'right'.
- internals/devops_agent/read.py: class AgentReadOptions(TypedDict, total=False) with record: AgentRecord; repository: str; permission: AgentPermission; request: int; eur_per_usd: Decimal.
- internals/devops_agent/list.py: class AgentListOptions(TypedDict, total=False) with record: AgentRecord; repository: str; offset: int; limit: int; requests: List[int]; eur_per_usd: Decimal; period_from: datetime; period_to: datetime.
- devops_agent.py: class DevOpsAgentRepository(SqlRepository[DevOpsAgentRun, RecordId, DevOpsAgentRun, NoPayload, int]). The constructor, update and delete are unchanged.
  - create overloads: (self, payload: DevOpsAgentRun) -> DevOpsAgentRun; (self, payload: DevOpsAgentRight) -> DevOpsAgentRight. Implementation: async def create(self, payload: Union[DevOpsAgentRun, DevOpsAgentRight]) -> Union[DevOpsAgentRun, DevOpsAgentRight].
  - read overloads: (self, key: Optional[RecordId] = None) -> Optional[DevOpsAgentRun]; (self, key: None = None, *, record: Literal[AgentRecord.RIGHT], repository: str, permission: AgentPermission) -> Optional[DevOpsAgentRight]; (self, key: None = None, *, record: Literal[AgentRecord.REQUEST_COUNT]) -> int; (self, key: None = None, *, record: Literal[AgentRecord.COST_TOTAL], request: int, eur_per_usd: Decimal) -> Decimal. Implementation: async def read(self, key: Optional[RecordId] = None, **kwargs: Unpack[AgentReadOptions]) -> Union[Optional[DevOpsAgentRun], Optional[DevOpsAgentRight], int, Decimal].
  - list overloads: (self, query: Optional[int] = None) -> List[DevOpsAgentRun]; (self, query: None = None, *, record: Literal[AgentRecord.RIGHT], repository: str) -> List[DevOpsAgentRight]; (self, query: None = None, *, record: Literal[AgentRecord.REQUEST_NUMBER], offset: int, limit: int) -> List[int]; (self, query: None = None, *, record: Literal[AgentRecord.COST], requests: List[int], eur_per_usd: Decimal) -> List[RunCost]; (self, query: None = None, *, record: Literal[AgentRecord.QUALITY_TOTALS], period_from: datetime, period_to: datetime) -> List[QualityTotals]. Implementation: async def list(self, query: Optional[int] = None, **kwargs: Unpack[AgentListOptions]) -> Union[List[DevOpsAgentRun], List[DevOpsAgentRight], List[int], List[RunCost], List[QualityTotals]].
  - Former call -> new call:
    - create_right(right) -> create(right)
    - read_right((repository, permission)) -> read(record=AgentRecord.RIGHT, repository=repository, permission=permission)
    - list_rights(repository) -> list(record=AgentRecord.RIGHT, repository=repository)
    - list_request_numbers(offset, limit) -> list(record=AgentRecord.REQUEST_NUMBER, offset=offset, limit=limit)
    - read_request_count() -> read(record=AgentRecord.REQUEST_COUNT)
    - list_costs(requests, eur_per_usd) -> list(record=AgentRecord.COST, requests=requests, eur_per_usd=eur_per_usd)
    - read_cost_total(request, eur_per_usd) -> read(record=AgentRecord.COST_TOTAL, request=request, eur_per_usd=eur_per_usd)
    - list_quality_totals(period_from, period_to) -> list(record=AgentRecord.QUALITY_TOTALS, period_from=period_from, period_to=period_to)

### <a id="k07"></a>K07: Tests of CopyRepository with typed options

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K28](#k28) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/storage/copy/copy/statements/test_statement_counts.py`
- `backend/devops/tests/storage/copy/copy/test_logs.py`
- `backend/devops/tests/storage/copy/copy/test_parts.py`
- `backend/devops/tests/storage/copy/copy/test_reads.py`
- `backend/devops/tests/storage/copy/copy/helpers.py`
- `backend/devops/tests/storage/copy/internals/test_enums.py`
- `backend/devops/tests/storage/copy/internals/copy/test_read.py`
- `backend/devops/tests/storage/copy/internals/copy/test_list.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/devops/tests/storage/copy/copy backend/devops/tests/storage/copy/internals` loads them; the only expected errors are imports of `erp_devops.storage.copy.internals.*`, not written yet.

**Brief:**

Rewrite the storage tests of `CopyRepository` so they call the five operations with the typed options of D602 (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md).

1. Every call of `read_part`, `create_copy_read`, `read_copy_read` and `list_copy_reads` becomes its new form, as the interface maps it. Keep each behaviour and each statement count (acceptance criterion 5).
2. Add a test that `read()` with no key returns `None` and runs no statement.
3. `internals/test_enums.py`: `TestEnums` for `CopyRecord`.
4. `internals/copy/test_read.py` and `test_list.py`: the TypedDicts' totality, keys and types.

The `tests/storage/copy/copy/` folder is at five files, so add no file there. Use real PostgreSQL and no mocks.

Interface (the tests and the code meet on it): Common form of D602 for the repository below:
- Each options class is class &lt;Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).
- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[&lt;Options>].
- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case &lt;Enum>.&lt;MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _&lt;former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.
- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_&lt;x>s did, and an empty list returns [] with no statement.
- With no key or query and no record, read returns None and list returns [], running no statement.
- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.
Folder backend/devops/src/erp_devops/storage/copy/:
- internals/__init__.py and internals/copy/__init__.py (packages).
- internals/enums.py: @unique class CopyRecord(StrEnum): PART = 'part', READ = 'read'.
- internals/copy/read.py: class CopyReadOptions(TypedDict, total=False) with record: CopyRecord; run_id: RecordId; tool: CopyTool; page: Optional[str].
- internals/copy/list.py: class CopyListOptions(TypedDict, total=False) with record: CopyRecord; run_id: RecordId.
- copy.py: class CopyRepository(SqlRepository[MaskedCopy, RecordId, MaskedCopy, NoPayload, NoPayload]). The constructor, update and delete are unchanged.
  - create overloads: (self, payload: MaskedCopy) -> MaskedCopy; (self, payload: CopyRead) -> CopyRead. Implementation: async def create(self, payload: Union[MaskedCopy, CopyRead]) -> Union[MaskedCopy, CopyRead].
  - read overloads: (self, key: Optional[RecordId] = None) -> Optional[MaskedCopy]; (self, key: None = None, *, record: Literal[CopyRecord.PART], run_id: RecordId, tool: CopyTool, page: Optional[str] = None) -> Optional[MaskedCopy]; (self, key: None = None, *, record: Literal[CopyRecord.READ], run_id: RecordId) -> Optional[CopyRead]. Implementation: async def read(self, key: Optional[RecordId] = None, **kwargs: Unpack[CopyReadOptions]) -> Union[Optional[MaskedCopy], Optional[CopyRead]].
  - list overloads: (self, query: Optional[NoPayload] = None) -> List[MaskedCopy], with the former behaviour; (self, query: None = None, *, record: Literal[CopyRecord.READ], run_id: RecordId) -> List[CopyRead]. Implementation: async def list(self, query: Optional[NoPayload] = None, **kwargs: Unpack[CopyListOptions]) -> Union[List[MaskedCopy], List[CopyRead]].
  - Former call -> new call:
    - read_part(run_id, tool, page) -> read(record=CopyRecord.PART, run_id=run_id, tool=tool, page=page)
    - create_copy_read(read) -> create(read)
    - read_copy_read(run_id) -> read(record=CopyRecord.READ, run_id=run_id)
    - list_copy_reads(run_id) -> list(record=CopyRecord.READ, run_id=run_id)

### <a id="k08"></a>K08: Tests of VulnerabilityCaseRepository with typed options

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K29](#k29) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/storage/github/vulnerability/case/test_cases.py`
- `backend/devops/tests/storage/github/vulnerability/case/test_listing.py`
- `backend/devops/tests/storage/github/vulnerability/case/test_notices.py`
- `backend/devops/tests/storage/github/vulnerability/case/test_start_lines.py`
- `backend/devops/tests/storage/github/vulnerability/case/helpers.py`
- `backend/devops/tests/storage/github/vulnerability/internals/test_enums.py`
- `backend/devops/tests/storage/github/vulnerability/internals/case/test_read.py`
- `backend/devops/tests/storage/github/vulnerability/internals/case/test_list.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/devops/tests/storage/github/vulnerability` loads them; the only expected errors are imports of `erp_devops.storage.github.vulnerability.internals.*`, not written yet.

**Brief:**

Rewrite the storage tests of `VulnerabilityCaseRepository` to the typed options of D602 (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md, including 'A read that locks the row is `read(key, for_update=True)`').

1. Every call of `read_for_update`, `read_counts`, `list_alerted`, `history`, `create_notice`, `create_notices` and `list_notices` becomes its new form, as the interface maps it. Keep the behaviours and the statement counts (criterion 5).
2. Rewrite `test_start_lines.py` so each of the five operations, and each `record` branch, logs its INFO `Start` line first.
3. `internals/test_enums.py`: `TestEnums` for `VulnerabilityCaseRecord`.
4. `internals/case/test_read.py` and `test_list.py`: the TypedDicts' totality, keys and types.

The `case/` folder is at five files, so add no file there. Use real PostgreSQL and no mocks.

Interface (the tests and the code meet on it): Common form of D602 for the repository below:
- Each options class is class &lt;Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).
- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[&lt;Options>].
- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case &lt;Enum>.&lt;MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _&lt;former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.
- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_&lt;x>s did, and an empty list returns [] with no statement.
- With no key or query and no record, read returns None and list returns [], running no statement.
- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.
Folder backend/devops/src/erp_devops/storage/github/vulnerability/:
- internals/__init__.py and internals/case/__init__.py (packages).
- internals/enums.py: @unique class VulnerabilityCaseRecord(StrEnum): ALERTED = 'alerted', COUNTS = 'counts', HISTORY = 'history', NOTICE = 'notice'.
- internals/case/read.py: class VulnerabilityCaseReadOptions(TypedDict, total=False) with for_update: bool; record: VulnerabilityCaseRecord; listing: ListingQuery.
- internals/case/list.py: class VulnerabilityCaseListOptions(TypedDict, total=False) with record: VulnerabilityCaseRecord; after: str; limit: int; advisory: str.
- case.py: class VulnerabilityCaseRepository, with the same generic arguments as today (key str, query ListingQuery). The constructor, update and delete are unchanged.
  - create overloads: (self, payload: VulnerabilityCase) -> VulnerabilityCase; (self, payload: VulnerabilityNotice) -> VulnerabilityNotice; (self, payload: List[VulnerabilityNotice]) -> List[VulnerabilityNotice]. Implementation: async def create(self, payload: Union[VulnerabilityCase, VulnerabilityNotice, List[VulnerabilityNotice]]) -> Union[VulnerabilityCase, VulnerabilityNotice, List[VulnerabilityNotice]].
  - read overloads: (self, key: Optional[str] = None, *, for_update: bool = False) -> Optional[VulnerabilityCase]; (self, key: None = None, *, record: Literal[VulnerabilityCaseRecord.COUNTS], listing: ListingQuery) -> ListingCounts. Implementation: async def read(self, key: Optional[str] = None, **kwargs: Unpack[VulnerabilityCaseReadOptions]) -> Union[Optional[VulnerabilityCase], ListingCounts].
  - list overloads: (self, query: Optional[ListingQuery] = None) -> List[VulnerabilityCase]; (self, query: None = None, *, record: Literal[VulnerabilityCaseRecord.ALERTED], after: str, limit: int) -> List[VulnerabilityCase]; (self, query: None = None, *, record: Literal[VulnerabilityCaseRecord.HISTORY], advisory: str) -> List[VulnerabilityCase]; (self, query: None = None, *, record: Literal[VulnerabilityCaseRecord.NOTICE], advisory: str) -> List[VulnerabilityNotice]. Implementation: async def list(self, query: Optional[ListingQuery] = None, **kwargs: Unpack[VulnerabilityCaseListOptions]) -> Union[List[VulnerabilityCase], List[VulnerabilityNotice]].
  - Former call -> new call:
    - read_for_update(key) -> read(key, for_update=True)
    - read_counts(query) -> read(record=VulnerabilityCaseRecord.COUNTS, listing=query)
    - list_alerted(after, limit) -> list(record=VulnerabilityCaseRecord.ALERTED, after=after, limit=limit)
    - history(key) -> list(record=VulnerabilityCaseRecord.HISTORY, advisory=key)
    - create_notice(notice) -> create(notice)
    - create_notices(notices) -> create(notices)
    - list_notices(advisory) -> list(record=VulnerabilityCaseRecord.NOTICE, advisory=advisory)

### <a id="k09"></a>K09: Tests of AuditRepository with typed options

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K30](#k30) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/storage/platform/audit/test_audit.py`
- `backend/devops/tests/storage/platform/audit/test_statements.py`
- `backend/devops/tests/storage/platform/internals/test_enums.py`
- `backend/devops/tests/storage/platform/internals/audit/test_read.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/devops/tests/storage/platform` loads them; the only expected errors are imports of `erp_devops.storage.platform.internals.*`, not written yet.

**Brief:**

Rewrite the storage tests of `AuditRepository` to the typed options of D602 (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md).

1. `create_entries` and `read_count` calls become their new forms, as the interface maps them. Keep behaviours and statement counts (criterion 5).
2. `internals/test_enums.py`: `TestEnums` for `AuditRecord`.
3. `internals/audit/test_read.py`: `AuditReadOptions`' totality, keys and types.

The `platform/audit/` test folder is at five files, so add no file there. Use real PostgreSQL and no mocks.

Interface (the tests and the code meet on it): Common form of D602 for the repository below:
- Each options class is class &lt;Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).
- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[&lt;Options>].
- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case &lt;Enum>.&lt;MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _&lt;former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.
- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_&lt;x>s did, and an empty list returns [] with no statement.
- With no key or query and no record, read returns None and list returns [], running no statement.
- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.
Folder backend/devops/src/erp_devops/storage/platform/:
- internals/__init__.py and internals/audit/__init__.py (packages).
- internals/enums.py: @unique class AuditRecord(StrEnum): COUNT = 'count'.
- internals/audit/read.py: class AuditReadOptions(TypedDict, total=False) with record: AuditRecord; query: AuditQuery.
- audit.py: class AuditRepository(SqlRepository[AuditEntry, RecordId, AuditEntry, NoPayload, AuditQuery]). The constructor, update and delete are unchanged.
  - create overloads: (self, payload: AuditEntry) -> AuditEntry; (self, payload: List[AuditEntry]) -> List[AuditEntry]. Implementation: async def create(self, payload: Union[AuditEntry, List[AuditEntry]]) -> Union[AuditEntry, List[AuditEntry]].
  - read overloads: (self, key: Optional[RecordId] = None) -> Optional[AuditEntry]; (self, key: None = None, *, record: Literal[AuditRecord.COUNT], query: AuditQuery) -> int. Implementation: async def read(self, key: Optional[RecordId] = None, **kwargs: Unpack[AuditReadOptions]) -> Union[Optional[AuditEntry], int].
  - list takes no option: async def list(self, query: Optional[AuditQuery] = None) -> List[AuditEntry], where None returns [].
  - Former call -> new call:
    - create_entries(entries) -> create(entries)
    - read_count(query) -> read(record=AuditRecord.COUNT, query=query)
ConfigurationRepository in the same folder takes no option (see K04).

### <a id="k10"></a>K10: Tests of RequestRepository and the request folder's enums

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K31](#k31), [K32](#k32) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/storage/request/request/queries/test_filings.py`
- `backend/devops/tests/storage/request/request/queries/test_reporters.py`
- `backend/devops/tests/storage/request/request/queries/test_waiting.py`
- `backend/devops/tests/storage/request/request/statements/test_statement_counts.py`
- `backend/devops/tests/storage/request/request/test_listing.py`
- `backend/devops/tests/storage/request/request/logs/test_start_lines.py`
- `backend/devops/tests/storage/request/internals/test_enums.py`
- `backend/devops/tests/storage/request/internals/request/test_read.py`
- `backend/devops/tests/storage/request/internals/request/test_list.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/devops/tests/storage/request/request backend/devops/tests/storage/request/internals` loads them; the only expected errors are imports of `erp_devops.storage.request.internals.*`, not written yet.

**Brief:**

Rewrite the storage tests of `RequestRepository` to the typed options of D602 (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md). The `request/` folder holds three repositories, so its `internals/` has `request/`, `status/` and `vote/`, and one `enums.py` holding the three enums.

1. Calls of `read_counts`, `read_reported`, `list_reporters`, `read_waiting`, `list_ticket_filings` and `list_feature_filings` become their new forms, as the interface maps them. Keep behaviours and statement counts (criterion 5).
2. Update `logs/test_start_lines.py` for the five operations and their branches.
3. `internals/test_enums.py`: one `TestEnums` class covering `RequestRecord`, `RequestStatusRecord` and `RequestVoteRecord`, all pinned below.
4. `internals/request/test_read.py` and `test_list.py`: the TypedDicts' totality, keys and types.

Use real PostgreSQL and no mocks.

Interface (the tests and the code meet on it): Common form of D602 for the repository below:
- Each options class is class &lt;Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).
- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[&lt;Options>].
- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case &lt;Enum>.&lt;MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _&lt;former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.
- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_&lt;x>s did, and an empty list returns [] with no statement.
- With no key or query and no record, read returns None and list returns [], running no statement.
- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.
Folder backend/devops/src/erp_devops/storage/request/:
- internals/__init__.py and internals/request/__init__.py (packages).
- internals/enums.py holds three enums, sorted by name:
  - @unique class RequestRecord(StrEnum): COUNTS = 'counts', FEATURE_FILING = 'feature-filing', REPORTED = 'reported', REPORTER = 'reporter', TICKET_FILING = 'ticket-filing', WAITING = 'waiting'.
  - @unique class RequestStatusRecord(StrEnum): COMMENT = 'comment', COMPANY_COUNTS = 'company-counts', COMPANY_ITEM = 'company-item', DECLINED = 'declined', DECLINED_COUNT = 'declined-count', NOTICE = 'notice', NOTICE_COUNT = 'notice-count', OFFER_CHOICE = 'offer-choice', OFFER_NOTICE = 'offer-notice', PLANNED = 'planned', RATING = 'rating', WEBHOOK = 'webhook'.
  - @unique class RequestVoteRecord(StrEnum): COUNT = 'count', DATED_COUNT = 'dated-count', LINE = 'line', LINE_COUNTS = 'line-counts', TALLY = 'tally'.
- internals/request/read.py: class RequestReadOptions(TypedDict, total=False) with record: RequestRecord; listing: ListingQuery; request: int; company: CompanyId.
- internals/request/list.py: class RequestListOptions(TypedDict, total=False) with record: RequestRecord; request: int; tickets: List[int]; features: List[int].
- request.py: class RequestRepository(SqlRepository[IntakeRecord, RecordId, IntakeRecord, IntakeRecord, ListingQuery]). The constructor, create, update and delete are unchanged.
  - read overloads: (self, key: Optional[RecordId] = None) -> Optional[IntakeRecord]; (self, key: None = None, *, record: Literal[RequestRecord.COUNTS], listing: ListingQuery) -> ListingCounts; (self, key: None = None, *, record: Literal[RequestRecord.REPORTED], request: int, company: CompanyId) -> Optional[IntakeRecord]; (self, key: None = None, *, record: Literal[RequestRecord.WAITING]) -> Optional[IntakeRecord]. Implementation: async def read(self, key: Optional[RecordId] = None, **kwargs: Unpack[RequestReadOptions]) -> Union[Optional[IntakeRecord], ListingCounts].
  - list overloads: (self, query: Optional[ListingQuery] = None) -> List[IntakeRecord]; (self, query: None = None, *, record: Literal[RequestRecord.REPORTER], request: int) -> List[IntakeRecord]; (self, query: None = None, *, record: Literal[RequestRecord.TICKET_FILING], tickets: List[int]) -> List[IntakeFiling]; (self, query: None = None, *, record: Literal[RequestRecord.FEATURE_FILING], features: List[int]) -> List[IntakeFiling]. Implementation: async def list(self, query: Optional[ListingQuery] = None, **kwargs: Unpack[RequestListOptions]) -> Union[List[IntakeRecord], List[IntakeFiling]].
  - Former call -> new call:
    - read_counts(query) -> read(record=RequestRecord.COUNTS, listing=query)
    - read_reported(request, company) -> read(record=RequestRecord.REPORTED, request=request, company=company)
    - list_reporters(request) -> list(record=RequestRecord.REPORTER, request=request)
    - read_waiting() -> read(record=RequestRecord.WAITING)
    - list_ticket_filings(tickets) -> list(record=RequestRecord.TICKET_FILING, tickets=tickets)
    - list_feature_filings(features) -> list(record=RequestRecord.FEATURE_FILING, features=features)

### <a id="k11"></a>K11: Tests of RequestStatusRepository with typed options

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K33](#k33) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/storage/request/status/atomic/test_writes.py`
- `backend/devops/tests/storage/request/status/listing/test_company_items.py`
- `backend/devops/tests/storage/request/status/listing/test_planned_and_declined.py`
- `backend/devops/tests/storage/request/status/statements/test_statement_counts.py`
- `backend/devops/tests/storage/request/status/test_customer_records.py`
- `backend/devops/tests/storage/request/status/test_failures.py`
- `backend/devops/tests/storage/request/status/test_notices_and_webhooks.py`
- `backend/devops/tests/storage/request/status/test_statuses.py`
- `backend/devops/tests/storage/request/status/logs/test_start_lines.py`
- `backend/devops/tests/storage/request/internals/status/test_read.py`
- `backend/devops/tests/storage/request/internals/status/test_list.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/devops/tests/storage/request/status backend/devops/tests/storage/request/internals/status` loads them; the only expected errors are imports of `erp_devops.storage.request.internals.*`, not written yet.

**Brief:**

Rewrite the storage tests of `RequestStatusRepository`, which has 20 named methods today, to the typed options of D602 (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md, including `read(key, for_update=True)` and the `record` option for the rating, offer choice and offer notice read with the same arguments).

1. Every former call becomes its new form, as the interface maps it. Keep behaviours and statement counts (criterion 5).
2. Add a test that `create([])` returns `[]` and runs no statement.
3. Update `logs/test_start_lines.py`.
4. `internals/status/test_read.py` and `test_list.py`: the TypedDicts' totality, keys and types.

`test_enums.py` for the folder belongs to K10, so do not write it. The `status/` folder is at five files, so add files only in its existing sub-folders or in `internals/`. Use real PostgreSQL and no mocks.

Interface (the tests and the code meet on it): Common form of D602 for the repository below:
- Each options class is class &lt;Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).
- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[&lt;Options>].
- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case &lt;Enum>.&lt;MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _&lt;former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.
- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_&lt;x>s did, and an empty list returns [] with no statement.
- With no key or query and no record, read returns None and list returns [], running no statement.
- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.
Folder backend/devops/src/erp_devops/storage/request/:
- internals/status/__init__.py (package).
- internals/enums.py (written by K31): @unique class RequestStatusRecord(StrEnum): COMMENT = 'comment', COMPANY_COUNTS = 'company-counts', COMPANY_ITEM = 'company-item', DECLINED = 'declined', DECLINED_COUNT = 'declined-count', NOTICE = 'notice', NOTICE_COUNT = 'notice-count', OFFER_CHOICE = 'offer-choice', OFFER_NOTICE = 'offer-notice', PLANNED = 'planned', RATING = 'rating', WEBHOOK = 'webhook'.
- internals/status/read.py: class RequestStatusReadOptions(TypedDict, total=False) with for_update: bool; record: RequestStatusRecord; listing: ListingQuery; request: int; company: CompanyId; channel: NoticeChannel.
- internals/status/list.py: class RequestStatusListOptions(TypedDict, total=False) with record: RequestStatusRecord; release: str; after: int; offset: int; limit: int; listing: ListingQuery; company: CompanyId; channel: NoticeChannel; request: int.
- status.py: class RequestStatusRepository(SqlRepository[RequestStatus, int, RequestStatus, NoPayload, int]). The constructor, update and delete are unchanged.
  - create overloads: (self, payload: RequestStatus) -> RequestStatus; (self, payload: RequestNotice) -> RequestNotice; (self, payload: List[RequestNotice]) -> List[RequestNotice]; (self, payload: RequestWebhook) -> RequestWebhook; (self, payload: List[RequestWebhook]) -> List[RequestWebhook]; (self, payload: RequestComment) -> RequestComment; (self, payload: RequestRating) -> RequestRating; (self, payload: RequestOfferChoice) -> RequestOfferChoice. Implementation: async def create(self, payload: Union[RequestStatus, RequestNotice, List[RequestNotice], RequestWebhook, List[RequestWebhook], RequestComment, RequestRating, RequestOfferChoice]) -> the Union of the same types. Its exceptions are unchanged (SERequestOfferChoiceAlreadyStoredError, SERequestStatusTicketMissingError).
  - read overloads: (self, key: Optional[int] = None, *, for_update: bool = False) -> Optional[RequestStatus]; (self, key: None = None, *, record: Literal[RequestStatusRecord.DECLINED_COUNT]) -> int; (self, key: None = None, *, record: Literal[RequestStatusRecord.COMPANY_COUNTS], listing: ListingQuery) -> ListingCounts; (self, key: None = None, *, record: Literal[RequestStatusRecord.NOTICE_COUNT], company: CompanyId, channel: NoticeChannel) -> int; (self, key: None = None, *, record: Literal[RequestStatusRecord.OFFER_NOTICE], request: int, company: CompanyId) -> Optional[RequestNotice]; (self, key: None = None, *, record: Literal[RequestStatusRecord.RATING], request: int, company: CompanyId) -> Optional[RequestRating]; (self, key: None = None, *, record: Literal[RequestStatusRecord.OFFER_CHOICE], request: int, company: CompanyId) -> Optional[RequestOfferChoice]. Implementation: async def read(self, key: Optional[int] = None, **kwargs: Unpack[RequestStatusReadOptions]) -> Union[Optional[RequestStatus], int, ListingCounts, Optional[RequestNotice], Optional[RequestRating], Optional[RequestOfferChoice]].
  - list overloads: (self, query: Optional[int] = None) -> List[RequestStatus]; (self, query: None = None, *, record: Literal[RequestStatusRecord.PLANNED], release: str, after: int, limit: int) -> List[RequestStatus]; (self, query: None = None, *, record: Literal[RequestStatusRecord.DECLINED], offset: int, limit: int) -> List[RequestStatus]; (self, query: None = None, *, record: Literal[RequestStatusRecord.COMPANY_ITEM], listing: ListingQuery) -> List[RequestStatusItem]; (self, query: None = None, *, record: Literal[RequestStatusRecord.NOTICE], company: CompanyId, channel: NoticeChannel, offset: int, limit: int) -> List[RequestNotice]; (self, query: None = None, *, record: Literal[RequestStatusRecord.WEBHOOK], request: int) -> List[RequestWebhook]; (self, query: None = None, *, record: Literal[RequestStatusRecord.COMMENT], request: int, company: CompanyId) -> List[RequestComment]. Implementation: async def list(self, query: Optional[int] = None, **kwargs: Unpack[RequestStatusListOptions]) -> Union[List[RequestStatus], List[RequestStatusItem], List[RequestNotice], List[RequestWebhook], List[RequestComment]].
  - Former call -> new call:
    - read_for_update(key) -> read(key, for_update=True)
    - list_planned(release, after, limit) -> list(record=RequestStatusRecord.PLANNED, release=release, after=after, limit=limit)
    - list_declined(offset, limit) -> list(record=RequestStatusRecord.DECLINED, offset=offset, limit=limit)
    - read_declined_count() -> read(record=RequestStatusRecord.DECLINED_COUNT)
    - list_company_items(query) -> list(record=RequestStatusRecord.COMPANY_ITEM, listing=query)
    - read_company_counts(query) -> read(record=RequestStatusRecord.COMPANY_COUNTS, listing=query)
    - create_notice(n) and create_notices(ns) -> create(n) and create(ns)
    - list_notices(company, channel, offset, limit) -> list(record=RequestStatusRecord.NOTICE, company=company, channel=channel, offset=offset, limit=limit)
    - read_notice_count(company, channel) -> read(record=RequestStatusRecord.NOTICE_COUNT, company=company, channel=channel)
    - read_offer_notice(request, company) -> read(record=RequestStatusRecord.OFFER_NOTICE, request=request, company=company)
    - create_webhook(w) and create_webhooks(ws) -> create(w) and create(ws)
    - list_webhooks(request) -> list(record=RequestStatusRecord.WEBHOOK, request=request)
    - create_comment(c) -> create(c)
    - list_comments(request, company) -> list(record=RequestStatusRecord.COMMENT, request=request, company=company)
    - create_rating(r) -> create(r)
    - read_rating(request, company) -> read(record=RequestStatusRecord.RATING, request=request, company=company)
    - create_offer_choice(c) -> create(c)
    - read_offer_choice(request, company) -> read(record=RequestStatusRecord.OFFER_CHOICE, request=request, company=company)

### <a id="k12"></a>K12: Tests of RequestVoteRepository with typed options

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K34](#k34) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/storage/request/vote/statements/test_statement_counts.py`
- `backend/devops/tests/storage/request/vote/test_company_lines.py`
- `backend/devops/tests/storage/request/vote/test_failures.py`
- `backend/devops/tests/storage/request/vote/test_votes.py`
- `backend/devops/tests/storage/request/vote/logs/test_start_lines.py`
- `backend/devops/tests/storage/request/internals/vote/test_read.py`
- `backend/devops/tests/storage/request/internals/vote/test_list.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/devops/tests/storage/request/vote backend/devops/tests/storage/request/internals/vote` loads them; the only expected errors are imports of `erp_devops.storage.request.internals.*`, not written yet.

**Brief:**

Rewrite the storage tests of `RequestVoteRepository` to the typed options of D602 (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md).

1. Calls of `read_vote_count`, `list_tallies`, `list_lines`, `read_line_counts` and `read_dated_count` become their new forms, as the interface maps them. Keep behaviours and statement counts (criterion 5).
2. Update `logs/test_start_lines.py`.
3. `internals/vote/test_read.py` and `test_list.py`: the TypedDicts' totality, keys and types.

`test_enums.py` for the folder belongs to K10, so do not write it. Use real PostgreSQL and no mocks.

Interface (the tests and the code meet on it): Common form of D602 for the repository below:
- Each options class is class &lt;Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).
- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[&lt;Options>].
- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case &lt;Enum>.&lt;MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _&lt;former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.
- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_&lt;x>s did, and an empty list returns [] with no statement.
- With no key or query and no record, read returns None and list returns [], running no statement.
- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.
Folder backend/devops/src/erp_devops/storage/request/:
- internals/vote/__init__.py (package).
- internals/enums.py (written by K31): @unique class RequestVoteRecord(StrEnum): COUNT = 'count', DATED_COUNT = 'dated-count', LINE = 'line', LINE_COUNTS = 'line-counts', TALLY = 'tally'.
- internals/vote/read.py: class RequestVoteReadOptions(TypedDict, total=False) with record: RequestVoteRecord; request: int; listing: ListingQuery; since: datetime; until: datetime.
- internals/vote/list.py: class RequestVoteListOptions(TypedDict, total=False) with record: RequestVoteRecord; requests: List[int]; company: CompanyId; listing: ListingQuery.
- vote.py: class RequestVoteRepository(SqlRepository[RequestVote, Tuple[int, CompanyId], RequestVote, NoPayload, int]). The constructor, create, update and delete are unchanged.
  - read overloads: (self, key: Optional[Tuple[int, CompanyId]] = None) -> Optional[RequestVote]; (self, key: None = None, *, record: Literal[RequestVoteRecord.COUNT], request: int) -> int; (self, key: None = None, *, record: Literal[RequestVoteRecord.LINE_COUNTS], listing: ListingQuery) -> ListingCounts; (self, key: None = None, *, record: Literal[RequestVoteRecord.DATED_COUNT], listing: ListingQuery, since: datetime, until: datetime) -> int. Implementation: async def read(self, key: Optional[Tuple[int, CompanyId]] = None, **kwargs: Unpack[RequestVoteReadOptions]) -> Union[Optional[RequestVote], int, ListingCounts].
  - list overloads: (self, query: Optional[int] = None) -> List[RequestVote]; (self, query: None = None, *, record: Literal[RequestVoteRecord.TALLY], requests: List[int], company: CompanyId) -> List[RequestVoteTally]; (self, query: None = None, *, record: Literal[RequestVoteRecord.LINE], listing: ListingQuery) -> List[RequestVote]. Implementation: async def list(self, query: Optional[int] = None, **kwargs: Unpack[RequestVoteListOptions]) -> Union[List[RequestVote], List[RequestVoteTally]].
  - Former call -> new call:
    - read_vote_count(request) -> read(record=RequestVoteRecord.COUNT, request=request)
    - list_tallies(requests, company) -> list(record=RequestVoteRecord.TALLY, requests=requests, company=company)
    - list_lines(query) -> list(record=RequestVoteRecord.LINE, listing=query)
    - read_line_counts(query) -> read(record=RequestVoteRecord.LINE_COUNTS, listing=query)
    - read_dated_count(query, since, until) -> read(record=RequestVoteRecord.DATED_COUNT, listing=query, since=since, until=until)

### <a id="k13"></a>K13: Tests of BudgetRepository with typed options

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K35](#k35) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/storage/spend/budget/budget/test_concurrency.py`
- `backend/devops/tests/storage/spend/budget/budget/test_notices.py`
- `backend/devops/tests/storage/spend/budget/budget/test_statements.py`
- `backend/devops/tests/storage/spend/budget/budget/logs/test_start_lines.py`
- `backend/devops/tests/storage/spend/budget/budget/helpers.py`
- `backend/devops/tests/storage/spend/internals/test_enums.py`
- `backend/devops/tests/storage/spend/internals/budget/test_read.py`
- `backend/devops/tests/storage/spend/internals/budget/test_list.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/devops/tests/storage/spend` loads them; the only expected errors are imports of `erp_devops.storage.spend.internals.*`, not written yet.

**Brief:**

Rewrite the storage tests of `BudgetRepository` to the typed options of D602 (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md).

1. Calls of `create_notice`, `create_notices`, `read_notice`, `list_notices`, `read_notice_count` and `list_request_notices` become their new forms, as the interface maps them. The tuple key of a notice becomes four named options. Keep behaviours and statement counts (criterion 5).
2. `internals/test_enums.py`: `TestEnums` for `BudgetRecord`.
3. `internals/budget/test_read.py` and `test_list.py`: the TypedDicts' totality, keys and types.

The `budget/budget/` folder is at five files, so add no file there. Use real PostgreSQL and no mocks.

Interface (the tests and the code meet on it): Common form of D602 for the repository below:
- Each options class is class &lt;Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).
- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[&lt;Options>].
- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case &lt;Enum>.&lt;MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _&lt;former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.
- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_&lt;x>s did, and an empty list returns [] with no statement.
- With no key or query and no record, read returns None and list returns [], running no statement.
- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.
Folder backend/devops/src/erp_devops/storage/spend/:
- internals/__init__.py and internals/budget/__init__.py (packages).
- internals/enums.py: @unique class BudgetRecord(StrEnum): NOTICE = 'notice', NOTICE_COUNT = 'notice-count', REQUEST_NOTICE = 'request-notice'.
- internals/budget/read.py: class BudgetReadOptions(TypedDict, total=False) with record: BudgetRecord; request: int; kind: BudgetNoticeKind; threshold_pct: int; amount_eur: Decimal.
- internals/budget/list.py: class BudgetListOptions(TypedDict, total=False) with record: BudgetRecord; offset: int; limit: int; request: int.
- budget.py: class BudgetRepository(SqlRepository[RequestBudget, int, RequestBudget, NoPayload, int]). The constructor, update and delete are unchanged.
  - create overloads: (self, payload: RequestBudget) -> RequestBudget; (self, payload: BudgetNotice) -> BudgetNotice; (self, payload: List[BudgetNotice]) -> List[BudgetNotice]. Implementation: async def create(self, payload: Union[RequestBudget, BudgetNotice, List[BudgetNotice]]) -> Union[RequestBudget, BudgetNotice, List[BudgetNotice]].
  - read overloads: (self, key: Optional[int] = None) -> Optional[RequestBudget]; (self, key: None = None, *, record: Literal[BudgetRecord.NOTICE], request: int, kind: BudgetNoticeKind, threshold_pct: int, amount_eur: Decimal) -> Optional[BudgetNotice]; (self, key: None = None, *, record: Literal[BudgetRecord.NOTICE_COUNT]) -> int. Implementation: async def read(self, key: Optional[int] = None, **kwargs: Unpack[BudgetReadOptions]) -> Union[Optional[RequestBudget], Optional[BudgetNotice], int].
  - list overloads: (self, query: Optional[int] = None) -> List[RequestBudget]; (self, query: None = None, *, record: Literal[BudgetRecord.NOTICE], offset: int, limit: int) -> List[BudgetNotice]; (self, query: None = None, *, record: Literal[BudgetRecord.REQUEST_NOTICE], request: int) -> List[BudgetNotice]. Implementation: async def list(self, query: Optional[int] = None, **kwargs: Unpack[BudgetListOptions]) -> Union[List[RequestBudget], List[BudgetNotice]].
  - Former call -> new call:
    - create_notice(n) and create_notices(ns) -> create(n) and create(ns)
    - read_notice((request, kind, threshold_pct, amount_eur)) -> read(record=BudgetRecord.NOTICE, request=request, kind=kind, threshold_pct=threshold_pct, amount_eur=amount_eur)
    - list_notices((offset, limit)) -> list(record=BudgetRecord.NOTICE, offset=offset, limit=limit)
    - read_notice_count() -> read(record=BudgetRecord.NOTICE_COUNT)
    - list_request_notices(request) -> list(record=BudgetRecord.REQUEST_NOTICE, request=request)

### <a id="k14"></a>K14: Tests of MeteringServerRepository on the erp_entities base

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K22](#k22), [K36](#k36), [K37](#k37) |

**Files** (only this task may change them in its wave):

- `backend/shared/metering/tests/storage/metering_server/test_metering_server.py`
- `backend/shared/metering/tests/storage/metering_server/test_metering_server_logs.py`
- `backend/shared/metering/tests/storage/metering_server/test_metering_server_request_id.py`
- `backend/shared/metering/tests/storage/metering_server/internals/metering_server/test_read.py`
- `tests/conventions/docstrings/backlog/backlog.txt`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/shared/metering/tests/storage/metering_server` loads them; the only expected error is the import of `erp_metering.storage.metering_server.internals.metering_server.read`, not written yet.

**Brief:**

D602 (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md, 'The shared libraries follow') puts `MeteringServerRepository` on the base of `erp_entities`, with the five names:
- `check_budget` becomes `read`;
- `reserve` becomes `create`;
- `settle` becomes `update`;
- `release` becomes `delete`.

1. Rewrite the three storage test files to these calls, as the interface maps them, keeping every behaviour against the stand-in server (HTTP routes, refusals, request-id header, logs).
2. Add tests for the new behaviours: the class subclasses `erp_entities.storage.base.BaseRepository`; `list` raises `SEOperationNotSupportedError` after its INFO line; `read()` without `paid_call` returns `None` and sends no request.
3. `internals/metering_server/test_read.py`: `MeteringServerReadOptions`' totality, keys and types.

4. `tests/conventions/docstrings/backlog/backlog.txt`: remove the lines of the three storage test files this task documents (`backend/shared/metering/tests/storage/metering_server/test_metering_server.py`, `test_metering_server_logs.py` and `test_metering_server_request_id.py`), since they now have their docstrings; keep every other line, the stand-in server file's included (the person's plan change of 2026-12-12).

The metering client's own tests need no change.

Interface (the tests and the code meet on it): Folder backend/shared/metering/src/erp_metering/storage/metering_server/:
- internals/__init__.py and internals/metering_server/__init__.py (packages).
- internals/metering_server/read.py: class MeteringServerReadOptions(TypedDict, total=False) with paid_call: PaidCall.
- metering_server.py: class MeteringServerRepository(BaseRepository[Union[BudgetCheck, Reservation, Settlement], RecordId, PaidCall, Settlement, NoPayload]), where BaseRepository is erp_entities.storage.base.BaseRepository. The constructor (http: httpx.AsyncClient, logger: Optional[Logger] = None), the ClassVars and _send are unchanged. The former private _unsupported(message, error) becomes _failure(self, message: str, error: Optional[Exception] = None) -> SEMeteringServerUnavailableError, so that the base's _unsupported(operation) is kept.
  - async def create(self, payload: PaidCall) -> Reservation: the former reserve. It raises SEMeteringReservationRefusedError on 409 and SEMeteringServerUnavailableError otherwise.
  - read overloads: (self, key: Optional[RecordId] = None) -> Optional[BudgetCheck], which returns None and sends no request when no paid_call is given (the key is not used: the server has no route that reads one reservation); (self, key: None = None, *, paid_call: PaidCall) -> BudgetCheck. Implementation, decorated @override: async def read(self, key: Optional[RecordId] = None, **kwargs: Unpack[MeteringServerReadOptions]) -> Optional[BudgetCheck]. This is the former check_budget. It raises SEMeteringServerUnavailableError.
  - async def update(self, key: RecordId, change: Settlement) -> Settlement: the former settle, posting to RESERVATIONS_PATH/&lt;key>/settlement. It raises SEMeteringServerUnavailableError.
  - async def delete(self, key: RecordId) -> None: the former release. It raises SEMeteringServerUnavailableError.
  - async def list(self, query: Optional[NoPayload] = None) -> List[Union[BudgetCheck, Reservation, Settlement]]: one INFO line, then raise self._unsupported('list').
  - Former call -> new call: check_budget(c) -> read(paid_call=c); reserve(c) -> create(c); settle(s) -> update(s.reservation_id, s); release(r) -> delete(r).
Module backend/shared/metering/src/erp_metering/service/metering/metering_client.py: MeteringClient keeps its methods and behaviour, and calls self.server.read(paid_call=...), create(...), update(reservation_id, Settlement(...)) and delete(reservation_id).

### <a id="k15"></a>K15: Tests of CountryPackRepository.read, now async, and of CountryRules

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K22](#k22), [K38](#k38), [K39](#k39) |

**Files** (only this task may change them in its wave):

- `backend/shared/country-rules/tests/storage/country_pack/test_country_pack.py`
- `backend/shared/country-rules/tests/service/country_rules/country_rules/conftest.py`
- `backend/shared/country-rules/tests/service/country_rules/country_rules/helpers.py`
- `backend/shared/country-rules/tests/service/country_rules/country_rules/test_country_rules_values_by_date.py`
- `backend/shared/country-rules/tests/service/country_rules/country_rules/test_country_rules_money_values.py`
- `backend/shared/country-rules/tests/service/country_rules/country_rules/test_country_rules_refusals.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/shared/country-rules/tests` loads them with no error.

**Brief:**

D602 (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md, 'The shared libraries follow') puts `CountryPackRepository` on the base of `erp_entities`: `get` becomes `read`, now `async`. The repository has no other operation, so `create`, `update`, `delete` and `list` are unsupported. `CountryRules.value` must await the read, so it becomes `async`, keeping its name and arguments (D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md, the services keep their named commands).

1. Rewrite `test_country_pack.py` to `await repository.read(country)`, keeping the refusals (invalid country, missing pack, unreadable pack) and the caching.
2. Add tests that the four unsupported operations raise `SEOperationNotSupportedError` and that `read()` with no key raises `SECountryPackNotFoundError`.
3. Rewrite the service tests to `await rules.value(...)`.

Async tests need no marker.

Interface (the tests and the code meet on it): Module backend/shared/country-rules/src/erp_country_rules/storage/country_pack/country_pack.py: class CountryPackRepository(BaseRepository[CountryPack, str, NoPayload, NoPayload, NoPayload]), where BaseRepository is erp_entities.storage.base.BaseRepository. The constructor (config: CountryRulesConfig, logger: Optional[Logger] = None), PACK_FILE_NAME, COUNTRY_PATTERN and packs are unchanged.
- async def read(self, key: Optional[str] = None) -> CountryPack: the former get. It raises SECountryPackNotFoundError (when key is None, when key is not two ASCII letters, or when there is no pack file) and SECountryPackUnreadable.
- async def create(self, payload: NoPayload) -> CountryPack; async def update(self, key: str, change: NoPayload) -> CountryPack; async def delete(self, key: str) -> None; async def list(self, query: Optional[NoPayload] = None) -> List[CountryPack]. Each is one INFO line, then raise self._unsupported('&lt;name>') (SEOperationNotSupportedError).
Module backend/shared/country-rules/src/erp_country_rules/service/country_rules/country_rules.py: class CountryRules, with an unchanged constructor. async def value(self, rule: str, country: str, date: datetime.date) -> Union[Money, Decimal] awaits self.repository.read(country) and raises SECountryPackNotFoundError, SECountryRuleNotFoundError and SECountryRuleNotInForceError, as before.

### <a id="k16"></a>K16: Service tests of agents, costs and audit calling the repositories' new form

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K40](#k40) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/service/agent/devops_agent/devops_agent/test_logs.py`
- `backend/devops/tests/service/agent/devops_agent/devops_agent/test_rights.py`
- `backend/devops/tests/service/agent/devops_agent/devops_agent/test_rights_changes.py`
- `backend/devops/tests/service/agent/devops_agent/devops_agent/test_run.py`
- `backend/devops/tests/service/agent/devops_agent/run_storage/test_run_statements.py`
- `backend/devops/tests/service/agent/devops_agent/run_storage/test_run_storage.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/devops/tests/service/agent` loads them; the only expected errors are imports of `erp_devops.storage.*.internals.enums`, not written yet.

**Brief:**

The services keep their named commands, and only their calls to the repositories change (D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md; D602: docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md). Acceptance criterion 7: the tests of the services pass, changed only where they call a repository.

In these test files, change only the lines that call a repository (`create_right`, `read_right`, `read_request_count`...) to the new forms the interface maps. Leave the calls to the services, the assertions and the behaviours as they are.

Interface (the tests and the code meet on it): The services keep their classes, methods and signatures: DevOpsAgentService (erp_devops/service/agent/devops_agent.py), the quality service (service/agent/quality.py), the cost service (service/spend/cost.py) and the audit service (service/platform/audit.py). Only their calls to the repositories change.
Enums: from erp_devops.storage.agent.internals.enums import AgentRecord (COST, COST_TOTAL, QUALITY_TOTALS, REQUEST_COUNT, REQUEST_NUMBER, RIGHT); from erp_devops.storage.platform.internals.enums import AuditRecord (COUNT).
Former call -> new call on DevOpsAgentRepository:
- create_right(right) -> create(right)
- read_right((repository, permission)) -> read(record=AgentRecord.RIGHT, repository=repository, permission=permission)
- list_rights(repository) -> list(record=AgentRecord.RIGHT, repository=repository)
- list_request_numbers(offset, limit) -> list(record=AgentRecord.REQUEST_NUMBER, offset=offset, limit=limit)
- read_request_count() -> read(record=AgentRecord.REQUEST_COUNT)
- list_costs(requests, eur_per_usd) -> list(record=AgentRecord.COST, requests=requests, eur_per_usd=eur_per_usd)
- read_cost_total(request, eur_per_usd) -> read(record=AgentRecord.COST_TOTAL, request=request, eur_per_usd=eur_per_usd)
- list_quality_totals(period_from, period_to) -> list(record=AgentRecord.QUALITY_TOTALS, period_from=period_from, period_to=period_to)
Former call -> new call on AuditRepository:
- create_entries(entries) -> create(entries)
- read_count(query) -> read(record=AuditRecord.COUNT, query=query)

### <a id="k17"></a>K17: Service and MCP tests of copies calling the repository's new form

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K41](#k41) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/service/copy/copy/test_construction.py`
- `backend/devops/tests/service/copy/copy/test_reads.py`
- `backend/devops/tests/service/copy/copy/tracking_copies.py`
- `backend/devops/tests/api/copy_mcp_server/test_copy_mcp_server.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/devops/tests/service/copy backend/devops/tests/api/copy_mcp_server` loads them; the only expected errors are imports of `erp_devops.storage.copy.internals.*`, not written yet.

**Brief:**

Only the calls to the repositories change (D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md; D602: docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md; criterion 7).

1. Change the `list_copy_reads` calls to the new form.
2. Rewrite `TrackingCopies` (`tracking_copies.py`). It must override only `read(self, key: Optional[RecordId] = None, **kwargs: Unpack[CopyReadOptions])`. It notes `read` when `kwargs.get('record')` is `None` and `read_part` when it is `CopyRecord.PART`, then delegates to `super().read(key, **kwargs)`.

The test helper may import `CopyReadOptions` (D602's import rule judges only `src/`). Keep every assertion on which reading the service used.

Interface (the tests and the code meet on it): The copy service (erp_devops/service/copy/copy.py) and CopyRefreshJob (service/jobs/copy_refresh_job.py) keep their classes, methods and signatures. Only their calls to CopyRepository change.
Enum: from erp_devops.storage.copy.internals.enums import CopyRecord (PART = 'part', READ = 'read'). Options: erp_devops.storage.copy.internals.copy.read.CopyReadOptions (record, run_id, tool, page).
CopyRepository.read: implementation read(self, key: Optional[RecordId] = None, **kwargs: Unpack[CopyReadOptions]); overload for parts: read(self, key: None = None, *, record: Literal[CopyRecord.PART], run_id: RecordId, tool: CopyTool, page: Optional[str] = None) -> Optional[MaskedCopy].
Former call -> new call:
- read_part(run_id, tool, page) -> read(record=CopyRecord.PART, run_id=run_id, tool=tool, page=page)
- create_copy_read(read) -> create(read)
- read_copy_read(run_id) -> read(record=CopyRecord.READ, run_id=run_id)
- list_copy_reads(run_id) -> list(record=CopyRecord.READ, run_id=run_id)

### <a id="k18"></a>K18: Service tests of vulnerability cases calling the repository's new form

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K42](#k42) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/service/github/vulnerability_case/concurrency/test_concurrent_cases.py`
- `backend/devops/tests/service/github/vulnerability_case/test_lifecycle.py`
- `backend/devops/tests/service/github/vulnerability_case/test_reports_and_alerts.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/devops/tests/service/github` loads them; the only expected errors are imports of `erp_devops.storage.*.internals.enums`, not written yet.

**Brief:**

Only the calls to the repositories change (D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md; D602: docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md; criterion 7).

In these files, change the calls on the `cases` repository (`cases.history(...)`, `cases.list_notices(...)`) to the new forms the interface maps. Calls to the service (`service.history(...)`) stay as they are: the service keeps its named commands.

Interface (the tests and the code meet on it): The services keep their classes, methods and signatures: VulnerabilityCaseService (erp_devops/service/github/vulnerability_case.py), the user feature service (service/github/user/feature.py) and the user ticket service (service/github/user/ticket/ticket.py). Only their calls to the repositories change.
Enums: from erp_devops.storage.github.vulnerability.internals.enums import VulnerabilityCaseRecord (ALERTED, COUNTS, HISTORY, NOTICE); from erp_devops.storage.request.internals.enums import RequestRecord (FEATURE_FILING, TICKET_FILING, WAITING, ...).
Former call -> new call on VulnerabilityCaseRepository:
- read_for_update(key) -> read(key, for_update=True)
- read_counts(query) -> read(record=VulnerabilityCaseRecord.COUNTS, listing=query)
- list_alerted(after, limit) -> list(record=VulnerabilityCaseRecord.ALERTED, after=after, limit=limit)
- history(key) -> list(record=VulnerabilityCaseRecord.HISTORY, advisory=key)
- create_notice(n) and create_notices(ns) -> create(n) and create(ns)
- list_notices(advisory) -> list(record=VulnerabilityCaseRecord.NOTICE, advisory=advisory)
Former call -> new call on RequestRepository:
- list_ticket_filings(tickets) -> list(record=RequestRecord.TICKET_FILING, tickets=tickets)
- list_feature_filings(features) -> list(record=RequestRecord.FEATURE_FILING, features=features)
- read_waiting() -> read(record=RequestRecord.WAITING)

### <a id="k19"></a>K19: Service tests of requests, statuses and votes calling the repositories' new form

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K43](#k43) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/service/request/status/customer/test_comments.py`
- `backend/devops/tests/service/request/status/customer/test_factory_offer_choice.py`
- `backend/devops/tests/service/request/status/customer/test_ratings.py`
- `backend/devops/tests/service/request/status/test_changes.py`
- `backend/devops/tests/service/request/status/test_factory_offer.py`
- `backend/devops/tests/service/request/status/test_github_events.py`
- `backend/devops/tests/service/request/status/test_notices.py`
- `backend/devops/tests/service/request/status/transactions/test_atomic_changes.py`
- `backend/devops/tests/service/request/status/transactions/failing_notices.py`
- `backend/devops/tests/service/request/vote/concurrency/test_concurrent_votes.py`
- `backend/devops/tests/service/request/vote/test_threshold.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/devops/tests/service/request` loads them; the only expected errors are imports of `erp_devops.storage.request.internals.enums`, not written yet.

**Brief:**

Only the calls to the repositories change (D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md; D602: docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md; criterion 7).

1. Change the calls on `statuses`, `votes`, `notices` and `requests` repositories (`list_notices`, `list_webhooks`, `list_comments`, `read_rating`, `read_offer_choice`, `read_vote_count`...) to the new forms the interface maps. Calls to the services (`service.list_notices(...)`, `service.list_declined(...)`, `service.list_comments(...)`) stay as they are.
2. Rewrite `FailingNoticeRepository` (`failing_notices.py`) so it overrides only `create(self, payload)`. It raises `SEDatabaseRefusedError` when the payload is a `RequestNotice` or a list of them, and otherwise delegates to `super().create(payload)`.

Interface (the tests and the code meet on it): The services keep their classes, methods and signatures: the request service (erp_devops/service/request/request.py), RequestStatusService (service/request/status.py) and RequestVoteService (service/request/vote.py). Only their calls to the repositories change.
Enums: from erp_devops.storage.request.internals.enums import RequestRecord, RequestStatusRecord, RequestVoteRecord.
Former call -> new call on RequestRepository:
- read_counts(query) -> read(record=RequestRecord.COUNTS, listing=query)
- read_reported(request, company) -> read(record=RequestRecord.REPORTED, request=request, company=company)
- list_reporters(request) -> list(record=RequestRecord.REPORTER, request=request)
Former call -> new call on RequestStatusRepository:
- read_for_update(key) -> read(key, for_update=True)
- list_planned(release, after, limit) -> list(record=RequestStatusRecord.PLANNED, release=release, after=after, limit=limit)
- list_declined(offset, limit) -> list(record=RequestStatusRecord.DECLINED, offset=offset, limit=limit)
- read_declined_count() -> read(record=RequestStatusRecord.DECLINED_COUNT)
- list_company_items(query) -> list(record=RequestStatusRecord.COMPANY_ITEM, listing=query)
- read_company_counts(query) -> read(record=RequestStatusRecord.COMPANY_COUNTS, listing=query)
- create_notice(n), create_notices(ns), create_webhook(w), create_webhooks(ws), create_comment(c), create_rating(r) and create_offer_choice(c) -> create(&lt;same argument>)
- list_notices(company, channel, offset, limit) -> list(record=RequestStatusRecord.NOTICE, company=company, channel=channel, offset=offset, limit=limit)
- read_notice_count(company, channel) -> read(record=RequestStatusRecord.NOTICE_COUNT, company=company, channel=channel)
- read_offer_notice(request, company) -> read(record=RequestStatusRecord.OFFER_NOTICE, request=request, company=company)
- list_webhooks(request) -> list(record=RequestStatusRecord.WEBHOOK, request=request)
- list_comments(request, company) -> list(record=RequestStatusRecord.COMMENT, request=request, company=company)
- read_rating(request, company) -> read(record=RequestStatusRecord.RATING, request=request, company=company)
- read_offer_choice(request, company) -> read(record=RequestStatusRecord.OFFER_CHOICE, request=request, company=company)
Former call -> new call on RequestVoteRepository:
- read_vote_count(request) -> read(record=RequestVoteRecord.COUNT, request=request)
- list_tallies(requests, company) -> list(record=RequestVoteRecord.TALLY, requests=requests, company=company)
- list_lines(query) -> list(record=RequestVoteRecord.LINE, listing=query)
- read_line_counts(query) -> read(record=RequestVoteRecord.LINE_COUNTS, listing=query)
- read_dated_count(query, since, until) -> read(record=RequestVoteRecord.DATED_COUNT, listing=query, since=since, until=until)
RequestStatusRepository.create implementation: async def create(self, payload: Union[RequestStatus, RequestNotice, List[RequestNotice], RequestWebhook, List[RequestWebhook], RequestComment, RequestRating, RequestOfferChoice]).

### <a id="k20"></a>K20: Service tests of budgets calling the repository's new form

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K44](#k44) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/service/spend/budget/budget/test_notices.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/devops/tests/service/spend/budget` loads it with no error.

**Brief:**

Only the calls to the repositories change (D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md; D602: docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md; criterion 7).

Change `budget_repository.create_notices(...)` to the new form. Calls to the service (`budget_service.list_notices(page, size)`) stay as they are.

Interface (the tests and the code meet on it): BudgetService (erp_devops/service/spend/budget.py) keeps its class, methods and signatures. Only its calls to BudgetRepository change.
Enum: from erp_devops.storage.spend.internals.enums import BudgetRecord (NOTICE, NOTICE_COUNT, REQUEST_NOTICE).
Former call -> new call:
- create_notice(n) and create_notices(ns) -> create(n) and create(ns)
- read_notice((request, kind, threshold_pct, amount_eur)) -> read(record=BudgetRecord.NOTICE, request=request, kind=kind, threshold_pct=threshold_pct, amount_eur=amount_eur)
- list_notices((offset, limit)) -> list(record=BudgetRecord.NOTICE, offset=offset, limit=limit)
- read_notice_count() -> read(record=BudgetRecord.NOTICE_COUNT)
- list_request_notices(request) -> list(record=BudgetRecord.REQUEST_NOTICE, request=request)

### <a id="k21"></a>K21: Performance tests calling the repositories' new form

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | none |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/performance/measured_calls.py`
- `backend/devops/tests/performance/test_plans.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/devops/tests/performance` loads them; the only expected errors are imports of `erp_devops.storage.*.internals.enums`, not written yet.

**Brief:**

The performance tests measure the query plans and statements of the repositories' reads. Acceptance criterion 5 of TICKET.md: the number of SQL statements of each operation is unchanged (D602: docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md).

Rewrite every call of a former named method in `measured_calls.py` and `test_plans.py` to the new form the interface maps, keeping the measured cases, their names and their expected plans.

Interface (the tests and the code meet on it): Enums (each in the internals/enums.py of its storage folder of erp_devops): AgentRecord (storage/agent), CopyRecord (storage/copy), AuditRecord (storage/platform), RequestRecord, RequestStatusRecord and RequestVoteRecord (storage/request), BudgetRecord (storage/spend).
Former call -> new call:
- RequestRepository:
  - read_counts(q) -> read(record=RequestRecord.COUNTS, listing=q)
  - read_reported(r, c) -> read(record=RequestRecord.REPORTED, request=r, company=c)
  - list_reporters(r) -> list(record=RequestRecord.REPORTER, request=r)
  - read_waiting() -> read(record=RequestRecord.WAITING)
  - list_ticket_filings(t) -> list(record=RequestRecord.TICKET_FILING, tickets=t)
  - list_feature_filings(f) -> list(record=RequestRecord.FEATURE_FILING, features=f)
- RequestStatusRepository:
  - list_planned(rel, after, limit) -> list(record=RequestStatusRecord.PLANNED, release=rel, after=after, limit=limit)
  - list_declined(o, l) -> list(record=RequestStatusRecord.DECLINED, offset=o, limit=l)
  - read_declined_count() -> read(record=RequestStatusRecord.DECLINED_COUNT)
  - list_company_items(q) -> list(record=RequestStatusRecord.COMPANY_ITEM, listing=q)
  - read_company_counts(q) -> read(record=RequestStatusRecord.COMPANY_COUNTS, listing=q)
  - list_notices(c, ch, o, l) -> list(record=RequestStatusRecord.NOTICE, company=c, channel=ch, offset=o, limit=l)
  - read_notice_count(c, ch) -> read(record=RequestStatusRecord.NOTICE_COUNT, company=c, channel=ch)
  - read_offer_notice(r, c) -> read(record=RequestStatusRecord.OFFER_NOTICE, request=r, company=c)
  - list_comments(r, c) -> list(record=RequestStatusRecord.COMMENT, request=r, company=c)
  - list_webhooks(r) -> list(record=RequestStatusRecord.WEBHOOK, request=r)
- RequestVoteRepository:
  - read_vote_count(r) -> read(record=RequestVoteRecord.COUNT, request=r)
  - list_tallies(rs, c) -> list(record=RequestVoteRecord.TALLY, requests=rs, company=c)
  - list_lines(q) -> list(record=RequestVoteRecord.LINE, listing=q)
  - read_line_counts(q) -> read(record=RequestVoteRecord.LINE_COUNTS, listing=q)
- DevOpsAgentRepository:
  - list_request_numbers(o, l) -> list(record=AgentRecord.REQUEST_NUMBER, offset=o, limit=l)
  - read_request_count() -> read(record=AgentRecord.REQUEST_COUNT)
  - list_costs(rs, e) -> list(record=AgentRecord.COST, requests=rs, eur_per_usd=e)
  - read_cost_total(r, e) -> read(record=AgentRecord.COST_TOTAL, request=r, eur_per_usd=e)
  - list_quality_totals(f, t) -> list(record=AgentRecord.QUALITY_TOTALS, period_from=f, period_to=t)
- AuditRepository: read_count(q) -> read(record=AuditRecord.COUNT, query=q)
- BudgetRepository:
  - list_notices((o, l)) -> list(record=BudgetRecord.NOTICE, offset=o, limit=l)
  - read_notice_count() -> read(record=BudgetRecord.NOTICE_COUNT)
  - list_request_notices(r) -> list(record=BudgetRecord.REQUEST_NOTICE, request=r)
- CopyRepository:
  - read_part(run, tool, page) -> read(record=CopyRecord.PART, run_id=run, tool=tool, page=page)
  - list_copy_reads(run) -> list(record=CopyRecord.READ, run_id=run)

### <a id="k22"></a>K22: erp-entities as a dependency of metering and country-rules

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K14](#k14), [K15](#k15) | [K36](#k36), [K38](#k38) |

**Files** (only this task may change them in its wave):

- `backend/shared/metering/pyproject.toml`
- `backend/shared/country-rules/pyproject.toml`
- `uv.lock`

**Done when:** `uv lock --check` passes and `uv sync` installs `erp-entities` with `erp-metering` and `erp-country-rules`.

**Brief:**

D602 (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md, 'The shared libraries follow') puts `CountryPackRepository` and `MeteringServerRepository` on the base of `erp_entities`.

1. Add `erp-entities` to the `dependencies` of `backend/shared/metering/pyproject.toml` and `backend/shared/country-rules/pyproject.toml`, with `erp-entities = { workspace = true }` under `[tool.uv.sources]`, as `backend/platform/pyproject.toml` does.
2. Run `uv lock` to refresh `uv.lock`, and change nothing else.

You are the only task of this ticket that owns `uv.lock`.

### <a id="k23"></a>K23: The devops repository base takes typed options

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K04](#k04) | [K25](#k25), [K27](#k27), [K28](#k28), [K29](#k29), [K30](#k30), [K32](#k32), [K33](#k33), [K34](#k34), [K35](#k35), [K45](#k45), [K46](#k46) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/bases/base.py`
- `backend/devops/src/erp_devops/storage/bases/internals/__init__.py`
- `backend/devops/src/erp_devops/storage/bases/internals/options.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/storage/bases -n 2` passes. `uv run mypy backend/devops/src` reports no error in `storage/bases/`. `uv run ruff check backend/devops/src/erp_devops/storage/bases` passes.

**Brief:**

Apply 'The bases take options' of D602 (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md) to the devops base, which is devops's own copy apart from `erp_entities` (D388, D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md).

1. Create `storage/bases/internals/options.py` with the empty `RepositoryOptions`.
2. Re-declare the five abstract operations in `BaseRepository`, with `**kwargs: Unpack[RepositoryOptions]` and an optional key for `read` and query for `list`.
3. Leave `EntityOperations` (utils/entities/operations.py) and `SqlRepository` unchanged.

Use Google docstrings, the banners and the import groups of AGENT.md. Use `Unpack` and `TypedDict` from `typing`. The subclasses get mypy errors until K25 and K27 to K35 land: those files are not yours (TKT-19).

Interface (the tests and the code meet on it): Module backend/devops/src/erp_devops/storage/bases/internals/options.py (package backend/devops/src/erp_devops/storage/bases/internals/__init__.py):
- class RepositoryOptions(TypedDict, total=False): no key. It is the options of every operation of the devops repository base (D602).
Module backend/devops/src/erp_devops/storage/bases/base.py, class BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](EntityOperations[RecordT, KeyT, CreateT, ChangeT, QueryT, List[RecordT]]). The type parameters are unchanged, and EntityOperations and SqlRepository are unchanged.
- @abstractmethod async def create(self, payload: CreateT, **kwargs: Unpack[RepositoryOptions]) -> RecordT
- @abstractmethod async def read(self, key: Optional[KeyT] = None, **kwargs: Unpack[RepositoryOptions]) -> Optional[RecordT]
- @abstractmethod async def update(self, key: KeyT, change: ChangeT, **kwargs: Unpack[RepositoryOptions]) -> RecordT
- @abstractmethod async def delete(self, key: KeyT, **kwargs: Unpack[RepositoryOptions]) -> None
- @abstractmethod async def list(self, query: Optional[QueryT] = None, **kwargs: Unpack[RepositoryOptions]) -> List[RecordT]
The devops repositories without options keep their bodies and get only these signatures. A key or query of None reads nothing: read returns None and list returns [], with no statement. Where the key type is None or the query type is NoPayload, None keeps its former meaning.
- CompanySourceRepository (erp_devops/storage/copy/company_source.py): async def read(self, key: Optional[CompanyId] = None) -> Optional[CompanySource]; async def list(self, query: Optional[NoPayload] = None) -> List[CompanySource]
- UserTicketRepository (erp_devops/storage/github/user/ticket/ticket.py): async def read(self, key: Optional[int] = None) -> Optional[ReadIssue]; async def list(self, query: Optional[GithubIssueQuery] = None) -> List[ReadIssue]
- VulnerabilityRepository (erp_devops/storage/github/vulnerability/vulnerability.py): async def read(self, key: Optional[str] = None) -> Optional[GithubAdvisory]; async def list(self, query: Optional[NoPayload] = None) -> List[GithubAdvisory]
- ConfigurationRepository (erp_devops/storage/platform/configuration.py): async def read(self, key: None = None) -> Optional[RawConfiguration]; async def list(self, query: Optional[NoPayload] = None) -> List[RawConfiguration]
The create, update and delete of these four are unchanged. An unsupported operation is still an INFO line followed by raise self._unsupported('&lt;name>').

### <a id="k24"></a>K24: The erp_entities repository base takes typed options

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K05](#k05) | [K26](#k26), [K36](#k36), [K38](#k38), [K45](#k45), [K47](#k47) |

**Files** (only this task may change them in its wave):

- `backend/shared/entities/src/erp_entities/storage/base.py`
- `backend/shared/entities/src/erp_entities/storage/internals/__init__.py`
- `backend/shared/entities/src/erp_entities/storage/internals/options.py`

**Done when:** `uv run --package erp-entities pytest backend/shared/entities/tests -n 2` passes. `uv run mypy backend/shared/entities/src` reports no error. `uv run ruff check backend/shared/entities` passes.

**Brief:**

Apply 'The bases take options' of D602 (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md: 'erp_entities has its own' `RepositoryOptions`) to `erp_entities.storage.base.BaseRepository` (D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md).

1. Create `storage/internals/options.py` with the empty `RepositoryOptions`.
2. Give each of the five abstract operations its `**kwargs: Unpack[RepositoryOptions]`, with an optional key for `read` and query for `list`.
3. Leave `BaseService` unchanged.

The platform repositories are converted by K26, and metering and country packs by K36 and K38.

Interface (the tests and the code meet on it): Module backend/shared/entities/src/erp_entities/storage/internals/options.py (package backend/shared/entities/src/erp_entities/storage/internals/__init__.py):
- class RepositoryOptions(TypedDict, total=False): no key.
Module backend/shared/entities/src/erp_entities/storage/base.py, class BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC). The type parameters, logger and _unsupported(self, operation: str) -> SEOperationNotSupportedError are unchanged.
- @abstractmethod async def create(self, payload: CreateT, **kwargs: Unpack[RepositoryOptions]) -> RecordT
- @abstractmethod async def read(self, key: Optional[KeyT] = None, **kwargs: Unpack[RepositoryOptions]) -> Optional[RecordT]
- @abstractmethod async def update(self, key: KeyT, change: ChangeT, **kwargs: Unpack[RepositoryOptions]) -> RecordT
- @abstractmethod async def delete(self, key: KeyT, **kwargs: Unpack[RepositoryOptions]) -> None
- @abstractmethod async def list(self, query: Optional[QueryT] = None, **kwargs: Unpack[RepositoryOptions]) -> List[RecordT]
Platform repositories (backend/platform/src/erp_platform/storage/), bodies unchanged:
- ContractRepository (contract/contract.py): async def read(self, key: Optional[Path] = None) -> Optional[OpenApiDocument], where None returns None and reads no file; async def list(self, query: Optional[NoPayload] = None) -> List[OpenApiDocument]
- ProblemRepository (problem/problem.py): async def read(self, key: None = None) -> Optional[ErrorCatalog]; async def list(self, query: Optional[NoPayload] = None) -> List[ErrorCatalog]
The create, update and delete of both are unchanged.

### <a id="k31"></a>K31: The enums of the request folder's internals

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K10](#k10) | [K32](#k32), [K33](#k33), [K34](#k34), [K46](#k46) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/request/internals/__init__.py`
- `backend/devops/src/erp_devops/storage/request/internals/enums.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/storage/request/internals/test_enums.py -n 2` passes, and ruff and mypy pass on the two files.

**Brief:**

D602 (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md, 'The layout': `request/` holds three repositories) gives `storage/request/internals/` one `enums.py` for its three repositories.

Write that file with the three `@unique` `StrEnum`s pinned below, sorted by name, members listed under `Attributes:`, with kebab-case values. Add the package's `__init__.py`. Do not touch the repositories: K32, K33 and K34 convert them.

Interface (the tests and the code meet on it): Common form of D602 for the repository below:
- Each options class is class &lt;Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).
- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[&lt;Options>].
- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case &lt;Enum>.&lt;MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _&lt;former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.
- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_&lt;x>s did, and an empty list returns [] with no statement.
- With no key or query and no record, read returns None and list returns [], running no statement.
- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.
Folder backend/devops/src/erp_devops/storage/request/:
- internals/__init__.py and internals/request/__init__.py (packages).
- internals/enums.py holds three enums, sorted by name:
  - @unique class RequestRecord(StrEnum): COUNTS = 'counts', FEATURE_FILING = 'feature-filing', REPORTED = 'reported', REPORTER = 'reporter', TICKET_FILING = 'ticket-filing', WAITING = 'waiting'.
  - @unique class RequestStatusRecord(StrEnum): COMMENT = 'comment', COMPANY_COUNTS = 'company-counts', COMPANY_ITEM = 'company-item', DECLINED = 'declined', DECLINED_COUNT = 'declined-count', NOTICE = 'notice', NOTICE_COUNT = 'notice-count', OFFER_CHOICE = 'offer-choice', OFFER_NOTICE = 'offer-notice', PLANNED = 'planned', RATING = 'rating', WEBHOOK = 'webhook'.
  - @unique class RequestVoteRecord(StrEnum): COUNT = 'count', DATED_COUNT = 'dated-count', LINE = 'line', LINE_COUNTS = 'line-counts', TALLY = 'tally'.
- internals/request/read.py: class RequestReadOptions(TypedDict, total=False) with record: RequestRecord; listing: ListingQuery; request: int; company: CompanyId.
- internals/request/list.py: class RequestListOptions(TypedDict, total=False) with record: RequestRecord; request: int; tickets: List[int]; features: List[int].
- request.py: class RequestRepository(SqlRepository[IntakeRecord, RecordId, IntakeRecord, IntakeRecord, ListingQuery]). The constructor, create, update and delete are unchanged.
  - read overloads: (self, key: Optional[RecordId] = None) -> Optional[IntakeRecord]; (self, key: None = None, *, record: Literal[RequestRecord.COUNTS], listing: ListingQuery) -> ListingCounts; (self, key: None = None, *, record: Literal[RequestRecord.REPORTED], request: int, company: CompanyId) -> Optional[IntakeRecord]; (self, key: None = None, *, record: Literal[RequestRecord.WAITING]) -> Optional[IntakeRecord]. Implementation: async def read(self, key: Optional[RecordId] = None, **kwargs: Unpack[RequestReadOptions]) -> Union[Optional[IntakeRecord], ListingCounts].
  - list overloads: (self, query: Optional[ListingQuery] = None) -> List[IntakeRecord]; (self, query: None = None, *, record: Literal[RequestRecord.REPORTER], request: int) -> List[IntakeRecord]; (self, query: None = None, *, record: Literal[RequestRecord.TICKET_FILING], tickets: List[int]) -> List[IntakeFiling]; (self, query: None = None, *, record: Literal[RequestRecord.FEATURE_FILING], features: List[int]) -> List[IntakeFiling]. Implementation: async def list(self, query: Optional[ListingQuery] = None, **kwargs: Unpack[RequestListOptions]) -> Union[List[IntakeRecord], List[IntakeFiling]].
  - Former call -> new call:
    - read_counts(query) -> read(record=RequestRecord.COUNTS, listing=query)
    - read_reported(request, company) -> read(record=RequestRecord.REPORTED, request=request, company=company)
    - list_reporters(request) -> list(record=RequestRecord.REPORTER, request=request)
    - read_waiting() -> read(record=RequestRecord.WAITING)
    - list_ticket_filings(tickets) -> list(record=RequestRecord.TICKET_FILING, tickets=tickets)
    - list_feature_filings(features) -> list(record=RequestRecord.FEATURE_FILING, features=features)

### <a id="k25"></a>K25: The devops repositories without options follow their base

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K04](#k04), [K23](#k23) | [K45](#k45), [K46](#k46) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/copy/company_source.py`
- `backend/devops/src/erp_devops/storage/github/user/ticket/ticket.py`
- `backend/devops/src/erp_devops/storage/github/vulnerability/vulnerability.py`
- `backend/devops/src/erp_devops/storage/platform/configuration.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/storage/bases backend/devops/tests/storage/copy/company_source backend/devops/tests/storage/github/user backend/devops/tests/storage/github/vulnerability/vulnerability backend/devops/tests/storage/platform/configuration -n 2` passes, and `uv run mypy backend/devops/src` reports no error in these four files.

**Brief:**

These four repositories already have only the five operations (D602: docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md). The base now makes `read`'s key and `list`'s query optional, so give their overrides the pinned signatures to keep them compatible with the base, and keep their bodies:
- a `None` key or query reads nothing (`None` or `[]`, no statement and no HTTP call), after the INFO `Start` line;
- where the key type is `None` or the query type is `NoPayload`, `None` keeps its former meaning.

Add no option and no other method.

Interface (the tests and the code meet on it): Module backend/devops/src/erp_devops/storage/bases/internals/options.py (package backend/devops/src/erp_devops/storage/bases/internals/__init__.py):
- class RepositoryOptions(TypedDict, total=False): no key. It is the options of every operation of the devops repository base (D602).
Module backend/devops/src/erp_devops/storage/bases/base.py, class BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](EntityOperations[RecordT, KeyT, CreateT, ChangeT, QueryT, List[RecordT]]). The type parameters are unchanged, and EntityOperations and SqlRepository are unchanged.
- @abstractmethod async def create(self, payload: CreateT, **kwargs: Unpack[RepositoryOptions]) -> RecordT
- @abstractmethod async def read(self, key: Optional[KeyT] = None, **kwargs: Unpack[RepositoryOptions]) -> Optional[RecordT]
- @abstractmethod async def update(self, key: KeyT, change: ChangeT, **kwargs: Unpack[RepositoryOptions]) -> RecordT
- @abstractmethod async def delete(self, key: KeyT, **kwargs: Unpack[RepositoryOptions]) -> None
- @abstractmethod async def list(self, query: Optional[QueryT] = None, **kwargs: Unpack[RepositoryOptions]) -> List[RecordT]
The devops repositories without options keep their bodies and get only these signatures. A key or query of None reads nothing: read returns None and list returns [], with no statement. Where the key type is None or the query type is NoPayload, None keeps its former meaning.
- CompanySourceRepository (erp_devops/storage/copy/company_source.py): async def read(self, key: Optional[CompanyId] = None) -> Optional[CompanySource]; async def list(self, query: Optional[NoPayload] = None) -> List[CompanySource]
- UserTicketRepository (erp_devops/storage/github/user/ticket/ticket.py): async def read(self, key: Optional[int] = None) -> Optional[ReadIssue]; async def list(self, query: Optional[GithubIssueQuery] = None) -> List[ReadIssue]
- VulnerabilityRepository (erp_devops/storage/github/vulnerability/vulnerability.py): async def read(self, key: Optional[str] = None) -> Optional[GithubAdvisory]; async def list(self, query: Optional[NoPayload] = None) -> List[GithubAdvisory]
- ConfigurationRepository (erp_devops/storage/platform/configuration.py): async def read(self, key: None = None) -> Optional[RawConfiguration]; async def list(self, query: Optional[NoPayload] = None) -> List[RawConfiguration]
The create, update and delete of these four are unchanged. An unsupported operation is still an INFO line followed by raise self._unsupported('&lt;name>').

### <a id="k26"></a>K26: The platform repositories follow their base

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K05](#k05), [K24](#k24) | [K45](#k45), [K47](#k47) |

**Files** (only this task may change them in its wave):

- `backend/platform/src/erp_platform/storage/contract/contract.py`
- `backend/platform/src/erp_platform/storage/problem/problem.py`

**Done when:** `uv run --package platform pytest backend/platform/tests -n 2` passes, and `uv run mypy backend/platform/src` reports no error.

**Brief:**

The repositories of `platform` follow their base (TICKET.md, What it delivers; D602: docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md).

Give `ContractRepository` and `ProblemRepository` the pinned `read` and `list` signatures, and keep every body and behaviour. Acceptance criterion 6: the OpenAPI document of `platform` is unchanged.

Interface (the tests and the code meet on it): Module backend/shared/entities/src/erp_entities/storage/internals/options.py (package backend/shared/entities/src/erp_entities/storage/internals/__init__.py):
- class RepositoryOptions(TypedDict, total=False): no key.
Module backend/shared/entities/src/erp_entities/storage/base.py, class BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC). The type parameters, logger and _unsupported(self, operation: str) -> SEOperationNotSupportedError are unchanged.
- @abstractmethod async def create(self, payload: CreateT, **kwargs: Unpack[RepositoryOptions]) -> RecordT
- @abstractmethod async def read(self, key: Optional[KeyT] = None, **kwargs: Unpack[RepositoryOptions]) -> Optional[RecordT]
- @abstractmethod async def update(self, key: KeyT, change: ChangeT, **kwargs: Unpack[RepositoryOptions]) -> RecordT
- @abstractmethod async def delete(self, key: KeyT, **kwargs: Unpack[RepositoryOptions]) -> None
- @abstractmethod async def list(self, query: Optional[QueryT] = None, **kwargs: Unpack[RepositoryOptions]) -> List[RecordT]
Platform repositories (backend/platform/src/erp_platform/storage/), bodies unchanged:
- ContractRepository (contract/contract.py): async def read(self, key: Optional[Path] = None) -> Optional[OpenApiDocument], where None returns None and reads no file; async def list(self, query: Optional[NoPayload] = None) -> List[OpenApiDocument]
- ProblemRepository (problem/problem.py): async def read(self, key: None = None) -> Optional[ErrorCatalog]; async def list(self, query: Optional[NoPayload] = None) -> List[ErrorCatalog]
The create, update and delete of both are unchanged.

### <a id="k27"></a>K27: DevOpsAgentRepository: its named methods become typed options

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K06](#k06), [K23](#k23) | [K40](#k40), [K46](#k46) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/agent/devops_agent.py`
- `backend/devops/src/erp_devops/storage/agent/internals/__init__.py`
- `backend/devops/src/erp_devops/storage/agent/internals/enums.py`
- `backend/devops/src/erp_devops/storage/agent/internals/devops_agent/__init__.py`
- `backend/devops/src/erp_devops/storage/agent/internals/devops_agent/read.py`
- `backend/devops/src/erp_devops/storage/agent/internals/devops_agent/list.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/storage/agent -n 2` passes. `uv run mypy backend/devops/src` reports no error in `storage/agent/`. `uv run ruff check backend/devops/src/erp_devops/storage/agent` passes.

**Brief:**

Apply D602 to `DevOpsAgentRepository` (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md; its own example is `self.agents.list(record=AgentRecord.RIGHT, repository=...)`). Use the layout D602 gives for `storage/agent/` and the common form pinned in the interface. Also follow docs/technical/architecture/service-and-repository-layers.md and AGENT.md (logs, docstrings, banners, sync methods before async ones).

The former named methods become private helpers that run the same SQL statements (criterion 5). Write no `Any` and no `Dict` in a signature (criterion 4).

The services call the former names until K40: their mypy errors are not yours to fix (TKT-19). `tests/conventions/repository_options/test_option_typing.py` (K01) checks your `list` overloads with mypy.

Interface (the tests and the code meet on it): Common form of D602 for the repository below:
- Each options class is class &lt;Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).
- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[&lt;Options>].
- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case &lt;Enum>.&lt;MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _&lt;former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.
- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_&lt;x>s did, and an empty list returns [] with no statement.
- With no key or query and no record, read returns None and list returns [], running no statement.
- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.
Folder backend/devops/src/erp_devops/storage/agent/:
- internals/__init__.py and internals/devops_agent/__init__.py (packages).
- internals/enums.py: @unique class AgentRecord(StrEnum): COST = 'cost', COST_TOTAL = 'cost-total', QUALITY_TOTALS = 'quality-totals', REQUEST_COUNT = 'request-count', REQUEST_NUMBER = 'request-number', RIGHT = 'right'.
- internals/devops_agent/read.py: class AgentReadOptions(TypedDict, total=False) with record: AgentRecord; repository: str; permission: AgentPermission; request: int; eur_per_usd: Decimal.
- internals/devops_agent/list.py: class AgentListOptions(TypedDict, total=False) with record: AgentRecord; repository: str; offset: int; limit: int; requests: List[int]; eur_per_usd: Decimal; period_from: datetime; period_to: datetime.
- devops_agent.py: class DevOpsAgentRepository(SqlRepository[DevOpsAgentRun, RecordId, DevOpsAgentRun, NoPayload, int]). The constructor, update and delete are unchanged.
  - create overloads: (self, payload: DevOpsAgentRun) -> DevOpsAgentRun; (self, payload: DevOpsAgentRight) -> DevOpsAgentRight. Implementation: async def create(self, payload: Union[DevOpsAgentRun, DevOpsAgentRight]) -> Union[DevOpsAgentRun, DevOpsAgentRight].
  - read overloads: (self, key: Optional[RecordId] = None) -> Optional[DevOpsAgentRun]; (self, key: None = None, *, record: Literal[AgentRecord.RIGHT], repository: str, permission: AgentPermission) -> Optional[DevOpsAgentRight]; (self, key: None = None, *, record: Literal[AgentRecord.REQUEST_COUNT]) -> int; (self, key: None = None, *, record: Literal[AgentRecord.COST_TOTAL], request: int, eur_per_usd: Decimal) -> Decimal. Implementation: async def read(self, key: Optional[RecordId] = None, **kwargs: Unpack[AgentReadOptions]) -> Union[Optional[DevOpsAgentRun], Optional[DevOpsAgentRight], int, Decimal].
  - list overloads: (self, query: Optional[int] = None) -> List[DevOpsAgentRun]; (self, query: None = None, *, record: Literal[AgentRecord.RIGHT], repository: str) -> List[DevOpsAgentRight]; (self, query: None = None, *, record: Literal[AgentRecord.REQUEST_NUMBER], offset: int, limit: int) -> List[int]; (self, query: None = None, *, record: Literal[AgentRecord.COST], requests: List[int], eur_per_usd: Decimal) -> List[RunCost]; (self, query: None = None, *, record: Literal[AgentRecord.QUALITY_TOTALS], period_from: datetime, period_to: datetime) -> List[QualityTotals]. Implementation: async def list(self, query: Optional[int] = None, **kwargs: Unpack[AgentListOptions]) -> Union[List[DevOpsAgentRun], List[DevOpsAgentRight], List[int], List[RunCost], List[QualityTotals]].
  - Former call -> new call:
    - create_right(right) -> create(right)
    - read_right((repository, permission)) -> read(record=AgentRecord.RIGHT, repository=repository, permission=permission)
    - list_rights(repository) -> list(record=AgentRecord.RIGHT, repository=repository)
    - list_request_numbers(offset, limit) -> list(record=AgentRecord.REQUEST_NUMBER, offset=offset, limit=limit)
    - read_request_count() -> read(record=AgentRecord.REQUEST_COUNT)
    - list_costs(requests, eur_per_usd) -> list(record=AgentRecord.COST, requests=requests, eur_per_usd=eur_per_usd)
    - read_cost_total(request, eur_per_usd) -> read(record=AgentRecord.COST_TOTAL, request=request, eur_per_usd=eur_per_usd)
    - list_quality_totals(period_from, period_to) -> list(record=AgentRecord.QUALITY_TOTALS, period_from=period_from, period_to=period_to)

### <a id="k28"></a>K28: CopyRepository: its named methods become typed options

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K07](#k07), [K23](#k23) | [K41](#k41), [K46](#k46) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/copy/copy.py`
- `backend/devops/src/erp_devops/storage/copy/internals/__init__.py`
- `backend/devops/src/erp_devops/storage/copy/internals/enums.py`
- `backend/devops/src/erp_devops/storage/copy/internals/copy/__init__.py`
- `backend/devops/src/erp_devops/storage/copy/internals/copy/read.py`
- `backend/devops/src/erp_devops/storage/copy/internals/copy/list.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/storage/copy -n 2` passes. `uv run mypy backend/devops/src` reports no error in `storage/copy/copy.py` or `storage/copy/internals/`. ruff passes on them.

**Brief:**

Apply D602 to `CopyRepository` (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md), with the internals/ layout and the common form pinned in the interface. Also follow docs/technical/architecture/service-and-repository-layers.md and AGENT.md.

The former named methods become private helpers that run the same statements (criterion 5). Write no `Any` and no `Dict` in a signature.

`company_source.py` in the same folder is K25's. The services call the former names until K41: their mypy errors are not yours to fix (TKT-19).

Interface (the tests and the code meet on it): Common form of D602 for the repository below:
- Each options class is class &lt;Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).
- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[&lt;Options>].
- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case &lt;Enum>.&lt;MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _&lt;former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.
- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_&lt;x>s did, and an empty list returns [] with no statement.
- With no key or query and no record, read returns None and list returns [], running no statement.
- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.
Folder backend/devops/src/erp_devops/storage/copy/:
- internals/__init__.py and internals/copy/__init__.py (packages).
- internals/enums.py: @unique class CopyRecord(StrEnum): PART = 'part', READ = 'read'.
- internals/copy/read.py: class CopyReadOptions(TypedDict, total=False) with record: CopyRecord; run_id: RecordId; tool: CopyTool; page: Optional[str].
- internals/copy/list.py: class CopyListOptions(TypedDict, total=False) with record: CopyRecord; run_id: RecordId.
- copy.py: class CopyRepository(SqlRepository[MaskedCopy, RecordId, MaskedCopy, NoPayload, NoPayload]). The constructor, update and delete are unchanged.
  - create overloads: (self, payload: MaskedCopy) -> MaskedCopy; (self, payload: CopyRead) -> CopyRead. Implementation: async def create(self, payload: Union[MaskedCopy, CopyRead]) -> Union[MaskedCopy, CopyRead].
  - read overloads: (self, key: Optional[RecordId] = None) -> Optional[MaskedCopy]; (self, key: None = None, *, record: Literal[CopyRecord.PART], run_id: RecordId, tool: CopyTool, page: Optional[str] = None) -> Optional[MaskedCopy]; (self, key: None = None, *, record: Literal[CopyRecord.READ], run_id: RecordId) -> Optional[CopyRead]. Implementation: async def read(self, key: Optional[RecordId] = None, **kwargs: Unpack[CopyReadOptions]) -> Union[Optional[MaskedCopy], Optional[CopyRead]].
  - list overloads: (self, query: Optional[NoPayload] = None) -> List[MaskedCopy], with the former behaviour; (self, query: None = None, *, record: Literal[CopyRecord.READ], run_id: RecordId) -> List[CopyRead]. Implementation: async def list(self, query: Optional[NoPayload] = None, **kwargs: Unpack[CopyListOptions]) -> Union[List[MaskedCopy], List[CopyRead]].
  - Former call -> new call:
    - read_part(run_id, tool, page) -> read(record=CopyRecord.PART, run_id=run_id, tool=tool, page=page)
    - create_copy_read(read) -> create(read)
    - read_copy_read(run_id) -> read(record=CopyRecord.READ, run_id=run_id)
    - list_copy_reads(run_id) -> list(record=CopyRecord.READ, run_id=run_id)

### <a id="k29"></a>K29: VulnerabilityCaseRepository: its named methods become typed options

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K08](#k08), [K23](#k23) | [K42](#k42), [K46](#k46) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/github/vulnerability/case.py`
- `backend/devops/src/erp_devops/storage/github/vulnerability/internals/__init__.py`
- `backend/devops/src/erp_devops/storage/github/vulnerability/internals/enums.py`
- `backend/devops/src/erp_devops/storage/github/vulnerability/internals/case/__init__.py`
- `backend/devops/src/erp_devops/storage/github/vulnerability/internals/case/read.py`
- `backend/devops/src/erp_devops/storage/github/vulnerability/internals/case/list.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/storage/github/vulnerability -n 2` passes. `uv run mypy backend/devops/src` reports no error in `case.py` or `storage/github/vulnerability/internals/`. ruff passes on them.

**Brief:**

Apply D602 to `VulnerabilityCaseRepository` (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md, including 'A read that locks the row is `read(key, for_update=True)`'), with the internals/ layout and the common form pinned in the interface. Also follow docs/technical/architecture/service-and-repository-layers.md and AGENT.md.

The former named methods become private helpers with the same statements (criterion 5). The locking read keeps its `FOR UPDATE`.

`vulnerability.py` in the same folder is K25's. The services call the former names until K42 (TKT-19).

Interface (the tests and the code meet on it): Common form of D602 for the repository below:
- Each options class is class &lt;Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).
- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[&lt;Options>].
- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case &lt;Enum>.&lt;MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _&lt;former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.
- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_&lt;x>s did, and an empty list returns [] with no statement.
- With no key or query and no record, read returns None and list returns [], running no statement.
- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.
Folder backend/devops/src/erp_devops/storage/github/vulnerability/:
- internals/__init__.py and internals/case/__init__.py (packages).
- internals/enums.py: @unique class VulnerabilityCaseRecord(StrEnum): ALERTED = 'alerted', COUNTS = 'counts', HISTORY = 'history', NOTICE = 'notice'.
- internals/case/read.py: class VulnerabilityCaseReadOptions(TypedDict, total=False) with for_update: bool; record: VulnerabilityCaseRecord; listing: ListingQuery.
- internals/case/list.py: class VulnerabilityCaseListOptions(TypedDict, total=False) with record: VulnerabilityCaseRecord; after: str; limit: int; advisory: str.
- case.py: class VulnerabilityCaseRepository, with the same generic arguments as today (key str, query ListingQuery). The constructor, update and delete are unchanged.
  - create overloads: (self, payload: VulnerabilityCase) -> VulnerabilityCase; (self, payload: VulnerabilityNotice) -> VulnerabilityNotice; (self, payload: List[VulnerabilityNotice]) -> List[VulnerabilityNotice]. Implementation: async def create(self, payload: Union[VulnerabilityCase, VulnerabilityNotice, List[VulnerabilityNotice]]) -> Union[VulnerabilityCase, VulnerabilityNotice, List[VulnerabilityNotice]].
  - read overloads: (self, key: Optional[str] = None, *, for_update: bool = False) -> Optional[VulnerabilityCase]; (self, key: None = None, *, record: Literal[VulnerabilityCaseRecord.COUNTS], listing: ListingQuery) -> ListingCounts. Implementation: async def read(self, key: Optional[str] = None, **kwargs: Unpack[VulnerabilityCaseReadOptions]) -> Union[Optional[VulnerabilityCase], ListingCounts].
  - list overloads: (self, query: Optional[ListingQuery] = None) -> List[VulnerabilityCase]; (self, query: None = None, *, record: Literal[VulnerabilityCaseRecord.ALERTED], after: str, limit: int) -> List[VulnerabilityCase]; (self, query: None = None, *, record: Literal[VulnerabilityCaseRecord.HISTORY], advisory: str) -> List[VulnerabilityCase]; (self, query: None = None, *, record: Literal[VulnerabilityCaseRecord.NOTICE], advisory: str) -> List[VulnerabilityNotice]. Implementation: async def list(self, query: Optional[ListingQuery] = None, **kwargs: Unpack[VulnerabilityCaseListOptions]) -> Union[List[VulnerabilityCase], List[VulnerabilityNotice]].
  - Former call -> new call:
    - read_for_update(key) -> read(key, for_update=True)
    - read_counts(query) -> read(record=VulnerabilityCaseRecord.COUNTS, listing=query)
    - list_alerted(after, limit) -> list(record=VulnerabilityCaseRecord.ALERTED, after=after, limit=limit)
    - history(key) -> list(record=VulnerabilityCaseRecord.HISTORY, advisory=key)
    - create_notice(notice) -> create(notice)
    - create_notices(notices) -> create(notices)
    - list_notices(advisory) -> list(record=VulnerabilityCaseRecord.NOTICE, advisory=advisory)

### <a id="k30"></a>K30: AuditRepository: its named methods become typed options

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K09](#k09), [K23](#k23) | [K40](#k40), [K46](#k46) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/platform/audit.py`
- `backend/devops/src/erp_devops/storage/platform/internals/__init__.py`
- `backend/devops/src/erp_devops/storage/platform/internals/enums.py`
- `backend/devops/src/erp_devops/storage/platform/internals/audit/__init__.py`
- `backend/devops/src/erp_devops/storage/platform/internals/audit/read.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/storage/platform -n 2` passes. `uv run mypy backend/devops/src` reports no error in `audit.py` or `storage/platform/internals/`. ruff passes on them.

**Brief:**

Apply D602 to `AuditRepository` (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md), with the internals/ layout and the common form pinned in the interface. Also follow docs/technical/architecture/service-and-repository-layers.md and AGENT.md.

`create_entries` and `read_count` become private helpers with the same statements (criterion 5).

`configuration.py` in the same folder is K25's. The services call the former names until K40 (TKT-19).

Interface (the tests and the code meet on it): Common form of D602 for the repository below:
- Each options class is class &lt;Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).
- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[&lt;Options>].
- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case &lt;Enum>.&lt;MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _&lt;former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.
- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_&lt;x>s did, and an empty list returns [] with no statement.
- With no key or query and no record, read returns None and list returns [], running no statement.
- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.
Folder backend/devops/src/erp_devops/storage/platform/:
- internals/__init__.py and internals/audit/__init__.py (packages).
- internals/enums.py: @unique class AuditRecord(StrEnum): COUNT = 'count'.
- internals/audit/read.py: class AuditReadOptions(TypedDict, total=False) with record: AuditRecord; query: AuditQuery.
- audit.py: class AuditRepository(SqlRepository[AuditEntry, RecordId, AuditEntry, NoPayload, AuditQuery]). The constructor, update and delete are unchanged.
  - create overloads: (self, payload: AuditEntry) -> AuditEntry; (self, payload: List[AuditEntry]) -> List[AuditEntry]. Implementation: async def create(self, payload: Union[AuditEntry, List[AuditEntry]]) -> Union[AuditEntry, List[AuditEntry]].
  - read overloads: (self, key: Optional[RecordId] = None) -> Optional[AuditEntry]; (self, key: None = None, *, record: Literal[AuditRecord.COUNT], query: AuditQuery) -> int. Implementation: async def read(self, key: Optional[RecordId] = None, **kwargs: Unpack[AuditReadOptions]) -> Union[Optional[AuditEntry], int].
  - list takes no option: async def list(self, query: Optional[AuditQuery] = None) -> List[AuditEntry], where None returns [].
  - Former call -> new call:
    - create_entries(entries) -> create(entries)
    - read_count(query) -> read(record=AuditRecord.COUNT, query=query)
ConfigurationRepository in the same folder takes no option (see K04).

### <a id="k32"></a>K32: RequestRepository: its named methods become typed options

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K10](#k10), [K23](#k23), [K31](#k31) | [K42](#k42), [K43](#k43), [K46](#k46) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/request/request.py`
- `backend/devops/src/erp_devops/storage/request/internals/request/__init__.py`
- `backend/devops/src/erp_devops/storage/request/internals/request/read.py`
- `backend/devops/src/erp_devops/storage/request/internals/request/list.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/storage/request/request backend/devops/tests/storage/request/internals/request -n 2` passes. `uv run mypy backend/devops/src` reports no error in `request.py` or `internals/request/`. ruff passes on them.

**Brief:**

Apply D602 to `RequestRepository` (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md), with `internals/request/` and the common form pinned in the interface. Also follow docs/technical/architecture/service-and-repository-layers.md and AGENT.md.

`internals/enums.py` is K31's: import `RequestRecord` from it and do not change it. The former named methods become private helpers with the same statements (criterion 5).

The services call the former names until K42 and K43 (TKT-19).

Interface (the tests and the code meet on it): Common form of D602 for the repository below:
- Each options class is class &lt;Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).
- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[&lt;Options>].
- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case &lt;Enum>.&lt;MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _&lt;former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.
- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_&lt;x>s did, and an empty list returns [] with no statement.
- With no key or query and no record, read returns None and list returns [], running no statement.
- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.
Folder backend/devops/src/erp_devops/storage/request/:
- internals/__init__.py and internals/request/__init__.py (packages).
- internals/enums.py holds three enums, sorted by name:
  - @unique class RequestRecord(StrEnum): COUNTS = 'counts', FEATURE_FILING = 'feature-filing', REPORTED = 'reported', REPORTER = 'reporter', TICKET_FILING = 'ticket-filing', WAITING = 'waiting'.
  - @unique class RequestStatusRecord(StrEnum): COMMENT = 'comment', COMPANY_COUNTS = 'company-counts', COMPANY_ITEM = 'company-item', DECLINED = 'declined', DECLINED_COUNT = 'declined-count', NOTICE = 'notice', NOTICE_COUNT = 'notice-count', OFFER_CHOICE = 'offer-choice', OFFER_NOTICE = 'offer-notice', PLANNED = 'planned', RATING = 'rating', WEBHOOK = 'webhook'.
  - @unique class RequestVoteRecord(StrEnum): COUNT = 'count', DATED_COUNT = 'dated-count', LINE = 'line', LINE_COUNTS = 'line-counts', TALLY = 'tally'.
- internals/request/read.py: class RequestReadOptions(TypedDict, total=False) with record: RequestRecord; listing: ListingQuery; request: int; company: CompanyId.
- internals/request/list.py: class RequestListOptions(TypedDict, total=False) with record: RequestRecord; request: int; tickets: List[int]; features: List[int].
- request.py: class RequestRepository(SqlRepository[IntakeRecord, RecordId, IntakeRecord, IntakeRecord, ListingQuery]). The constructor, create, update and delete are unchanged.
  - read overloads: (self, key: Optional[RecordId] = None) -> Optional[IntakeRecord]; (self, key: None = None, *, record: Literal[RequestRecord.COUNTS], listing: ListingQuery) -> ListingCounts; (self, key: None = None, *, record: Literal[RequestRecord.REPORTED], request: int, company: CompanyId) -> Optional[IntakeRecord]; (self, key: None = None, *, record: Literal[RequestRecord.WAITING]) -> Optional[IntakeRecord]. Implementation: async def read(self, key: Optional[RecordId] = None, **kwargs: Unpack[RequestReadOptions]) -> Union[Optional[IntakeRecord], ListingCounts].
  - list overloads: (self, query: Optional[ListingQuery] = None) -> List[IntakeRecord]; (self, query: None = None, *, record: Literal[RequestRecord.REPORTER], request: int) -> List[IntakeRecord]; (self, query: None = None, *, record: Literal[RequestRecord.TICKET_FILING], tickets: List[int]) -> List[IntakeFiling]; (self, query: None = None, *, record: Literal[RequestRecord.FEATURE_FILING], features: List[int]) -> List[IntakeFiling]. Implementation: async def list(self, query: Optional[ListingQuery] = None, **kwargs: Unpack[RequestListOptions]) -> Union[List[IntakeRecord], List[IntakeFiling]].
  - Former call -> new call:
    - read_counts(query) -> read(record=RequestRecord.COUNTS, listing=query)
    - read_reported(request, company) -> read(record=RequestRecord.REPORTED, request=request, company=company)
    - list_reporters(request) -> list(record=RequestRecord.REPORTER, request=request)
    - read_waiting() -> read(record=RequestRecord.WAITING)
    - list_ticket_filings(tickets) -> list(record=RequestRecord.TICKET_FILING, tickets=tickets)
    - list_feature_filings(features) -> list(record=RequestRecord.FEATURE_FILING, features=features)

### <a id="k33"></a>K33: RequestStatusRepository: its 20 named methods become typed options

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K11](#k11), [K23](#k23), [K31](#k31) | [K43](#k43), [K46](#k46) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/request/status.py`
- `backend/devops/src/erp_devops/storage/request/internals/status/__init__.py`
- `backend/devops/src/erp_devops/storage/request/internals/status/read.py`
- `backend/devops/src/erp_devops/storage/request/internals/status/list.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/storage/request/status backend/devops/tests/storage/request/internals/status -n 2` passes. `uv run mypy backend/devops/src` reports no error in `status.py` or `internals/status/`. ruff passes on them.

**Brief:**

Apply D602 to `RequestStatusRepository` (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md: the `record` option exists because the rating, the offer choice and the offer notice are all read with a request and a company). Use `internals/status/` and the common form pinned in the interface. Also follow docs/technical/architecture/service-and-repository-layers.md and AGENT.md.

`internals/enums.py` is K31's: import `RequestStatusRecord` from it. The former named methods become private helpers with the same statements and the same exceptions (criterion 5). The locking read keeps its `FOR UPDATE`.

The services call the former names until K43 (TKT-19).

Interface (the tests and the code meet on it): Common form of D602 for the repository below:
- Each options class is class &lt;Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).
- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[&lt;Options>].
- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case &lt;Enum>.&lt;MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _&lt;former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.
- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_&lt;x>s did, and an empty list returns [] with no statement.
- With no key or query and no record, read returns None and list returns [], running no statement.
- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.
Folder backend/devops/src/erp_devops/storage/request/:
- internals/status/__init__.py (package).
- internals/enums.py (written by K31): @unique class RequestStatusRecord(StrEnum): COMMENT = 'comment', COMPANY_COUNTS = 'company-counts', COMPANY_ITEM = 'company-item', DECLINED = 'declined', DECLINED_COUNT = 'declined-count', NOTICE = 'notice', NOTICE_COUNT = 'notice-count', OFFER_CHOICE = 'offer-choice', OFFER_NOTICE = 'offer-notice', PLANNED = 'planned', RATING = 'rating', WEBHOOK = 'webhook'.
- internals/status/read.py: class RequestStatusReadOptions(TypedDict, total=False) with for_update: bool; record: RequestStatusRecord; listing: ListingQuery; request: int; company: CompanyId; channel: NoticeChannel.
- internals/status/list.py: class RequestStatusListOptions(TypedDict, total=False) with record: RequestStatusRecord; release: str; after: int; offset: int; limit: int; listing: ListingQuery; company: CompanyId; channel: NoticeChannel; request: int.
- status.py: class RequestStatusRepository(SqlRepository[RequestStatus, int, RequestStatus, NoPayload, int]). The constructor, update and delete are unchanged.
  - create overloads: (self, payload: RequestStatus) -> RequestStatus; (self, payload: RequestNotice) -> RequestNotice; (self, payload: List[RequestNotice]) -> List[RequestNotice]; (self, payload: RequestWebhook) -> RequestWebhook; (self, payload: List[RequestWebhook]) -> List[RequestWebhook]; (self, payload: RequestComment) -> RequestComment; (self, payload: RequestRating) -> RequestRating; (self, payload: RequestOfferChoice) -> RequestOfferChoice. Implementation: async def create(self, payload: Union[RequestStatus, RequestNotice, List[RequestNotice], RequestWebhook, List[RequestWebhook], RequestComment, RequestRating, RequestOfferChoice]) -> the Union of the same types. Its exceptions are unchanged (SERequestOfferChoiceAlreadyStoredError, SERequestStatusTicketMissingError).
  - read overloads: (self, key: Optional[int] = None, *, for_update: bool = False) -> Optional[RequestStatus]; (self, key: None = None, *, record: Literal[RequestStatusRecord.DECLINED_COUNT]) -> int; (self, key: None = None, *, record: Literal[RequestStatusRecord.COMPANY_COUNTS], listing: ListingQuery) -> ListingCounts; (self, key: None = None, *, record: Literal[RequestStatusRecord.NOTICE_COUNT], company: CompanyId, channel: NoticeChannel) -> int; (self, key: None = None, *, record: Literal[RequestStatusRecord.OFFER_NOTICE], request: int, company: CompanyId) -> Optional[RequestNotice]; (self, key: None = None, *, record: Literal[RequestStatusRecord.RATING], request: int, company: CompanyId) -> Optional[RequestRating]; (self, key: None = None, *, record: Literal[RequestStatusRecord.OFFER_CHOICE], request: int, company: CompanyId) -> Optional[RequestOfferChoice]. Implementation: async def read(self, key: Optional[int] = None, **kwargs: Unpack[RequestStatusReadOptions]) -> Union[Optional[RequestStatus], int, ListingCounts, Optional[RequestNotice], Optional[RequestRating], Optional[RequestOfferChoice]].
  - list overloads: (self, query: Optional[int] = None) -> List[RequestStatus]; (self, query: None = None, *, record: Literal[RequestStatusRecord.PLANNED], release: str, after: int, limit: int) -> List[RequestStatus]; (self, query: None = None, *, record: Literal[RequestStatusRecord.DECLINED], offset: int, limit: int) -> List[RequestStatus]; (self, query: None = None, *, record: Literal[RequestStatusRecord.COMPANY_ITEM], listing: ListingQuery) -> List[RequestStatusItem]; (self, query: None = None, *, record: Literal[RequestStatusRecord.NOTICE], company: CompanyId, channel: NoticeChannel, offset: int, limit: int) -> List[RequestNotice]; (self, query: None = None, *, record: Literal[RequestStatusRecord.WEBHOOK], request: int) -> List[RequestWebhook]; (self, query: None = None, *, record: Literal[RequestStatusRecord.COMMENT], request: int, company: CompanyId) -> List[RequestComment]. Implementation: async def list(self, query: Optional[int] = None, **kwargs: Unpack[RequestStatusListOptions]) -> Union[List[RequestStatus], List[RequestStatusItem], List[RequestNotice], List[RequestWebhook], List[RequestComment]].
  - Former call -> new call:
    - read_for_update(key) -> read(key, for_update=True)
    - list_planned(release, after, limit) -> list(record=RequestStatusRecord.PLANNED, release=release, after=after, limit=limit)
    - list_declined(offset, limit) -> list(record=RequestStatusRecord.DECLINED, offset=offset, limit=limit)
    - read_declined_count() -> read(record=RequestStatusRecord.DECLINED_COUNT)
    - list_company_items(query) -> list(record=RequestStatusRecord.COMPANY_ITEM, listing=query)
    - read_company_counts(query) -> read(record=RequestStatusRecord.COMPANY_COUNTS, listing=query)
    - create_notice(n) and create_notices(ns) -> create(n) and create(ns)
    - list_notices(company, channel, offset, limit) -> list(record=RequestStatusRecord.NOTICE, company=company, channel=channel, offset=offset, limit=limit)
    - read_notice_count(company, channel) -> read(record=RequestStatusRecord.NOTICE_COUNT, company=company, channel=channel)
    - read_offer_notice(request, company) -> read(record=RequestStatusRecord.OFFER_NOTICE, request=request, company=company)
    - create_webhook(w) and create_webhooks(ws) -> create(w) and create(ws)
    - list_webhooks(request) -> list(record=RequestStatusRecord.WEBHOOK, request=request)
    - create_comment(c) -> create(c)
    - list_comments(request, company) -> list(record=RequestStatusRecord.COMMENT, request=request, company=company)
    - create_rating(r) -> create(r)
    - read_rating(request, company) -> read(record=RequestStatusRecord.RATING, request=request, company=company)
    - create_offer_choice(c) -> create(c)
    - read_offer_choice(request, company) -> read(record=RequestStatusRecord.OFFER_CHOICE, request=request, company=company)

### <a id="k34"></a>K34: RequestVoteRepository: its named methods become typed options

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K12](#k12), [K23](#k23), [K31](#k31) | [K43](#k43), [K46](#k46) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/request/vote.py`
- `backend/devops/src/erp_devops/storage/request/internals/vote/__init__.py`
- `backend/devops/src/erp_devops/storage/request/internals/vote/read.py`
- `backend/devops/src/erp_devops/storage/request/internals/vote/list.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/storage/request/vote backend/devops/tests/storage/request/internals/vote -n 2` passes. `uv run mypy backend/devops/src` reports no error in `vote.py` or `internals/vote/`. ruff passes on them.

**Brief:**

Apply D602 to `RequestVoteRepository` (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md), with `internals/vote/` and the common form pinned in the interface. Also follow docs/technical/architecture/service-and-repository-layers.md and AGENT.md.

`internals/enums.py` is K31's: import `RequestVoteRecord` from it. The former named methods become private helpers with the same statements (criterion 5).

The services call the former names until K43 (TKT-19).

Interface (the tests and the code meet on it): Common form of D602 for the repository below:
- Each options class is class &lt;Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).
- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[&lt;Options>].
- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case &lt;Enum>.&lt;MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _&lt;former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.
- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_&lt;x>s did, and an empty list returns [] with no statement.
- With no key or query and no record, read returns None and list returns [], running no statement.
- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.
Folder backend/devops/src/erp_devops/storage/request/:
- internals/vote/__init__.py (package).
- internals/enums.py (written by K31): @unique class RequestVoteRecord(StrEnum): COUNT = 'count', DATED_COUNT = 'dated-count', LINE = 'line', LINE_COUNTS = 'line-counts', TALLY = 'tally'.
- internals/vote/read.py: class RequestVoteReadOptions(TypedDict, total=False) with record: RequestVoteRecord; request: int; listing: ListingQuery; since: datetime; until: datetime.
- internals/vote/list.py: class RequestVoteListOptions(TypedDict, total=False) with record: RequestVoteRecord; requests: List[int]; company: CompanyId; listing: ListingQuery.
- vote.py: class RequestVoteRepository(SqlRepository[RequestVote, Tuple[int, CompanyId], RequestVote, NoPayload, int]). The constructor, create, update and delete are unchanged.
  - read overloads: (self, key: Optional[Tuple[int, CompanyId]] = None) -> Optional[RequestVote]; (self, key: None = None, *, record: Literal[RequestVoteRecord.COUNT], request: int) -> int; (self, key: None = None, *, record: Literal[RequestVoteRecord.LINE_COUNTS], listing: ListingQuery) -> ListingCounts; (self, key: None = None, *, record: Literal[RequestVoteRecord.DATED_COUNT], listing: ListingQuery, since: datetime, until: datetime) -> int. Implementation: async def read(self, key: Optional[Tuple[int, CompanyId]] = None, **kwargs: Unpack[RequestVoteReadOptions]) -> Union[Optional[RequestVote], int, ListingCounts].
  - list overloads: (self, query: Optional[int] = None) -> List[RequestVote]; (self, query: None = None, *, record: Literal[RequestVoteRecord.TALLY], requests: List[int], company: CompanyId) -> List[RequestVoteTally]; (self, query: None = None, *, record: Literal[RequestVoteRecord.LINE], listing: ListingQuery) -> List[RequestVote]. Implementation: async def list(self, query: Optional[int] = None, **kwargs: Unpack[RequestVoteListOptions]) -> Union[List[RequestVote], List[RequestVoteTally]].
  - Former call -> new call:
    - read_vote_count(request) -> read(record=RequestVoteRecord.COUNT, request=request)
    - list_tallies(requests, company) -> list(record=RequestVoteRecord.TALLY, requests=requests, company=company)
    - list_lines(query) -> list(record=RequestVoteRecord.LINE, listing=query)
    - read_line_counts(query) -> read(record=RequestVoteRecord.LINE_COUNTS, listing=query)
    - read_dated_count(query, since, until) -> read(record=RequestVoteRecord.DATED_COUNT, listing=query, since=since, until=until)

### <a id="k35"></a>K35: BudgetRepository: its named methods become typed options

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K13](#k13), [K23](#k23) | [K44](#k44), [K46](#k46) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/spend/budget.py`
- `backend/devops/src/erp_devops/storage/spend/internals/__init__.py`
- `backend/devops/src/erp_devops/storage/spend/internals/enums.py`
- `backend/devops/src/erp_devops/storage/spend/internals/budget/__init__.py`
- `backend/devops/src/erp_devops/storage/spend/internals/budget/read.py`
- `backend/devops/src/erp_devops/storage/spend/internals/budget/list.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/storage/spend -n 2` passes. `uv run mypy backend/devops/src` reports no error in `storage/spend/`. ruff passes on it.

**Brief:**

Apply D602 to `BudgetRepository` (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md), with the internals/ layout and the common form pinned in the interface. Also follow docs/technical/architecture/service-and-repository-layers.md and AGENT.md.

The tuple key of a notice becomes four named options. The former named methods become private helpers with the same statements, including the `ON CONFLICT DO NOTHING` (criterion 5).

The services call the former names until K44 (TKT-19).

Interface (the tests and the code meet on it): Common form of D602 for the repository below:
- Each options class is class &lt;Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).
- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[&lt;Options>].
- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case &lt;Enum>.&lt;MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _&lt;former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.
- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_&lt;x>s did, and an empty list returns [] with no statement.
- With no key or query and no record, read returns None and list returns [], running no statement.
- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.
Folder backend/devops/src/erp_devops/storage/spend/:
- internals/__init__.py and internals/budget/__init__.py (packages).
- internals/enums.py: @unique class BudgetRecord(StrEnum): NOTICE = 'notice', NOTICE_COUNT = 'notice-count', REQUEST_NOTICE = 'request-notice'.
- internals/budget/read.py: class BudgetReadOptions(TypedDict, total=False) with record: BudgetRecord; request: int; kind: BudgetNoticeKind; threshold_pct: int; amount_eur: Decimal.
- internals/budget/list.py: class BudgetListOptions(TypedDict, total=False) with record: BudgetRecord; offset: int; limit: int; request: int.
- budget.py: class BudgetRepository(SqlRepository[RequestBudget, int, RequestBudget, NoPayload, int]). The constructor, update and delete are unchanged.
  - create overloads: (self, payload: RequestBudget) -> RequestBudget; (self, payload: BudgetNotice) -> BudgetNotice; (self, payload: List[BudgetNotice]) -> List[BudgetNotice]. Implementation: async def create(self, payload: Union[RequestBudget, BudgetNotice, List[BudgetNotice]]) -> Union[RequestBudget, BudgetNotice, List[BudgetNotice]].
  - read overloads: (self, key: Optional[int] = None) -> Optional[RequestBudget]; (self, key: None = None, *, record: Literal[BudgetRecord.NOTICE], request: int, kind: BudgetNoticeKind, threshold_pct: int, amount_eur: Decimal) -> Optional[BudgetNotice]; (self, key: None = None, *, record: Literal[BudgetRecord.NOTICE_COUNT]) -> int. Implementation: async def read(self, key: Optional[int] = None, **kwargs: Unpack[BudgetReadOptions]) -> Union[Optional[RequestBudget], Optional[BudgetNotice], int].
  - list overloads: (self, query: Optional[int] = None) -> List[RequestBudget]; (self, query: None = None, *, record: Literal[BudgetRecord.NOTICE], offset: int, limit: int) -> List[BudgetNotice]; (self, query: None = None, *, record: Literal[BudgetRecord.REQUEST_NOTICE], request: int) -> List[BudgetNotice]. Implementation: async def list(self, query: Optional[int] = None, **kwargs: Unpack[BudgetListOptions]) -> Union[List[RequestBudget], List[BudgetNotice]].
  - Former call -> new call:
    - create_notice(n) and create_notices(ns) -> create(n) and create(ns)
    - read_notice((request, kind, threshold_pct, amount_eur)) -> read(record=BudgetRecord.NOTICE, request=request, kind=kind, threshold_pct=threshold_pct, amount_eur=amount_eur)
    - list_notices((offset, limit)) -> list(record=BudgetRecord.NOTICE, offset=offset, limit=limit)
    - read_notice_count() -> read(record=BudgetRecord.NOTICE_COUNT)
    - list_request_notices(request) -> list(record=BudgetRecord.REQUEST_NOTICE, request=request)

### <a id="k36"></a>K36: MeteringServerRepository on the erp_entities base, with the five names

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K14](#k14), [K22](#k22), [K24](#k24) | [K37](#k37), [K45](#k45), [K47](#k47) |

**Files** (only this task may change them in its wave):

- `backend/shared/metering/src/erp_metering/storage/metering_server/metering_server.py`
- `backend/shared/metering/src/erp_metering/storage/metering_server/internals/__init__.py`
- `backend/shared/metering/src/erp_metering/storage/metering_server/internals/metering_server/__init__.py`
- `backend/shared/metering/src/erp_metering/storage/metering_server/internals/metering_server/read.py`

**Done when:** `uv run --package erp-metering pytest backend/shared/metering/tests/storage/metering_server -n 2` passes. `uv run mypy backend/shared/metering/src` reports no error in `storage/`. ruff passes.

**Brief:**

Apply D602's table for the shared libraries (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md: `check_budget` becomes `read`, `reserve` becomes `create`, `settle` becomes `update`, `release` becomes `delete`) to `MeteringServerRepository`. It now subclasses `erp_entities.storage.base.BaseRepository` (D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md).

1. Rename the private `_unsupported(message, error)` to `_failure`, so that the base's `_unsupported(operation)` is kept.
2. Make `list` an unsupported operation.
3. Keep the routes, the statuses, the request-id header and the logs.

Do not import `erp_entities.storage.internals`, which is private to its folder. The metering client is converted by K37 (TKT-19).

Interface (the tests and the code meet on it): Folder backend/shared/metering/src/erp_metering/storage/metering_server/:
- internals/__init__.py and internals/metering_server/__init__.py (packages).
- internals/metering_server/read.py: class MeteringServerReadOptions(TypedDict, total=False) with paid_call: PaidCall.
- metering_server.py: class MeteringServerRepository(BaseRepository[Union[BudgetCheck, Reservation, Settlement], RecordId, PaidCall, Settlement, NoPayload]), where BaseRepository is erp_entities.storage.base.BaseRepository. The constructor (http: httpx.AsyncClient, logger: Optional[Logger] = None), the ClassVars and _send are unchanged. The former private _unsupported(message, error) becomes _failure(self, message: str, error: Optional[Exception] = None) -> SEMeteringServerUnavailableError, so that the base's _unsupported(operation) is kept.
  - async def create(self, payload: PaidCall) -> Reservation: the former reserve. It raises SEMeteringReservationRefusedError on 409 and SEMeteringServerUnavailableError otherwise.
  - read overloads: (self, key: Optional[RecordId] = None) -> Optional[BudgetCheck], which returns None and sends no request when no paid_call is given (the key is not used: the server has no route that reads one reservation); (self, key: None = None, *, paid_call: PaidCall) -> BudgetCheck. Implementation, decorated @override: async def read(self, key: Optional[RecordId] = None, **kwargs: Unpack[MeteringServerReadOptions]) -> Optional[BudgetCheck]. This is the former check_budget. It raises SEMeteringServerUnavailableError.
  - async def update(self, key: RecordId, change: Settlement) -> Settlement: the former settle, posting to RESERVATIONS_PATH/&lt;key>/settlement. It raises SEMeteringServerUnavailableError.
  - async def delete(self, key: RecordId) -> None: the former release. It raises SEMeteringServerUnavailableError.
  - async def list(self, query: Optional[NoPayload] = None) -> List[Union[BudgetCheck, Reservation, Settlement]]: one INFO line, then raise self._unsupported('list').
  - Former call -> new call: check_budget(c) -> read(paid_call=c); reserve(c) -> create(c); settle(s) -> update(s.reservation_id, s); release(r) -> delete(r).
Module backend/shared/metering/src/erp_metering/service/metering/metering_client.py: MeteringClient keeps its methods and behaviour, and calls self.server.read(paid_call=...), create(...), update(reservation_id, Settlement(...)) and delete(reservation_id).

### <a id="k38"></a>K38: CountryPackRepository on the erp_entities base, get becomes async read

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K15](#k15), [K22](#k22), [K24](#k24) | [K39](#k39), [K45](#k45), [K47](#k47) |

**Files** (only this task may change them in its wave):

- `backend/shared/country-rules/src/erp_country_rules/storage/country_pack/country_pack.py`

**Done when:** `uv run --package erp-country-rules pytest backend/shared/country-rules/tests/storage -n 2` passes. `uv run mypy backend/shared/country-rules/src` reports no error in `storage/`. ruff passes.

**Brief:**

Apply D602's table for the shared libraries (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md: `CountryPackRepository.get` becomes `read`, now `async`) and put the class on `erp_entities.storage.base.BaseRepository` (D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md).

Keep the path-traversal check before any path is built, and the cache. The four other operations are unsupported: each logs its INFO line, then does `raise self._unsupported(...)`.

`CountryRules` is converted by K39 (TKT-19).

Interface (the tests and the code meet on it): Module backend/shared/country-rules/src/erp_country_rules/storage/country_pack/country_pack.py: class CountryPackRepository(BaseRepository[CountryPack, str, NoPayload, NoPayload, NoPayload]), where BaseRepository is erp_entities.storage.base.BaseRepository. The constructor (config: CountryRulesConfig, logger: Optional[Logger] = None), PACK_FILE_NAME, COUNTRY_PATTERN and packs are unchanged.
- async def read(self, key: Optional[str] = None) -> CountryPack: the former get. It raises SECountryPackNotFoundError (when key is None, when key is not two ASCII letters, or when there is no pack file) and SECountryPackUnreadable.
- async def create(self, payload: NoPayload) -> CountryPack; async def update(self, key: str, change: NoPayload) -> CountryPack; async def delete(self, key: str) -> None; async def list(self, query: Optional[NoPayload] = None) -> List[CountryPack]. Each is one INFO line, then raise self._unsupported('&lt;name>') (SEOperationNotSupportedError).
Module backend/shared/country-rules/src/erp_country_rules/service/country_rules/country_rules.py: class CountryRules, with an unchanged constructor. async def value(self, rule: str, country: str, date: datetime.date) -> Union[Money, Decimal] awaits self.repository.read(country) and raises SECountryPackNotFoundError, SECountryRuleNotFoundError and SECountryRuleNotInForceError, as before.

### <a id="k37"></a>K37: MeteringClient calls the repository's five operations

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K14](#k14), [K36](#k36) | [K45](#k45), [K47](#k47) |

**Files** (only this task may change them in its wave):

- `backend/shared/metering/src/erp_metering/service/metering/metering_client.py`

**Done when:** `uv run --package erp-metering pytest backend/shared/metering/tests -n 2` passes, and `uv run mypy backend/shared/metering/src` reports no error.

**Brief:**

The services keep their named commands, and only their calls to the repositories change (D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md; D602: docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md).

In `MeteringClient`, replace `check_budget`, `reserve`, `settle` and `release` with the pinned calls. Keep every behaviour: the over-budget flag, the legal-duty path, and the release and settle that never raise.

Interface (the tests and the code meet on it): Folder backend/shared/metering/src/erp_metering/storage/metering_server/:
- internals/__init__.py and internals/metering_server/__init__.py (packages).
- internals/metering_server/read.py: class MeteringServerReadOptions(TypedDict, total=False) with paid_call: PaidCall.
- metering_server.py: class MeteringServerRepository(BaseRepository[Union[BudgetCheck, Reservation, Settlement], RecordId, PaidCall, Settlement, NoPayload]), where BaseRepository is erp_entities.storage.base.BaseRepository. The constructor (http: httpx.AsyncClient, logger: Optional[Logger] = None), the ClassVars and _send are unchanged. The former private _unsupported(message, error) becomes _failure(self, message: str, error: Optional[Exception] = None) -> SEMeteringServerUnavailableError, so that the base's _unsupported(operation) is kept.
  - async def create(self, payload: PaidCall) -> Reservation: the former reserve. It raises SEMeteringReservationRefusedError on 409 and SEMeteringServerUnavailableError otherwise.
  - read overloads: (self, key: Optional[RecordId] = None) -> Optional[BudgetCheck], which returns None and sends no request when no paid_call is given (the key is not used: the server has no route that reads one reservation); (self, key: None = None, *, paid_call: PaidCall) -> BudgetCheck. Implementation, decorated @override: async def read(self, key: Optional[RecordId] = None, **kwargs: Unpack[MeteringServerReadOptions]) -> Optional[BudgetCheck]. This is the former check_budget. It raises SEMeteringServerUnavailableError.
  - async def update(self, key: RecordId, change: Settlement) -> Settlement: the former settle, posting to RESERVATIONS_PATH/&lt;key>/settlement. It raises SEMeteringServerUnavailableError.
  - async def delete(self, key: RecordId) -> None: the former release. It raises SEMeteringServerUnavailableError.
  - async def list(self, query: Optional[NoPayload] = None) -> List[Union[BudgetCheck, Reservation, Settlement]]: one INFO line, then raise self._unsupported('list').
  - Former call -> new call: check_budget(c) -> read(paid_call=c); reserve(c) -> create(c); settle(s) -> update(s.reservation_id, s); release(r) -> delete(r).
Module backend/shared/metering/src/erp_metering/service/metering/metering_client.py: MeteringClient keeps its methods and behaviour, and calls self.server.read(paid_call=...), create(...), update(reservation_id, Settlement(...)) and delete(reservation_id).

### <a id="k39"></a>K39: CountryRules awaits the country pack read

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K15](#k15), [K38](#k38) | [K45](#k45), [K47](#k47) |

**Files** (only this task may change them in its wave):

- `backend/shared/country-rules/src/erp_country_rules/service/country_rules/country_rules.py`

**Done when:** `uv run --package erp-country-rules pytest backend/shared/country-rules/tests -n 2` passes, and `uv run mypy backend/shared/country-rules/src` reports no error.

**Brief:**

The repository's `read` is now `async` (D602: docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md), so `CountryRules.value` becomes `async def` and awaits `self.repository.read(country)`. It keeps its name, arguments, result and exceptions (D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md).

In the class, the async public method goes after the sync helpers. No caller outside the library's tests exists.

Interface (the tests and the code meet on it): Module backend/shared/country-rules/src/erp_country_rules/storage/country_pack/country_pack.py: class CountryPackRepository(BaseRepository[CountryPack, str, NoPayload, NoPayload, NoPayload]), where BaseRepository is erp_entities.storage.base.BaseRepository. The constructor (config: CountryRulesConfig, logger: Optional[Logger] = None), PACK_FILE_NAME, COUNTRY_PATTERN and packs are unchanged.
- async def read(self, key: Optional[str] = None) -> CountryPack: the former get. It raises SECountryPackNotFoundError (when key is None, when key is not two ASCII letters, or when there is no pack file) and SECountryPackUnreadable.
- async def create(self, payload: NoPayload) -> CountryPack; async def update(self, key: str, change: NoPayload) -> CountryPack; async def delete(self, key: str) -> None; async def list(self, query: Optional[NoPayload] = None) -> List[CountryPack]. Each is one INFO line, then raise self._unsupported('&lt;name>') (SEOperationNotSupportedError).
Module backend/shared/country-rules/src/erp_country_rules/service/country_rules/country_rules.py: class CountryRules, with an unchanged constructor. async def value(self, rule: str, country: str, date: datetime.date) -> Union[Money, Decimal] awaits self.repository.read(country) and raises SECountryPackNotFoundError, SECountryRuleNotFoundError and SECountryRuleNotInForceError, as before.

### <a id="k40"></a>K40: Agent, quality, cost and audit services call the repositories' new form

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K16](#k16), [K27](#k27), [K30](#k30) | [K45](#k45), [K46](#k46) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/agent/devops_agent.py`
- `backend/devops/src/erp_devops/service/agent/quality.py`
- `backend/devops/src/erp_devops/service/spend/cost.py`
- `backend/devops/src/erp_devops/service/platform/audit.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/agent backend/devops/tests/service/spend/cost backend/devops/tests/service/platform backend/devops/tests/api/v1/agent -n 2` passes, and `uv run mypy backend/devops/src` reports no error in these four files.

**Brief:**

The services keep their named commands, and only their calls to the repositories change (D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md; D602: docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md, 'The services keep their named commands').

Replace each call of a former repository method with the pinned form, importing the enums from `internals/enums.py`: D602 lets the services import only that module of `internals/`. Change no service signature, no behaviour and no log. Acceptance criterion 6: the OpenAPI document stays unchanged.

Interface (the tests and the code meet on it): The services keep their classes, methods and signatures: DevOpsAgentService (erp_devops/service/agent/devops_agent.py), the quality service (service/agent/quality.py), the cost service (service/spend/cost.py) and the audit service (service/platform/audit.py). Only their calls to the repositories change.
Enums: from erp_devops.storage.agent.internals.enums import AgentRecord (COST, COST_TOTAL, QUALITY_TOTALS, REQUEST_COUNT, REQUEST_NUMBER, RIGHT); from erp_devops.storage.platform.internals.enums import AuditRecord (COUNT).
Former call -> new call on DevOpsAgentRepository:
- create_right(right) -> create(right)
- read_right((repository, permission)) -> read(record=AgentRecord.RIGHT, repository=repository, permission=permission)
- list_rights(repository) -> list(record=AgentRecord.RIGHT, repository=repository)
- list_request_numbers(offset, limit) -> list(record=AgentRecord.REQUEST_NUMBER, offset=offset, limit=limit)
- read_request_count() -> read(record=AgentRecord.REQUEST_COUNT)
- list_costs(requests, eur_per_usd) -> list(record=AgentRecord.COST, requests=requests, eur_per_usd=eur_per_usd)
- read_cost_total(request, eur_per_usd) -> read(record=AgentRecord.COST_TOTAL, request=request, eur_per_usd=eur_per_usd)
- list_quality_totals(period_from, period_to) -> list(record=AgentRecord.QUALITY_TOTALS, period_from=period_from, period_to=period_to)
Former call -> new call on AuditRepository:
- create_entries(entries) -> create(entries)
- read_count(query) -> read(record=AuditRecord.COUNT, query=query)

### <a id="k41"></a>K41: Copy service and refresh job call the repository's new form

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K17](#k17), [K28](#k28) | [K45](#k45), [K46](#k46) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/copy/copy.py`
- `backend/devops/src/erp_devops/service/jobs/copy_refresh_job.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/copy backend/devops/tests/service/jobs backend/devops/tests/api/copy_mcp_server -n 2` passes, and `uv run mypy backend/devops/src` reports no error in these two files.

**Brief:**

Only the calls to the repositories change (D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md; D602: docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md).

Replace `read_part` and `create_copy_read` with the pinned forms, importing `CopyRecord` from `erp_devops.storage.copy.internals.enums`. Change no service signature, behaviour or log.

Interface (the tests and the code meet on it): The copy service (erp_devops/service/copy/copy.py) and CopyRefreshJob (service/jobs/copy_refresh_job.py) keep their classes, methods and signatures. Only their calls to CopyRepository change.
Enum: from erp_devops.storage.copy.internals.enums import CopyRecord (PART = 'part', READ = 'read'). Options: erp_devops.storage.copy.internals.copy.read.CopyReadOptions (record, run_id, tool, page).
CopyRepository.read: implementation read(self, key: Optional[RecordId] = None, **kwargs: Unpack[CopyReadOptions]); overload for parts: read(self, key: None = None, *, record: Literal[CopyRecord.PART], run_id: RecordId, tool: CopyTool, page: Optional[str] = None) -> Optional[MaskedCopy].
Former call -> new call:
- read_part(run_id, tool, page) -> read(record=CopyRecord.PART, run_id=run_id, tool=tool, page=page)
- create_copy_read(read) -> create(read)
- read_copy_read(run_id) -> read(record=CopyRecord.READ, run_id=run_id)
- list_copy_reads(run_id) -> list(record=CopyRecord.READ, run_id=run_id)

### <a id="k42"></a>K42: GitHub services call the repositories' new form

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K18](#k18), [K29](#k29), [K32](#k32) | [K45](#k45), [K46](#k46) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/github/user/feature.py`
- `backend/devops/src/erp_devops/service/github/user/ticket/ticket.py`
- `backend/devops/src/erp_devops/service/github/vulnerability_case.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/github backend/devops/tests/api/v1/github -n 2` passes, and `uv run mypy backend/devops/src` reports no error in these three files.

**Brief:**

Only the calls to the repositories change (D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md; D602: docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md).

Replace the calls on `self.cases` and `self.requests` with the pinned forms, importing the enums from the `internals/enums.py` modules. `VulnerabilityCaseService.history` keeps its name: it is a named command of the service. Acceptance criterion 6: the OpenAPI document stays unchanged.

Interface (the tests and the code meet on it): The services keep their classes, methods and signatures: VulnerabilityCaseService (erp_devops/service/github/vulnerability_case.py), the user feature service (service/github/user/feature.py) and the user ticket service (service/github/user/ticket/ticket.py). Only their calls to the repositories change.
Enums: from erp_devops.storage.github.vulnerability.internals.enums import VulnerabilityCaseRecord (ALERTED, COUNTS, HISTORY, NOTICE); from erp_devops.storage.request.internals.enums import RequestRecord (FEATURE_FILING, TICKET_FILING, WAITING, ...).
Former call -> new call on VulnerabilityCaseRepository:
- read_for_update(key) -> read(key, for_update=True)
- read_counts(query) -> read(record=VulnerabilityCaseRecord.COUNTS, listing=query)
- list_alerted(after, limit) -> list(record=VulnerabilityCaseRecord.ALERTED, after=after, limit=limit)
- history(key) -> list(record=VulnerabilityCaseRecord.HISTORY, advisory=key)
- create_notice(n) and create_notices(ns) -> create(n) and create(ns)
- list_notices(advisory) -> list(record=VulnerabilityCaseRecord.NOTICE, advisory=advisory)
Former call -> new call on RequestRepository:
- list_ticket_filings(tickets) -> list(record=RequestRecord.TICKET_FILING, tickets=tickets)
- list_feature_filings(features) -> list(record=RequestRecord.FEATURE_FILING, features=features)
- read_waiting() -> read(record=RequestRecord.WAITING)

### <a id="k43"></a>K43: Request, status and vote services call the repositories' new form

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K19](#k19), [K32](#k32), [K33](#k33), [K34](#k34) | [K45](#k45), [K46](#k46) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/request/request.py`
- `backend/devops/src/erp_devops/service/request/status.py`
- `backend/devops/src/erp_devops/service/request/vote.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/request backend/devops/tests/api/v1/request -n 2` passes, and `uv run mypy backend/devops/src` reports no error in these three files.

**Brief:**

Only the calls to the repositories change (D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md; D602: docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md).

Replace each call of a former repository method on `self.requests`, `self.statuses` and `self.votes` with the pinned form, importing the three enums from `erp_devops.storage.request.internals.enums`. The services' own `list_notices`, `list_declined` and `list_comments` keep their names: they are named commands. Keep transactions, locks, behaviours and logs. Acceptance criterion 6: the OpenAPI document stays unchanged.

Interface (the tests and the code meet on it): The services keep their classes, methods and signatures: the request service (erp_devops/service/request/request.py), RequestStatusService (service/request/status.py) and RequestVoteService (service/request/vote.py). Only their calls to the repositories change.
Enums: from erp_devops.storage.request.internals.enums import RequestRecord, RequestStatusRecord, RequestVoteRecord.
Former call -> new call on RequestRepository:
- read_counts(query) -> read(record=RequestRecord.COUNTS, listing=query)
- read_reported(request, company) -> read(record=RequestRecord.REPORTED, request=request, company=company)
- list_reporters(request) -> list(record=RequestRecord.REPORTER, request=request)
Former call -> new call on RequestStatusRepository:
- read_for_update(key) -> read(key, for_update=True)
- list_planned(release, after, limit) -> list(record=RequestStatusRecord.PLANNED, release=release, after=after, limit=limit)
- list_declined(offset, limit) -> list(record=RequestStatusRecord.DECLINED, offset=offset, limit=limit)
- read_declined_count() -> read(record=RequestStatusRecord.DECLINED_COUNT)
- list_company_items(query) -> list(record=RequestStatusRecord.COMPANY_ITEM, listing=query)
- read_company_counts(query) -> read(record=RequestStatusRecord.COMPANY_COUNTS, listing=query)
- create_notice(n), create_notices(ns), create_webhook(w), create_webhooks(ws), create_comment(c), create_rating(r) and create_offer_choice(c) -> create(&lt;same argument>)
- list_notices(company, channel, offset, limit) -> list(record=RequestStatusRecord.NOTICE, company=company, channel=channel, offset=offset, limit=limit)
- read_notice_count(company, channel) -> read(record=RequestStatusRecord.NOTICE_COUNT, company=company, channel=channel)
- read_offer_notice(request, company) -> read(record=RequestStatusRecord.OFFER_NOTICE, request=request, company=company)
- list_webhooks(request) -> list(record=RequestStatusRecord.WEBHOOK, request=request)
- list_comments(request, company) -> list(record=RequestStatusRecord.COMMENT, request=request, company=company)
- read_rating(request, company) -> read(record=RequestStatusRecord.RATING, request=request, company=company)
- read_offer_choice(request, company) -> read(record=RequestStatusRecord.OFFER_CHOICE, request=request, company=company)
Former call -> new call on RequestVoteRepository:
- read_vote_count(request) -> read(record=RequestVoteRecord.COUNT, request=request)
- list_tallies(requests, company) -> list(record=RequestVoteRecord.TALLY, requests=requests, company=company)
- list_lines(query) -> list(record=RequestVoteRecord.LINE, listing=query)
- read_line_counts(query) -> read(record=RequestVoteRecord.LINE_COUNTS, listing=query)
- read_dated_count(query, since, until) -> read(record=RequestVoteRecord.DATED_COUNT, listing=query, since=since, until=until)
RequestStatusRepository.create implementation: async def create(self, payload: Union[RequestStatus, RequestNotice, List[RequestNotice], RequestWebhook, List[RequestWebhook], RequestComment, RequestRating, RequestOfferChoice]).

### <a id="k44"></a>K44: Budget service calls the repository's new form

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K20](#k20), [K35](#k35) | [K45](#k45), [K46](#k46) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/spend/budget.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/spend/budget backend/devops/tests/api/v1/spend -n 2` passes, and `uv run mypy backend/devops/src` reports no error in this file.

**Brief:**

Only the calls to the repositories change (D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md; D602: docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md).

Replace `list_request_notices`, `list_notices`, `read_notice_count` and `create_notices` on `self.budget_repository` with the pinned forms, importing `BudgetRecord` from `erp_devops.storage.spend.internals.enums`. `BudgetService.list_notices(page, size)` keeps its name and signature. Acceptance criterion 6: the OpenAPI document stays unchanged.

Interface (the tests and the code meet on it): BudgetService (erp_devops/service/spend/budget.py) keeps its class, methods and signatures. Only its calls to BudgetRepository change.
Enum: from erp_devops.storage.spend.internals.enums import BudgetRecord (NOTICE, NOTICE_COUNT, REQUEST_NOTICE).
Former call -> new call:
- create_notice(n) and create_notices(ns) -> create(n) and create(ns)
- read_notice((request, kind, threshold_pct, amount_eur)) -> read(record=BudgetRecord.NOTICE, request=request, kind=kind, threshold_pct=threshold_pct, amount_eur=amount_eur)
- list_notices((offset, limit)) -> list(record=BudgetRecord.NOTICE, offset=offset, limit=limit)
- read_notice_count() -> read(record=BudgetRecord.NOTICE_COUNT)
- list_request_notices(request) -> list(record=BudgetRecord.REQUEST_NOTICE, request=request)

### <a id="k45"></a>K45: AGENT.md and the architecture pages state the five operations and their options

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 5 | [K01](#k01), [K02](#k02), [K03](#k03), [K23](#k23), [K24](#k24), [K25](#k25), [K26](#k26), [K36](#k36), [K37](#k37), [K38](#k38), [K39](#k39), [K40](#k40), [K41](#k41), [K42](#k42), [K43](#k43), [K44](#k44) | none |

**Files** (only this task may change them in its wave):

- `AGENT.md`
- `docs/technical/architecture/service-and-repository-layers.md`
- `docs/technical/architecture/conventions.md`
- `docs/technical/architecture/repository-layout.md`
- `docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md`

**Done when:** `AGENT.md` and the three pages name D602, the five operations, the `internals/` layout and the four conventions tests, matching the code. `python3 .claude/scripts/docs/readmes.py check` and the docs link checks of `tests/` pass.

**Brief:**

D602 (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md, Consequences) says AGENT.md, the service and repository layers page and the conventions page are updated by T1.76 with the code. It also revises D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md) and completes D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md).

1. `AGENT.md`, Layout and 'One service and one repository per entity': a repository's public methods are only `create`, `read`, `update`, `delete` and `list`. Its other records are typed options (`TypedDict` in `internals/<entity>/<operation>.py`, `record` enum in `internals/enums.py`, one `@overload` per kind of result). `internals/` is private to its folder, but for `enums.py`. Each overload stub has its own docstring (what that overload does, its `Args:` and `Returns:`), judged by the docstring completeness rule, and no log (the person's plan change of 2026-12-12; D602's Consequences say so).
2. `docs/technical/architecture/service-and-repository-layers.md`: replace the paragraph on the other records as named methods with the options of the five operations, with D602's example and the bases' `RepositoryOptions`.
3. `docs/technical/architecture/conventions.md`: add the four tests of `tests/conventions/repository_options/`, the overload exclusion of the log test, and the docstring completeness rule, which judges each overload stub and reports one without a docstring (ruff's `D418` is off in `pyproject.toml`). `AGENT.md`, 'Docstrings and comments', already states that rule: keep it.
4. `docs/technical/architecture/repository-layout.md`: name the five operations of the bases, the `internals/` layout and D602.

Write in plain British English with no em dashes. State nothing D602 does not state. Read the code as delivered for the exact names.

### <a id="k46"></a>K46: The devops README and graph show the repositories' options

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 5 | [K23](#k23), [K25](#k25), [K27](#k27), [K28](#k28), [K29](#k29), [K30](#k30), [K31](#k31), [K32](#k32), [K33](#k33), [K34](#k34), [K35](#k35), [K40](#k40), [K41](#k41), [K42](#k42), [K43](#k43), [K44](#k44) | none |

**Files** (only this task may change them in its wave):

- `backend/devops/README.md`
- `backend/devops/.graphify/graph.svg`
- `backend/devops/.graphify/GRAPH_REPORT.md`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/devops` prints nothing.

**Brief:**

TKT-29 (docs/harness/rules/tkt-29.md): the ticket changed the code of `backend/devops/`, so update its README with the `readme` skill (`.claude/skills/readme/`). The README must say that each repository has the five operations of D602 (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md), with its typed options and its `internals/` folders, and that the services keep their named commands (D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md). Update its Mermaid diagram if the storage layer is drawn.

Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/devops`. The container READMEs (`backend/`) belong to no task.

### <a id="k47"></a>K47: READMEs and graphs of entities, metering, country-rules and platform

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 5 | [K24](#k24), [K26](#k26), [K36](#k36), [K37](#k37), [K38](#k38), [K39](#k39) | none |

**Files** (only this task may change them in its wave):

- `backend/shared/entities/README.md`
- `backend/shared/entities/.graphify/graph.svg`
- `backend/shared/entities/.graphify/GRAPH_REPORT.md`
- `backend/shared/metering/README.md`
- `backend/shared/metering/.graphify/graph.svg`
- `backend/shared/metering/.graphify/GRAPH_REPORT.md`
- `backend/shared/country-rules/README.md`
- `backend/shared/country-rules/.graphify/graph.svg`
- `backend/shared/country-rules/.graphify/GRAPH_REPORT.md`
- `backend/platform/README.md`
- `backend/platform/.graphify/graph.svg`
- `backend/platform/.graphify/GRAPH_REPORT.md`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/shared/entities`, `--folder backend/shared/metering`, `--folder backend/shared/country-rules` and `--folder backend/platform` each print nothing.

**Brief:**

TKT-29 (docs/harness/rules/tkt-29.md): update the README of each folder whose code this ticket changed, with the `readme` skill.
- `backend/shared/entities`: the bases take `**kwargs: Unpack[RepositoryOptions]`.
- `backend/shared/metering`: `MeteringServerRepository` is on the `erp_entities` base, and `check_budget`, `reserve`, `settle` and `release` became `read`, `create`, `update` and `delete`.
- `backend/shared/country-rules`: `CountryPackRepository.get` became async `read`, and `CountryRules.value` is async.
- `backend/platform`: its repositories follow their base.

All of this is from D602 (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md). Redraw each graph with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>`. The container READMEs (`backend/`, `backend/shared/`) belong to no task.

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Conventions tests of D602: five operations, typed options, internals",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/conventions/repository_options/repository_option_scanner.py",
      "tests/conventions/repository_options/test_repository_option_scanner.py",
      "tests/conventions/repository_options/test_repository_options.py",
      "tests/conventions/repository_options/test_option_typing.py"
    ],
    "brief": "Write the conventions tests that D602 asks for (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md, section Consequences), in a new folder `tests/conventions/repository_options/` (`tests/conventions/` already has five files). Follow the shape of `tests/conventions/entities/operations/entity_operation_scanner.py`: a scanner class that reads a tree with `ast`, and offenders returned as sorted `path:line reason` texts. Also follow the rules in docs/technical/architecture/conventions.md and docs/technical/architecture/service-and-repository-layers.md.\n\n1. `repository_option_scanner.py`: `RepositoryOptionScanner`, as pinned in the interface.\n2. `test_repository_option_scanner.py`: `TestRepositoryOptionScanner`. For each rule, one fixture tree in `tmp_path` that the rule reports and one compliant tree that passes. Acceptance criterion 3 of TICKET.md asks for this.\n3. `test_repository_options.py`: `TestRepositoryOptions`, with one test per rule on the real repository root, each asserting an empty list. These tests fail until the repository tasks land, which is expected.\n4. `test_option_typing.py`: `TestOptionTyping`, for acceptance criterion 2. Run mypy with `mypy.api.run` and the root `pyproject.toml` configuration on a snippet in `tmp_path` that calls `DevOpsAgentRepository.list`. Assert that the accepted call gets no error, and that the call with a missing option, the call with a wrong type and the call with an unknown option each get an error on their line.\n\nGive every test a docstring starting with `Check that`. Do not use `unittest.mock`. The scanner reads only the `src/` folders that `tests.conventions.helpers.source_folders` lists.\n\nInterface (the tests and the code meet on it): Module tests/conventions/repository_options/repository_option_scanner.py:\nclass RepositoryOptionScanner:\n  OPERATIONS: ClassVar[Tuple[str, ...]] = ('create', 'read', 'update', 'delete', 'list')\n  POSITIONAL: ClassVar[Dict[str, Tuple[str, ...]]] = {'create': ('payload',), 'read': ('key',), 'update': ('key', 'change'), 'delete': ('key',), 'list': ('query',)}\n  INTERNALS: ClassVar[str] = 'internals'\n  ENUMS: ClassVar[str] = 'enums'\n  STORAGE_LAYER: ClassVar[str] = 'storage'\n  REPOSITORY_BASE: ClassVar[str] = 'BaseRepository'\n  def __init__(self, root: Path) -> None\n  def extra_public_methods(self) -> List[str]: each method (sync, async or property) of a repository class whose name does not start with '_' and is not in OPERATIONS.\n  def untyped_options(self) -> List[str]: in a repository class, each operation definition (overload stubs included) that has *args; a **kwargs not annotated Unpack[<Name>]; a positional parameter other than POSITIONAL[operation]; or a keyword-only parameter (on an overload) that is not a key of the TypedDict the implementation's **kwargs unpacks (the class is found by its import in the module). It also reports any keyword-only parameter on the implementation itself.\n  def stray_option_types(self) -> List[str]: each class based on TypedDict, defined below a storage/ folder or named *Options, that is not below a folder named internals.\n  def internals_imports(self) -> List[str]: each import of a module whose dotted path holds an 'internals' part, other than '<...>.internals.enums', made from a file outside the folder that holds that internals/ folder.\nA repository class is a module-level class named BaseRepository, or a class named *Repository in a file below a storage/ folder, in the source folders of tests.conventions.helpers.source_folders(root). Each method returns sorted 'path:line reason' texts, with path relative to root in posix form, and returns [] when the tree complies.\n\nUsed by test_option_typing.py (written by K27): module erp_devops.storage.agent.internals.enums holds @unique class AgentRecord(StrEnum) with RIGHT = 'right'. Module erp_devops.storage.agent.devops_agent holds DevOpsAgentRepository, whose list has the overloads list(self, query: Optional[int] = None) -> List[DevOpsAgentRun] and list(self, query: None = None, *, record: Literal[AgentRecord.RIGHT], repository: str) -> List[DevOpsAgentRight], with the implementation list(self, query: Optional[int] = None, **kwargs: Unpack[AgentListOptions]). Accepted: await repository.list(record=AgentRecord.RIGHT, repository='gpbcom/SimpleERP'). Refused: list(record=AgentRecord.RIGHT) (missing), list(record=AgentRecord.RIGHT, repository=1) (wrong type), and list(record=AgentRecord.RIGHT, repository='x', colour='red') (unknown).",
    "done_when": "`uv run --all-packages pytest --collect-only -q tests/conventions/repository_options` loads the four files, and `uv run pytest tests/conventions/repository_options/test_repository_option_scanner.py -n 2` passes. `test_repository_options.py` and `test_option_typing.py` pass once K23 to K39 have landed.",
    "interface": "Module tests/conventions/repository_options/repository_option_scanner.py:\nclass RepositoryOptionScanner:\n  OPERATIONS: ClassVar[Tuple[str, ...]] = ('create', 'read', 'update', 'delete', 'list')\n  POSITIONAL: ClassVar[Dict[str, Tuple[str, ...]]] = {'create': ('payload',), 'read': ('key',), 'update': ('key', 'change'), 'delete': ('key',), 'list': ('query',)}\n  INTERNALS: ClassVar[str] = 'internals'\n  ENUMS: ClassVar[str] = 'enums'\n  STORAGE_LAYER: ClassVar[str] = 'storage'\n  REPOSITORY_BASE: ClassVar[str] = 'BaseRepository'\n  def __init__(self, root: Path) -> None\n  def extra_public_methods(self) -> List[str]: each method (sync, async or property) of a repository class whose name does not start with '_' and is not in OPERATIONS.\n  def untyped_options(self) -> List[str]: in a repository class, each operation definition (overload stubs included) that has *args; a **kwargs not annotated Unpack[<Name>]; a positional parameter other than POSITIONAL[operation]; or a keyword-only parameter (on an overload) that is not a key of the TypedDict the implementation's **kwargs unpacks (the class is found by its import in the module). It also reports any keyword-only parameter on the implementation itself.\n  def stray_option_types(self) -> List[str]: each class based on TypedDict, defined below a storage/ folder or named *Options, that is not below a folder named internals.\n  def internals_imports(self) -> List[str]: each import of a module whose dotted path holds an 'internals' part, other than '<...>.internals.enums', made from a file outside the folder that holds that internals/ folder.\nA repository class is a module-level class named BaseRepository, or a class named *Repository in a file below a storage/ folder, in the source folders of tests.conventions.helpers.source_folders(root). Each method returns sorted 'path:line reason' texts, with path relative to root in posix form, and returns [] when the tree complies.\n\nUsed by test_option_typing.py (written by K27): module erp_devops.storage.agent.internals.enums holds @unique class AgentRecord(StrEnum) with RIGHT = 'right'. Module erp_devops.storage.agent.devops_agent holds DevOpsAgentRepository, whose list has the overloads list(self, query: Optional[int] = None) -> List[DevOpsAgentRun] and list(self, query: None = None, *, record: Literal[AgentRecord.RIGHT], repository: str) -> List[DevOpsAgentRight], with the implementation list(self, query: Optional[int] = None, **kwargs: Unpack[AgentListOptions]). Accepted: await repository.list(record=AgentRecord.RIGHT, repository='gpbcom/SimpleERP'). Refused: list(record=AgentRecord.RIGHT) (missing), list(record=AgentRecord.RIGHT, repository=1) (wrong type), and list(record=AgentRecord.RIGHT, repository='x', colour='red') (unknown).",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Conventions: overload stubs left out of the log and docstring tests",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/conventions/logs/entry_logs/entry_log_scanner.py",
      "tests/conventions/logs/entry_logs/test_entry_log_scanner.py",
      "tests/conventions/docstrings/completeness/docstring_completeness_scanner.py",
      "tests/conventions/docstrings/completeness/test_docstring_completeness_scanner.py",
      "tests/conventions/docstrings/backlog/docstring_backlog_scanner.py",
      "tests/conventions/docstrings/backlog/test_docstring_backlog_scanner.py",
      "pyproject.toml"
    ],
    "brief": "D602 (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md, Consequences) says: 'The tests on docstrings and logs leave out the `@overload` lines, which have no body'. The repositories now get `@overload` stubs (`async def`, body `...`, no docstring, no log) before the implementation of `create`, `read` or `list`.\n\nMake the scanners above leave out every function decorated `@overload` or `@typing.overload`:\n- the entry-log rule: an INFO `Start` line first in every public method of a repository, service or endpoint;\n- the docstring completeness rule;\n- the docstring presence rule of the backlog scanner.\n\nThe implementation that follows the stubs is still judged. For each scanner, add fixture tests showing that a stub is left alone and that the implementation is still reported when it lacks its docstring or its `Start` line. Keep the scanners' public names. The rules are in docs/technical/architecture/conventions.md. `tests/conventions/logs/silent_functions/silent_function_scanner.py` already handles overloads and can serve as a model.\n\nInterface (the tests and the code meet on it): Scanner classes keep their names and public methods: tests/conventions/logs/entry_logs/entry_log_scanner.py, tests/conventions/docstrings/completeness/docstring_completeness_scanner.py and tests/conventions/docstrings/backlog/docstring_backlog_scanner.py. Each now skips any FunctionDef or AsyncFunctionDef whose decorator list holds the name 'overload' or the attribute 'typing.overload'. The undecorated implementation that follows the stubs is judged as before.",
    "done_when": "`uv run pytest tests/conventions/logs/entry_logs tests/conventions/docstrings -n 2` passes, including the new overload fixture tests.",
    "interface": "Scanner classes keep their names and public methods: tests/conventions/logs/entry_logs/entry_log_scanner.py, tests/conventions/docstrings/completeness/docstring_completeness_scanner.py and tests/conventions/docstrings/backlog/docstring_backlog_scanner.py. Each now skips any FunctionDef or AsyncFunctionDef whose decorator list holds the name 'overload' or the attribute 'typing.overload'. The undecorated implementation that follows the stubs is judged as before.",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Conventions: the internals/ folders of D602 accepted by the folder rules",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/conventions/helpers.py",
      "tests/conventions/entity_folders/entity_folder_scanner.py",
      "tests/conventions/entity_folders/test_entity_folder_scanner.py",
      "tests/conventions/entities/entity_layer_scanner.py",
      "tests/conventions/entities/test_entity_layer_scanner.py"
    ],
    "brief": "D602 (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md, Choice, 'The layout') adds an `internals/` folder in each `storage/` folder whose repositories take options. It holds:\n- `internals/enums.py`;\n- `internals/<entity>/<operation>.py` (`read.py`, `list.py`);\n- in devops, `storage/bases/internals/options.py`;\n- in erp_entities, `storage/internals/options.py`;\n- in erp_metering, `storage/metering_server/internals/metering_server/read.py`.\n\nThe tests mirror these folders under `tests/storage/.../internals/`. These folders are about no entity and are no domain (D580, D582, D581 as revised by D602: docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md).\n\nFirst write fixture tests that build this layout in `tmp_path` and run the scanners of `entity_folders/` and `entities/` on it. Then change the scanners, and `helpers.py` if needed, only where a fixture is reported. Prefer one rule, 'a folder named `internals` inside a `storage/` folder, and every folder below it', to a list of paths: `NO_ENTITY_FOLDERS` fails on a path that names no folder, and these folders do not exist yet. Keep every public name, and the rules in docs/technical/architecture/conventions.md.\n\nInterface (the tests and the code meet on it): Scanners keep their class names and public methods: tests/conventions/entity_folders/entity_folder_scanner.py and tests/conventions/entities/entity_layer_scanner.py. A folder named 'internals' directly inside a folder of a storage/ layer (in src/ and in tests/), and every folder below it, is about no entity and no domain. Its files are not judged by the D580 and D582 rules: enums.py, options.py, <entity>/read.py, <entity>/list.py, and their test_<name>.py mirrors.",
    "done_when": "`uv run pytest tests/conventions/entity_folders tests/conventions/entities -n 2` passes, including the new fixtures of the internals/ layout.",
    "interface": "Scanners keep their class names and public methods: tests/conventions/entity_folders/entity_folder_scanner.py and tests/conventions/entities/entity_layer_scanner.py. A folder named 'internals' directly inside a folder of a storage/ layer (in src/ and in tests/), and every folder below it, is about no entity and no domain. Its files are not judged by the D580 and D582 rules: enums.py, options.py, <entity>/read.py, <entity>/list.py, and their test_<name>.py mirrors.",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "Tests of the devops repository base with options",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/storage/bases/test_base.py",
      "backend/devops/tests/storage/bases/sample.py",
      "backend/devops/tests/storage/bases/test_subclass_signatures.py",
      "backend/devops/tests/storage/bases/internals/test_options.py"
    ],
    "brief": "Test the devops base of the repositories as D602 changes it (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md, 'The bases take options'; D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md).\n\nWhat to cover:\n- Each of the five abstract operations has a `**kwargs` parameter (VAR_KEYWORD) and no `*args`.\n- `read`'s `key` and `list`'s `query` default to `None`.\n- `RepositoryOptions` is a TypedDict with `__total__` False and no key.\n- `sample.py`: update `SampleRepository` to the new signatures.\n- `test_subclass_signatures.py`: one parametrized test, through `inspect.signature`, that `read`'s `key` and `list`'s `query` default to `None` on `CompanySourceRepository`, `UserTicketRepository`, `VulnerabilityRepository` and `ConfigurationRepository`, the devops repositories that take no option.\n\nUse one `Test<Subject>` class per file. Each test is named as a sentence, with a docstring starting `Check that`. Do not use `unittest.mock`.\n\nInterface (the tests and the code meet on it): Module backend/devops/src/erp_devops/storage/bases/internals/options.py (package backend/devops/src/erp_devops/storage/bases/internals/__init__.py):\n- class RepositoryOptions(TypedDict, total=False): no key. It is the options of every operation of the devops repository base (D602).\nModule backend/devops/src/erp_devops/storage/bases/base.py, class BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](EntityOperations[RecordT, KeyT, CreateT, ChangeT, QueryT, List[RecordT]]). The type parameters are unchanged, and EntityOperations and SqlRepository are unchanged.\n- @abstractmethod async def create(self, payload: CreateT, **kwargs: Unpack[RepositoryOptions]) -> RecordT\n- @abstractmethod async def read(self, key: Optional[KeyT] = None, **kwargs: Unpack[RepositoryOptions]) -> Optional[RecordT]\n- @abstractmethod async def update(self, key: KeyT, change: ChangeT, **kwargs: Unpack[RepositoryOptions]) -> RecordT\n- @abstractmethod async def delete(self, key: KeyT, **kwargs: Unpack[RepositoryOptions]) -> None\n- @abstractmethod async def list(self, query: Optional[QueryT] = None, **kwargs: Unpack[RepositoryOptions]) -> List[RecordT]\nThe devops repositories without options keep their bodies and get only these signatures. A key or query of None reads nothing: read returns None and list returns [], with no statement. Where the key type is None or the query type is NoPayload, None keeps its former meaning.\n- CompanySourceRepository (erp_devops/storage/copy/company_source.py): async def read(self, key: Optional[CompanyId] = None) -> Optional[CompanySource]; async def list(self, query: Optional[NoPayload] = None) -> List[CompanySource]\n- UserTicketRepository (erp_devops/storage/github/user/ticket/ticket.py): async def read(self, key: Optional[int] = None) -> Optional[ReadIssue]; async def list(self, query: Optional[GithubIssueQuery] = None) -> List[ReadIssue]\n- VulnerabilityRepository (erp_devops/storage/github/vulnerability/vulnerability.py): async def read(self, key: Optional[str] = None) -> Optional[GithubAdvisory]; async def list(self, query: Optional[NoPayload] = None) -> List[GithubAdvisory]\n- ConfigurationRepository (erp_devops/storage/platform/configuration.py): async def read(self, key: None = None) -> Optional[RawConfiguration]; async def list(self, query: Optional[NoPayload] = None) -> List[RawConfiguration]\nThe create, update and delete of these four are unchanged. An unsupported operation is still an INFO line followed by raise self._unsupported('<name>').",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/devops/tests/storage/bases/test_base.py backend/devops/tests/storage/bases/test_subclass_signatures.py backend/devops/tests/storage/bases/internals/test_options.py` loads them; the only expected error is the import of `erp_devops.storage.bases.internals.options`, not written yet.",
    "interface": "Module backend/devops/src/erp_devops/storage/bases/internals/options.py (package backend/devops/src/erp_devops/storage/bases/internals/__init__.py):\n- class RepositoryOptions(TypedDict, total=False): no key. It is the options of every operation of the devops repository base (D602).\nModule backend/devops/src/erp_devops/storage/bases/base.py, class BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](EntityOperations[RecordT, KeyT, CreateT, ChangeT, QueryT, List[RecordT]]). The type parameters are unchanged, and EntityOperations and SqlRepository are unchanged.\n- @abstractmethod async def create(self, payload: CreateT, **kwargs: Unpack[RepositoryOptions]) -> RecordT\n- @abstractmethod async def read(self, key: Optional[KeyT] = None, **kwargs: Unpack[RepositoryOptions]) -> Optional[RecordT]\n- @abstractmethod async def update(self, key: KeyT, change: ChangeT, **kwargs: Unpack[RepositoryOptions]) -> RecordT\n- @abstractmethod async def delete(self, key: KeyT, **kwargs: Unpack[RepositoryOptions]) -> None\n- @abstractmethod async def list(self, query: Optional[QueryT] = None, **kwargs: Unpack[RepositoryOptions]) -> List[RecordT]\nThe devops repositories without options keep their bodies and get only these signatures. A key or query of None reads nothing: read returns None and list returns [], with no statement. Where the key type is None or the query type is NoPayload, None keeps its former meaning.\n- CompanySourceRepository (erp_devops/storage/copy/company_source.py): async def read(self, key: Optional[CompanyId] = None) -> Optional[CompanySource]; async def list(self, query: Optional[NoPayload] = None) -> List[CompanySource]\n- UserTicketRepository (erp_devops/storage/github/user/ticket/ticket.py): async def read(self, key: Optional[int] = None) -> Optional[ReadIssue]; async def list(self, query: Optional[GithubIssueQuery] = None) -> List[ReadIssue]\n- VulnerabilityRepository (erp_devops/storage/github/vulnerability/vulnerability.py): async def read(self, key: Optional[str] = None) -> Optional[GithubAdvisory]; async def list(self, query: Optional[NoPayload] = None) -> List[GithubAdvisory]\n- ConfigurationRepository (erp_devops/storage/platform/configuration.py): async def read(self, key: None = None) -> Optional[RawConfiguration]; async def list(self, query: Optional[NoPayload] = None) -> List[RawConfiguration]\nThe create, update and delete of these four are unchanged. An unsupported operation is still an INFO line followed by raise self._unsupported('<name>').",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "Tests of the erp_entities repository base with options",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/shared/entities/tests/storage/test_base.py",
      "backend/shared/entities/tests/storage/note.py",
      "backend/shared/entities/tests/storage/internals/test_options.py"
    ],
    "brief": "Test the `erp_entities` base of the repositories as D602 changes it (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md, 'The bases take options': `erp_entities` has its own `RepositoryOptions`; D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md).\n\nWhat to cover:\n- Each of the five abstract operations has a `**kwargs` parameter and no `*args`.\n- `read`'s `key` and `list`'s `query` default to `None`.\n- `RepositoryOptions` is a TypedDict with `__total__` False and no key.\n- `NoteRepository` in `note.py` follows the new signatures.\n\nKeep the existing tests of `test_base.py`. The platform repositories are covered by their existing tests (backend/platform/tests) and by mypy.\n\nInterface (the tests and the code meet on it): Module backend/shared/entities/src/erp_entities/storage/internals/options.py (package backend/shared/entities/src/erp_entities/storage/internals/__init__.py):\n- class RepositoryOptions(TypedDict, total=False): no key.\nModule backend/shared/entities/src/erp_entities/storage/base.py, class BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC). The type parameters, logger and _unsupported(self, operation: str) -> SEOperationNotSupportedError are unchanged.\n- @abstractmethod async def create(self, payload: CreateT, **kwargs: Unpack[RepositoryOptions]) -> RecordT\n- @abstractmethod async def read(self, key: Optional[KeyT] = None, **kwargs: Unpack[RepositoryOptions]) -> Optional[RecordT]\n- @abstractmethod async def update(self, key: KeyT, change: ChangeT, **kwargs: Unpack[RepositoryOptions]) -> RecordT\n- @abstractmethod async def delete(self, key: KeyT, **kwargs: Unpack[RepositoryOptions]) -> None\n- @abstractmethod async def list(self, query: Optional[QueryT] = None, **kwargs: Unpack[RepositoryOptions]) -> List[RecordT]\nPlatform repositories (backend/platform/src/erp_platform/storage/), bodies unchanged:\n- ContractRepository (contract/contract.py): async def read(self, key: Optional[Path] = None) -> Optional[OpenApiDocument], where None returns None and reads no file; async def list(self, query: Optional[NoPayload] = None) -> List[OpenApiDocument]\n- ProblemRepository (problem/problem.py): async def read(self, key: None = None) -> Optional[ErrorCatalog]; async def list(self, query: Optional[NoPayload] = None) -> List[ErrorCatalog]\nThe create, update and delete of both are unchanged.",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/shared/entities/tests/storage` loads them; the only expected error is the import of `erp_entities.storage.internals.options`, not written yet.",
    "interface": "Module backend/shared/entities/src/erp_entities/storage/internals/options.py (package backend/shared/entities/src/erp_entities/storage/internals/__init__.py):\n- class RepositoryOptions(TypedDict, total=False): no key.\nModule backend/shared/entities/src/erp_entities/storage/base.py, class BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC). The type parameters, logger and _unsupported(self, operation: str) -> SEOperationNotSupportedError are unchanged.\n- @abstractmethod async def create(self, payload: CreateT, **kwargs: Unpack[RepositoryOptions]) -> RecordT\n- @abstractmethod async def read(self, key: Optional[KeyT] = None, **kwargs: Unpack[RepositoryOptions]) -> Optional[RecordT]\n- @abstractmethod async def update(self, key: KeyT, change: ChangeT, **kwargs: Unpack[RepositoryOptions]) -> RecordT\n- @abstractmethod async def delete(self, key: KeyT, **kwargs: Unpack[RepositoryOptions]) -> None\n- @abstractmethod async def list(self, query: Optional[QueryT] = None, **kwargs: Unpack[RepositoryOptions]) -> List[RecordT]\nPlatform repositories (backend/platform/src/erp_platform/storage/), bodies unchanged:\n- ContractRepository (contract/contract.py): async def read(self, key: Optional[Path] = None) -> Optional[OpenApiDocument], where None returns None and reads no file; async def list(self, query: Optional[NoPayload] = None) -> List[OpenApiDocument]\n- ProblemRepository (problem/problem.py): async def read(self, key: None = None) -> Optional[ErrorCatalog]; async def list(self, query: Optional[NoPayload] = None) -> List[ErrorCatalog]\nThe create, update and delete of both are unchanged.",
    "wave": 1
  },
  {
    "id": "K06",
    "title": "Tests of DevOpsAgentRepository with typed options",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/storage/agent/devops_agent/devops_agent/test_costs.py",
      "backend/devops/tests/storage/agent/devops_agent/devops_agent/test_repository_rights.py",
      "backend/devops/tests/storage/agent/devops_agent/devops_agent/test_statements.py",
      "backend/devops/tests/storage/agent/devops_agent/quality_totals/test_quality_totals.py",
      "backend/devops/tests/storage/agent/devops_agent/helpers.py",
      "backend/devops/tests/storage/agent/internals/test_enums.py",
      "backend/devops/tests/storage/agent/internals/devops_agent/test_read.py",
      "backend/devops/tests/storage/agent/internals/devops_agent/test_list.py"
    ],
    "brief": "Rewrite the storage tests of `DevOpsAgentRepository` so they call the five operations with the typed options of D602 (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md: the `record` option, one `@overload` per kind of result).\n\n1. Every call of a former named method becomes its new form, as the interface maps it. Keep each behaviour and each statement count (acceptance criterion 5: the number of SQL statements is unchanged).\n2. Add a test that a call without `record` reads or lists the main record. Add a test that `read()` with no key returns `None`, and that `list()` with no query returns `[]`.\n3. `internals/test_enums.py`: `TestEnums` for `AgentRecord`: its members, its kebab-case values, and `@unique`.\n4. `internals/devops_agent/test_read.py` and `test_list.py`: the options are TypedDicts, `total=False`, with exactly the keys and types pinned. Check them with `typing.get_type_hints`.\n\nThe `devops_agent/devops_agent/` folder is at its limit of five files, so add no file there. Use real PostgreSQL as the existing tests do, and no mocks.\n\nInterface (the tests and the code meet on it): Common form of D602 for the repository below:\n- Each options class is class <Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).\n- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[<Options>].\n- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case <Enum>.<MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _<former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.\n- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_<x>s did, and an empty list returns [] with no statement.\n- With no key or query and no record, read returns None and list returns [], running no statement.\n- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.\nFolder backend/devops/src/erp_devops/storage/agent/:\n- internals/__init__.py and internals/devops_agent/__init__.py (packages).\n- internals/enums.py: @unique class AgentRecord(StrEnum): COST = 'cost', COST_TOTAL = 'cost-total', QUALITY_TOTALS = 'quality-totals', REQUEST_COUNT = 'request-count', REQUEST_NUMBER = 'request-number', RIGHT = 'right'.\n- internals/devops_agent/read.py: class AgentReadOptions(TypedDict, total=False) with record: AgentRecord; repository: str; permission: AgentPermission; request: int; eur_per_usd: Decimal.\n- internals/devops_agent/list.py: class AgentListOptions(TypedDict, total=False) with record: AgentRecord; repository: str; offset: int; limit: int; requests: List[int]; eur_per_usd: Decimal; period_from: datetime; period_to: datetime.\n- devops_agent.py: class DevOpsAgentRepository(SqlRepository[DevOpsAgentRun, RecordId, DevOpsAgentRun, NoPayload, int]). The constructor, update and delete are unchanged.\n  - create overloads: (self, payload: DevOpsAgentRun) -> DevOpsAgentRun; (self, payload: DevOpsAgentRight) -> DevOpsAgentRight. Implementation: async def create(self, payload: Union[DevOpsAgentRun, DevOpsAgentRight]) -> Union[DevOpsAgentRun, DevOpsAgentRight].\n  - read overloads: (self, key: Optional[RecordId] = None) -> Optional[DevOpsAgentRun]; (self, key: None = None, *, record: Literal[AgentRecord.RIGHT], repository: str, permission: AgentPermission) -> Optional[DevOpsAgentRight]; (self, key: None = None, *, record: Literal[AgentRecord.REQUEST_COUNT]) -> int; (self, key: None = None, *, record: Literal[AgentRecord.COST_TOTAL], request: int, eur_per_usd: Decimal) -> Decimal. Implementation: async def read(self, key: Optional[RecordId] = None, **kwargs: Unpack[AgentReadOptions]) -> Union[Optional[DevOpsAgentRun], Optional[DevOpsAgentRight], int, Decimal].\n  - list overloads: (self, query: Optional[int] = None) -> List[DevOpsAgentRun]; (self, query: None = None, *, record: Literal[AgentRecord.RIGHT], repository: str) -> List[DevOpsAgentRight]; (self, query: None = None, *, record: Literal[AgentRecord.REQUEST_NUMBER], offset: int, limit: int) -> List[int]; (self, query: None = None, *, record: Literal[AgentRecord.COST], requests: List[int], eur_per_usd: Decimal) -> List[RunCost]; (self, query: None = None, *, record: Literal[AgentRecord.QUALITY_TOTALS], period_from: datetime, period_to: datetime) -> List[QualityTotals]. Implementation: async def list(self, query: Optional[int] = None, **kwargs: Unpack[AgentListOptions]) -> Union[List[DevOpsAgentRun], List[DevOpsAgentRight], List[int], List[RunCost], List[QualityTotals]].\n  - Former call -> new call:\n    - create_right(right) -> create(right)\n    - read_right((repository, permission)) -> read(record=AgentRecord.RIGHT, repository=repository, permission=permission)\n    - list_rights(repository) -> list(record=AgentRecord.RIGHT, repository=repository)\n    - list_request_numbers(offset, limit) -> list(record=AgentRecord.REQUEST_NUMBER, offset=offset, limit=limit)\n    - read_request_count() -> read(record=AgentRecord.REQUEST_COUNT)\n    - list_costs(requests, eur_per_usd) -> list(record=AgentRecord.COST, requests=requests, eur_per_usd=eur_per_usd)\n    - read_cost_total(request, eur_per_usd) -> read(record=AgentRecord.COST_TOTAL, request=request, eur_per_usd=eur_per_usd)\n    - list_quality_totals(period_from, period_to) -> list(record=AgentRecord.QUALITY_TOTALS, period_from=period_from, period_to=period_to)",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/devops/tests/storage/agent` loads them; the only expected errors are imports of `erp_devops.storage.agent.internals.*`, not written yet.",
    "interface": "Common form of D602 for the repository below:\n- Each options class is class <Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).\n- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[<Options>].\n- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case <Enum>.<MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _<former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.\n- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_<x>s did, and an empty list returns [] with no statement.\n- With no key or query and no record, read returns None and list returns [], running no statement.\n- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.\nFolder backend/devops/src/erp_devops/storage/agent/:\n- internals/__init__.py and internals/devops_agent/__init__.py (packages).\n- internals/enums.py: @unique class AgentRecord(StrEnum): COST = 'cost', COST_TOTAL = 'cost-total', QUALITY_TOTALS = 'quality-totals', REQUEST_COUNT = 'request-count', REQUEST_NUMBER = 'request-number', RIGHT = 'right'.\n- internals/devops_agent/read.py: class AgentReadOptions(TypedDict, total=False) with record: AgentRecord; repository: str; permission: AgentPermission; request: int; eur_per_usd: Decimal.\n- internals/devops_agent/list.py: class AgentListOptions(TypedDict, total=False) with record: AgentRecord; repository: str; offset: int; limit: int; requests: List[int]; eur_per_usd: Decimal; period_from: datetime; period_to: datetime.\n- devops_agent.py: class DevOpsAgentRepository(SqlRepository[DevOpsAgentRun, RecordId, DevOpsAgentRun, NoPayload, int]). The constructor, update and delete are unchanged.\n  - create overloads: (self, payload: DevOpsAgentRun) -> DevOpsAgentRun; (self, payload: DevOpsAgentRight) -> DevOpsAgentRight. Implementation: async def create(self, payload: Union[DevOpsAgentRun, DevOpsAgentRight]) -> Union[DevOpsAgentRun, DevOpsAgentRight].\n  - read overloads: (self, key: Optional[RecordId] = None) -> Optional[DevOpsAgentRun]; (self, key: None = None, *, record: Literal[AgentRecord.RIGHT], repository: str, permission: AgentPermission) -> Optional[DevOpsAgentRight]; (self, key: None = None, *, record: Literal[AgentRecord.REQUEST_COUNT]) -> int; (self, key: None = None, *, record: Literal[AgentRecord.COST_TOTAL], request: int, eur_per_usd: Decimal) -> Decimal. Implementation: async def read(self, key: Optional[RecordId] = None, **kwargs: Unpack[AgentReadOptions]) -> Union[Optional[DevOpsAgentRun], Optional[DevOpsAgentRight], int, Decimal].\n  - list overloads: (self, query: Optional[int] = None) -> List[DevOpsAgentRun]; (self, query: None = None, *, record: Literal[AgentRecord.RIGHT], repository: str) -> List[DevOpsAgentRight]; (self, query: None = None, *, record: Literal[AgentRecord.REQUEST_NUMBER], offset: int, limit: int) -> List[int]; (self, query: None = None, *, record: Literal[AgentRecord.COST], requests: List[int], eur_per_usd: Decimal) -> List[RunCost]; (self, query: None = None, *, record: Literal[AgentRecord.QUALITY_TOTALS], period_from: datetime, period_to: datetime) -> List[QualityTotals]. Implementation: async def list(self, query: Optional[int] = None, **kwargs: Unpack[AgentListOptions]) -> Union[List[DevOpsAgentRun], List[DevOpsAgentRight], List[int], List[RunCost], List[QualityTotals]].\n  - Former call -> new call:\n    - create_right(right) -> create(right)\n    - read_right((repository, permission)) -> read(record=AgentRecord.RIGHT, repository=repository, permission=permission)\n    - list_rights(repository) -> list(record=AgentRecord.RIGHT, repository=repository)\n    - list_request_numbers(offset, limit) -> list(record=AgentRecord.REQUEST_NUMBER, offset=offset, limit=limit)\n    - read_request_count() -> read(record=AgentRecord.REQUEST_COUNT)\n    - list_costs(requests, eur_per_usd) -> list(record=AgentRecord.COST, requests=requests, eur_per_usd=eur_per_usd)\n    - read_cost_total(request, eur_per_usd) -> read(record=AgentRecord.COST_TOTAL, request=request, eur_per_usd=eur_per_usd)\n    - list_quality_totals(period_from, period_to) -> list(record=AgentRecord.QUALITY_TOTALS, period_from=period_from, period_to=period_to)",
    "wave": 1
  },
  {
    "id": "K07",
    "title": "Tests of CopyRepository with typed options",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/storage/copy/copy/statements/test_statement_counts.py",
      "backend/devops/tests/storage/copy/copy/test_logs.py",
      "backend/devops/tests/storage/copy/copy/test_parts.py",
      "backend/devops/tests/storage/copy/copy/test_reads.py",
      "backend/devops/tests/storage/copy/copy/helpers.py",
      "backend/devops/tests/storage/copy/internals/test_enums.py",
      "backend/devops/tests/storage/copy/internals/copy/test_read.py",
      "backend/devops/tests/storage/copy/internals/copy/test_list.py"
    ],
    "brief": "Rewrite the storage tests of `CopyRepository` so they call the five operations with the typed options of D602 (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md).\n\n1. Every call of `read_part`, `create_copy_read`, `read_copy_read` and `list_copy_reads` becomes its new form, as the interface maps it. Keep each behaviour and each statement count (acceptance criterion 5).\n2. Add a test that `read()` with no key returns `None` and runs no statement.\n3. `internals/test_enums.py`: `TestEnums` for `CopyRecord`.\n4. `internals/copy/test_read.py` and `test_list.py`: the TypedDicts' totality, keys and types.\n\nThe `tests/storage/copy/copy/` folder is at five files, so add no file there. Use real PostgreSQL and no mocks.\n\nInterface (the tests and the code meet on it): Common form of D602 for the repository below:\n- Each options class is class <Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).\n- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[<Options>].\n- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case <Enum>.<MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _<former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.\n- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_<x>s did, and an empty list returns [] with no statement.\n- With no key or query and no record, read returns None and list returns [], running no statement.\n- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.\nFolder backend/devops/src/erp_devops/storage/copy/:\n- internals/__init__.py and internals/copy/__init__.py (packages).\n- internals/enums.py: @unique class CopyRecord(StrEnum): PART = 'part', READ = 'read'.\n- internals/copy/read.py: class CopyReadOptions(TypedDict, total=False) with record: CopyRecord; run_id: RecordId; tool: CopyTool; page: Optional[str].\n- internals/copy/list.py: class CopyListOptions(TypedDict, total=False) with record: CopyRecord; run_id: RecordId.\n- copy.py: class CopyRepository(SqlRepository[MaskedCopy, RecordId, MaskedCopy, NoPayload, NoPayload]). The constructor, update and delete are unchanged.\n  - create overloads: (self, payload: MaskedCopy) -> MaskedCopy; (self, payload: CopyRead) -> CopyRead. Implementation: async def create(self, payload: Union[MaskedCopy, CopyRead]) -> Union[MaskedCopy, CopyRead].\n  - read overloads: (self, key: Optional[RecordId] = None) -> Optional[MaskedCopy]; (self, key: None = None, *, record: Literal[CopyRecord.PART], run_id: RecordId, tool: CopyTool, page: Optional[str] = None) -> Optional[MaskedCopy]; (self, key: None = None, *, record: Literal[CopyRecord.READ], run_id: RecordId) -> Optional[CopyRead]. Implementation: async def read(self, key: Optional[RecordId] = None, **kwargs: Unpack[CopyReadOptions]) -> Union[Optional[MaskedCopy], Optional[CopyRead]].\n  - list overloads: (self, query: Optional[NoPayload] = None) -> List[MaskedCopy], with the former behaviour; (self, query: None = None, *, record: Literal[CopyRecord.READ], run_id: RecordId) -> List[CopyRead]. Implementation: async def list(self, query: Optional[NoPayload] = None, **kwargs: Unpack[CopyListOptions]) -> Union[List[MaskedCopy], List[CopyRead]].\n  - Former call -> new call:\n    - read_part(run_id, tool, page) -> read(record=CopyRecord.PART, run_id=run_id, tool=tool, page=page)\n    - create_copy_read(read) -> create(read)\n    - read_copy_read(run_id) -> read(record=CopyRecord.READ, run_id=run_id)\n    - list_copy_reads(run_id) -> list(record=CopyRecord.READ, run_id=run_id)",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/devops/tests/storage/copy/copy backend/devops/tests/storage/copy/internals` loads them; the only expected errors are imports of `erp_devops.storage.copy.internals.*`, not written yet.",
    "interface": "Common form of D602 for the repository below:\n- Each options class is class <Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).\n- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[<Options>].\n- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case <Enum>.<MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _<former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.\n- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_<x>s did, and an empty list returns [] with no statement.\n- With no key or query and no record, read returns None and list returns [], running no statement.\n- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.\nFolder backend/devops/src/erp_devops/storage/copy/:\n- internals/__init__.py and internals/copy/__init__.py (packages).\n- internals/enums.py: @unique class CopyRecord(StrEnum): PART = 'part', READ = 'read'.\n- internals/copy/read.py: class CopyReadOptions(TypedDict, total=False) with record: CopyRecord; run_id: RecordId; tool: CopyTool; page: Optional[str].\n- internals/copy/list.py: class CopyListOptions(TypedDict, total=False) with record: CopyRecord; run_id: RecordId.\n- copy.py: class CopyRepository(SqlRepository[MaskedCopy, RecordId, MaskedCopy, NoPayload, NoPayload]). The constructor, update and delete are unchanged.\n  - create overloads: (self, payload: MaskedCopy) -> MaskedCopy; (self, payload: CopyRead) -> CopyRead. Implementation: async def create(self, payload: Union[MaskedCopy, CopyRead]) -> Union[MaskedCopy, CopyRead].\n  - read overloads: (self, key: Optional[RecordId] = None) -> Optional[MaskedCopy]; (self, key: None = None, *, record: Literal[CopyRecord.PART], run_id: RecordId, tool: CopyTool, page: Optional[str] = None) -> Optional[MaskedCopy]; (self, key: None = None, *, record: Literal[CopyRecord.READ], run_id: RecordId) -> Optional[CopyRead]. Implementation: async def read(self, key: Optional[RecordId] = None, **kwargs: Unpack[CopyReadOptions]) -> Union[Optional[MaskedCopy], Optional[CopyRead]].\n  - list overloads: (self, query: Optional[NoPayload] = None) -> List[MaskedCopy], with the former behaviour; (self, query: None = None, *, record: Literal[CopyRecord.READ], run_id: RecordId) -> List[CopyRead]. Implementation: async def list(self, query: Optional[NoPayload] = None, **kwargs: Unpack[CopyListOptions]) -> Union[List[MaskedCopy], List[CopyRead]].\n  - Former call -> new call:\n    - read_part(run_id, tool, page) -> read(record=CopyRecord.PART, run_id=run_id, tool=tool, page=page)\n    - create_copy_read(read) -> create(read)\n    - read_copy_read(run_id) -> read(record=CopyRecord.READ, run_id=run_id)\n    - list_copy_reads(run_id) -> list(record=CopyRecord.READ, run_id=run_id)",
    "wave": 1
  },
  {
    "id": "K08",
    "title": "Tests of VulnerabilityCaseRepository with typed options",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/storage/github/vulnerability/case/test_cases.py",
      "backend/devops/tests/storage/github/vulnerability/case/test_listing.py",
      "backend/devops/tests/storage/github/vulnerability/case/test_notices.py",
      "backend/devops/tests/storage/github/vulnerability/case/test_start_lines.py",
      "backend/devops/tests/storage/github/vulnerability/case/helpers.py",
      "backend/devops/tests/storage/github/vulnerability/internals/test_enums.py",
      "backend/devops/tests/storage/github/vulnerability/internals/case/test_read.py",
      "backend/devops/tests/storage/github/vulnerability/internals/case/test_list.py"
    ],
    "brief": "Rewrite the storage tests of `VulnerabilityCaseRepository` to the typed options of D602 (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md, including 'A read that locks the row is `read(key, for_update=True)`').\n\n1. Every call of `read_for_update`, `read_counts`, `list_alerted`, `history`, `create_notice`, `create_notices` and `list_notices` becomes its new form, as the interface maps it. Keep the behaviours and the statement counts (criterion 5).\n2. Rewrite `test_start_lines.py` so each of the five operations, and each `record` branch, logs its INFO `Start` line first.\n3. `internals/test_enums.py`: `TestEnums` for `VulnerabilityCaseRecord`.\n4. `internals/case/test_read.py` and `test_list.py`: the TypedDicts' totality, keys and types.\n\nThe `case/` folder is at five files, so add no file there. Use real PostgreSQL and no mocks.\n\nInterface (the tests and the code meet on it): Common form of D602 for the repository below:\n- Each options class is class <Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).\n- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[<Options>].\n- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case <Enum>.<MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _<former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.\n- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_<x>s did, and an empty list returns [] with no statement.\n- With no key or query and no record, read returns None and list returns [], running no statement.\n- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.\nFolder backend/devops/src/erp_devops/storage/github/vulnerability/:\n- internals/__init__.py and internals/case/__init__.py (packages).\n- internals/enums.py: @unique class VulnerabilityCaseRecord(StrEnum): ALERTED = 'alerted', COUNTS = 'counts', HISTORY = 'history', NOTICE = 'notice'.\n- internals/case/read.py: class VulnerabilityCaseReadOptions(TypedDict, total=False) with for_update: bool; record: VulnerabilityCaseRecord; listing: ListingQuery.\n- internals/case/list.py: class VulnerabilityCaseListOptions(TypedDict, total=False) with record: VulnerabilityCaseRecord; after: str; limit: int; advisory: str.\n- case.py: class VulnerabilityCaseRepository, with the same generic arguments as today (key str, query ListingQuery). The constructor, update and delete are unchanged.\n  - create overloads: (self, payload: VulnerabilityCase) -> VulnerabilityCase; (self, payload: VulnerabilityNotice) -> VulnerabilityNotice; (self, payload: List[VulnerabilityNotice]) -> List[VulnerabilityNotice]. Implementation: async def create(self, payload: Union[VulnerabilityCase, VulnerabilityNotice, List[VulnerabilityNotice]]) -> Union[VulnerabilityCase, VulnerabilityNotice, List[VulnerabilityNotice]].\n  - read overloads: (self, key: Optional[str] = None, *, for_update: bool = False) -> Optional[VulnerabilityCase]; (self, key: None = None, *, record: Literal[VulnerabilityCaseRecord.COUNTS], listing: ListingQuery) -> ListingCounts. Implementation: async def read(self, key: Optional[str] = None, **kwargs: Unpack[VulnerabilityCaseReadOptions]) -> Union[Optional[VulnerabilityCase], ListingCounts].\n  - list overloads: (self, query: Optional[ListingQuery] = None) -> List[VulnerabilityCase]; (self, query: None = None, *, record: Literal[VulnerabilityCaseRecord.ALERTED], after: str, limit: int) -> List[VulnerabilityCase]; (self, query: None = None, *, record: Literal[VulnerabilityCaseRecord.HISTORY], advisory: str) -> List[VulnerabilityCase]; (self, query: None = None, *, record: Literal[VulnerabilityCaseRecord.NOTICE], advisory: str) -> List[VulnerabilityNotice]. Implementation: async def list(self, query: Optional[ListingQuery] = None, **kwargs: Unpack[VulnerabilityCaseListOptions]) -> Union[List[VulnerabilityCase], List[VulnerabilityNotice]].\n  - Former call -> new call:\n    - read_for_update(key) -> read(key, for_update=True)\n    - read_counts(query) -> read(record=VulnerabilityCaseRecord.COUNTS, listing=query)\n    - list_alerted(after, limit) -> list(record=VulnerabilityCaseRecord.ALERTED, after=after, limit=limit)\n    - history(key) -> list(record=VulnerabilityCaseRecord.HISTORY, advisory=key)\n    - create_notice(notice) -> create(notice)\n    - create_notices(notices) -> create(notices)\n    - list_notices(advisory) -> list(record=VulnerabilityCaseRecord.NOTICE, advisory=advisory)",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/devops/tests/storage/github/vulnerability` loads them; the only expected errors are imports of `erp_devops.storage.github.vulnerability.internals.*`, not written yet.",
    "interface": "Common form of D602 for the repository below:\n- Each options class is class <Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).\n- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[<Options>].\n- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case <Enum>.<MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _<former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.\n- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_<x>s did, and an empty list returns [] with no statement.\n- With no key or query and no record, read returns None and list returns [], running no statement.\n- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.\nFolder backend/devops/src/erp_devops/storage/github/vulnerability/:\n- internals/__init__.py and internals/case/__init__.py (packages).\n- internals/enums.py: @unique class VulnerabilityCaseRecord(StrEnum): ALERTED = 'alerted', COUNTS = 'counts', HISTORY = 'history', NOTICE = 'notice'.\n- internals/case/read.py: class VulnerabilityCaseReadOptions(TypedDict, total=False) with for_update: bool; record: VulnerabilityCaseRecord; listing: ListingQuery.\n- internals/case/list.py: class VulnerabilityCaseListOptions(TypedDict, total=False) with record: VulnerabilityCaseRecord; after: str; limit: int; advisory: str.\n- case.py: class VulnerabilityCaseRepository, with the same generic arguments as today (key str, query ListingQuery). The constructor, update and delete are unchanged.\n  - create overloads: (self, payload: VulnerabilityCase) -> VulnerabilityCase; (self, payload: VulnerabilityNotice) -> VulnerabilityNotice; (self, payload: List[VulnerabilityNotice]) -> List[VulnerabilityNotice]. Implementation: async def create(self, payload: Union[VulnerabilityCase, VulnerabilityNotice, List[VulnerabilityNotice]]) -> Union[VulnerabilityCase, VulnerabilityNotice, List[VulnerabilityNotice]].\n  - read overloads: (self, key: Optional[str] = None, *, for_update: bool = False) -> Optional[VulnerabilityCase]; (self, key: None = None, *, record: Literal[VulnerabilityCaseRecord.COUNTS], listing: ListingQuery) -> ListingCounts. Implementation: async def read(self, key: Optional[str] = None, **kwargs: Unpack[VulnerabilityCaseReadOptions]) -> Union[Optional[VulnerabilityCase], ListingCounts].\n  - list overloads: (self, query: Optional[ListingQuery] = None) -> List[VulnerabilityCase]; (self, query: None = None, *, record: Literal[VulnerabilityCaseRecord.ALERTED], after: str, limit: int) -> List[VulnerabilityCase]; (self, query: None = None, *, record: Literal[VulnerabilityCaseRecord.HISTORY], advisory: str) -> List[VulnerabilityCase]; (self, query: None = None, *, record: Literal[VulnerabilityCaseRecord.NOTICE], advisory: str) -> List[VulnerabilityNotice]. Implementation: async def list(self, query: Optional[ListingQuery] = None, **kwargs: Unpack[VulnerabilityCaseListOptions]) -> Union[List[VulnerabilityCase], List[VulnerabilityNotice]].\n  - Former call -> new call:\n    - read_for_update(key) -> read(key, for_update=True)\n    - read_counts(query) -> read(record=VulnerabilityCaseRecord.COUNTS, listing=query)\n    - list_alerted(after, limit) -> list(record=VulnerabilityCaseRecord.ALERTED, after=after, limit=limit)\n    - history(key) -> list(record=VulnerabilityCaseRecord.HISTORY, advisory=key)\n    - create_notice(notice) -> create(notice)\n    - create_notices(notices) -> create(notices)\n    - list_notices(advisory) -> list(record=VulnerabilityCaseRecord.NOTICE, advisory=advisory)",
    "wave": 1
  },
  {
    "id": "K09",
    "title": "Tests of AuditRepository with typed options",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/storage/platform/audit/test_audit.py",
      "backend/devops/tests/storage/platform/audit/test_statements.py",
      "backend/devops/tests/storage/platform/internals/test_enums.py",
      "backend/devops/tests/storage/platform/internals/audit/test_read.py"
    ],
    "brief": "Rewrite the storage tests of `AuditRepository` to the typed options of D602 (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md).\n\n1. `create_entries` and `read_count` calls become their new forms, as the interface maps them. Keep behaviours and statement counts (criterion 5).\n2. `internals/test_enums.py`: `TestEnums` for `AuditRecord`.\n3. `internals/audit/test_read.py`: `AuditReadOptions`' totality, keys and types.\n\nThe `platform/audit/` test folder is at five files, so add no file there. Use real PostgreSQL and no mocks.\n\nInterface (the tests and the code meet on it): Common form of D602 for the repository below:\n- Each options class is class <Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).\n- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[<Options>].\n- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case <Enum>.<MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _<former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.\n- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_<x>s did, and an empty list returns [] with no statement.\n- With no key or query and no record, read returns None and list returns [], running no statement.\n- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.\nFolder backend/devops/src/erp_devops/storage/platform/:\n- internals/__init__.py and internals/audit/__init__.py (packages).\n- internals/enums.py: @unique class AuditRecord(StrEnum): COUNT = 'count'.\n- internals/audit/read.py: class AuditReadOptions(TypedDict, total=False) with record: AuditRecord; query: AuditQuery.\n- audit.py: class AuditRepository(SqlRepository[AuditEntry, RecordId, AuditEntry, NoPayload, AuditQuery]). The constructor, update and delete are unchanged.\n  - create overloads: (self, payload: AuditEntry) -> AuditEntry; (self, payload: List[AuditEntry]) -> List[AuditEntry]. Implementation: async def create(self, payload: Union[AuditEntry, List[AuditEntry]]) -> Union[AuditEntry, List[AuditEntry]].\n  - read overloads: (self, key: Optional[RecordId] = None) -> Optional[AuditEntry]; (self, key: None = None, *, record: Literal[AuditRecord.COUNT], query: AuditQuery) -> int. Implementation: async def read(self, key: Optional[RecordId] = None, **kwargs: Unpack[AuditReadOptions]) -> Union[Optional[AuditEntry], int].\n  - list takes no option: async def list(self, query: Optional[AuditQuery] = None) -> List[AuditEntry], where None returns [].\n  - Former call -> new call:\n    - create_entries(entries) -> create(entries)\n    - read_count(query) -> read(record=AuditRecord.COUNT, query=query)\nConfigurationRepository in the same folder takes no option (see K04).",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/devops/tests/storage/platform` loads them; the only expected errors are imports of `erp_devops.storage.platform.internals.*`, not written yet.",
    "interface": "Common form of D602 for the repository below:\n- Each options class is class <Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).\n- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[<Options>].\n- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case <Enum>.<MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _<former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.\n- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_<x>s did, and an empty list returns [] with no statement.\n- With no key or query and no record, read returns None and list returns [], running no statement.\n- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.\nFolder backend/devops/src/erp_devops/storage/platform/:\n- internals/__init__.py and internals/audit/__init__.py (packages).\n- internals/enums.py: @unique class AuditRecord(StrEnum): COUNT = 'count'.\n- internals/audit/read.py: class AuditReadOptions(TypedDict, total=False) with record: AuditRecord; query: AuditQuery.\n- audit.py: class AuditRepository(SqlRepository[AuditEntry, RecordId, AuditEntry, NoPayload, AuditQuery]). The constructor, update and delete are unchanged.\n  - create overloads: (self, payload: AuditEntry) -> AuditEntry; (self, payload: List[AuditEntry]) -> List[AuditEntry]. Implementation: async def create(self, payload: Union[AuditEntry, List[AuditEntry]]) -> Union[AuditEntry, List[AuditEntry]].\n  - read overloads: (self, key: Optional[RecordId] = None) -> Optional[AuditEntry]; (self, key: None = None, *, record: Literal[AuditRecord.COUNT], query: AuditQuery) -> int. Implementation: async def read(self, key: Optional[RecordId] = None, **kwargs: Unpack[AuditReadOptions]) -> Union[Optional[AuditEntry], int].\n  - list takes no option: async def list(self, query: Optional[AuditQuery] = None) -> List[AuditEntry], where None returns [].\n  - Former call -> new call:\n    - create_entries(entries) -> create(entries)\n    - read_count(query) -> read(record=AuditRecord.COUNT, query=query)\nConfigurationRepository in the same folder takes no option (see K04).",
    "wave": 1
  },
  {
    "id": "K10",
    "title": "Tests of RequestRepository and the request folder's enums",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/storage/request/request/queries/test_filings.py",
      "backend/devops/tests/storage/request/request/queries/test_reporters.py",
      "backend/devops/tests/storage/request/request/queries/test_waiting.py",
      "backend/devops/tests/storage/request/request/statements/test_statement_counts.py",
      "backend/devops/tests/storage/request/request/test_listing.py",
      "backend/devops/tests/storage/request/request/logs/test_start_lines.py",
      "backend/devops/tests/storage/request/internals/test_enums.py",
      "backend/devops/tests/storage/request/internals/request/test_read.py",
      "backend/devops/tests/storage/request/internals/request/test_list.py"
    ],
    "brief": "Rewrite the storage tests of `RequestRepository` to the typed options of D602 (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md). The `request/` folder holds three repositories, so its `internals/` has `request/`, `status/` and `vote/`, and one `enums.py` holding the three enums.\n\n1. Calls of `read_counts`, `read_reported`, `list_reporters`, `read_waiting`, `list_ticket_filings` and `list_feature_filings` become their new forms, as the interface maps them. Keep behaviours and statement counts (criterion 5).\n2. Update `logs/test_start_lines.py` for the five operations and their branches.\n3. `internals/test_enums.py`: one `TestEnums` class covering `RequestRecord`, `RequestStatusRecord` and `RequestVoteRecord`, all pinned below.\n4. `internals/request/test_read.py` and `test_list.py`: the TypedDicts' totality, keys and types.\n\nUse real PostgreSQL and no mocks.\n\nInterface (the tests and the code meet on it): Common form of D602 for the repository below:\n- Each options class is class <Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).\n- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[<Options>].\n- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case <Enum>.<MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _<former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.\n- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_<x>s did, and an empty list returns [] with no statement.\n- With no key or query and no record, read returns None and list returns [], running no statement.\n- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.\nFolder backend/devops/src/erp_devops/storage/request/:\n- internals/__init__.py and internals/request/__init__.py (packages).\n- internals/enums.py holds three enums, sorted by name:\n  - @unique class RequestRecord(StrEnum): COUNTS = 'counts', FEATURE_FILING = 'feature-filing', REPORTED = 'reported', REPORTER = 'reporter', TICKET_FILING = 'ticket-filing', WAITING = 'waiting'.\n  - @unique class RequestStatusRecord(StrEnum): COMMENT = 'comment', COMPANY_COUNTS = 'company-counts', COMPANY_ITEM = 'company-item', DECLINED = 'declined', DECLINED_COUNT = 'declined-count', NOTICE = 'notice', NOTICE_COUNT = 'notice-count', OFFER_CHOICE = 'offer-choice', OFFER_NOTICE = 'offer-notice', PLANNED = 'planned', RATING = 'rating', WEBHOOK = 'webhook'.\n  - @unique class RequestVoteRecord(StrEnum): COUNT = 'count', DATED_COUNT = 'dated-count', LINE = 'line', LINE_COUNTS = 'line-counts', TALLY = 'tally'.\n- internals/request/read.py: class RequestReadOptions(TypedDict, total=False) with record: RequestRecord; listing: ListingQuery; request: int; company: CompanyId.\n- internals/request/list.py: class RequestListOptions(TypedDict, total=False) with record: RequestRecord; request: int; tickets: List[int]; features: List[int].\n- request.py: class RequestRepository(SqlRepository[IntakeRecord, RecordId, IntakeRecord, IntakeRecord, ListingQuery]). The constructor, create, update and delete are unchanged.\n  - read overloads: (self, key: Optional[RecordId] = None) -> Optional[IntakeRecord]; (self, key: None = None, *, record: Literal[RequestRecord.COUNTS], listing: ListingQuery) -> ListingCounts; (self, key: None = None, *, record: Literal[RequestRecord.REPORTED], request: int, company: CompanyId) -> Optional[IntakeRecord]; (self, key: None = None, *, record: Literal[RequestRecord.WAITING]) -> Optional[IntakeRecord]. Implementation: async def read(self, key: Optional[RecordId] = None, **kwargs: Unpack[RequestReadOptions]) -> Union[Optional[IntakeRecord], ListingCounts].\n  - list overloads: (self, query: Optional[ListingQuery] = None) -> List[IntakeRecord]; (self, query: None = None, *, record: Literal[RequestRecord.REPORTER], request: int) -> List[IntakeRecord]; (self, query: None = None, *, record: Literal[RequestRecord.TICKET_FILING], tickets: List[int]) -> List[IntakeFiling]; (self, query: None = None, *, record: Literal[RequestRecord.FEATURE_FILING], features: List[int]) -> List[IntakeFiling]. Implementation: async def list(self, query: Optional[ListingQuery] = None, **kwargs: Unpack[RequestListOptions]) -> Union[List[IntakeRecord], List[IntakeFiling]].\n  - Former call -> new call:\n    - read_counts(query) -> read(record=RequestRecord.COUNTS, listing=query)\n    - read_reported(request, company) -> read(record=RequestRecord.REPORTED, request=request, company=company)\n    - list_reporters(request) -> list(record=RequestRecord.REPORTER, request=request)\n    - read_waiting() -> read(record=RequestRecord.WAITING)\n    - list_ticket_filings(tickets) -> list(record=RequestRecord.TICKET_FILING, tickets=tickets)\n    - list_feature_filings(features) -> list(record=RequestRecord.FEATURE_FILING, features=features)",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/devops/tests/storage/request/request backend/devops/tests/storage/request/internals` loads them; the only expected errors are imports of `erp_devops.storage.request.internals.*`, not written yet.",
    "interface": "Common form of D602 for the repository below:\n- Each options class is class <Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).\n- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[<Options>].\n- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case <Enum>.<MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _<former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.\n- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_<x>s did, and an empty list returns [] with no statement.\n- With no key or query and no record, read returns None and list returns [], running no statement.\n- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.\nFolder backend/devops/src/erp_devops/storage/request/:\n- internals/__init__.py and internals/request/__init__.py (packages).\n- internals/enums.py holds three enums, sorted by name:\n  - @unique class RequestRecord(StrEnum): COUNTS = 'counts', FEATURE_FILING = 'feature-filing', REPORTED = 'reported', REPORTER = 'reporter', TICKET_FILING = 'ticket-filing', WAITING = 'waiting'.\n  - @unique class RequestStatusRecord(StrEnum): COMMENT = 'comment', COMPANY_COUNTS = 'company-counts', COMPANY_ITEM = 'company-item', DECLINED = 'declined', DECLINED_COUNT = 'declined-count', NOTICE = 'notice', NOTICE_COUNT = 'notice-count', OFFER_CHOICE = 'offer-choice', OFFER_NOTICE = 'offer-notice', PLANNED = 'planned', RATING = 'rating', WEBHOOK = 'webhook'.\n  - @unique class RequestVoteRecord(StrEnum): COUNT = 'count', DATED_COUNT = 'dated-count', LINE = 'line', LINE_COUNTS = 'line-counts', TALLY = 'tally'.\n- internals/request/read.py: class RequestReadOptions(TypedDict, total=False) with record: RequestRecord; listing: ListingQuery; request: int; company: CompanyId.\n- internals/request/list.py: class RequestListOptions(TypedDict, total=False) with record: RequestRecord; request: int; tickets: List[int]; features: List[int].\n- request.py: class RequestRepository(SqlRepository[IntakeRecord, RecordId, IntakeRecord, IntakeRecord, ListingQuery]). The constructor, create, update and delete are unchanged.\n  - read overloads: (self, key: Optional[RecordId] = None) -> Optional[IntakeRecord]; (self, key: None = None, *, record: Literal[RequestRecord.COUNTS], listing: ListingQuery) -> ListingCounts; (self, key: None = None, *, record: Literal[RequestRecord.REPORTED], request: int, company: CompanyId) -> Optional[IntakeRecord]; (self, key: None = None, *, record: Literal[RequestRecord.WAITING]) -> Optional[IntakeRecord]. Implementation: async def read(self, key: Optional[RecordId] = None, **kwargs: Unpack[RequestReadOptions]) -> Union[Optional[IntakeRecord], ListingCounts].\n  - list overloads: (self, query: Optional[ListingQuery] = None) -> List[IntakeRecord]; (self, query: None = None, *, record: Literal[RequestRecord.REPORTER], request: int) -> List[IntakeRecord]; (self, query: None = None, *, record: Literal[RequestRecord.TICKET_FILING], tickets: List[int]) -> List[IntakeFiling]; (self, query: None = None, *, record: Literal[RequestRecord.FEATURE_FILING], features: List[int]) -> List[IntakeFiling]. Implementation: async def list(self, query: Optional[ListingQuery] = None, **kwargs: Unpack[RequestListOptions]) -> Union[List[IntakeRecord], List[IntakeFiling]].\n  - Former call -> new call:\n    - read_counts(query) -> read(record=RequestRecord.COUNTS, listing=query)\n    - read_reported(request, company) -> read(record=RequestRecord.REPORTED, request=request, company=company)\n    - list_reporters(request) -> list(record=RequestRecord.REPORTER, request=request)\n    - read_waiting() -> read(record=RequestRecord.WAITING)\n    - list_ticket_filings(tickets) -> list(record=RequestRecord.TICKET_FILING, tickets=tickets)\n    - list_feature_filings(features) -> list(record=RequestRecord.FEATURE_FILING, features=features)",
    "wave": 1
  },
  {
    "id": "K11",
    "title": "Tests of RequestStatusRepository with typed options",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/storage/request/status/atomic/test_writes.py",
      "backend/devops/tests/storage/request/status/listing/test_company_items.py",
      "backend/devops/tests/storage/request/status/listing/test_planned_and_declined.py",
      "backend/devops/tests/storage/request/status/statements/test_statement_counts.py",
      "backend/devops/tests/storage/request/status/test_customer_records.py",
      "backend/devops/tests/storage/request/status/test_failures.py",
      "backend/devops/tests/storage/request/status/test_notices_and_webhooks.py",
      "backend/devops/tests/storage/request/status/test_statuses.py",
      "backend/devops/tests/storage/request/status/logs/test_start_lines.py",
      "backend/devops/tests/storage/request/internals/status/test_read.py",
      "backend/devops/tests/storage/request/internals/status/test_list.py"
    ],
    "brief": "Rewrite the storage tests of `RequestStatusRepository`, which has 20 named methods today, to the typed options of D602 (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md, including `read(key, for_update=True)` and the `record` option for the rating, offer choice and offer notice read with the same arguments).\n\n1. Every former call becomes its new form, as the interface maps it. Keep behaviours and statement counts (criterion 5).\n2. Add a test that `create([])` returns `[]` and runs no statement.\n3. Update `logs/test_start_lines.py`.\n4. `internals/status/test_read.py` and `test_list.py`: the TypedDicts' totality, keys and types.\n\n`test_enums.py` for the folder belongs to K10, so do not write it. The `status/` folder is at five files, so add files only in its existing sub-folders or in `internals/`. Use real PostgreSQL and no mocks.\n\nInterface (the tests and the code meet on it): Common form of D602 for the repository below:\n- Each options class is class <Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).\n- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[<Options>].\n- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case <Enum>.<MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _<former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.\n- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_<x>s did, and an empty list returns [] with no statement.\n- With no key or query and no record, read returns None and list returns [], running no statement.\n- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.\nFolder backend/devops/src/erp_devops/storage/request/:\n- internals/status/__init__.py (package).\n- internals/enums.py (written by K31): @unique class RequestStatusRecord(StrEnum): COMMENT = 'comment', COMPANY_COUNTS = 'company-counts', COMPANY_ITEM = 'company-item', DECLINED = 'declined', DECLINED_COUNT = 'declined-count', NOTICE = 'notice', NOTICE_COUNT = 'notice-count', OFFER_CHOICE = 'offer-choice', OFFER_NOTICE = 'offer-notice', PLANNED = 'planned', RATING = 'rating', WEBHOOK = 'webhook'.\n- internals/status/read.py: class RequestStatusReadOptions(TypedDict, total=False) with for_update: bool; record: RequestStatusRecord; listing: ListingQuery; request: int; company: CompanyId; channel: NoticeChannel.\n- internals/status/list.py: class RequestStatusListOptions(TypedDict, total=False) with record: RequestStatusRecord; release: str; after: int; offset: int; limit: int; listing: ListingQuery; company: CompanyId; channel: NoticeChannel; request: int.\n- status.py: class RequestStatusRepository(SqlRepository[RequestStatus, int, RequestStatus, NoPayload, int]). The constructor, update and delete are unchanged.\n  - create overloads: (self, payload: RequestStatus) -> RequestStatus; (self, payload: RequestNotice) -> RequestNotice; (self, payload: List[RequestNotice]) -> List[RequestNotice]; (self, payload: RequestWebhook) -> RequestWebhook; (self, payload: List[RequestWebhook]) -> List[RequestWebhook]; (self, payload: RequestComment) -> RequestComment; (self, payload: RequestRating) -> RequestRating; (self, payload: RequestOfferChoice) -> RequestOfferChoice. Implementation: async def create(self, payload: Union[RequestStatus, RequestNotice, List[RequestNotice], RequestWebhook, List[RequestWebhook], RequestComment, RequestRating, RequestOfferChoice]) -> the Union of the same types. Its exceptions are unchanged (SERequestOfferChoiceAlreadyStoredError, SERequestStatusTicketMissingError).\n  - read overloads: (self, key: Optional[int] = None, *, for_update: bool = False) -> Optional[RequestStatus]; (self, key: None = None, *, record: Literal[RequestStatusRecord.DECLINED_COUNT]) -> int; (self, key: None = None, *, record: Literal[RequestStatusRecord.COMPANY_COUNTS], listing: ListingQuery) -> ListingCounts; (self, key: None = None, *, record: Literal[RequestStatusRecord.NOTICE_COUNT], company: CompanyId, channel: NoticeChannel) -> int; (self, key: None = None, *, record: Literal[RequestStatusRecord.OFFER_NOTICE], request: int, company: CompanyId) -> Optional[RequestNotice]; (self, key: None = None, *, record: Literal[RequestStatusRecord.RATING], request: int, company: CompanyId) -> Optional[RequestRating]; (self, key: None = None, *, record: Literal[RequestStatusRecord.OFFER_CHOICE], request: int, company: CompanyId) -> Optional[RequestOfferChoice]. Implementation: async def read(self, key: Optional[int] = None, **kwargs: Unpack[RequestStatusReadOptions]) -> Union[Optional[RequestStatus], int, ListingCounts, Optional[RequestNotice], Optional[RequestRating], Optional[RequestOfferChoice]].\n  - list overloads: (self, query: Optional[int] = None) -> List[RequestStatus]; (self, query: None = None, *, record: Literal[RequestStatusRecord.PLANNED], release: str, after: int, limit: int) -> List[RequestStatus]; (self, query: None = None, *, record: Literal[RequestStatusRecord.DECLINED], offset: int, limit: int) -> List[RequestStatus]; (self, query: None = None, *, record: Literal[RequestStatusRecord.COMPANY_ITEM], listing: ListingQuery) -> List[RequestStatusItem]; (self, query: None = None, *, record: Literal[RequestStatusRecord.NOTICE], company: CompanyId, channel: NoticeChannel, offset: int, limit: int) -> List[RequestNotice]; (self, query: None = None, *, record: Literal[RequestStatusRecord.WEBHOOK], request: int) -> List[RequestWebhook]; (self, query: None = None, *, record: Literal[RequestStatusRecord.COMMENT], request: int, company: CompanyId) -> List[RequestComment]. Implementation: async def list(self, query: Optional[int] = None, **kwargs: Unpack[RequestStatusListOptions]) -> Union[List[RequestStatus], List[RequestStatusItem], List[RequestNotice], List[RequestWebhook], List[RequestComment]].\n  - Former call -> new call:\n    - read_for_update(key) -> read(key, for_update=True)\n    - list_planned(release, after, limit) -> list(record=RequestStatusRecord.PLANNED, release=release, after=after, limit=limit)\n    - list_declined(offset, limit) -> list(record=RequestStatusRecord.DECLINED, offset=offset, limit=limit)\n    - read_declined_count() -> read(record=RequestStatusRecord.DECLINED_COUNT)\n    - list_company_items(query) -> list(record=RequestStatusRecord.COMPANY_ITEM, listing=query)\n    - read_company_counts(query) -> read(record=RequestStatusRecord.COMPANY_COUNTS, listing=query)\n    - create_notice(n) and create_notices(ns) -> create(n) and create(ns)\n    - list_notices(company, channel, offset, limit) -> list(record=RequestStatusRecord.NOTICE, company=company, channel=channel, offset=offset, limit=limit)\n    - read_notice_count(company, channel) -> read(record=RequestStatusRecord.NOTICE_COUNT, company=company, channel=channel)\n    - read_offer_notice(request, company) -> read(record=RequestStatusRecord.OFFER_NOTICE, request=request, company=company)\n    - create_webhook(w) and create_webhooks(ws) -> create(w) and create(ws)\n    - list_webhooks(request) -> list(record=RequestStatusRecord.WEBHOOK, request=request)\n    - create_comment(c) -> create(c)\n    - list_comments(request, company) -> list(record=RequestStatusRecord.COMMENT, request=request, company=company)\n    - create_rating(r) -> create(r)\n    - read_rating(request, company) -> read(record=RequestStatusRecord.RATING, request=request, company=company)\n    - create_offer_choice(c) -> create(c)\n    - read_offer_choice(request, company) -> read(record=RequestStatusRecord.OFFER_CHOICE, request=request, company=company)",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/devops/tests/storage/request/status backend/devops/tests/storage/request/internals/status` loads them; the only expected errors are imports of `erp_devops.storage.request.internals.*`, not written yet.",
    "interface": "Common form of D602 for the repository below:\n- Each options class is class <Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).\n- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[<Options>].\n- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case <Enum>.<MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _<former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.\n- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_<x>s did, and an empty list returns [] with no statement.\n- With no key or query and no record, read returns None and list returns [], running no statement.\n- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.\nFolder backend/devops/src/erp_devops/storage/request/:\n- internals/status/__init__.py (package).\n- internals/enums.py (written by K31): @unique class RequestStatusRecord(StrEnum): COMMENT = 'comment', COMPANY_COUNTS = 'company-counts', COMPANY_ITEM = 'company-item', DECLINED = 'declined', DECLINED_COUNT = 'declined-count', NOTICE = 'notice', NOTICE_COUNT = 'notice-count', OFFER_CHOICE = 'offer-choice', OFFER_NOTICE = 'offer-notice', PLANNED = 'planned', RATING = 'rating', WEBHOOK = 'webhook'.\n- internals/status/read.py: class RequestStatusReadOptions(TypedDict, total=False) with for_update: bool; record: RequestStatusRecord; listing: ListingQuery; request: int; company: CompanyId; channel: NoticeChannel.\n- internals/status/list.py: class RequestStatusListOptions(TypedDict, total=False) with record: RequestStatusRecord; release: str; after: int; offset: int; limit: int; listing: ListingQuery; company: CompanyId; channel: NoticeChannel; request: int.\n- status.py: class RequestStatusRepository(SqlRepository[RequestStatus, int, RequestStatus, NoPayload, int]). The constructor, update and delete are unchanged.\n  - create overloads: (self, payload: RequestStatus) -> RequestStatus; (self, payload: RequestNotice) -> RequestNotice; (self, payload: List[RequestNotice]) -> List[RequestNotice]; (self, payload: RequestWebhook) -> RequestWebhook; (self, payload: List[RequestWebhook]) -> List[RequestWebhook]; (self, payload: RequestComment) -> RequestComment; (self, payload: RequestRating) -> RequestRating; (self, payload: RequestOfferChoice) -> RequestOfferChoice. Implementation: async def create(self, payload: Union[RequestStatus, RequestNotice, List[RequestNotice], RequestWebhook, List[RequestWebhook], RequestComment, RequestRating, RequestOfferChoice]) -> the Union of the same types. Its exceptions are unchanged (SERequestOfferChoiceAlreadyStoredError, SERequestStatusTicketMissingError).\n  - read overloads: (self, key: Optional[int] = None, *, for_update: bool = False) -> Optional[RequestStatus]; (self, key: None = None, *, record: Literal[RequestStatusRecord.DECLINED_COUNT]) -> int; (self, key: None = None, *, record: Literal[RequestStatusRecord.COMPANY_COUNTS], listing: ListingQuery) -> ListingCounts; (self, key: None = None, *, record: Literal[RequestStatusRecord.NOTICE_COUNT], company: CompanyId, channel: NoticeChannel) -> int; (self, key: None = None, *, record: Literal[RequestStatusRecord.OFFER_NOTICE], request: int, company: CompanyId) -> Optional[RequestNotice]; (self, key: None = None, *, record: Literal[RequestStatusRecord.RATING], request: int, company: CompanyId) -> Optional[RequestRating]; (self, key: None = None, *, record: Literal[RequestStatusRecord.OFFER_CHOICE], request: int, company: CompanyId) -> Optional[RequestOfferChoice]. Implementation: async def read(self, key: Optional[int] = None, **kwargs: Unpack[RequestStatusReadOptions]) -> Union[Optional[RequestStatus], int, ListingCounts, Optional[RequestNotice], Optional[RequestRating], Optional[RequestOfferChoice]].\n  - list overloads: (self, query: Optional[int] = None) -> List[RequestStatus]; (self, query: None = None, *, record: Literal[RequestStatusRecord.PLANNED], release: str, after: int, limit: int) -> List[RequestStatus]; (self, query: None = None, *, record: Literal[RequestStatusRecord.DECLINED], offset: int, limit: int) -> List[RequestStatus]; (self, query: None = None, *, record: Literal[RequestStatusRecord.COMPANY_ITEM], listing: ListingQuery) -> List[RequestStatusItem]; (self, query: None = None, *, record: Literal[RequestStatusRecord.NOTICE], company: CompanyId, channel: NoticeChannel, offset: int, limit: int) -> List[RequestNotice]; (self, query: None = None, *, record: Literal[RequestStatusRecord.WEBHOOK], request: int) -> List[RequestWebhook]; (self, query: None = None, *, record: Literal[RequestStatusRecord.COMMENT], request: int, company: CompanyId) -> List[RequestComment]. Implementation: async def list(self, query: Optional[int] = None, **kwargs: Unpack[RequestStatusListOptions]) -> Union[List[RequestStatus], List[RequestStatusItem], List[RequestNotice], List[RequestWebhook], List[RequestComment]].\n  - Former call -> new call:\n    - read_for_update(key) -> read(key, for_update=True)\n    - list_planned(release, after, limit) -> list(record=RequestStatusRecord.PLANNED, release=release, after=after, limit=limit)\n    - list_declined(offset, limit) -> list(record=RequestStatusRecord.DECLINED, offset=offset, limit=limit)\n    - read_declined_count() -> read(record=RequestStatusRecord.DECLINED_COUNT)\n    - list_company_items(query) -> list(record=RequestStatusRecord.COMPANY_ITEM, listing=query)\n    - read_company_counts(query) -> read(record=RequestStatusRecord.COMPANY_COUNTS, listing=query)\n    - create_notice(n) and create_notices(ns) -> create(n) and create(ns)\n    - list_notices(company, channel, offset, limit) -> list(record=RequestStatusRecord.NOTICE, company=company, channel=channel, offset=offset, limit=limit)\n    - read_notice_count(company, channel) -> read(record=RequestStatusRecord.NOTICE_COUNT, company=company, channel=channel)\n    - read_offer_notice(request, company) -> read(record=RequestStatusRecord.OFFER_NOTICE, request=request, company=company)\n    - create_webhook(w) and create_webhooks(ws) -> create(w) and create(ws)\n    - list_webhooks(request) -> list(record=RequestStatusRecord.WEBHOOK, request=request)\n    - create_comment(c) -> create(c)\n    - list_comments(request, company) -> list(record=RequestStatusRecord.COMMENT, request=request, company=company)\n    - create_rating(r) -> create(r)\n    - read_rating(request, company) -> read(record=RequestStatusRecord.RATING, request=request, company=company)\n    - create_offer_choice(c) -> create(c)\n    - read_offer_choice(request, company) -> read(record=RequestStatusRecord.OFFER_CHOICE, request=request, company=company)",
    "wave": 1
  },
  {
    "id": "K12",
    "title": "Tests of RequestVoteRepository with typed options",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/storage/request/vote/statements/test_statement_counts.py",
      "backend/devops/tests/storage/request/vote/test_company_lines.py",
      "backend/devops/tests/storage/request/vote/test_failures.py",
      "backend/devops/tests/storage/request/vote/test_votes.py",
      "backend/devops/tests/storage/request/vote/logs/test_start_lines.py",
      "backend/devops/tests/storage/request/internals/vote/test_read.py",
      "backend/devops/tests/storage/request/internals/vote/test_list.py"
    ],
    "brief": "Rewrite the storage tests of `RequestVoteRepository` to the typed options of D602 (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md).\n\n1. Calls of `read_vote_count`, `list_tallies`, `list_lines`, `read_line_counts` and `read_dated_count` become their new forms, as the interface maps them. Keep behaviours and statement counts (criterion 5).\n2. Update `logs/test_start_lines.py`.\n3. `internals/vote/test_read.py` and `test_list.py`: the TypedDicts' totality, keys and types.\n\n`test_enums.py` for the folder belongs to K10, so do not write it. Use real PostgreSQL and no mocks.\n\nInterface (the tests and the code meet on it): Common form of D602 for the repository below:\n- Each options class is class <Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).\n- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[<Options>].\n- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case <Enum>.<MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _<former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.\n- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_<x>s did, and an empty list returns [] with no statement.\n- With no key or query and no record, read returns None and list returns [], running no statement.\n- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.\nFolder backend/devops/src/erp_devops/storage/request/:\n- internals/vote/__init__.py (package).\n- internals/enums.py (written by K31): @unique class RequestVoteRecord(StrEnum): COUNT = 'count', DATED_COUNT = 'dated-count', LINE = 'line', LINE_COUNTS = 'line-counts', TALLY = 'tally'.\n- internals/vote/read.py: class RequestVoteReadOptions(TypedDict, total=False) with record: RequestVoteRecord; request: int; listing: ListingQuery; since: datetime; until: datetime.\n- internals/vote/list.py: class RequestVoteListOptions(TypedDict, total=False) with record: RequestVoteRecord; requests: List[int]; company: CompanyId; listing: ListingQuery.\n- vote.py: class RequestVoteRepository(SqlRepository[RequestVote, Tuple[int, CompanyId], RequestVote, NoPayload, int]). The constructor, create, update and delete are unchanged.\n  - read overloads: (self, key: Optional[Tuple[int, CompanyId]] = None) -> Optional[RequestVote]; (self, key: None = None, *, record: Literal[RequestVoteRecord.COUNT], request: int) -> int; (self, key: None = None, *, record: Literal[RequestVoteRecord.LINE_COUNTS], listing: ListingQuery) -> ListingCounts; (self, key: None = None, *, record: Literal[RequestVoteRecord.DATED_COUNT], listing: ListingQuery, since: datetime, until: datetime) -> int. Implementation: async def read(self, key: Optional[Tuple[int, CompanyId]] = None, **kwargs: Unpack[RequestVoteReadOptions]) -> Union[Optional[RequestVote], int, ListingCounts].\n  - list overloads: (self, query: Optional[int] = None) -> List[RequestVote]; (self, query: None = None, *, record: Literal[RequestVoteRecord.TALLY], requests: List[int], company: CompanyId) -> List[RequestVoteTally]; (self, query: None = None, *, record: Literal[RequestVoteRecord.LINE], listing: ListingQuery) -> List[RequestVote]. Implementation: async def list(self, query: Optional[int] = None, **kwargs: Unpack[RequestVoteListOptions]) -> Union[List[RequestVote], List[RequestVoteTally]].\n  - Former call -> new call:\n    - read_vote_count(request) -> read(record=RequestVoteRecord.COUNT, request=request)\n    - list_tallies(requests, company) -> list(record=RequestVoteRecord.TALLY, requests=requests, company=company)\n    - list_lines(query) -> list(record=RequestVoteRecord.LINE, listing=query)\n    - read_line_counts(query) -> read(record=RequestVoteRecord.LINE_COUNTS, listing=query)\n    - read_dated_count(query, since, until) -> read(record=RequestVoteRecord.DATED_COUNT, listing=query, since=since, until=until)",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/devops/tests/storage/request/vote backend/devops/tests/storage/request/internals/vote` loads them; the only expected errors are imports of `erp_devops.storage.request.internals.*`, not written yet.",
    "interface": "Common form of D602 for the repository below:\n- Each options class is class <Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).\n- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[<Options>].\n- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case <Enum>.<MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _<former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.\n- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_<x>s did, and an empty list returns [] with no statement.\n- With no key or query and no record, read returns None and list returns [], running no statement.\n- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.\nFolder backend/devops/src/erp_devops/storage/request/:\n- internals/vote/__init__.py (package).\n- internals/enums.py (written by K31): @unique class RequestVoteRecord(StrEnum): COUNT = 'count', DATED_COUNT = 'dated-count', LINE = 'line', LINE_COUNTS = 'line-counts', TALLY = 'tally'.\n- internals/vote/read.py: class RequestVoteReadOptions(TypedDict, total=False) with record: RequestVoteRecord; request: int; listing: ListingQuery; since: datetime; until: datetime.\n- internals/vote/list.py: class RequestVoteListOptions(TypedDict, total=False) with record: RequestVoteRecord; requests: List[int]; company: CompanyId; listing: ListingQuery.\n- vote.py: class RequestVoteRepository(SqlRepository[RequestVote, Tuple[int, CompanyId], RequestVote, NoPayload, int]). The constructor, create, update and delete are unchanged.\n  - read overloads: (self, key: Optional[Tuple[int, CompanyId]] = None) -> Optional[RequestVote]; (self, key: None = None, *, record: Literal[RequestVoteRecord.COUNT], request: int) -> int; (self, key: None = None, *, record: Literal[RequestVoteRecord.LINE_COUNTS], listing: ListingQuery) -> ListingCounts; (self, key: None = None, *, record: Literal[RequestVoteRecord.DATED_COUNT], listing: ListingQuery, since: datetime, until: datetime) -> int. Implementation: async def read(self, key: Optional[Tuple[int, CompanyId]] = None, **kwargs: Unpack[RequestVoteReadOptions]) -> Union[Optional[RequestVote], int, ListingCounts].\n  - list overloads: (self, query: Optional[int] = None) -> List[RequestVote]; (self, query: None = None, *, record: Literal[RequestVoteRecord.TALLY], requests: List[int], company: CompanyId) -> List[RequestVoteTally]; (self, query: None = None, *, record: Literal[RequestVoteRecord.LINE], listing: ListingQuery) -> List[RequestVote]. Implementation: async def list(self, query: Optional[int] = None, **kwargs: Unpack[RequestVoteListOptions]) -> Union[List[RequestVote], List[RequestVoteTally]].\n  - Former call -> new call:\n    - read_vote_count(request) -> read(record=RequestVoteRecord.COUNT, request=request)\n    - list_tallies(requests, company) -> list(record=RequestVoteRecord.TALLY, requests=requests, company=company)\n    - list_lines(query) -> list(record=RequestVoteRecord.LINE, listing=query)\n    - read_line_counts(query) -> read(record=RequestVoteRecord.LINE_COUNTS, listing=query)\n    - read_dated_count(query, since, until) -> read(record=RequestVoteRecord.DATED_COUNT, listing=query, since=since, until=until)",
    "wave": 1
  },
  {
    "id": "K13",
    "title": "Tests of BudgetRepository with typed options",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/storage/spend/budget/budget/test_concurrency.py",
      "backend/devops/tests/storage/spend/budget/budget/test_notices.py",
      "backend/devops/tests/storage/spend/budget/budget/test_statements.py",
      "backend/devops/tests/storage/spend/budget/budget/logs/test_start_lines.py",
      "backend/devops/tests/storage/spend/budget/budget/helpers.py",
      "backend/devops/tests/storage/spend/internals/test_enums.py",
      "backend/devops/tests/storage/spend/internals/budget/test_read.py",
      "backend/devops/tests/storage/spend/internals/budget/test_list.py"
    ],
    "brief": "Rewrite the storage tests of `BudgetRepository` to the typed options of D602 (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md).\n\n1. Calls of `create_notice`, `create_notices`, `read_notice`, `list_notices`, `read_notice_count` and `list_request_notices` become their new forms, as the interface maps them. The tuple key of a notice becomes four named options. Keep behaviours and statement counts (criterion 5).\n2. `internals/test_enums.py`: `TestEnums` for `BudgetRecord`.\n3. `internals/budget/test_read.py` and `test_list.py`: the TypedDicts' totality, keys and types.\n\nThe `budget/budget/` folder is at five files, so add no file there. Use real PostgreSQL and no mocks.\n\nInterface (the tests and the code meet on it): Common form of D602 for the repository below:\n- Each options class is class <Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).\n- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[<Options>].\n- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case <Enum>.<MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _<former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.\n- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_<x>s did, and an empty list returns [] with no statement.\n- With no key or query and no record, read returns None and list returns [], running no statement.\n- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.\nFolder backend/devops/src/erp_devops/storage/spend/:\n- internals/__init__.py and internals/budget/__init__.py (packages).\n- internals/enums.py: @unique class BudgetRecord(StrEnum): NOTICE = 'notice', NOTICE_COUNT = 'notice-count', REQUEST_NOTICE = 'request-notice'.\n- internals/budget/read.py: class BudgetReadOptions(TypedDict, total=False) with record: BudgetRecord; request: int; kind: BudgetNoticeKind; threshold_pct: int; amount_eur: Decimal.\n- internals/budget/list.py: class BudgetListOptions(TypedDict, total=False) with record: BudgetRecord; offset: int; limit: int; request: int.\n- budget.py: class BudgetRepository(SqlRepository[RequestBudget, int, RequestBudget, NoPayload, int]). The constructor, update and delete are unchanged.\n  - create overloads: (self, payload: RequestBudget) -> RequestBudget; (self, payload: BudgetNotice) -> BudgetNotice; (self, payload: List[BudgetNotice]) -> List[BudgetNotice]. Implementation: async def create(self, payload: Union[RequestBudget, BudgetNotice, List[BudgetNotice]]) -> Union[RequestBudget, BudgetNotice, List[BudgetNotice]].\n  - read overloads: (self, key: Optional[int] = None) -> Optional[RequestBudget]; (self, key: None = None, *, record: Literal[BudgetRecord.NOTICE], request: int, kind: BudgetNoticeKind, threshold_pct: int, amount_eur: Decimal) -> Optional[BudgetNotice]; (self, key: None = None, *, record: Literal[BudgetRecord.NOTICE_COUNT]) -> int. Implementation: async def read(self, key: Optional[int] = None, **kwargs: Unpack[BudgetReadOptions]) -> Union[Optional[RequestBudget], Optional[BudgetNotice], int].\n  - list overloads: (self, query: Optional[int] = None) -> List[RequestBudget]; (self, query: None = None, *, record: Literal[BudgetRecord.NOTICE], offset: int, limit: int) -> List[BudgetNotice]; (self, query: None = None, *, record: Literal[BudgetRecord.REQUEST_NOTICE], request: int) -> List[BudgetNotice]. Implementation: async def list(self, query: Optional[int] = None, **kwargs: Unpack[BudgetListOptions]) -> Union[List[RequestBudget], List[BudgetNotice]].\n  - Former call -> new call:\n    - create_notice(n) and create_notices(ns) -> create(n) and create(ns)\n    - read_notice((request, kind, threshold_pct, amount_eur)) -> read(record=BudgetRecord.NOTICE, request=request, kind=kind, threshold_pct=threshold_pct, amount_eur=amount_eur)\n    - list_notices((offset, limit)) -> list(record=BudgetRecord.NOTICE, offset=offset, limit=limit)\n    - read_notice_count() -> read(record=BudgetRecord.NOTICE_COUNT)\n    - list_request_notices(request) -> list(record=BudgetRecord.REQUEST_NOTICE, request=request)",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/devops/tests/storage/spend` loads them; the only expected errors are imports of `erp_devops.storage.spend.internals.*`, not written yet.",
    "interface": "Common form of D602 for the repository below:\n- Each options class is class <Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).\n- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[<Options>].\n- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case <Enum>.<MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _<former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.\n- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_<x>s did, and an empty list returns [] with no statement.\n- With no key or query and no record, read returns None and list returns [], running no statement.\n- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.\nFolder backend/devops/src/erp_devops/storage/spend/:\n- internals/__init__.py and internals/budget/__init__.py (packages).\n- internals/enums.py: @unique class BudgetRecord(StrEnum): NOTICE = 'notice', NOTICE_COUNT = 'notice-count', REQUEST_NOTICE = 'request-notice'.\n- internals/budget/read.py: class BudgetReadOptions(TypedDict, total=False) with record: BudgetRecord; request: int; kind: BudgetNoticeKind; threshold_pct: int; amount_eur: Decimal.\n- internals/budget/list.py: class BudgetListOptions(TypedDict, total=False) with record: BudgetRecord; offset: int; limit: int; request: int.\n- budget.py: class BudgetRepository(SqlRepository[RequestBudget, int, RequestBudget, NoPayload, int]). The constructor, update and delete are unchanged.\n  - create overloads: (self, payload: RequestBudget) -> RequestBudget; (self, payload: BudgetNotice) -> BudgetNotice; (self, payload: List[BudgetNotice]) -> List[BudgetNotice]. Implementation: async def create(self, payload: Union[RequestBudget, BudgetNotice, List[BudgetNotice]]) -> Union[RequestBudget, BudgetNotice, List[BudgetNotice]].\n  - read overloads: (self, key: Optional[int] = None) -> Optional[RequestBudget]; (self, key: None = None, *, record: Literal[BudgetRecord.NOTICE], request: int, kind: BudgetNoticeKind, threshold_pct: int, amount_eur: Decimal) -> Optional[BudgetNotice]; (self, key: None = None, *, record: Literal[BudgetRecord.NOTICE_COUNT]) -> int. Implementation: async def read(self, key: Optional[int] = None, **kwargs: Unpack[BudgetReadOptions]) -> Union[Optional[RequestBudget], Optional[BudgetNotice], int].\n  - list overloads: (self, query: Optional[int] = None) -> List[RequestBudget]; (self, query: None = None, *, record: Literal[BudgetRecord.NOTICE], offset: int, limit: int) -> List[BudgetNotice]; (self, query: None = None, *, record: Literal[BudgetRecord.REQUEST_NOTICE], request: int) -> List[BudgetNotice]. Implementation: async def list(self, query: Optional[int] = None, **kwargs: Unpack[BudgetListOptions]) -> Union[List[RequestBudget], List[BudgetNotice]].\n  - Former call -> new call:\n    - create_notice(n) and create_notices(ns) -> create(n) and create(ns)\n    - read_notice((request, kind, threshold_pct, amount_eur)) -> read(record=BudgetRecord.NOTICE, request=request, kind=kind, threshold_pct=threshold_pct, amount_eur=amount_eur)\n    - list_notices((offset, limit)) -> list(record=BudgetRecord.NOTICE, offset=offset, limit=limit)\n    - read_notice_count() -> read(record=BudgetRecord.NOTICE_COUNT)\n    - list_request_notices(request) -> list(record=BudgetRecord.REQUEST_NOTICE, request=request)",
    "wave": 1
  },
  {
    "id": "K14",
    "title": "Tests of MeteringServerRepository on the erp_entities base",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/shared/metering/tests/storage/metering_server/test_metering_server.py",
      "backend/shared/metering/tests/storage/metering_server/test_metering_server_logs.py",
      "backend/shared/metering/tests/storage/metering_server/test_metering_server_request_id.py",
      "backend/shared/metering/tests/storage/metering_server/internals/metering_server/test_read.py",
      "tests/conventions/docstrings/backlog/backlog.txt"
    ],
    "brief": "D602 (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md, 'The shared libraries follow') puts `MeteringServerRepository` on the base of `erp_entities`, with the five names:\n- `check_budget` becomes `read`;\n- `reserve` becomes `create`;\n- `settle` becomes `update`;\n- `release` becomes `delete`.\n\n1. Rewrite the three storage test files to these calls, as the interface maps them, keeping every behaviour against the stand-in server (HTTP routes, refusals, request-id header, logs).\n2. Add tests for the new behaviours: the class subclasses `erp_entities.storage.base.BaseRepository`; `list` raises `SEOperationNotSupportedError` after its INFO line; `read()` without `paid_call` returns `None` and sends no request.\n3. `internals/metering_server/test_read.py`: `MeteringServerReadOptions`' totality, keys and types.\n\n4. `tests/conventions/docstrings/backlog/backlog.txt`: remove the lines of the three storage test files this task documents (`backend/shared/metering/tests/storage/metering_server/test_metering_server.py`, `test_metering_server_logs.py` and `test_metering_server_request_id.py`), since they now have their docstrings; keep every other line, the stand-in server file's included (the person's plan change of 2026-12-12).\n\nThe metering client's own tests need no change.\n\nInterface (the tests and the code meet on it): Folder backend/shared/metering/src/erp_metering/storage/metering_server/:\n- internals/__init__.py and internals/metering_server/__init__.py (packages).\n- internals/metering_server/read.py: class MeteringServerReadOptions(TypedDict, total=False) with paid_call: PaidCall.\n- metering_server.py: class MeteringServerRepository(BaseRepository[Union[BudgetCheck, Reservation, Settlement], RecordId, PaidCall, Settlement, NoPayload]), where BaseRepository is erp_entities.storage.base.BaseRepository. The constructor (http: httpx.AsyncClient, logger: Optional[Logger] = None), the ClassVars and _send are unchanged. The former private _unsupported(message, error) becomes _failure(self, message: str, error: Optional[Exception] = None) -> SEMeteringServerUnavailableError, so that the base's _unsupported(operation) is kept.\n  - async def create(self, payload: PaidCall) -> Reservation: the former reserve. It raises SEMeteringReservationRefusedError on 409 and SEMeteringServerUnavailableError otherwise.\n  - read overloads: (self, key: Optional[RecordId] = None) -> Optional[BudgetCheck], which returns None and sends no request when no paid_call is given (the key is not used: the server has no route that reads one reservation); (self, key: None = None, *, paid_call: PaidCall) -> BudgetCheck. Implementation, decorated @override: async def read(self, key: Optional[RecordId] = None, **kwargs: Unpack[MeteringServerReadOptions]) -> Optional[BudgetCheck]. This is the former check_budget. It raises SEMeteringServerUnavailableError.\n  - async def update(self, key: RecordId, change: Settlement) -> Settlement: the former settle, posting to RESERVATIONS_PATH/<key>/settlement. It raises SEMeteringServerUnavailableError.\n  - async def delete(self, key: RecordId) -> None: the former release. It raises SEMeteringServerUnavailableError.\n  - async def list(self, query: Optional[NoPayload] = None) -> List[Union[BudgetCheck, Reservation, Settlement]]: one INFO line, then raise self._unsupported('list').\n  - Former call -> new call: check_budget(c) -> read(paid_call=c); reserve(c) -> create(c); settle(s) -> update(s.reservation_id, s); release(r) -> delete(r).\nModule backend/shared/metering/src/erp_metering/service/metering/metering_client.py: MeteringClient keeps its methods and behaviour, and calls self.server.read(paid_call=...), create(...), update(reservation_id, Settlement(...)) and delete(reservation_id).",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/shared/metering/tests/storage/metering_server` loads them; the only expected error is the import of `erp_metering.storage.metering_server.internals.metering_server.read`, not written yet.",
    "interface": "Folder backend/shared/metering/src/erp_metering/storage/metering_server/:\n- internals/__init__.py and internals/metering_server/__init__.py (packages).\n- internals/metering_server/read.py: class MeteringServerReadOptions(TypedDict, total=False) with paid_call: PaidCall.\n- metering_server.py: class MeteringServerRepository(BaseRepository[Union[BudgetCheck, Reservation, Settlement], RecordId, PaidCall, Settlement, NoPayload]), where BaseRepository is erp_entities.storage.base.BaseRepository. The constructor (http: httpx.AsyncClient, logger: Optional[Logger] = None), the ClassVars and _send are unchanged. The former private _unsupported(message, error) becomes _failure(self, message: str, error: Optional[Exception] = None) -> SEMeteringServerUnavailableError, so that the base's _unsupported(operation) is kept.\n  - async def create(self, payload: PaidCall) -> Reservation: the former reserve. It raises SEMeteringReservationRefusedError on 409 and SEMeteringServerUnavailableError otherwise.\n  - read overloads: (self, key: Optional[RecordId] = None) -> Optional[BudgetCheck], which returns None and sends no request when no paid_call is given (the key is not used: the server has no route that reads one reservation); (self, key: None = None, *, paid_call: PaidCall) -> BudgetCheck. Implementation, decorated @override: async def read(self, key: Optional[RecordId] = None, **kwargs: Unpack[MeteringServerReadOptions]) -> Optional[BudgetCheck]. This is the former check_budget. It raises SEMeteringServerUnavailableError.\n  - async def update(self, key: RecordId, change: Settlement) -> Settlement: the former settle, posting to RESERVATIONS_PATH/<key>/settlement. It raises SEMeteringServerUnavailableError.\n  - async def delete(self, key: RecordId) -> None: the former release. It raises SEMeteringServerUnavailableError.\n  - async def list(self, query: Optional[NoPayload] = None) -> List[Union[BudgetCheck, Reservation, Settlement]]: one INFO line, then raise self._unsupported('list').\n  - Former call -> new call: check_budget(c) -> read(paid_call=c); reserve(c) -> create(c); settle(s) -> update(s.reservation_id, s); release(r) -> delete(r).\nModule backend/shared/metering/src/erp_metering/service/metering/metering_client.py: MeteringClient keeps its methods and behaviour, and calls self.server.read(paid_call=...), create(...), update(reservation_id, Settlement(...)) and delete(reservation_id).",
    "wave": 1
  },
  {
    "id": "K15",
    "title": "Tests of CountryPackRepository.read, now async, and of CountryRules",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/shared/country-rules/tests/storage/country_pack/test_country_pack.py",
      "backend/shared/country-rules/tests/service/country_rules/country_rules/conftest.py",
      "backend/shared/country-rules/tests/service/country_rules/country_rules/helpers.py",
      "backend/shared/country-rules/tests/service/country_rules/country_rules/test_country_rules_values_by_date.py",
      "backend/shared/country-rules/tests/service/country_rules/country_rules/test_country_rules_money_values.py",
      "backend/shared/country-rules/tests/service/country_rules/country_rules/test_country_rules_refusals.py"
    ],
    "brief": "D602 (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md, 'The shared libraries follow') puts `CountryPackRepository` on the base of `erp_entities`: `get` becomes `read`, now `async`. The repository has no other operation, so `create`, `update`, `delete` and `list` are unsupported. `CountryRules.value` must await the read, so it becomes `async`, keeping its name and arguments (D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md, the services keep their named commands).\n\n1. Rewrite `test_country_pack.py` to `await repository.read(country)`, keeping the refusals (invalid country, missing pack, unreadable pack) and the caching.\n2. Add tests that the four unsupported operations raise `SEOperationNotSupportedError` and that `read()` with no key raises `SECountryPackNotFoundError`.\n3. Rewrite the service tests to `await rules.value(...)`.\n\nAsync tests need no marker.\n\nInterface (the tests and the code meet on it): Module backend/shared/country-rules/src/erp_country_rules/storage/country_pack/country_pack.py: class CountryPackRepository(BaseRepository[CountryPack, str, NoPayload, NoPayload, NoPayload]), where BaseRepository is erp_entities.storage.base.BaseRepository. The constructor (config: CountryRulesConfig, logger: Optional[Logger] = None), PACK_FILE_NAME, COUNTRY_PATTERN and packs are unchanged.\n- async def read(self, key: Optional[str] = None) -> CountryPack: the former get. It raises SECountryPackNotFoundError (when key is None, when key is not two ASCII letters, or when there is no pack file) and SECountryPackUnreadable.\n- async def create(self, payload: NoPayload) -> CountryPack; async def update(self, key: str, change: NoPayload) -> CountryPack; async def delete(self, key: str) -> None; async def list(self, query: Optional[NoPayload] = None) -> List[CountryPack]. Each is one INFO line, then raise self._unsupported('<name>') (SEOperationNotSupportedError).\nModule backend/shared/country-rules/src/erp_country_rules/service/country_rules/country_rules.py: class CountryRules, with an unchanged constructor. async def value(self, rule: str, country: str, date: datetime.date) -> Union[Money, Decimal] awaits self.repository.read(country) and raises SECountryPackNotFoundError, SECountryRuleNotFoundError and SECountryRuleNotInForceError, as before.",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/shared/country-rules/tests` loads them with no error.",
    "interface": "Module backend/shared/country-rules/src/erp_country_rules/storage/country_pack/country_pack.py: class CountryPackRepository(BaseRepository[CountryPack, str, NoPayload, NoPayload, NoPayload]), where BaseRepository is erp_entities.storage.base.BaseRepository. The constructor (config: CountryRulesConfig, logger: Optional[Logger] = None), PACK_FILE_NAME, COUNTRY_PATTERN and packs are unchanged.\n- async def read(self, key: Optional[str] = None) -> CountryPack: the former get. It raises SECountryPackNotFoundError (when key is None, when key is not two ASCII letters, or when there is no pack file) and SECountryPackUnreadable.\n- async def create(self, payload: NoPayload) -> CountryPack; async def update(self, key: str, change: NoPayload) -> CountryPack; async def delete(self, key: str) -> None; async def list(self, query: Optional[NoPayload] = None) -> List[CountryPack]. Each is one INFO line, then raise self._unsupported('<name>') (SEOperationNotSupportedError).\nModule backend/shared/country-rules/src/erp_country_rules/service/country_rules/country_rules.py: class CountryRules, with an unchanged constructor. async def value(self, rule: str, country: str, date: datetime.date) -> Union[Money, Decimal] awaits self.repository.read(country) and raises SECountryPackNotFoundError, SECountryRuleNotFoundError and SECountryRuleNotInForceError, as before.",
    "wave": 1
  },
  {
    "id": "K16",
    "title": "Service tests of agents, costs and audit calling the repositories' new form",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/service/agent/devops_agent/devops_agent/test_logs.py",
      "backend/devops/tests/service/agent/devops_agent/devops_agent/test_rights.py",
      "backend/devops/tests/service/agent/devops_agent/devops_agent/test_rights_changes.py",
      "backend/devops/tests/service/agent/devops_agent/devops_agent/test_run.py",
      "backend/devops/tests/service/agent/devops_agent/run_storage/test_run_statements.py",
      "backend/devops/tests/service/agent/devops_agent/run_storage/test_run_storage.py"
    ],
    "brief": "The services keep their named commands, and only their calls to the repositories change (D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md; D602: docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md). Acceptance criterion 7: the tests of the services pass, changed only where they call a repository.\n\nIn these test files, change only the lines that call a repository (`create_right`, `read_right`, `read_request_count`...) to the new forms the interface maps. Leave the calls to the services, the assertions and the behaviours as they are.\n\nInterface (the tests and the code meet on it): The services keep their classes, methods and signatures: DevOpsAgentService (erp_devops/service/agent/devops_agent.py), the quality service (service/agent/quality.py), the cost service (service/spend/cost.py) and the audit service (service/platform/audit.py). Only their calls to the repositories change.\nEnums: from erp_devops.storage.agent.internals.enums import AgentRecord (COST, COST_TOTAL, QUALITY_TOTALS, REQUEST_COUNT, REQUEST_NUMBER, RIGHT); from erp_devops.storage.platform.internals.enums import AuditRecord (COUNT).\nFormer call -> new call on DevOpsAgentRepository:\n- create_right(right) -> create(right)\n- read_right((repository, permission)) -> read(record=AgentRecord.RIGHT, repository=repository, permission=permission)\n- list_rights(repository) -> list(record=AgentRecord.RIGHT, repository=repository)\n- list_request_numbers(offset, limit) -> list(record=AgentRecord.REQUEST_NUMBER, offset=offset, limit=limit)\n- read_request_count() -> read(record=AgentRecord.REQUEST_COUNT)\n- list_costs(requests, eur_per_usd) -> list(record=AgentRecord.COST, requests=requests, eur_per_usd=eur_per_usd)\n- read_cost_total(request, eur_per_usd) -> read(record=AgentRecord.COST_TOTAL, request=request, eur_per_usd=eur_per_usd)\n- list_quality_totals(period_from, period_to) -> list(record=AgentRecord.QUALITY_TOTALS, period_from=period_from, period_to=period_to)\nFormer call -> new call on AuditRepository:\n- create_entries(entries) -> create(entries)\n- read_count(query) -> read(record=AuditRecord.COUNT, query=query)",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/devops/tests/service/agent` loads them; the only expected errors are imports of `erp_devops.storage.*.internals.enums`, not written yet.",
    "interface": "The services keep their classes, methods and signatures: DevOpsAgentService (erp_devops/service/agent/devops_agent.py), the quality service (service/agent/quality.py), the cost service (service/spend/cost.py) and the audit service (service/platform/audit.py). Only their calls to the repositories change.\nEnums: from erp_devops.storage.agent.internals.enums import AgentRecord (COST, COST_TOTAL, QUALITY_TOTALS, REQUEST_COUNT, REQUEST_NUMBER, RIGHT); from erp_devops.storage.platform.internals.enums import AuditRecord (COUNT).\nFormer call -> new call on DevOpsAgentRepository:\n- create_right(right) -> create(right)\n- read_right((repository, permission)) -> read(record=AgentRecord.RIGHT, repository=repository, permission=permission)\n- list_rights(repository) -> list(record=AgentRecord.RIGHT, repository=repository)\n- list_request_numbers(offset, limit) -> list(record=AgentRecord.REQUEST_NUMBER, offset=offset, limit=limit)\n- read_request_count() -> read(record=AgentRecord.REQUEST_COUNT)\n- list_costs(requests, eur_per_usd) -> list(record=AgentRecord.COST, requests=requests, eur_per_usd=eur_per_usd)\n- read_cost_total(request, eur_per_usd) -> read(record=AgentRecord.COST_TOTAL, request=request, eur_per_usd=eur_per_usd)\n- list_quality_totals(period_from, period_to) -> list(record=AgentRecord.QUALITY_TOTALS, period_from=period_from, period_to=period_to)\nFormer call -> new call on AuditRepository:\n- create_entries(entries) -> create(entries)\n- read_count(query) -> read(record=AuditRecord.COUNT, query=query)",
    "wave": 1
  },
  {
    "id": "K17",
    "title": "Service and MCP tests of copies calling the repository's new form",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/service/copy/copy/test_construction.py",
      "backend/devops/tests/service/copy/copy/test_reads.py",
      "backend/devops/tests/service/copy/copy/tracking_copies.py",
      "backend/devops/tests/api/copy_mcp_server/test_copy_mcp_server.py"
    ],
    "brief": "Only the calls to the repositories change (D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md; D602: docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md; criterion 7).\n\n1. Change the `list_copy_reads` calls to the new form.\n2. Rewrite `TrackingCopies` (`tracking_copies.py`). It must override only `read(self, key: Optional[RecordId] = None, **kwargs: Unpack[CopyReadOptions])`. It notes `read` when `kwargs.get('record')` is `None` and `read_part` when it is `CopyRecord.PART`, then delegates to `super().read(key, **kwargs)`.\n\nThe test helper may import `CopyReadOptions` (D602's import rule judges only `src/`). Keep every assertion on which reading the service used.\n\nInterface (the tests and the code meet on it): The copy service (erp_devops/service/copy/copy.py) and CopyRefreshJob (service/jobs/copy_refresh_job.py) keep their classes, methods and signatures. Only their calls to CopyRepository change.\nEnum: from erp_devops.storage.copy.internals.enums import CopyRecord (PART = 'part', READ = 'read'). Options: erp_devops.storage.copy.internals.copy.read.CopyReadOptions (record, run_id, tool, page).\nCopyRepository.read: implementation read(self, key: Optional[RecordId] = None, **kwargs: Unpack[CopyReadOptions]); overload for parts: read(self, key: None = None, *, record: Literal[CopyRecord.PART], run_id: RecordId, tool: CopyTool, page: Optional[str] = None) -> Optional[MaskedCopy].\nFormer call -> new call:\n- read_part(run_id, tool, page) -> read(record=CopyRecord.PART, run_id=run_id, tool=tool, page=page)\n- create_copy_read(read) -> create(read)\n- read_copy_read(run_id) -> read(record=CopyRecord.READ, run_id=run_id)\n- list_copy_reads(run_id) -> list(record=CopyRecord.READ, run_id=run_id)",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/devops/tests/service/copy backend/devops/tests/api/copy_mcp_server` loads them; the only expected errors are imports of `erp_devops.storage.copy.internals.*`, not written yet.",
    "interface": "The copy service (erp_devops/service/copy/copy.py) and CopyRefreshJob (service/jobs/copy_refresh_job.py) keep their classes, methods and signatures. Only their calls to CopyRepository change.\nEnum: from erp_devops.storage.copy.internals.enums import CopyRecord (PART = 'part', READ = 'read'). Options: erp_devops.storage.copy.internals.copy.read.CopyReadOptions (record, run_id, tool, page).\nCopyRepository.read: implementation read(self, key: Optional[RecordId] = None, **kwargs: Unpack[CopyReadOptions]); overload for parts: read(self, key: None = None, *, record: Literal[CopyRecord.PART], run_id: RecordId, tool: CopyTool, page: Optional[str] = None) -> Optional[MaskedCopy].\nFormer call -> new call:\n- read_part(run_id, tool, page) -> read(record=CopyRecord.PART, run_id=run_id, tool=tool, page=page)\n- create_copy_read(read) -> create(read)\n- read_copy_read(run_id) -> read(record=CopyRecord.READ, run_id=run_id)\n- list_copy_reads(run_id) -> list(record=CopyRecord.READ, run_id=run_id)",
    "wave": 1
  },
  {
    "id": "K18",
    "title": "Service tests of vulnerability cases calling the repository's new form",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/service/github/vulnerability_case/concurrency/test_concurrent_cases.py",
      "backend/devops/tests/service/github/vulnerability_case/test_lifecycle.py",
      "backend/devops/tests/service/github/vulnerability_case/test_reports_and_alerts.py"
    ],
    "brief": "Only the calls to the repositories change (D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md; D602: docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md; criterion 7).\n\nIn these files, change the calls on the `cases` repository (`cases.history(...)`, `cases.list_notices(...)`) to the new forms the interface maps. Calls to the service (`service.history(...)`) stay as they are: the service keeps its named commands.\n\nInterface (the tests and the code meet on it): The services keep their classes, methods and signatures: VulnerabilityCaseService (erp_devops/service/github/vulnerability_case.py), the user feature service (service/github/user/feature.py) and the user ticket service (service/github/user/ticket/ticket.py). Only their calls to the repositories change.\nEnums: from erp_devops.storage.github.vulnerability.internals.enums import VulnerabilityCaseRecord (ALERTED, COUNTS, HISTORY, NOTICE); from erp_devops.storage.request.internals.enums import RequestRecord (FEATURE_FILING, TICKET_FILING, WAITING, ...).\nFormer call -> new call on VulnerabilityCaseRepository:\n- read_for_update(key) -> read(key, for_update=True)\n- read_counts(query) -> read(record=VulnerabilityCaseRecord.COUNTS, listing=query)\n- list_alerted(after, limit) -> list(record=VulnerabilityCaseRecord.ALERTED, after=after, limit=limit)\n- history(key) -> list(record=VulnerabilityCaseRecord.HISTORY, advisory=key)\n- create_notice(n) and create_notices(ns) -> create(n) and create(ns)\n- list_notices(advisory) -> list(record=VulnerabilityCaseRecord.NOTICE, advisory=advisory)\nFormer call -> new call on RequestRepository:\n- list_ticket_filings(tickets) -> list(record=RequestRecord.TICKET_FILING, tickets=tickets)\n- list_feature_filings(features) -> list(record=RequestRecord.FEATURE_FILING, features=features)\n- read_waiting() -> read(record=RequestRecord.WAITING)",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/devops/tests/service/github` loads them; the only expected errors are imports of `erp_devops.storage.*.internals.enums`, not written yet.",
    "interface": "The services keep their classes, methods and signatures: VulnerabilityCaseService (erp_devops/service/github/vulnerability_case.py), the user feature service (service/github/user/feature.py) and the user ticket service (service/github/user/ticket/ticket.py). Only their calls to the repositories change.\nEnums: from erp_devops.storage.github.vulnerability.internals.enums import VulnerabilityCaseRecord (ALERTED, COUNTS, HISTORY, NOTICE); from erp_devops.storage.request.internals.enums import RequestRecord (FEATURE_FILING, TICKET_FILING, WAITING, ...).\nFormer call -> new call on VulnerabilityCaseRepository:\n- read_for_update(key) -> read(key, for_update=True)\n- read_counts(query) -> read(record=VulnerabilityCaseRecord.COUNTS, listing=query)\n- list_alerted(after, limit) -> list(record=VulnerabilityCaseRecord.ALERTED, after=after, limit=limit)\n- history(key) -> list(record=VulnerabilityCaseRecord.HISTORY, advisory=key)\n- create_notice(n) and create_notices(ns) -> create(n) and create(ns)\n- list_notices(advisory) -> list(record=VulnerabilityCaseRecord.NOTICE, advisory=advisory)\nFormer call -> new call on RequestRepository:\n- list_ticket_filings(tickets) -> list(record=RequestRecord.TICKET_FILING, tickets=tickets)\n- list_feature_filings(features) -> list(record=RequestRecord.FEATURE_FILING, features=features)\n- read_waiting() -> read(record=RequestRecord.WAITING)",
    "wave": 1
  },
  {
    "id": "K19",
    "title": "Service tests of requests, statuses and votes calling the repositories' new form",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/service/request/status/customer/test_comments.py",
      "backend/devops/tests/service/request/status/customer/test_factory_offer_choice.py",
      "backend/devops/tests/service/request/status/customer/test_ratings.py",
      "backend/devops/tests/service/request/status/test_changes.py",
      "backend/devops/tests/service/request/status/test_factory_offer.py",
      "backend/devops/tests/service/request/status/test_github_events.py",
      "backend/devops/tests/service/request/status/test_notices.py",
      "backend/devops/tests/service/request/status/transactions/test_atomic_changes.py",
      "backend/devops/tests/service/request/status/transactions/failing_notices.py",
      "backend/devops/tests/service/request/vote/concurrency/test_concurrent_votes.py",
      "backend/devops/tests/service/request/vote/test_threshold.py"
    ],
    "brief": "Only the calls to the repositories change (D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md; D602: docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md; criterion 7).\n\n1. Change the calls on `statuses`, `votes`, `notices` and `requests` repositories (`list_notices`, `list_webhooks`, `list_comments`, `read_rating`, `read_offer_choice`, `read_vote_count`...) to the new forms the interface maps. Calls to the services (`service.list_notices(...)`, `service.list_declined(...)`, `service.list_comments(...)`) stay as they are.\n2. Rewrite `FailingNoticeRepository` (`failing_notices.py`) so it overrides only `create(self, payload)`. It raises `SEDatabaseRefusedError` when the payload is a `RequestNotice` or a list of them, and otherwise delegates to `super().create(payload)`.\n\nInterface (the tests and the code meet on it): The services keep their classes, methods and signatures: the request service (erp_devops/service/request/request.py), RequestStatusService (service/request/status.py) and RequestVoteService (service/request/vote.py). Only their calls to the repositories change.\nEnums: from erp_devops.storage.request.internals.enums import RequestRecord, RequestStatusRecord, RequestVoteRecord.\nFormer call -> new call on RequestRepository:\n- read_counts(query) -> read(record=RequestRecord.COUNTS, listing=query)\n- read_reported(request, company) -> read(record=RequestRecord.REPORTED, request=request, company=company)\n- list_reporters(request) -> list(record=RequestRecord.REPORTER, request=request)\nFormer call -> new call on RequestStatusRepository:\n- read_for_update(key) -> read(key, for_update=True)\n- list_planned(release, after, limit) -> list(record=RequestStatusRecord.PLANNED, release=release, after=after, limit=limit)\n- list_declined(offset, limit) -> list(record=RequestStatusRecord.DECLINED, offset=offset, limit=limit)\n- read_declined_count() -> read(record=RequestStatusRecord.DECLINED_COUNT)\n- list_company_items(query) -> list(record=RequestStatusRecord.COMPANY_ITEM, listing=query)\n- read_company_counts(query) -> read(record=RequestStatusRecord.COMPANY_COUNTS, listing=query)\n- create_notice(n), create_notices(ns), create_webhook(w), create_webhooks(ws), create_comment(c), create_rating(r) and create_offer_choice(c) -> create(<same argument>)\n- list_notices(company, channel, offset, limit) -> list(record=RequestStatusRecord.NOTICE, company=company, channel=channel, offset=offset, limit=limit)\n- read_notice_count(company, channel) -> read(record=RequestStatusRecord.NOTICE_COUNT, company=company, channel=channel)\n- read_offer_notice(request, company) -> read(record=RequestStatusRecord.OFFER_NOTICE, request=request, company=company)\n- list_webhooks(request) -> list(record=RequestStatusRecord.WEBHOOK, request=request)\n- list_comments(request, company) -> list(record=RequestStatusRecord.COMMENT, request=request, company=company)\n- read_rating(request, company) -> read(record=RequestStatusRecord.RATING, request=request, company=company)\n- read_offer_choice(request, company) -> read(record=RequestStatusRecord.OFFER_CHOICE, request=request, company=company)\nFormer call -> new call on RequestVoteRepository:\n- read_vote_count(request) -> read(record=RequestVoteRecord.COUNT, request=request)\n- list_tallies(requests, company) -> list(record=RequestVoteRecord.TALLY, requests=requests, company=company)\n- list_lines(query) -> list(record=RequestVoteRecord.LINE, listing=query)\n- read_line_counts(query) -> read(record=RequestVoteRecord.LINE_COUNTS, listing=query)\n- read_dated_count(query, since, until) -> read(record=RequestVoteRecord.DATED_COUNT, listing=query, since=since, until=until)\nRequestStatusRepository.create implementation: async def create(self, payload: Union[RequestStatus, RequestNotice, List[RequestNotice], RequestWebhook, List[RequestWebhook], RequestComment, RequestRating, RequestOfferChoice]).",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/devops/tests/service/request` loads them; the only expected errors are imports of `erp_devops.storage.request.internals.enums`, not written yet.",
    "interface": "The services keep their classes, methods and signatures: the request service (erp_devops/service/request/request.py), RequestStatusService (service/request/status.py) and RequestVoteService (service/request/vote.py). Only their calls to the repositories change.\nEnums: from erp_devops.storage.request.internals.enums import RequestRecord, RequestStatusRecord, RequestVoteRecord.\nFormer call -> new call on RequestRepository:\n- read_counts(query) -> read(record=RequestRecord.COUNTS, listing=query)\n- read_reported(request, company) -> read(record=RequestRecord.REPORTED, request=request, company=company)\n- list_reporters(request) -> list(record=RequestRecord.REPORTER, request=request)\nFormer call -> new call on RequestStatusRepository:\n- read_for_update(key) -> read(key, for_update=True)\n- list_planned(release, after, limit) -> list(record=RequestStatusRecord.PLANNED, release=release, after=after, limit=limit)\n- list_declined(offset, limit) -> list(record=RequestStatusRecord.DECLINED, offset=offset, limit=limit)\n- read_declined_count() -> read(record=RequestStatusRecord.DECLINED_COUNT)\n- list_company_items(query) -> list(record=RequestStatusRecord.COMPANY_ITEM, listing=query)\n- read_company_counts(query) -> read(record=RequestStatusRecord.COMPANY_COUNTS, listing=query)\n- create_notice(n), create_notices(ns), create_webhook(w), create_webhooks(ws), create_comment(c), create_rating(r) and create_offer_choice(c) -> create(<same argument>)\n- list_notices(company, channel, offset, limit) -> list(record=RequestStatusRecord.NOTICE, company=company, channel=channel, offset=offset, limit=limit)\n- read_notice_count(company, channel) -> read(record=RequestStatusRecord.NOTICE_COUNT, company=company, channel=channel)\n- read_offer_notice(request, company) -> read(record=RequestStatusRecord.OFFER_NOTICE, request=request, company=company)\n- list_webhooks(request) -> list(record=RequestStatusRecord.WEBHOOK, request=request)\n- list_comments(request, company) -> list(record=RequestStatusRecord.COMMENT, request=request, company=company)\n- read_rating(request, company) -> read(record=RequestStatusRecord.RATING, request=request, company=company)\n- read_offer_choice(request, company) -> read(record=RequestStatusRecord.OFFER_CHOICE, request=request, company=company)\nFormer call -> new call on RequestVoteRepository:\n- read_vote_count(request) -> read(record=RequestVoteRecord.COUNT, request=request)\n- list_tallies(requests, company) -> list(record=RequestVoteRecord.TALLY, requests=requests, company=company)\n- list_lines(query) -> list(record=RequestVoteRecord.LINE, listing=query)\n- read_line_counts(query) -> read(record=RequestVoteRecord.LINE_COUNTS, listing=query)\n- read_dated_count(query, since, until) -> read(record=RequestVoteRecord.DATED_COUNT, listing=query, since=since, until=until)\nRequestStatusRepository.create implementation: async def create(self, payload: Union[RequestStatus, RequestNotice, List[RequestNotice], RequestWebhook, List[RequestWebhook], RequestComment, RequestRating, RequestOfferChoice]).",
    "wave": 1
  },
  {
    "id": "K20",
    "title": "Service tests of budgets calling the repository's new form",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/service/spend/budget/budget/test_notices.py"
    ],
    "brief": "Only the calls to the repositories change (D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md; D602: docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md; criterion 7).\n\nChange `budget_repository.create_notices(...)` to the new form. Calls to the service (`budget_service.list_notices(page, size)`) stay as they are.\n\nInterface (the tests and the code meet on it): BudgetService (erp_devops/service/spend/budget.py) keeps its class, methods and signatures. Only its calls to BudgetRepository change.\nEnum: from erp_devops.storage.spend.internals.enums import BudgetRecord (NOTICE, NOTICE_COUNT, REQUEST_NOTICE).\nFormer call -> new call:\n- create_notice(n) and create_notices(ns) -> create(n) and create(ns)\n- read_notice((request, kind, threshold_pct, amount_eur)) -> read(record=BudgetRecord.NOTICE, request=request, kind=kind, threshold_pct=threshold_pct, amount_eur=amount_eur)\n- list_notices((offset, limit)) -> list(record=BudgetRecord.NOTICE, offset=offset, limit=limit)\n- read_notice_count() -> read(record=BudgetRecord.NOTICE_COUNT)\n- list_request_notices(request) -> list(record=BudgetRecord.REQUEST_NOTICE, request=request)",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/devops/tests/service/spend/budget` loads it with no error.",
    "interface": "BudgetService (erp_devops/service/spend/budget.py) keeps its class, methods and signatures. Only its calls to BudgetRepository change.\nEnum: from erp_devops.storage.spend.internals.enums import BudgetRecord (NOTICE, NOTICE_COUNT, REQUEST_NOTICE).\nFormer call -> new call:\n- create_notice(n) and create_notices(ns) -> create(n) and create(ns)\n- read_notice((request, kind, threshold_pct, amount_eur)) -> read(record=BudgetRecord.NOTICE, request=request, kind=kind, threshold_pct=threshold_pct, amount_eur=amount_eur)\n- list_notices((offset, limit)) -> list(record=BudgetRecord.NOTICE, offset=offset, limit=limit)\n- read_notice_count() -> read(record=BudgetRecord.NOTICE_COUNT)\n- list_request_notices(request) -> list(record=BudgetRecord.REQUEST_NOTICE, request=request)",
    "wave": 1
  },
  {
    "id": "K21",
    "title": "Performance tests calling the repositories' new form",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/performance/measured_calls.py",
      "backend/devops/tests/performance/test_plans.py"
    ],
    "brief": "The performance tests measure the query plans and statements of the repositories' reads. Acceptance criterion 5 of TICKET.md: the number of SQL statements of each operation is unchanged (D602: docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md).\n\nRewrite every call of a former named method in `measured_calls.py` and `test_plans.py` to the new form the interface maps, keeping the measured cases, their names and their expected plans.\n\nInterface (the tests and the code meet on it): Enums (each in the internals/enums.py of its storage folder of erp_devops): AgentRecord (storage/agent), CopyRecord (storage/copy), AuditRecord (storage/platform), RequestRecord, RequestStatusRecord and RequestVoteRecord (storage/request), BudgetRecord (storage/spend).\nFormer call -> new call:\n- RequestRepository:\n  - read_counts(q) -> read(record=RequestRecord.COUNTS, listing=q)\n  - read_reported(r, c) -> read(record=RequestRecord.REPORTED, request=r, company=c)\n  - list_reporters(r) -> list(record=RequestRecord.REPORTER, request=r)\n  - read_waiting() -> read(record=RequestRecord.WAITING)\n  - list_ticket_filings(t) -> list(record=RequestRecord.TICKET_FILING, tickets=t)\n  - list_feature_filings(f) -> list(record=RequestRecord.FEATURE_FILING, features=f)\n- RequestStatusRepository:\n  - list_planned(rel, after, limit) -> list(record=RequestStatusRecord.PLANNED, release=rel, after=after, limit=limit)\n  - list_declined(o, l) -> list(record=RequestStatusRecord.DECLINED, offset=o, limit=l)\n  - read_declined_count() -> read(record=RequestStatusRecord.DECLINED_COUNT)\n  - list_company_items(q) -> list(record=RequestStatusRecord.COMPANY_ITEM, listing=q)\n  - read_company_counts(q) -> read(record=RequestStatusRecord.COMPANY_COUNTS, listing=q)\n  - list_notices(c, ch, o, l) -> list(record=RequestStatusRecord.NOTICE, company=c, channel=ch, offset=o, limit=l)\n  - read_notice_count(c, ch) -> read(record=RequestStatusRecord.NOTICE_COUNT, company=c, channel=ch)\n  - read_offer_notice(r, c) -> read(record=RequestStatusRecord.OFFER_NOTICE, request=r, company=c)\n  - list_comments(r, c) -> list(record=RequestStatusRecord.COMMENT, request=r, company=c)\n  - list_webhooks(r) -> list(record=RequestStatusRecord.WEBHOOK, request=r)\n- RequestVoteRepository:\n  - read_vote_count(r) -> read(record=RequestVoteRecord.COUNT, request=r)\n  - list_tallies(rs, c) -> list(record=RequestVoteRecord.TALLY, requests=rs, company=c)\n  - list_lines(q) -> list(record=RequestVoteRecord.LINE, listing=q)\n  - read_line_counts(q) -> read(record=RequestVoteRecord.LINE_COUNTS, listing=q)\n- DevOpsAgentRepository:\n  - list_request_numbers(o, l) -> list(record=AgentRecord.REQUEST_NUMBER, offset=o, limit=l)\n  - read_request_count() -> read(record=AgentRecord.REQUEST_COUNT)\n  - list_costs(rs, e) -> list(record=AgentRecord.COST, requests=rs, eur_per_usd=e)\n  - read_cost_total(r, e) -> read(record=AgentRecord.COST_TOTAL, request=r, eur_per_usd=e)\n  - list_quality_totals(f, t) -> list(record=AgentRecord.QUALITY_TOTALS, period_from=f, period_to=t)\n- AuditRepository: read_count(q) -> read(record=AuditRecord.COUNT, query=q)\n- BudgetRepository:\n  - list_notices((o, l)) -> list(record=BudgetRecord.NOTICE, offset=o, limit=l)\n  - read_notice_count() -> read(record=BudgetRecord.NOTICE_COUNT)\n  - list_request_notices(r) -> list(record=BudgetRecord.REQUEST_NOTICE, request=r)\n- CopyRepository:\n  - read_part(run, tool, page) -> read(record=CopyRecord.PART, run_id=run, tool=tool, page=page)\n  - list_copy_reads(run) -> list(record=CopyRecord.READ, run_id=run)",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/devops/tests/performance` loads them; the only expected errors are imports of `erp_devops.storage.*.internals.enums`, not written yet.",
    "interface": "Enums (each in the internals/enums.py of its storage folder of erp_devops): AgentRecord (storage/agent), CopyRecord (storage/copy), AuditRecord (storage/platform), RequestRecord, RequestStatusRecord and RequestVoteRecord (storage/request), BudgetRecord (storage/spend).\nFormer call -> new call:\n- RequestRepository:\n  - read_counts(q) -> read(record=RequestRecord.COUNTS, listing=q)\n  - read_reported(r, c) -> read(record=RequestRecord.REPORTED, request=r, company=c)\n  - list_reporters(r) -> list(record=RequestRecord.REPORTER, request=r)\n  - read_waiting() -> read(record=RequestRecord.WAITING)\n  - list_ticket_filings(t) -> list(record=RequestRecord.TICKET_FILING, tickets=t)\n  - list_feature_filings(f) -> list(record=RequestRecord.FEATURE_FILING, features=f)\n- RequestStatusRepository:\n  - list_planned(rel, after, limit) -> list(record=RequestStatusRecord.PLANNED, release=rel, after=after, limit=limit)\n  - list_declined(o, l) -> list(record=RequestStatusRecord.DECLINED, offset=o, limit=l)\n  - read_declined_count() -> read(record=RequestStatusRecord.DECLINED_COUNT)\n  - list_company_items(q) -> list(record=RequestStatusRecord.COMPANY_ITEM, listing=q)\n  - read_company_counts(q) -> read(record=RequestStatusRecord.COMPANY_COUNTS, listing=q)\n  - list_notices(c, ch, o, l) -> list(record=RequestStatusRecord.NOTICE, company=c, channel=ch, offset=o, limit=l)\n  - read_notice_count(c, ch) -> read(record=RequestStatusRecord.NOTICE_COUNT, company=c, channel=ch)\n  - read_offer_notice(r, c) -> read(record=RequestStatusRecord.OFFER_NOTICE, request=r, company=c)\n  - list_comments(r, c) -> list(record=RequestStatusRecord.COMMENT, request=r, company=c)\n  - list_webhooks(r) -> list(record=RequestStatusRecord.WEBHOOK, request=r)\n- RequestVoteRepository:\n  - read_vote_count(r) -> read(record=RequestVoteRecord.COUNT, request=r)\n  - list_tallies(rs, c) -> list(record=RequestVoteRecord.TALLY, requests=rs, company=c)\n  - list_lines(q) -> list(record=RequestVoteRecord.LINE, listing=q)\n  - read_line_counts(q) -> read(record=RequestVoteRecord.LINE_COUNTS, listing=q)\n- DevOpsAgentRepository:\n  - list_request_numbers(o, l) -> list(record=AgentRecord.REQUEST_NUMBER, offset=o, limit=l)\n  - read_request_count() -> read(record=AgentRecord.REQUEST_COUNT)\n  - list_costs(rs, e) -> list(record=AgentRecord.COST, requests=rs, eur_per_usd=e)\n  - read_cost_total(r, e) -> read(record=AgentRecord.COST_TOTAL, request=r, eur_per_usd=e)\n  - list_quality_totals(f, t) -> list(record=AgentRecord.QUALITY_TOTALS, period_from=f, period_to=t)\n- AuditRepository: read_count(q) -> read(record=AuditRecord.COUNT, query=q)\n- BudgetRepository:\n  - list_notices((o, l)) -> list(record=BudgetRecord.NOTICE, offset=o, limit=l)\n  - read_notice_count() -> read(record=BudgetRecord.NOTICE_COUNT)\n  - list_request_notices(r) -> list(record=BudgetRecord.REQUEST_NOTICE, request=r)\n- CopyRepository:\n  - read_part(run, tool, page) -> read(record=CopyRecord.PART, run_id=run, tool=tool, page=page)\n  - list_copy_reads(run) -> list(record=CopyRecord.READ, run_id=run)",
    "wave": 1
  },
  {
    "id": "K22",
    "title": "erp-entities as a dependency of metering and country-rules",
    "agent": "implementer",
    "depends_on": [
      "K14",
      "K15"
    ],
    "files": [
      "backend/shared/metering/pyproject.toml",
      "backend/shared/country-rules/pyproject.toml",
      "uv.lock"
    ],
    "brief": "D602 (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md, 'The shared libraries follow') puts `CountryPackRepository` and `MeteringServerRepository` on the base of `erp_entities`.\n\n1. Add `erp-entities` to the `dependencies` of `backend/shared/metering/pyproject.toml` and `backend/shared/country-rules/pyproject.toml`, with `erp-entities = { workspace = true }` under `[tool.uv.sources]`, as `backend/platform/pyproject.toml` does.\n2. Run `uv lock` to refresh `uv.lock`, and change nothing else.\n\nYou are the only task of this ticket that owns `uv.lock`.",
    "done_when": "`uv lock --check` passes and `uv sync` installs `erp-entities` with `erp-metering` and `erp-country-rules`.",
    "interface": "",
    "wave": 2
  },
  {
    "id": "K23",
    "title": "The devops repository base takes typed options",
    "agent": "implementer",
    "depends_on": [
      "K04"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/bases/base.py",
      "backend/devops/src/erp_devops/storage/bases/internals/__init__.py",
      "backend/devops/src/erp_devops/storage/bases/internals/options.py"
    ],
    "brief": "Apply 'The bases take options' of D602 (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md) to the devops base, which is devops's own copy apart from `erp_entities` (D388, D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md).\n\n1. Create `storage/bases/internals/options.py` with the empty `RepositoryOptions`.\n2. Re-declare the five abstract operations in `BaseRepository`, with `**kwargs: Unpack[RepositoryOptions]` and an optional key for `read` and query for `list`.\n3. Leave `EntityOperations` (utils/entities/operations.py) and `SqlRepository` unchanged.\n\nUse Google docstrings, the banners and the import groups of AGENT.md. Use `Unpack` and `TypedDict` from `typing`. The subclasses get mypy errors until K25 and K27 to K35 land: those files are not yours (TKT-19).\n\nInterface (the tests and the code meet on it): Module backend/devops/src/erp_devops/storage/bases/internals/options.py (package backend/devops/src/erp_devops/storage/bases/internals/__init__.py):\n- class RepositoryOptions(TypedDict, total=False): no key. It is the options of every operation of the devops repository base (D602).\nModule backend/devops/src/erp_devops/storage/bases/base.py, class BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](EntityOperations[RecordT, KeyT, CreateT, ChangeT, QueryT, List[RecordT]]). The type parameters are unchanged, and EntityOperations and SqlRepository are unchanged.\n- @abstractmethod async def create(self, payload: CreateT, **kwargs: Unpack[RepositoryOptions]) -> RecordT\n- @abstractmethod async def read(self, key: Optional[KeyT] = None, **kwargs: Unpack[RepositoryOptions]) -> Optional[RecordT]\n- @abstractmethod async def update(self, key: KeyT, change: ChangeT, **kwargs: Unpack[RepositoryOptions]) -> RecordT\n- @abstractmethod async def delete(self, key: KeyT, **kwargs: Unpack[RepositoryOptions]) -> None\n- @abstractmethod async def list(self, query: Optional[QueryT] = None, **kwargs: Unpack[RepositoryOptions]) -> List[RecordT]\nThe devops repositories without options keep their bodies and get only these signatures. A key or query of None reads nothing: read returns None and list returns [], with no statement. Where the key type is None or the query type is NoPayload, None keeps its former meaning.\n- CompanySourceRepository (erp_devops/storage/copy/company_source.py): async def read(self, key: Optional[CompanyId] = None) -> Optional[CompanySource]; async def list(self, query: Optional[NoPayload] = None) -> List[CompanySource]\n- UserTicketRepository (erp_devops/storage/github/user/ticket/ticket.py): async def read(self, key: Optional[int] = None) -> Optional[ReadIssue]; async def list(self, query: Optional[GithubIssueQuery] = None) -> List[ReadIssue]\n- VulnerabilityRepository (erp_devops/storage/github/vulnerability/vulnerability.py): async def read(self, key: Optional[str] = None) -> Optional[GithubAdvisory]; async def list(self, query: Optional[NoPayload] = None) -> List[GithubAdvisory]\n- ConfigurationRepository (erp_devops/storage/platform/configuration.py): async def read(self, key: None = None) -> Optional[RawConfiguration]; async def list(self, query: Optional[NoPayload] = None) -> List[RawConfiguration]\nThe create, update and delete of these four are unchanged. An unsupported operation is still an INFO line followed by raise self._unsupported('<name>').",
    "done_when": "`uv run --package devops pytest backend/devops/tests/storage/bases -n 2` passes. `uv run mypy backend/devops/src` reports no error in `storage/bases/`. `uv run ruff check backend/devops/src/erp_devops/storage/bases` passes.",
    "interface": "Module backend/devops/src/erp_devops/storage/bases/internals/options.py (package backend/devops/src/erp_devops/storage/bases/internals/__init__.py):\n- class RepositoryOptions(TypedDict, total=False): no key. It is the options of every operation of the devops repository base (D602).\nModule backend/devops/src/erp_devops/storage/bases/base.py, class BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](EntityOperations[RecordT, KeyT, CreateT, ChangeT, QueryT, List[RecordT]]). The type parameters are unchanged, and EntityOperations and SqlRepository are unchanged.\n- @abstractmethod async def create(self, payload: CreateT, **kwargs: Unpack[RepositoryOptions]) -> RecordT\n- @abstractmethod async def read(self, key: Optional[KeyT] = None, **kwargs: Unpack[RepositoryOptions]) -> Optional[RecordT]\n- @abstractmethod async def update(self, key: KeyT, change: ChangeT, **kwargs: Unpack[RepositoryOptions]) -> RecordT\n- @abstractmethod async def delete(self, key: KeyT, **kwargs: Unpack[RepositoryOptions]) -> None\n- @abstractmethod async def list(self, query: Optional[QueryT] = None, **kwargs: Unpack[RepositoryOptions]) -> List[RecordT]\nThe devops repositories without options keep their bodies and get only these signatures. A key or query of None reads nothing: read returns None and list returns [], with no statement. Where the key type is None or the query type is NoPayload, None keeps its former meaning.\n- CompanySourceRepository (erp_devops/storage/copy/company_source.py): async def read(self, key: Optional[CompanyId] = None) -> Optional[CompanySource]; async def list(self, query: Optional[NoPayload] = None) -> List[CompanySource]\n- UserTicketRepository (erp_devops/storage/github/user/ticket/ticket.py): async def read(self, key: Optional[int] = None) -> Optional[ReadIssue]; async def list(self, query: Optional[GithubIssueQuery] = None) -> List[ReadIssue]\n- VulnerabilityRepository (erp_devops/storage/github/vulnerability/vulnerability.py): async def read(self, key: Optional[str] = None) -> Optional[GithubAdvisory]; async def list(self, query: Optional[NoPayload] = None) -> List[GithubAdvisory]\n- ConfigurationRepository (erp_devops/storage/platform/configuration.py): async def read(self, key: None = None) -> Optional[RawConfiguration]; async def list(self, query: Optional[NoPayload] = None) -> List[RawConfiguration]\nThe create, update and delete of these four are unchanged. An unsupported operation is still an INFO line followed by raise self._unsupported('<name>').",
    "wave": 2
  },
  {
    "id": "K24",
    "title": "The erp_entities repository base takes typed options",
    "agent": "implementer",
    "depends_on": [
      "K05"
    ],
    "files": [
      "backend/shared/entities/src/erp_entities/storage/base.py",
      "backend/shared/entities/src/erp_entities/storage/internals/__init__.py",
      "backend/shared/entities/src/erp_entities/storage/internals/options.py"
    ],
    "brief": "Apply 'The bases take options' of D602 (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md: 'erp_entities has its own' `RepositoryOptions`) to `erp_entities.storage.base.BaseRepository` (D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md).\n\n1. Create `storage/internals/options.py` with the empty `RepositoryOptions`.\n2. Give each of the five abstract operations its `**kwargs: Unpack[RepositoryOptions]`, with an optional key for `read` and query for `list`.\n3. Leave `BaseService` unchanged.\n\nThe platform repositories are converted by K26, and metering and country packs by K36 and K38.\n\nInterface (the tests and the code meet on it): Module backend/shared/entities/src/erp_entities/storage/internals/options.py (package backend/shared/entities/src/erp_entities/storage/internals/__init__.py):\n- class RepositoryOptions(TypedDict, total=False): no key.\nModule backend/shared/entities/src/erp_entities/storage/base.py, class BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC). The type parameters, logger and _unsupported(self, operation: str) -> SEOperationNotSupportedError are unchanged.\n- @abstractmethod async def create(self, payload: CreateT, **kwargs: Unpack[RepositoryOptions]) -> RecordT\n- @abstractmethod async def read(self, key: Optional[KeyT] = None, **kwargs: Unpack[RepositoryOptions]) -> Optional[RecordT]\n- @abstractmethod async def update(self, key: KeyT, change: ChangeT, **kwargs: Unpack[RepositoryOptions]) -> RecordT\n- @abstractmethod async def delete(self, key: KeyT, **kwargs: Unpack[RepositoryOptions]) -> None\n- @abstractmethod async def list(self, query: Optional[QueryT] = None, **kwargs: Unpack[RepositoryOptions]) -> List[RecordT]\nPlatform repositories (backend/platform/src/erp_platform/storage/), bodies unchanged:\n- ContractRepository (contract/contract.py): async def read(self, key: Optional[Path] = None) -> Optional[OpenApiDocument], where None returns None and reads no file; async def list(self, query: Optional[NoPayload] = None) -> List[OpenApiDocument]\n- ProblemRepository (problem/problem.py): async def read(self, key: None = None) -> Optional[ErrorCatalog]; async def list(self, query: Optional[NoPayload] = None) -> List[ErrorCatalog]\nThe create, update and delete of both are unchanged.",
    "done_when": "`uv run --package erp-entities pytest backend/shared/entities/tests -n 2` passes. `uv run mypy backend/shared/entities/src` reports no error. `uv run ruff check backend/shared/entities` passes.",
    "interface": "Module backend/shared/entities/src/erp_entities/storage/internals/options.py (package backend/shared/entities/src/erp_entities/storage/internals/__init__.py):\n- class RepositoryOptions(TypedDict, total=False): no key.\nModule backend/shared/entities/src/erp_entities/storage/base.py, class BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC). The type parameters, logger and _unsupported(self, operation: str) -> SEOperationNotSupportedError are unchanged.\n- @abstractmethod async def create(self, payload: CreateT, **kwargs: Unpack[RepositoryOptions]) -> RecordT\n- @abstractmethod async def read(self, key: Optional[KeyT] = None, **kwargs: Unpack[RepositoryOptions]) -> Optional[RecordT]\n- @abstractmethod async def update(self, key: KeyT, change: ChangeT, **kwargs: Unpack[RepositoryOptions]) -> RecordT\n- @abstractmethod async def delete(self, key: KeyT, **kwargs: Unpack[RepositoryOptions]) -> None\n- @abstractmethod async def list(self, query: Optional[QueryT] = None, **kwargs: Unpack[RepositoryOptions]) -> List[RecordT]\nPlatform repositories (backend/platform/src/erp_platform/storage/), bodies unchanged:\n- ContractRepository (contract/contract.py): async def read(self, key: Optional[Path] = None) -> Optional[OpenApiDocument], where None returns None and reads no file; async def list(self, query: Optional[NoPayload] = None) -> List[OpenApiDocument]\n- ProblemRepository (problem/problem.py): async def read(self, key: None = None) -> Optional[ErrorCatalog]; async def list(self, query: Optional[NoPayload] = None) -> List[ErrorCatalog]\nThe create, update and delete of both are unchanged.",
    "wave": 2
  },
  {
    "id": "K31",
    "title": "The enums of the request folder's internals",
    "agent": "implementer",
    "depends_on": [
      "K10"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/request/internals/__init__.py",
      "backend/devops/src/erp_devops/storage/request/internals/enums.py"
    ],
    "brief": "D602 (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md, 'The layout': `request/` holds three repositories) gives `storage/request/internals/` one `enums.py` for its three repositories.\n\nWrite that file with the three `@unique` `StrEnum`s pinned below, sorted by name, members listed under `Attributes:`, with kebab-case values. Add the package's `__init__.py`. Do not touch the repositories: K32, K33 and K34 convert them.\n\nInterface (the tests and the code meet on it): Common form of D602 for the repository below:\n- Each options class is class <Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).\n- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[<Options>].\n- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case <Enum>.<MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _<former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.\n- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_<x>s did, and an empty list returns [] with no statement.\n- With no key or query and no record, read returns None and list returns [], running no statement.\n- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.\nFolder backend/devops/src/erp_devops/storage/request/:\n- internals/__init__.py and internals/request/__init__.py (packages).\n- internals/enums.py holds three enums, sorted by name:\n  - @unique class RequestRecord(StrEnum): COUNTS = 'counts', FEATURE_FILING = 'feature-filing', REPORTED = 'reported', REPORTER = 'reporter', TICKET_FILING = 'ticket-filing', WAITING = 'waiting'.\n  - @unique class RequestStatusRecord(StrEnum): COMMENT = 'comment', COMPANY_COUNTS = 'company-counts', COMPANY_ITEM = 'company-item', DECLINED = 'declined', DECLINED_COUNT = 'declined-count', NOTICE = 'notice', NOTICE_COUNT = 'notice-count', OFFER_CHOICE = 'offer-choice', OFFER_NOTICE = 'offer-notice', PLANNED = 'planned', RATING = 'rating', WEBHOOK = 'webhook'.\n  - @unique class RequestVoteRecord(StrEnum): COUNT = 'count', DATED_COUNT = 'dated-count', LINE = 'line', LINE_COUNTS = 'line-counts', TALLY = 'tally'.\n- internals/request/read.py: class RequestReadOptions(TypedDict, total=False) with record: RequestRecord; listing: ListingQuery; request: int; company: CompanyId.\n- internals/request/list.py: class RequestListOptions(TypedDict, total=False) with record: RequestRecord; request: int; tickets: List[int]; features: List[int].\n- request.py: class RequestRepository(SqlRepository[IntakeRecord, RecordId, IntakeRecord, IntakeRecord, ListingQuery]). The constructor, create, update and delete are unchanged.\n  - read overloads: (self, key: Optional[RecordId] = None) -> Optional[IntakeRecord]; (self, key: None = None, *, record: Literal[RequestRecord.COUNTS], listing: ListingQuery) -> ListingCounts; (self, key: None = None, *, record: Literal[RequestRecord.REPORTED], request: int, company: CompanyId) -> Optional[IntakeRecord]; (self, key: None = None, *, record: Literal[RequestRecord.WAITING]) -> Optional[IntakeRecord]. Implementation: async def read(self, key: Optional[RecordId] = None, **kwargs: Unpack[RequestReadOptions]) -> Union[Optional[IntakeRecord], ListingCounts].\n  - list overloads: (self, query: Optional[ListingQuery] = None) -> List[IntakeRecord]; (self, query: None = None, *, record: Literal[RequestRecord.REPORTER], request: int) -> List[IntakeRecord]; (self, query: None = None, *, record: Literal[RequestRecord.TICKET_FILING], tickets: List[int]) -> List[IntakeFiling]; (self, query: None = None, *, record: Literal[RequestRecord.FEATURE_FILING], features: List[int]) -> List[IntakeFiling]. Implementation: async def list(self, query: Optional[ListingQuery] = None, **kwargs: Unpack[RequestListOptions]) -> Union[List[IntakeRecord], List[IntakeFiling]].\n  - Former call -> new call:\n    - read_counts(query) -> read(record=RequestRecord.COUNTS, listing=query)\n    - read_reported(request, company) -> read(record=RequestRecord.REPORTED, request=request, company=company)\n    - list_reporters(request) -> list(record=RequestRecord.REPORTER, request=request)\n    - read_waiting() -> read(record=RequestRecord.WAITING)\n    - list_ticket_filings(tickets) -> list(record=RequestRecord.TICKET_FILING, tickets=tickets)\n    - list_feature_filings(features) -> list(record=RequestRecord.FEATURE_FILING, features=features)",
    "done_when": "`uv run --package devops pytest backend/devops/tests/storage/request/internals/test_enums.py -n 2` passes, and ruff and mypy pass on the two files.",
    "interface": "Common form of D602 for the repository below:\n- Each options class is class <Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).\n- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[<Options>].\n- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case <Enum>.<MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _<former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.\n- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_<x>s did, and an empty list returns [] with no statement.\n- With no key or query and no record, read returns None and list returns [], running no statement.\n- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.\nFolder backend/devops/src/erp_devops/storage/request/:\n- internals/__init__.py and internals/request/__init__.py (packages).\n- internals/enums.py holds three enums, sorted by name:\n  - @unique class RequestRecord(StrEnum): COUNTS = 'counts', FEATURE_FILING = 'feature-filing', REPORTED = 'reported', REPORTER = 'reporter', TICKET_FILING = 'ticket-filing', WAITING = 'waiting'.\n  - @unique class RequestStatusRecord(StrEnum): COMMENT = 'comment', COMPANY_COUNTS = 'company-counts', COMPANY_ITEM = 'company-item', DECLINED = 'declined', DECLINED_COUNT = 'declined-count', NOTICE = 'notice', NOTICE_COUNT = 'notice-count', OFFER_CHOICE = 'offer-choice', OFFER_NOTICE = 'offer-notice', PLANNED = 'planned', RATING = 'rating', WEBHOOK = 'webhook'.\n  - @unique class RequestVoteRecord(StrEnum): COUNT = 'count', DATED_COUNT = 'dated-count', LINE = 'line', LINE_COUNTS = 'line-counts', TALLY = 'tally'.\n- internals/request/read.py: class RequestReadOptions(TypedDict, total=False) with record: RequestRecord; listing: ListingQuery; request: int; company: CompanyId.\n- internals/request/list.py: class RequestListOptions(TypedDict, total=False) with record: RequestRecord; request: int; tickets: List[int]; features: List[int].\n- request.py: class RequestRepository(SqlRepository[IntakeRecord, RecordId, IntakeRecord, IntakeRecord, ListingQuery]). The constructor, create, update and delete are unchanged.\n  - read overloads: (self, key: Optional[RecordId] = None) -> Optional[IntakeRecord]; (self, key: None = None, *, record: Literal[RequestRecord.COUNTS], listing: ListingQuery) -> ListingCounts; (self, key: None = None, *, record: Literal[RequestRecord.REPORTED], request: int, company: CompanyId) -> Optional[IntakeRecord]; (self, key: None = None, *, record: Literal[RequestRecord.WAITING]) -> Optional[IntakeRecord]. Implementation: async def read(self, key: Optional[RecordId] = None, **kwargs: Unpack[RequestReadOptions]) -> Union[Optional[IntakeRecord], ListingCounts].\n  - list overloads: (self, query: Optional[ListingQuery] = None) -> List[IntakeRecord]; (self, query: None = None, *, record: Literal[RequestRecord.REPORTER], request: int) -> List[IntakeRecord]; (self, query: None = None, *, record: Literal[RequestRecord.TICKET_FILING], tickets: List[int]) -> List[IntakeFiling]; (self, query: None = None, *, record: Literal[RequestRecord.FEATURE_FILING], features: List[int]) -> List[IntakeFiling]. Implementation: async def list(self, query: Optional[ListingQuery] = None, **kwargs: Unpack[RequestListOptions]) -> Union[List[IntakeRecord], List[IntakeFiling]].\n  - Former call -> new call:\n    - read_counts(query) -> read(record=RequestRecord.COUNTS, listing=query)\n    - read_reported(request, company) -> read(record=RequestRecord.REPORTED, request=request, company=company)\n    - list_reporters(request) -> list(record=RequestRecord.REPORTER, request=request)\n    - read_waiting() -> read(record=RequestRecord.WAITING)\n    - list_ticket_filings(tickets) -> list(record=RequestRecord.TICKET_FILING, tickets=tickets)\n    - list_feature_filings(features) -> list(record=RequestRecord.FEATURE_FILING, features=features)",
    "wave": 2
  },
  {
    "id": "K25",
    "title": "The devops repositories without options follow their base",
    "agent": "implementer",
    "depends_on": [
      "K04",
      "K23"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/copy/company_source.py",
      "backend/devops/src/erp_devops/storage/github/user/ticket/ticket.py",
      "backend/devops/src/erp_devops/storage/github/vulnerability/vulnerability.py",
      "backend/devops/src/erp_devops/storage/platform/configuration.py"
    ],
    "brief": "These four repositories already have only the five operations (D602: docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md). The base now makes `read`'s key and `list`'s query optional, so give their overrides the pinned signatures to keep them compatible with the base, and keep their bodies:\n- a `None` key or query reads nothing (`None` or `[]`, no statement and no HTTP call), after the INFO `Start` line;\n- where the key type is `None` or the query type is `NoPayload`, `None` keeps its former meaning.\n\nAdd no option and no other method.\n\nInterface (the tests and the code meet on it): Module backend/devops/src/erp_devops/storage/bases/internals/options.py (package backend/devops/src/erp_devops/storage/bases/internals/__init__.py):\n- class RepositoryOptions(TypedDict, total=False): no key. It is the options of every operation of the devops repository base (D602).\nModule backend/devops/src/erp_devops/storage/bases/base.py, class BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](EntityOperations[RecordT, KeyT, CreateT, ChangeT, QueryT, List[RecordT]]). The type parameters are unchanged, and EntityOperations and SqlRepository are unchanged.\n- @abstractmethod async def create(self, payload: CreateT, **kwargs: Unpack[RepositoryOptions]) -> RecordT\n- @abstractmethod async def read(self, key: Optional[KeyT] = None, **kwargs: Unpack[RepositoryOptions]) -> Optional[RecordT]\n- @abstractmethod async def update(self, key: KeyT, change: ChangeT, **kwargs: Unpack[RepositoryOptions]) -> RecordT\n- @abstractmethod async def delete(self, key: KeyT, **kwargs: Unpack[RepositoryOptions]) -> None\n- @abstractmethod async def list(self, query: Optional[QueryT] = None, **kwargs: Unpack[RepositoryOptions]) -> List[RecordT]\nThe devops repositories without options keep their bodies and get only these signatures. A key or query of None reads nothing: read returns None and list returns [], with no statement. Where the key type is None or the query type is NoPayload, None keeps its former meaning.\n- CompanySourceRepository (erp_devops/storage/copy/company_source.py): async def read(self, key: Optional[CompanyId] = None) -> Optional[CompanySource]; async def list(self, query: Optional[NoPayload] = None) -> List[CompanySource]\n- UserTicketRepository (erp_devops/storage/github/user/ticket/ticket.py): async def read(self, key: Optional[int] = None) -> Optional[ReadIssue]; async def list(self, query: Optional[GithubIssueQuery] = None) -> List[ReadIssue]\n- VulnerabilityRepository (erp_devops/storage/github/vulnerability/vulnerability.py): async def read(self, key: Optional[str] = None) -> Optional[GithubAdvisory]; async def list(self, query: Optional[NoPayload] = None) -> List[GithubAdvisory]\n- ConfigurationRepository (erp_devops/storage/platform/configuration.py): async def read(self, key: None = None) -> Optional[RawConfiguration]; async def list(self, query: Optional[NoPayload] = None) -> List[RawConfiguration]\nThe create, update and delete of these four are unchanged. An unsupported operation is still an INFO line followed by raise self._unsupported('<name>').",
    "done_when": "`uv run --package devops pytest backend/devops/tests/storage/bases backend/devops/tests/storage/copy/company_source backend/devops/tests/storage/github/user backend/devops/tests/storage/github/vulnerability/vulnerability backend/devops/tests/storage/platform/configuration -n 2` passes, and `uv run mypy backend/devops/src` reports no error in these four files.",
    "interface": "Module backend/devops/src/erp_devops/storage/bases/internals/options.py (package backend/devops/src/erp_devops/storage/bases/internals/__init__.py):\n- class RepositoryOptions(TypedDict, total=False): no key. It is the options of every operation of the devops repository base (D602).\nModule backend/devops/src/erp_devops/storage/bases/base.py, class BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](EntityOperations[RecordT, KeyT, CreateT, ChangeT, QueryT, List[RecordT]]). The type parameters are unchanged, and EntityOperations and SqlRepository are unchanged.\n- @abstractmethod async def create(self, payload: CreateT, **kwargs: Unpack[RepositoryOptions]) -> RecordT\n- @abstractmethod async def read(self, key: Optional[KeyT] = None, **kwargs: Unpack[RepositoryOptions]) -> Optional[RecordT]\n- @abstractmethod async def update(self, key: KeyT, change: ChangeT, **kwargs: Unpack[RepositoryOptions]) -> RecordT\n- @abstractmethod async def delete(self, key: KeyT, **kwargs: Unpack[RepositoryOptions]) -> None\n- @abstractmethod async def list(self, query: Optional[QueryT] = None, **kwargs: Unpack[RepositoryOptions]) -> List[RecordT]\nThe devops repositories without options keep their bodies and get only these signatures. A key or query of None reads nothing: read returns None and list returns [], with no statement. Where the key type is None or the query type is NoPayload, None keeps its former meaning.\n- CompanySourceRepository (erp_devops/storage/copy/company_source.py): async def read(self, key: Optional[CompanyId] = None) -> Optional[CompanySource]; async def list(self, query: Optional[NoPayload] = None) -> List[CompanySource]\n- UserTicketRepository (erp_devops/storage/github/user/ticket/ticket.py): async def read(self, key: Optional[int] = None) -> Optional[ReadIssue]; async def list(self, query: Optional[GithubIssueQuery] = None) -> List[ReadIssue]\n- VulnerabilityRepository (erp_devops/storage/github/vulnerability/vulnerability.py): async def read(self, key: Optional[str] = None) -> Optional[GithubAdvisory]; async def list(self, query: Optional[NoPayload] = None) -> List[GithubAdvisory]\n- ConfigurationRepository (erp_devops/storage/platform/configuration.py): async def read(self, key: None = None) -> Optional[RawConfiguration]; async def list(self, query: Optional[NoPayload] = None) -> List[RawConfiguration]\nThe create, update and delete of these four are unchanged. An unsupported operation is still an INFO line followed by raise self._unsupported('<name>').",
    "wave": 3
  },
  {
    "id": "K26",
    "title": "The platform repositories follow their base",
    "agent": "implementer",
    "depends_on": [
      "K05",
      "K24"
    ],
    "files": [
      "backend/platform/src/erp_platform/storage/contract/contract.py",
      "backend/platform/src/erp_platform/storage/problem/problem.py"
    ],
    "brief": "The repositories of `platform` follow their base (TICKET.md, What it delivers; D602: docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md).\n\nGive `ContractRepository` and `ProblemRepository` the pinned `read` and `list` signatures, and keep every body and behaviour. Acceptance criterion 6: the OpenAPI document of `platform` is unchanged.\n\nInterface (the tests and the code meet on it): Module backend/shared/entities/src/erp_entities/storage/internals/options.py (package backend/shared/entities/src/erp_entities/storage/internals/__init__.py):\n- class RepositoryOptions(TypedDict, total=False): no key.\nModule backend/shared/entities/src/erp_entities/storage/base.py, class BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC). The type parameters, logger and _unsupported(self, operation: str) -> SEOperationNotSupportedError are unchanged.\n- @abstractmethod async def create(self, payload: CreateT, **kwargs: Unpack[RepositoryOptions]) -> RecordT\n- @abstractmethod async def read(self, key: Optional[KeyT] = None, **kwargs: Unpack[RepositoryOptions]) -> Optional[RecordT]\n- @abstractmethod async def update(self, key: KeyT, change: ChangeT, **kwargs: Unpack[RepositoryOptions]) -> RecordT\n- @abstractmethod async def delete(self, key: KeyT, **kwargs: Unpack[RepositoryOptions]) -> None\n- @abstractmethod async def list(self, query: Optional[QueryT] = None, **kwargs: Unpack[RepositoryOptions]) -> List[RecordT]\nPlatform repositories (backend/platform/src/erp_platform/storage/), bodies unchanged:\n- ContractRepository (contract/contract.py): async def read(self, key: Optional[Path] = None) -> Optional[OpenApiDocument], where None returns None and reads no file; async def list(self, query: Optional[NoPayload] = None) -> List[OpenApiDocument]\n- ProblemRepository (problem/problem.py): async def read(self, key: None = None) -> Optional[ErrorCatalog]; async def list(self, query: Optional[NoPayload] = None) -> List[ErrorCatalog]\nThe create, update and delete of both are unchanged.",
    "done_when": "`uv run --package platform pytest backend/platform/tests -n 2` passes, and `uv run mypy backend/platform/src` reports no error.",
    "interface": "Module backend/shared/entities/src/erp_entities/storage/internals/options.py (package backend/shared/entities/src/erp_entities/storage/internals/__init__.py):\n- class RepositoryOptions(TypedDict, total=False): no key.\nModule backend/shared/entities/src/erp_entities/storage/base.py, class BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC). The type parameters, logger and _unsupported(self, operation: str) -> SEOperationNotSupportedError are unchanged.\n- @abstractmethod async def create(self, payload: CreateT, **kwargs: Unpack[RepositoryOptions]) -> RecordT\n- @abstractmethod async def read(self, key: Optional[KeyT] = None, **kwargs: Unpack[RepositoryOptions]) -> Optional[RecordT]\n- @abstractmethod async def update(self, key: KeyT, change: ChangeT, **kwargs: Unpack[RepositoryOptions]) -> RecordT\n- @abstractmethod async def delete(self, key: KeyT, **kwargs: Unpack[RepositoryOptions]) -> None\n- @abstractmethod async def list(self, query: Optional[QueryT] = None, **kwargs: Unpack[RepositoryOptions]) -> List[RecordT]\nPlatform repositories (backend/platform/src/erp_platform/storage/), bodies unchanged:\n- ContractRepository (contract/contract.py): async def read(self, key: Optional[Path] = None) -> Optional[OpenApiDocument], where None returns None and reads no file; async def list(self, query: Optional[NoPayload] = None) -> List[OpenApiDocument]\n- ProblemRepository (problem/problem.py): async def read(self, key: None = None) -> Optional[ErrorCatalog]; async def list(self, query: Optional[NoPayload] = None) -> List[ErrorCatalog]\nThe create, update and delete of both are unchanged.",
    "wave": 3
  },
  {
    "id": "K27",
    "title": "DevOpsAgentRepository: its named methods become typed options",
    "agent": "implementer",
    "depends_on": [
      "K06",
      "K23"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/agent/devops_agent.py",
      "backend/devops/src/erp_devops/storage/agent/internals/__init__.py",
      "backend/devops/src/erp_devops/storage/agent/internals/enums.py",
      "backend/devops/src/erp_devops/storage/agent/internals/devops_agent/__init__.py",
      "backend/devops/src/erp_devops/storage/agent/internals/devops_agent/read.py",
      "backend/devops/src/erp_devops/storage/agent/internals/devops_agent/list.py"
    ],
    "brief": "Apply D602 to `DevOpsAgentRepository` (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md; its own example is `self.agents.list(record=AgentRecord.RIGHT, repository=...)`). Use the layout D602 gives for `storage/agent/` and the common form pinned in the interface. Also follow docs/technical/architecture/service-and-repository-layers.md and AGENT.md (logs, docstrings, banners, sync methods before async ones).\n\nThe former named methods become private helpers that run the same SQL statements (criterion 5). Write no `Any` and no `Dict` in a signature (criterion 4).\n\nThe services call the former names until K40: their mypy errors are not yours to fix (TKT-19). `tests/conventions/repository_options/test_option_typing.py` (K01) checks your `list` overloads with mypy.\n\nInterface (the tests and the code meet on it): Common form of D602 for the repository below:\n- Each options class is class <Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).\n- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[<Options>].\n- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case <Enum>.<MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _<former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.\n- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_<x>s did, and an empty list returns [] with no statement.\n- With no key or query and no record, read returns None and list returns [], running no statement.\n- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.\nFolder backend/devops/src/erp_devops/storage/agent/:\n- internals/__init__.py and internals/devops_agent/__init__.py (packages).\n- internals/enums.py: @unique class AgentRecord(StrEnum): COST = 'cost', COST_TOTAL = 'cost-total', QUALITY_TOTALS = 'quality-totals', REQUEST_COUNT = 'request-count', REQUEST_NUMBER = 'request-number', RIGHT = 'right'.\n- internals/devops_agent/read.py: class AgentReadOptions(TypedDict, total=False) with record: AgentRecord; repository: str; permission: AgentPermission; request: int; eur_per_usd: Decimal.\n- internals/devops_agent/list.py: class AgentListOptions(TypedDict, total=False) with record: AgentRecord; repository: str; offset: int; limit: int; requests: List[int]; eur_per_usd: Decimal; period_from: datetime; period_to: datetime.\n- devops_agent.py: class DevOpsAgentRepository(SqlRepository[DevOpsAgentRun, RecordId, DevOpsAgentRun, NoPayload, int]). The constructor, update and delete are unchanged.\n  - create overloads: (self, payload: DevOpsAgentRun) -> DevOpsAgentRun; (self, payload: DevOpsAgentRight) -> DevOpsAgentRight. Implementation: async def create(self, payload: Union[DevOpsAgentRun, DevOpsAgentRight]) -> Union[DevOpsAgentRun, DevOpsAgentRight].\n  - read overloads: (self, key: Optional[RecordId] = None) -> Optional[DevOpsAgentRun]; (self, key: None = None, *, record: Literal[AgentRecord.RIGHT], repository: str, permission: AgentPermission) -> Optional[DevOpsAgentRight]; (self, key: None = None, *, record: Literal[AgentRecord.REQUEST_COUNT]) -> int; (self, key: None = None, *, record: Literal[AgentRecord.COST_TOTAL], request: int, eur_per_usd: Decimal) -> Decimal. Implementation: async def read(self, key: Optional[RecordId] = None, **kwargs: Unpack[AgentReadOptions]) -> Union[Optional[DevOpsAgentRun], Optional[DevOpsAgentRight], int, Decimal].\n  - list overloads: (self, query: Optional[int] = None) -> List[DevOpsAgentRun]; (self, query: None = None, *, record: Literal[AgentRecord.RIGHT], repository: str) -> List[DevOpsAgentRight]; (self, query: None = None, *, record: Literal[AgentRecord.REQUEST_NUMBER], offset: int, limit: int) -> List[int]; (self, query: None = None, *, record: Literal[AgentRecord.COST], requests: List[int], eur_per_usd: Decimal) -> List[RunCost]; (self, query: None = None, *, record: Literal[AgentRecord.QUALITY_TOTALS], period_from: datetime, period_to: datetime) -> List[QualityTotals]. Implementation: async def list(self, query: Optional[int] = None, **kwargs: Unpack[AgentListOptions]) -> Union[List[DevOpsAgentRun], List[DevOpsAgentRight], List[int], List[RunCost], List[QualityTotals]].\n  - Former call -> new call:\n    - create_right(right) -> create(right)\n    - read_right((repository, permission)) -> read(record=AgentRecord.RIGHT, repository=repository, permission=permission)\n    - list_rights(repository) -> list(record=AgentRecord.RIGHT, repository=repository)\n    - list_request_numbers(offset, limit) -> list(record=AgentRecord.REQUEST_NUMBER, offset=offset, limit=limit)\n    - read_request_count() -> read(record=AgentRecord.REQUEST_COUNT)\n    - list_costs(requests, eur_per_usd) -> list(record=AgentRecord.COST, requests=requests, eur_per_usd=eur_per_usd)\n    - read_cost_total(request, eur_per_usd) -> read(record=AgentRecord.COST_TOTAL, request=request, eur_per_usd=eur_per_usd)\n    - list_quality_totals(period_from, period_to) -> list(record=AgentRecord.QUALITY_TOTALS, period_from=period_from, period_to=period_to)",
    "done_when": "`uv run --package devops pytest backend/devops/tests/storage/agent -n 2` passes. `uv run mypy backend/devops/src` reports no error in `storage/agent/`. `uv run ruff check backend/devops/src/erp_devops/storage/agent` passes.",
    "interface": "Common form of D602 for the repository below:\n- Each options class is class <Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).\n- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[<Options>].\n- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case <Enum>.<MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _<former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.\n- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_<x>s did, and an empty list returns [] with no statement.\n- With no key or query and no record, read returns None and list returns [], running no statement.\n- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.\nFolder backend/devops/src/erp_devops/storage/agent/:\n- internals/__init__.py and internals/devops_agent/__init__.py (packages).\n- internals/enums.py: @unique class AgentRecord(StrEnum): COST = 'cost', COST_TOTAL = 'cost-total', QUALITY_TOTALS = 'quality-totals', REQUEST_COUNT = 'request-count', REQUEST_NUMBER = 'request-number', RIGHT = 'right'.\n- internals/devops_agent/read.py: class AgentReadOptions(TypedDict, total=False) with record: AgentRecord; repository: str; permission: AgentPermission; request: int; eur_per_usd: Decimal.\n- internals/devops_agent/list.py: class AgentListOptions(TypedDict, total=False) with record: AgentRecord; repository: str; offset: int; limit: int; requests: List[int]; eur_per_usd: Decimal; period_from: datetime; period_to: datetime.\n- devops_agent.py: class DevOpsAgentRepository(SqlRepository[DevOpsAgentRun, RecordId, DevOpsAgentRun, NoPayload, int]). The constructor, update and delete are unchanged.\n  - create overloads: (self, payload: DevOpsAgentRun) -> DevOpsAgentRun; (self, payload: DevOpsAgentRight) -> DevOpsAgentRight. Implementation: async def create(self, payload: Union[DevOpsAgentRun, DevOpsAgentRight]) -> Union[DevOpsAgentRun, DevOpsAgentRight].\n  - read overloads: (self, key: Optional[RecordId] = None) -> Optional[DevOpsAgentRun]; (self, key: None = None, *, record: Literal[AgentRecord.RIGHT], repository: str, permission: AgentPermission) -> Optional[DevOpsAgentRight]; (self, key: None = None, *, record: Literal[AgentRecord.REQUEST_COUNT]) -> int; (self, key: None = None, *, record: Literal[AgentRecord.COST_TOTAL], request: int, eur_per_usd: Decimal) -> Decimal. Implementation: async def read(self, key: Optional[RecordId] = None, **kwargs: Unpack[AgentReadOptions]) -> Union[Optional[DevOpsAgentRun], Optional[DevOpsAgentRight], int, Decimal].\n  - list overloads: (self, query: Optional[int] = None) -> List[DevOpsAgentRun]; (self, query: None = None, *, record: Literal[AgentRecord.RIGHT], repository: str) -> List[DevOpsAgentRight]; (self, query: None = None, *, record: Literal[AgentRecord.REQUEST_NUMBER], offset: int, limit: int) -> List[int]; (self, query: None = None, *, record: Literal[AgentRecord.COST], requests: List[int], eur_per_usd: Decimal) -> List[RunCost]; (self, query: None = None, *, record: Literal[AgentRecord.QUALITY_TOTALS], period_from: datetime, period_to: datetime) -> List[QualityTotals]. Implementation: async def list(self, query: Optional[int] = None, **kwargs: Unpack[AgentListOptions]) -> Union[List[DevOpsAgentRun], List[DevOpsAgentRight], List[int], List[RunCost], List[QualityTotals]].\n  - Former call -> new call:\n    - create_right(right) -> create(right)\n    - read_right((repository, permission)) -> read(record=AgentRecord.RIGHT, repository=repository, permission=permission)\n    - list_rights(repository) -> list(record=AgentRecord.RIGHT, repository=repository)\n    - list_request_numbers(offset, limit) -> list(record=AgentRecord.REQUEST_NUMBER, offset=offset, limit=limit)\n    - read_request_count() -> read(record=AgentRecord.REQUEST_COUNT)\n    - list_costs(requests, eur_per_usd) -> list(record=AgentRecord.COST, requests=requests, eur_per_usd=eur_per_usd)\n    - read_cost_total(request, eur_per_usd) -> read(record=AgentRecord.COST_TOTAL, request=request, eur_per_usd=eur_per_usd)\n    - list_quality_totals(period_from, period_to) -> list(record=AgentRecord.QUALITY_TOTALS, period_from=period_from, period_to=period_to)",
    "wave": 3
  },
  {
    "id": "K28",
    "title": "CopyRepository: its named methods become typed options",
    "agent": "implementer",
    "depends_on": [
      "K07",
      "K23"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/copy/copy.py",
      "backend/devops/src/erp_devops/storage/copy/internals/__init__.py",
      "backend/devops/src/erp_devops/storage/copy/internals/enums.py",
      "backend/devops/src/erp_devops/storage/copy/internals/copy/__init__.py",
      "backend/devops/src/erp_devops/storage/copy/internals/copy/read.py",
      "backend/devops/src/erp_devops/storage/copy/internals/copy/list.py"
    ],
    "brief": "Apply D602 to `CopyRepository` (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md), with the internals/ layout and the common form pinned in the interface. Also follow docs/technical/architecture/service-and-repository-layers.md and AGENT.md.\n\nThe former named methods become private helpers that run the same statements (criterion 5). Write no `Any` and no `Dict` in a signature.\n\n`company_source.py` in the same folder is K25's. The services call the former names until K41: their mypy errors are not yours to fix (TKT-19).\n\nInterface (the tests and the code meet on it): Common form of D602 for the repository below:\n- Each options class is class <Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).\n- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[<Options>].\n- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case <Enum>.<MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _<former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.\n- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_<x>s did, and an empty list returns [] with no statement.\n- With no key or query and no record, read returns None and list returns [], running no statement.\n- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.\nFolder backend/devops/src/erp_devops/storage/copy/:\n- internals/__init__.py and internals/copy/__init__.py (packages).\n- internals/enums.py: @unique class CopyRecord(StrEnum): PART = 'part', READ = 'read'.\n- internals/copy/read.py: class CopyReadOptions(TypedDict, total=False) with record: CopyRecord; run_id: RecordId; tool: CopyTool; page: Optional[str].\n- internals/copy/list.py: class CopyListOptions(TypedDict, total=False) with record: CopyRecord; run_id: RecordId.\n- copy.py: class CopyRepository(SqlRepository[MaskedCopy, RecordId, MaskedCopy, NoPayload, NoPayload]). The constructor, update and delete are unchanged.\n  - create overloads: (self, payload: MaskedCopy) -> MaskedCopy; (self, payload: CopyRead) -> CopyRead. Implementation: async def create(self, payload: Union[MaskedCopy, CopyRead]) -> Union[MaskedCopy, CopyRead].\n  - read overloads: (self, key: Optional[RecordId] = None) -> Optional[MaskedCopy]; (self, key: None = None, *, record: Literal[CopyRecord.PART], run_id: RecordId, tool: CopyTool, page: Optional[str] = None) -> Optional[MaskedCopy]; (self, key: None = None, *, record: Literal[CopyRecord.READ], run_id: RecordId) -> Optional[CopyRead]. Implementation: async def read(self, key: Optional[RecordId] = None, **kwargs: Unpack[CopyReadOptions]) -> Union[Optional[MaskedCopy], Optional[CopyRead]].\n  - list overloads: (self, query: Optional[NoPayload] = None) -> List[MaskedCopy], with the former behaviour; (self, query: None = None, *, record: Literal[CopyRecord.READ], run_id: RecordId) -> List[CopyRead]. Implementation: async def list(self, query: Optional[NoPayload] = None, **kwargs: Unpack[CopyListOptions]) -> Union[List[MaskedCopy], List[CopyRead]].\n  - Former call -> new call:\n    - read_part(run_id, tool, page) -> read(record=CopyRecord.PART, run_id=run_id, tool=tool, page=page)\n    - create_copy_read(read) -> create(read)\n    - read_copy_read(run_id) -> read(record=CopyRecord.READ, run_id=run_id)\n    - list_copy_reads(run_id) -> list(record=CopyRecord.READ, run_id=run_id)",
    "done_when": "`uv run --package devops pytest backend/devops/tests/storage/copy -n 2` passes. `uv run mypy backend/devops/src` reports no error in `storage/copy/copy.py` or `storage/copy/internals/`. ruff passes on them.",
    "interface": "Common form of D602 for the repository below:\n- Each options class is class <Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).\n- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[<Options>].\n- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case <Enum>.<MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _<former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.\n- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_<x>s did, and an empty list returns [] with no statement.\n- With no key or query and no record, read returns None and list returns [], running no statement.\n- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.\nFolder backend/devops/src/erp_devops/storage/copy/:\n- internals/__init__.py and internals/copy/__init__.py (packages).\n- internals/enums.py: @unique class CopyRecord(StrEnum): PART = 'part', READ = 'read'.\n- internals/copy/read.py: class CopyReadOptions(TypedDict, total=False) with record: CopyRecord; run_id: RecordId; tool: CopyTool; page: Optional[str].\n- internals/copy/list.py: class CopyListOptions(TypedDict, total=False) with record: CopyRecord; run_id: RecordId.\n- copy.py: class CopyRepository(SqlRepository[MaskedCopy, RecordId, MaskedCopy, NoPayload, NoPayload]). The constructor, update and delete are unchanged.\n  - create overloads: (self, payload: MaskedCopy) -> MaskedCopy; (self, payload: CopyRead) -> CopyRead. Implementation: async def create(self, payload: Union[MaskedCopy, CopyRead]) -> Union[MaskedCopy, CopyRead].\n  - read overloads: (self, key: Optional[RecordId] = None) -> Optional[MaskedCopy]; (self, key: None = None, *, record: Literal[CopyRecord.PART], run_id: RecordId, tool: CopyTool, page: Optional[str] = None) -> Optional[MaskedCopy]; (self, key: None = None, *, record: Literal[CopyRecord.READ], run_id: RecordId) -> Optional[CopyRead]. Implementation: async def read(self, key: Optional[RecordId] = None, **kwargs: Unpack[CopyReadOptions]) -> Union[Optional[MaskedCopy], Optional[CopyRead]].\n  - list overloads: (self, query: Optional[NoPayload] = None) -> List[MaskedCopy], with the former behaviour; (self, query: None = None, *, record: Literal[CopyRecord.READ], run_id: RecordId) -> List[CopyRead]. Implementation: async def list(self, query: Optional[NoPayload] = None, **kwargs: Unpack[CopyListOptions]) -> Union[List[MaskedCopy], List[CopyRead]].\n  - Former call -> new call:\n    - read_part(run_id, tool, page) -> read(record=CopyRecord.PART, run_id=run_id, tool=tool, page=page)\n    - create_copy_read(read) -> create(read)\n    - read_copy_read(run_id) -> read(record=CopyRecord.READ, run_id=run_id)\n    - list_copy_reads(run_id) -> list(record=CopyRecord.READ, run_id=run_id)",
    "wave": 3
  },
  {
    "id": "K29",
    "title": "VulnerabilityCaseRepository: its named methods become typed options",
    "agent": "implementer",
    "depends_on": [
      "K08",
      "K23"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/github/vulnerability/case.py",
      "backend/devops/src/erp_devops/storage/github/vulnerability/internals/__init__.py",
      "backend/devops/src/erp_devops/storage/github/vulnerability/internals/enums.py",
      "backend/devops/src/erp_devops/storage/github/vulnerability/internals/case/__init__.py",
      "backend/devops/src/erp_devops/storage/github/vulnerability/internals/case/read.py",
      "backend/devops/src/erp_devops/storage/github/vulnerability/internals/case/list.py"
    ],
    "brief": "Apply D602 to `VulnerabilityCaseRepository` (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md, including 'A read that locks the row is `read(key, for_update=True)`'), with the internals/ layout and the common form pinned in the interface. Also follow docs/technical/architecture/service-and-repository-layers.md and AGENT.md.\n\nThe former named methods become private helpers with the same statements (criterion 5). The locking read keeps its `FOR UPDATE`.\n\n`vulnerability.py` in the same folder is K25's. The services call the former names until K42 (TKT-19).\n\nInterface (the tests and the code meet on it): Common form of D602 for the repository below:\n- Each options class is class <Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).\n- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[<Options>].\n- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case <Enum>.<MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _<former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.\n- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_<x>s did, and an empty list returns [] with no statement.\n- With no key or query and no record, read returns None and list returns [], running no statement.\n- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.\nFolder backend/devops/src/erp_devops/storage/github/vulnerability/:\n- internals/__init__.py and internals/case/__init__.py (packages).\n- internals/enums.py: @unique class VulnerabilityCaseRecord(StrEnum): ALERTED = 'alerted', COUNTS = 'counts', HISTORY = 'history', NOTICE = 'notice'.\n- internals/case/read.py: class VulnerabilityCaseReadOptions(TypedDict, total=False) with for_update: bool; record: VulnerabilityCaseRecord; listing: ListingQuery.\n- internals/case/list.py: class VulnerabilityCaseListOptions(TypedDict, total=False) with record: VulnerabilityCaseRecord; after: str; limit: int; advisory: str.\n- case.py: class VulnerabilityCaseRepository, with the same generic arguments as today (key str, query ListingQuery). The constructor, update and delete are unchanged.\n  - create overloads: (self, payload: VulnerabilityCase) -> VulnerabilityCase; (self, payload: VulnerabilityNotice) -> VulnerabilityNotice; (self, payload: List[VulnerabilityNotice]) -> List[VulnerabilityNotice]. Implementation: async def create(self, payload: Union[VulnerabilityCase, VulnerabilityNotice, List[VulnerabilityNotice]]) -> Union[VulnerabilityCase, VulnerabilityNotice, List[VulnerabilityNotice]].\n  - read overloads: (self, key: Optional[str] = None, *, for_update: bool = False) -> Optional[VulnerabilityCase]; (self, key: None = None, *, record: Literal[VulnerabilityCaseRecord.COUNTS], listing: ListingQuery) -> ListingCounts. Implementation: async def read(self, key: Optional[str] = None, **kwargs: Unpack[VulnerabilityCaseReadOptions]) -> Union[Optional[VulnerabilityCase], ListingCounts].\n  - list overloads: (self, query: Optional[ListingQuery] = None) -> List[VulnerabilityCase]; (self, query: None = None, *, record: Literal[VulnerabilityCaseRecord.ALERTED], after: str, limit: int) -> List[VulnerabilityCase]; (self, query: None = None, *, record: Literal[VulnerabilityCaseRecord.HISTORY], advisory: str) -> List[VulnerabilityCase]; (self, query: None = None, *, record: Literal[VulnerabilityCaseRecord.NOTICE], advisory: str) -> List[VulnerabilityNotice]. Implementation: async def list(self, query: Optional[ListingQuery] = None, **kwargs: Unpack[VulnerabilityCaseListOptions]) -> Union[List[VulnerabilityCase], List[VulnerabilityNotice]].\n  - Former call -> new call:\n    - read_for_update(key) -> read(key, for_update=True)\n    - read_counts(query) -> read(record=VulnerabilityCaseRecord.COUNTS, listing=query)\n    - list_alerted(after, limit) -> list(record=VulnerabilityCaseRecord.ALERTED, after=after, limit=limit)\n    - history(key) -> list(record=VulnerabilityCaseRecord.HISTORY, advisory=key)\n    - create_notice(notice) -> create(notice)\n    - create_notices(notices) -> create(notices)\n    - list_notices(advisory) -> list(record=VulnerabilityCaseRecord.NOTICE, advisory=advisory)",
    "done_when": "`uv run --package devops pytest backend/devops/tests/storage/github/vulnerability -n 2` passes. `uv run mypy backend/devops/src` reports no error in `case.py` or `storage/github/vulnerability/internals/`. ruff passes on them.",
    "interface": "Common form of D602 for the repository below:\n- Each options class is class <Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).\n- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[<Options>].\n- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case <Enum>.<MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _<former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.\n- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_<x>s did, and an empty list returns [] with no statement.\n- With no key or query and no record, read returns None and list returns [], running no statement.\n- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.\nFolder backend/devops/src/erp_devops/storage/github/vulnerability/:\n- internals/__init__.py and internals/case/__init__.py (packages).\n- internals/enums.py: @unique class VulnerabilityCaseRecord(StrEnum): ALERTED = 'alerted', COUNTS = 'counts', HISTORY = 'history', NOTICE = 'notice'.\n- internals/case/read.py: class VulnerabilityCaseReadOptions(TypedDict, total=False) with for_update: bool; record: VulnerabilityCaseRecord; listing: ListingQuery.\n- internals/case/list.py: class VulnerabilityCaseListOptions(TypedDict, total=False) with record: VulnerabilityCaseRecord; after: str; limit: int; advisory: str.\n- case.py: class VulnerabilityCaseRepository, with the same generic arguments as today (key str, query ListingQuery). The constructor, update and delete are unchanged.\n  - create overloads: (self, payload: VulnerabilityCase) -> VulnerabilityCase; (self, payload: VulnerabilityNotice) -> VulnerabilityNotice; (self, payload: List[VulnerabilityNotice]) -> List[VulnerabilityNotice]. Implementation: async def create(self, payload: Union[VulnerabilityCase, VulnerabilityNotice, List[VulnerabilityNotice]]) -> Union[VulnerabilityCase, VulnerabilityNotice, List[VulnerabilityNotice]].\n  - read overloads: (self, key: Optional[str] = None, *, for_update: bool = False) -> Optional[VulnerabilityCase]; (self, key: None = None, *, record: Literal[VulnerabilityCaseRecord.COUNTS], listing: ListingQuery) -> ListingCounts. Implementation: async def read(self, key: Optional[str] = None, **kwargs: Unpack[VulnerabilityCaseReadOptions]) -> Union[Optional[VulnerabilityCase], ListingCounts].\n  - list overloads: (self, query: Optional[ListingQuery] = None) -> List[VulnerabilityCase]; (self, query: None = None, *, record: Literal[VulnerabilityCaseRecord.ALERTED], after: str, limit: int) -> List[VulnerabilityCase]; (self, query: None = None, *, record: Literal[VulnerabilityCaseRecord.HISTORY], advisory: str) -> List[VulnerabilityCase]; (self, query: None = None, *, record: Literal[VulnerabilityCaseRecord.NOTICE], advisory: str) -> List[VulnerabilityNotice]. Implementation: async def list(self, query: Optional[ListingQuery] = None, **kwargs: Unpack[VulnerabilityCaseListOptions]) -> Union[List[VulnerabilityCase], List[VulnerabilityNotice]].\n  - Former call -> new call:\n    - read_for_update(key) -> read(key, for_update=True)\n    - read_counts(query) -> read(record=VulnerabilityCaseRecord.COUNTS, listing=query)\n    - list_alerted(after, limit) -> list(record=VulnerabilityCaseRecord.ALERTED, after=after, limit=limit)\n    - history(key) -> list(record=VulnerabilityCaseRecord.HISTORY, advisory=key)\n    - create_notice(notice) -> create(notice)\n    - create_notices(notices) -> create(notices)\n    - list_notices(advisory) -> list(record=VulnerabilityCaseRecord.NOTICE, advisory=advisory)",
    "wave": 3
  },
  {
    "id": "K30",
    "title": "AuditRepository: its named methods become typed options",
    "agent": "implementer",
    "depends_on": [
      "K09",
      "K23"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/platform/audit.py",
      "backend/devops/src/erp_devops/storage/platform/internals/__init__.py",
      "backend/devops/src/erp_devops/storage/platform/internals/enums.py",
      "backend/devops/src/erp_devops/storage/platform/internals/audit/__init__.py",
      "backend/devops/src/erp_devops/storage/platform/internals/audit/read.py"
    ],
    "brief": "Apply D602 to `AuditRepository` (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md), with the internals/ layout and the common form pinned in the interface. Also follow docs/technical/architecture/service-and-repository-layers.md and AGENT.md.\n\n`create_entries` and `read_count` become private helpers with the same statements (criterion 5).\n\n`configuration.py` in the same folder is K25's. The services call the former names until K40 (TKT-19).\n\nInterface (the tests and the code meet on it): Common form of D602 for the repository below:\n- Each options class is class <Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).\n- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[<Options>].\n- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case <Enum>.<MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _<former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.\n- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_<x>s did, and an empty list returns [] with no statement.\n- With no key or query and no record, read returns None and list returns [], running no statement.\n- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.\nFolder backend/devops/src/erp_devops/storage/platform/:\n- internals/__init__.py and internals/audit/__init__.py (packages).\n- internals/enums.py: @unique class AuditRecord(StrEnum): COUNT = 'count'.\n- internals/audit/read.py: class AuditReadOptions(TypedDict, total=False) with record: AuditRecord; query: AuditQuery.\n- audit.py: class AuditRepository(SqlRepository[AuditEntry, RecordId, AuditEntry, NoPayload, AuditQuery]). The constructor, update and delete are unchanged.\n  - create overloads: (self, payload: AuditEntry) -> AuditEntry; (self, payload: List[AuditEntry]) -> List[AuditEntry]. Implementation: async def create(self, payload: Union[AuditEntry, List[AuditEntry]]) -> Union[AuditEntry, List[AuditEntry]].\n  - read overloads: (self, key: Optional[RecordId] = None) -> Optional[AuditEntry]; (self, key: None = None, *, record: Literal[AuditRecord.COUNT], query: AuditQuery) -> int. Implementation: async def read(self, key: Optional[RecordId] = None, **kwargs: Unpack[AuditReadOptions]) -> Union[Optional[AuditEntry], int].\n  - list takes no option: async def list(self, query: Optional[AuditQuery] = None) -> List[AuditEntry], where None returns [].\n  - Former call -> new call:\n    - create_entries(entries) -> create(entries)\n    - read_count(query) -> read(record=AuditRecord.COUNT, query=query)\nConfigurationRepository in the same folder takes no option (see K04).",
    "done_when": "`uv run --package devops pytest backend/devops/tests/storage/platform -n 2` passes. `uv run mypy backend/devops/src` reports no error in `audit.py` or `storage/platform/internals/`. ruff passes on them.",
    "interface": "Common form of D602 for the repository below:\n- Each options class is class <Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).\n- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[<Options>].\n- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case <Enum>.<MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _<former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.\n- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_<x>s did, and an empty list returns [] with no statement.\n- With no key or query and no record, read returns None and list returns [], running no statement.\n- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.\nFolder backend/devops/src/erp_devops/storage/platform/:\n- internals/__init__.py and internals/audit/__init__.py (packages).\n- internals/enums.py: @unique class AuditRecord(StrEnum): COUNT = 'count'.\n- internals/audit/read.py: class AuditReadOptions(TypedDict, total=False) with record: AuditRecord; query: AuditQuery.\n- audit.py: class AuditRepository(SqlRepository[AuditEntry, RecordId, AuditEntry, NoPayload, AuditQuery]). The constructor, update and delete are unchanged.\n  - create overloads: (self, payload: AuditEntry) -> AuditEntry; (self, payload: List[AuditEntry]) -> List[AuditEntry]. Implementation: async def create(self, payload: Union[AuditEntry, List[AuditEntry]]) -> Union[AuditEntry, List[AuditEntry]].\n  - read overloads: (self, key: Optional[RecordId] = None) -> Optional[AuditEntry]; (self, key: None = None, *, record: Literal[AuditRecord.COUNT], query: AuditQuery) -> int. Implementation: async def read(self, key: Optional[RecordId] = None, **kwargs: Unpack[AuditReadOptions]) -> Union[Optional[AuditEntry], int].\n  - list takes no option: async def list(self, query: Optional[AuditQuery] = None) -> List[AuditEntry], where None returns [].\n  - Former call -> new call:\n    - create_entries(entries) -> create(entries)\n    - read_count(query) -> read(record=AuditRecord.COUNT, query=query)\nConfigurationRepository in the same folder takes no option (see K04).",
    "wave": 3
  },
  {
    "id": "K32",
    "title": "RequestRepository: its named methods become typed options",
    "agent": "implementer",
    "depends_on": [
      "K10",
      "K23",
      "K31"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/request/request.py",
      "backend/devops/src/erp_devops/storage/request/internals/request/__init__.py",
      "backend/devops/src/erp_devops/storage/request/internals/request/read.py",
      "backend/devops/src/erp_devops/storage/request/internals/request/list.py"
    ],
    "brief": "Apply D602 to `RequestRepository` (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md), with `internals/request/` and the common form pinned in the interface. Also follow docs/technical/architecture/service-and-repository-layers.md and AGENT.md.\n\n`internals/enums.py` is K31's: import `RequestRecord` from it and do not change it. The former named methods become private helpers with the same statements (criterion 5).\n\nThe services call the former names until K42 and K43 (TKT-19).\n\nInterface (the tests and the code meet on it): Common form of D602 for the repository below:\n- Each options class is class <Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).\n- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[<Options>].\n- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case <Enum>.<MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _<former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.\n- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_<x>s did, and an empty list returns [] with no statement.\n- With no key or query and no record, read returns None and list returns [], running no statement.\n- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.\nFolder backend/devops/src/erp_devops/storage/request/:\n- internals/__init__.py and internals/request/__init__.py (packages).\n- internals/enums.py holds three enums, sorted by name:\n  - @unique class RequestRecord(StrEnum): COUNTS = 'counts', FEATURE_FILING = 'feature-filing', REPORTED = 'reported', REPORTER = 'reporter', TICKET_FILING = 'ticket-filing', WAITING = 'waiting'.\n  - @unique class RequestStatusRecord(StrEnum): COMMENT = 'comment', COMPANY_COUNTS = 'company-counts', COMPANY_ITEM = 'company-item', DECLINED = 'declined', DECLINED_COUNT = 'declined-count', NOTICE = 'notice', NOTICE_COUNT = 'notice-count', OFFER_CHOICE = 'offer-choice', OFFER_NOTICE = 'offer-notice', PLANNED = 'planned', RATING = 'rating', WEBHOOK = 'webhook'.\n  - @unique class RequestVoteRecord(StrEnum): COUNT = 'count', DATED_COUNT = 'dated-count', LINE = 'line', LINE_COUNTS = 'line-counts', TALLY = 'tally'.\n- internals/request/read.py: class RequestReadOptions(TypedDict, total=False) with record: RequestRecord; listing: ListingQuery; request: int; company: CompanyId.\n- internals/request/list.py: class RequestListOptions(TypedDict, total=False) with record: RequestRecord; request: int; tickets: List[int]; features: List[int].\n- request.py: class RequestRepository(SqlRepository[IntakeRecord, RecordId, IntakeRecord, IntakeRecord, ListingQuery]). The constructor, create, update and delete are unchanged.\n  - read overloads: (self, key: Optional[RecordId] = None) -> Optional[IntakeRecord]; (self, key: None = None, *, record: Literal[RequestRecord.COUNTS], listing: ListingQuery) -> ListingCounts; (self, key: None = None, *, record: Literal[RequestRecord.REPORTED], request: int, company: CompanyId) -> Optional[IntakeRecord]; (self, key: None = None, *, record: Literal[RequestRecord.WAITING]) -> Optional[IntakeRecord]. Implementation: async def read(self, key: Optional[RecordId] = None, **kwargs: Unpack[RequestReadOptions]) -> Union[Optional[IntakeRecord], ListingCounts].\n  - list overloads: (self, query: Optional[ListingQuery] = None) -> List[IntakeRecord]; (self, query: None = None, *, record: Literal[RequestRecord.REPORTER], request: int) -> List[IntakeRecord]; (self, query: None = None, *, record: Literal[RequestRecord.TICKET_FILING], tickets: List[int]) -> List[IntakeFiling]; (self, query: None = None, *, record: Literal[RequestRecord.FEATURE_FILING], features: List[int]) -> List[IntakeFiling]. Implementation: async def list(self, query: Optional[ListingQuery] = None, **kwargs: Unpack[RequestListOptions]) -> Union[List[IntakeRecord], List[IntakeFiling]].\n  - Former call -> new call:\n    - read_counts(query) -> read(record=RequestRecord.COUNTS, listing=query)\n    - read_reported(request, company) -> read(record=RequestRecord.REPORTED, request=request, company=company)\n    - list_reporters(request) -> list(record=RequestRecord.REPORTER, request=request)\n    - read_waiting() -> read(record=RequestRecord.WAITING)\n    - list_ticket_filings(tickets) -> list(record=RequestRecord.TICKET_FILING, tickets=tickets)\n    - list_feature_filings(features) -> list(record=RequestRecord.FEATURE_FILING, features=features)",
    "done_when": "`uv run --package devops pytest backend/devops/tests/storage/request/request backend/devops/tests/storage/request/internals/request -n 2` passes. `uv run mypy backend/devops/src` reports no error in `request.py` or `internals/request/`. ruff passes on them.",
    "interface": "Common form of D602 for the repository below:\n- Each options class is class <Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).\n- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[<Options>].\n- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case <Enum>.<MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _<former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.\n- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_<x>s did, and an empty list returns [] with no statement.\n- With no key or query and no record, read returns None and list returns [], running no statement.\n- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.\nFolder backend/devops/src/erp_devops/storage/request/:\n- internals/__init__.py and internals/request/__init__.py (packages).\n- internals/enums.py holds three enums, sorted by name:\n  - @unique class RequestRecord(StrEnum): COUNTS = 'counts', FEATURE_FILING = 'feature-filing', REPORTED = 'reported', REPORTER = 'reporter', TICKET_FILING = 'ticket-filing', WAITING = 'waiting'.\n  - @unique class RequestStatusRecord(StrEnum): COMMENT = 'comment', COMPANY_COUNTS = 'company-counts', COMPANY_ITEM = 'company-item', DECLINED = 'declined', DECLINED_COUNT = 'declined-count', NOTICE = 'notice', NOTICE_COUNT = 'notice-count', OFFER_CHOICE = 'offer-choice', OFFER_NOTICE = 'offer-notice', PLANNED = 'planned', RATING = 'rating', WEBHOOK = 'webhook'.\n  - @unique class RequestVoteRecord(StrEnum): COUNT = 'count', DATED_COUNT = 'dated-count', LINE = 'line', LINE_COUNTS = 'line-counts', TALLY = 'tally'.\n- internals/request/read.py: class RequestReadOptions(TypedDict, total=False) with record: RequestRecord; listing: ListingQuery; request: int; company: CompanyId.\n- internals/request/list.py: class RequestListOptions(TypedDict, total=False) with record: RequestRecord; request: int; tickets: List[int]; features: List[int].\n- request.py: class RequestRepository(SqlRepository[IntakeRecord, RecordId, IntakeRecord, IntakeRecord, ListingQuery]). The constructor, create, update and delete are unchanged.\n  - read overloads: (self, key: Optional[RecordId] = None) -> Optional[IntakeRecord]; (self, key: None = None, *, record: Literal[RequestRecord.COUNTS], listing: ListingQuery) -> ListingCounts; (self, key: None = None, *, record: Literal[RequestRecord.REPORTED], request: int, company: CompanyId) -> Optional[IntakeRecord]; (self, key: None = None, *, record: Literal[RequestRecord.WAITING]) -> Optional[IntakeRecord]. Implementation: async def read(self, key: Optional[RecordId] = None, **kwargs: Unpack[RequestReadOptions]) -> Union[Optional[IntakeRecord], ListingCounts].\n  - list overloads: (self, query: Optional[ListingQuery] = None) -> List[IntakeRecord]; (self, query: None = None, *, record: Literal[RequestRecord.REPORTER], request: int) -> List[IntakeRecord]; (self, query: None = None, *, record: Literal[RequestRecord.TICKET_FILING], tickets: List[int]) -> List[IntakeFiling]; (self, query: None = None, *, record: Literal[RequestRecord.FEATURE_FILING], features: List[int]) -> List[IntakeFiling]. Implementation: async def list(self, query: Optional[ListingQuery] = None, **kwargs: Unpack[RequestListOptions]) -> Union[List[IntakeRecord], List[IntakeFiling]].\n  - Former call -> new call:\n    - read_counts(query) -> read(record=RequestRecord.COUNTS, listing=query)\n    - read_reported(request, company) -> read(record=RequestRecord.REPORTED, request=request, company=company)\n    - list_reporters(request) -> list(record=RequestRecord.REPORTER, request=request)\n    - read_waiting() -> read(record=RequestRecord.WAITING)\n    - list_ticket_filings(tickets) -> list(record=RequestRecord.TICKET_FILING, tickets=tickets)\n    - list_feature_filings(features) -> list(record=RequestRecord.FEATURE_FILING, features=features)",
    "wave": 3
  },
  {
    "id": "K33",
    "title": "RequestStatusRepository: its 20 named methods become typed options",
    "agent": "implementer",
    "depends_on": [
      "K11",
      "K23",
      "K31"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/request/status.py",
      "backend/devops/src/erp_devops/storage/request/internals/status/__init__.py",
      "backend/devops/src/erp_devops/storage/request/internals/status/read.py",
      "backend/devops/src/erp_devops/storage/request/internals/status/list.py"
    ],
    "brief": "Apply D602 to `RequestStatusRepository` (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md: the `record` option exists because the rating, the offer choice and the offer notice are all read with a request and a company). Use `internals/status/` and the common form pinned in the interface. Also follow docs/technical/architecture/service-and-repository-layers.md and AGENT.md.\n\n`internals/enums.py` is K31's: import `RequestStatusRecord` from it. The former named methods become private helpers with the same statements and the same exceptions (criterion 5). The locking read keeps its `FOR UPDATE`.\n\nThe services call the former names until K43 (TKT-19).\n\nInterface (the tests and the code meet on it): Common form of D602 for the repository below:\n- Each options class is class <Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).\n- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[<Options>].\n- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case <Enum>.<MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _<former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.\n- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_<x>s did, and an empty list returns [] with no statement.\n- With no key or query and no record, read returns None and list returns [], running no statement.\n- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.\nFolder backend/devops/src/erp_devops/storage/request/:\n- internals/status/__init__.py (package).\n- internals/enums.py (written by K31): @unique class RequestStatusRecord(StrEnum): COMMENT = 'comment', COMPANY_COUNTS = 'company-counts', COMPANY_ITEM = 'company-item', DECLINED = 'declined', DECLINED_COUNT = 'declined-count', NOTICE = 'notice', NOTICE_COUNT = 'notice-count', OFFER_CHOICE = 'offer-choice', OFFER_NOTICE = 'offer-notice', PLANNED = 'planned', RATING = 'rating', WEBHOOK = 'webhook'.\n- internals/status/read.py: class RequestStatusReadOptions(TypedDict, total=False) with for_update: bool; record: RequestStatusRecord; listing: ListingQuery; request: int; company: CompanyId; channel: NoticeChannel.\n- internals/status/list.py: class RequestStatusListOptions(TypedDict, total=False) with record: RequestStatusRecord; release: str; after: int; offset: int; limit: int; listing: ListingQuery; company: CompanyId; channel: NoticeChannel; request: int.\n- status.py: class RequestStatusRepository(SqlRepository[RequestStatus, int, RequestStatus, NoPayload, int]). The constructor, update and delete are unchanged.\n  - create overloads: (self, payload: RequestStatus) -> RequestStatus; (self, payload: RequestNotice) -> RequestNotice; (self, payload: List[RequestNotice]) -> List[RequestNotice]; (self, payload: RequestWebhook) -> RequestWebhook; (self, payload: List[RequestWebhook]) -> List[RequestWebhook]; (self, payload: RequestComment) -> RequestComment; (self, payload: RequestRating) -> RequestRating; (self, payload: RequestOfferChoice) -> RequestOfferChoice. Implementation: async def create(self, payload: Union[RequestStatus, RequestNotice, List[RequestNotice], RequestWebhook, List[RequestWebhook], RequestComment, RequestRating, RequestOfferChoice]) -> the Union of the same types. Its exceptions are unchanged (SERequestOfferChoiceAlreadyStoredError, SERequestStatusTicketMissingError).\n  - read overloads: (self, key: Optional[int] = None, *, for_update: bool = False) -> Optional[RequestStatus]; (self, key: None = None, *, record: Literal[RequestStatusRecord.DECLINED_COUNT]) -> int; (self, key: None = None, *, record: Literal[RequestStatusRecord.COMPANY_COUNTS], listing: ListingQuery) -> ListingCounts; (self, key: None = None, *, record: Literal[RequestStatusRecord.NOTICE_COUNT], company: CompanyId, channel: NoticeChannel) -> int; (self, key: None = None, *, record: Literal[RequestStatusRecord.OFFER_NOTICE], request: int, company: CompanyId) -> Optional[RequestNotice]; (self, key: None = None, *, record: Literal[RequestStatusRecord.RATING], request: int, company: CompanyId) -> Optional[RequestRating]; (self, key: None = None, *, record: Literal[RequestStatusRecord.OFFER_CHOICE], request: int, company: CompanyId) -> Optional[RequestOfferChoice]. Implementation: async def read(self, key: Optional[int] = None, **kwargs: Unpack[RequestStatusReadOptions]) -> Union[Optional[RequestStatus], int, ListingCounts, Optional[RequestNotice], Optional[RequestRating], Optional[RequestOfferChoice]].\n  - list overloads: (self, query: Optional[int] = None) -> List[RequestStatus]; (self, query: None = None, *, record: Literal[RequestStatusRecord.PLANNED], release: str, after: int, limit: int) -> List[RequestStatus]; (self, query: None = None, *, record: Literal[RequestStatusRecord.DECLINED], offset: int, limit: int) -> List[RequestStatus]; (self, query: None = None, *, record: Literal[RequestStatusRecord.COMPANY_ITEM], listing: ListingQuery) -> List[RequestStatusItem]; (self, query: None = None, *, record: Literal[RequestStatusRecord.NOTICE], company: CompanyId, channel: NoticeChannel, offset: int, limit: int) -> List[RequestNotice]; (self, query: None = None, *, record: Literal[RequestStatusRecord.WEBHOOK], request: int) -> List[RequestWebhook]; (self, query: None = None, *, record: Literal[RequestStatusRecord.COMMENT], request: int, company: CompanyId) -> List[RequestComment]. Implementation: async def list(self, query: Optional[int] = None, **kwargs: Unpack[RequestStatusListOptions]) -> Union[List[RequestStatus], List[RequestStatusItem], List[RequestNotice], List[RequestWebhook], List[RequestComment]].\n  - Former call -> new call:\n    - read_for_update(key) -> read(key, for_update=True)\n    - list_planned(release, after, limit) -> list(record=RequestStatusRecord.PLANNED, release=release, after=after, limit=limit)\n    - list_declined(offset, limit) -> list(record=RequestStatusRecord.DECLINED, offset=offset, limit=limit)\n    - read_declined_count() -> read(record=RequestStatusRecord.DECLINED_COUNT)\n    - list_company_items(query) -> list(record=RequestStatusRecord.COMPANY_ITEM, listing=query)\n    - read_company_counts(query) -> read(record=RequestStatusRecord.COMPANY_COUNTS, listing=query)\n    - create_notice(n) and create_notices(ns) -> create(n) and create(ns)\n    - list_notices(company, channel, offset, limit) -> list(record=RequestStatusRecord.NOTICE, company=company, channel=channel, offset=offset, limit=limit)\n    - read_notice_count(company, channel) -> read(record=RequestStatusRecord.NOTICE_COUNT, company=company, channel=channel)\n    - read_offer_notice(request, company) -> read(record=RequestStatusRecord.OFFER_NOTICE, request=request, company=company)\n    - create_webhook(w) and create_webhooks(ws) -> create(w) and create(ws)\n    - list_webhooks(request) -> list(record=RequestStatusRecord.WEBHOOK, request=request)\n    - create_comment(c) -> create(c)\n    - list_comments(request, company) -> list(record=RequestStatusRecord.COMMENT, request=request, company=company)\n    - create_rating(r) -> create(r)\n    - read_rating(request, company) -> read(record=RequestStatusRecord.RATING, request=request, company=company)\n    - create_offer_choice(c) -> create(c)\n    - read_offer_choice(request, company) -> read(record=RequestStatusRecord.OFFER_CHOICE, request=request, company=company)",
    "done_when": "`uv run --package devops pytest backend/devops/tests/storage/request/status backend/devops/tests/storage/request/internals/status -n 2` passes. `uv run mypy backend/devops/src` reports no error in `status.py` or `internals/status/`. ruff passes on them.",
    "interface": "Common form of D602 for the repository below:\n- Each options class is class <Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).\n- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[<Options>].\n- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case <Enum>.<MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _<former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.\n- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_<x>s did, and an empty list returns [] with no statement.\n- With no key or query and no record, read returns None and list returns [], running no statement.\n- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.\nFolder backend/devops/src/erp_devops/storage/request/:\n- internals/status/__init__.py (package).\n- internals/enums.py (written by K31): @unique class RequestStatusRecord(StrEnum): COMMENT = 'comment', COMPANY_COUNTS = 'company-counts', COMPANY_ITEM = 'company-item', DECLINED = 'declined', DECLINED_COUNT = 'declined-count', NOTICE = 'notice', NOTICE_COUNT = 'notice-count', OFFER_CHOICE = 'offer-choice', OFFER_NOTICE = 'offer-notice', PLANNED = 'planned', RATING = 'rating', WEBHOOK = 'webhook'.\n- internals/status/read.py: class RequestStatusReadOptions(TypedDict, total=False) with for_update: bool; record: RequestStatusRecord; listing: ListingQuery; request: int; company: CompanyId; channel: NoticeChannel.\n- internals/status/list.py: class RequestStatusListOptions(TypedDict, total=False) with record: RequestStatusRecord; release: str; after: int; offset: int; limit: int; listing: ListingQuery; company: CompanyId; channel: NoticeChannel; request: int.\n- status.py: class RequestStatusRepository(SqlRepository[RequestStatus, int, RequestStatus, NoPayload, int]). The constructor, update and delete are unchanged.\n  - create overloads: (self, payload: RequestStatus) -> RequestStatus; (self, payload: RequestNotice) -> RequestNotice; (self, payload: List[RequestNotice]) -> List[RequestNotice]; (self, payload: RequestWebhook) -> RequestWebhook; (self, payload: List[RequestWebhook]) -> List[RequestWebhook]; (self, payload: RequestComment) -> RequestComment; (self, payload: RequestRating) -> RequestRating; (self, payload: RequestOfferChoice) -> RequestOfferChoice. Implementation: async def create(self, payload: Union[RequestStatus, RequestNotice, List[RequestNotice], RequestWebhook, List[RequestWebhook], RequestComment, RequestRating, RequestOfferChoice]) -> the Union of the same types. Its exceptions are unchanged (SERequestOfferChoiceAlreadyStoredError, SERequestStatusTicketMissingError).\n  - read overloads: (self, key: Optional[int] = None, *, for_update: bool = False) -> Optional[RequestStatus]; (self, key: None = None, *, record: Literal[RequestStatusRecord.DECLINED_COUNT]) -> int; (self, key: None = None, *, record: Literal[RequestStatusRecord.COMPANY_COUNTS], listing: ListingQuery) -> ListingCounts; (self, key: None = None, *, record: Literal[RequestStatusRecord.NOTICE_COUNT], company: CompanyId, channel: NoticeChannel) -> int; (self, key: None = None, *, record: Literal[RequestStatusRecord.OFFER_NOTICE], request: int, company: CompanyId) -> Optional[RequestNotice]; (self, key: None = None, *, record: Literal[RequestStatusRecord.RATING], request: int, company: CompanyId) -> Optional[RequestRating]; (self, key: None = None, *, record: Literal[RequestStatusRecord.OFFER_CHOICE], request: int, company: CompanyId) -> Optional[RequestOfferChoice]. Implementation: async def read(self, key: Optional[int] = None, **kwargs: Unpack[RequestStatusReadOptions]) -> Union[Optional[RequestStatus], int, ListingCounts, Optional[RequestNotice], Optional[RequestRating], Optional[RequestOfferChoice]].\n  - list overloads: (self, query: Optional[int] = None) -> List[RequestStatus]; (self, query: None = None, *, record: Literal[RequestStatusRecord.PLANNED], release: str, after: int, limit: int) -> List[RequestStatus]; (self, query: None = None, *, record: Literal[RequestStatusRecord.DECLINED], offset: int, limit: int) -> List[RequestStatus]; (self, query: None = None, *, record: Literal[RequestStatusRecord.COMPANY_ITEM], listing: ListingQuery) -> List[RequestStatusItem]; (self, query: None = None, *, record: Literal[RequestStatusRecord.NOTICE], company: CompanyId, channel: NoticeChannel, offset: int, limit: int) -> List[RequestNotice]; (self, query: None = None, *, record: Literal[RequestStatusRecord.WEBHOOK], request: int) -> List[RequestWebhook]; (self, query: None = None, *, record: Literal[RequestStatusRecord.COMMENT], request: int, company: CompanyId) -> List[RequestComment]. Implementation: async def list(self, query: Optional[int] = None, **kwargs: Unpack[RequestStatusListOptions]) -> Union[List[RequestStatus], List[RequestStatusItem], List[RequestNotice], List[RequestWebhook], List[RequestComment]].\n  - Former call -> new call:\n    - read_for_update(key) -> read(key, for_update=True)\n    - list_planned(release, after, limit) -> list(record=RequestStatusRecord.PLANNED, release=release, after=after, limit=limit)\n    - list_declined(offset, limit) -> list(record=RequestStatusRecord.DECLINED, offset=offset, limit=limit)\n    - read_declined_count() -> read(record=RequestStatusRecord.DECLINED_COUNT)\n    - list_company_items(query) -> list(record=RequestStatusRecord.COMPANY_ITEM, listing=query)\n    - read_company_counts(query) -> read(record=RequestStatusRecord.COMPANY_COUNTS, listing=query)\n    - create_notice(n) and create_notices(ns) -> create(n) and create(ns)\n    - list_notices(company, channel, offset, limit) -> list(record=RequestStatusRecord.NOTICE, company=company, channel=channel, offset=offset, limit=limit)\n    - read_notice_count(company, channel) -> read(record=RequestStatusRecord.NOTICE_COUNT, company=company, channel=channel)\n    - read_offer_notice(request, company) -> read(record=RequestStatusRecord.OFFER_NOTICE, request=request, company=company)\n    - create_webhook(w) and create_webhooks(ws) -> create(w) and create(ws)\n    - list_webhooks(request) -> list(record=RequestStatusRecord.WEBHOOK, request=request)\n    - create_comment(c) -> create(c)\n    - list_comments(request, company) -> list(record=RequestStatusRecord.COMMENT, request=request, company=company)\n    - create_rating(r) -> create(r)\n    - read_rating(request, company) -> read(record=RequestStatusRecord.RATING, request=request, company=company)\n    - create_offer_choice(c) -> create(c)\n    - read_offer_choice(request, company) -> read(record=RequestStatusRecord.OFFER_CHOICE, request=request, company=company)",
    "wave": 3
  },
  {
    "id": "K34",
    "title": "RequestVoteRepository: its named methods become typed options",
    "agent": "implementer",
    "depends_on": [
      "K12",
      "K23",
      "K31"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/request/vote.py",
      "backend/devops/src/erp_devops/storage/request/internals/vote/__init__.py",
      "backend/devops/src/erp_devops/storage/request/internals/vote/read.py",
      "backend/devops/src/erp_devops/storage/request/internals/vote/list.py"
    ],
    "brief": "Apply D602 to `RequestVoteRepository` (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md), with `internals/vote/` and the common form pinned in the interface. Also follow docs/technical/architecture/service-and-repository-layers.md and AGENT.md.\n\n`internals/enums.py` is K31's: import `RequestVoteRecord` from it. The former named methods become private helpers with the same statements (criterion 5).\n\nThe services call the former names until K43 (TKT-19).\n\nInterface (the tests and the code meet on it): Common form of D602 for the repository below:\n- Each options class is class <Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).\n- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[<Options>].\n- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case <Enum>.<MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _<former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.\n- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_<x>s did, and an empty list returns [] with no statement.\n- With no key or query and no record, read returns None and list returns [], running no statement.\n- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.\nFolder backend/devops/src/erp_devops/storage/request/:\n- internals/vote/__init__.py (package).\n- internals/enums.py (written by K31): @unique class RequestVoteRecord(StrEnum): COUNT = 'count', DATED_COUNT = 'dated-count', LINE = 'line', LINE_COUNTS = 'line-counts', TALLY = 'tally'.\n- internals/vote/read.py: class RequestVoteReadOptions(TypedDict, total=False) with record: RequestVoteRecord; request: int; listing: ListingQuery; since: datetime; until: datetime.\n- internals/vote/list.py: class RequestVoteListOptions(TypedDict, total=False) with record: RequestVoteRecord; requests: List[int]; company: CompanyId; listing: ListingQuery.\n- vote.py: class RequestVoteRepository(SqlRepository[RequestVote, Tuple[int, CompanyId], RequestVote, NoPayload, int]). The constructor, create, update and delete are unchanged.\n  - read overloads: (self, key: Optional[Tuple[int, CompanyId]] = None) -> Optional[RequestVote]; (self, key: None = None, *, record: Literal[RequestVoteRecord.COUNT], request: int) -> int; (self, key: None = None, *, record: Literal[RequestVoteRecord.LINE_COUNTS], listing: ListingQuery) -> ListingCounts; (self, key: None = None, *, record: Literal[RequestVoteRecord.DATED_COUNT], listing: ListingQuery, since: datetime, until: datetime) -> int. Implementation: async def read(self, key: Optional[Tuple[int, CompanyId]] = None, **kwargs: Unpack[RequestVoteReadOptions]) -> Union[Optional[RequestVote], int, ListingCounts].\n  - list overloads: (self, query: Optional[int] = None) -> List[RequestVote]; (self, query: None = None, *, record: Literal[RequestVoteRecord.TALLY], requests: List[int], company: CompanyId) -> List[RequestVoteTally]; (self, query: None = None, *, record: Literal[RequestVoteRecord.LINE], listing: ListingQuery) -> List[RequestVote]. Implementation: async def list(self, query: Optional[int] = None, **kwargs: Unpack[RequestVoteListOptions]) -> Union[List[RequestVote], List[RequestVoteTally]].\n  - Former call -> new call:\n    - read_vote_count(request) -> read(record=RequestVoteRecord.COUNT, request=request)\n    - list_tallies(requests, company) -> list(record=RequestVoteRecord.TALLY, requests=requests, company=company)\n    - list_lines(query) -> list(record=RequestVoteRecord.LINE, listing=query)\n    - read_line_counts(query) -> read(record=RequestVoteRecord.LINE_COUNTS, listing=query)\n    - read_dated_count(query, since, until) -> read(record=RequestVoteRecord.DATED_COUNT, listing=query, since=since, until=until)",
    "done_when": "`uv run --package devops pytest backend/devops/tests/storage/request/vote backend/devops/tests/storage/request/internals/vote -n 2` passes. `uv run mypy backend/devops/src` reports no error in `vote.py` or `internals/vote/`. ruff passes on them.",
    "interface": "Common form of D602 for the repository below:\n- Each options class is class <Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).\n- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[<Options>].\n- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case <Enum>.<MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _<former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.\n- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_<x>s did, and an empty list returns [] with no statement.\n- With no key or query and no record, read returns None and list returns [], running no statement.\n- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.\nFolder backend/devops/src/erp_devops/storage/request/:\n- internals/vote/__init__.py (package).\n- internals/enums.py (written by K31): @unique class RequestVoteRecord(StrEnum): COUNT = 'count', DATED_COUNT = 'dated-count', LINE = 'line', LINE_COUNTS = 'line-counts', TALLY = 'tally'.\n- internals/vote/read.py: class RequestVoteReadOptions(TypedDict, total=False) with record: RequestVoteRecord; request: int; listing: ListingQuery; since: datetime; until: datetime.\n- internals/vote/list.py: class RequestVoteListOptions(TypedDict, total=False) with record: RequestVoteRecord; requests: List[int]; company: CompanyId; listing: ListingQuery.\n- vote.py: class RequestVoteRepository(SqlRepository[RequestVote, Tuple[int, CompanyId], RequestVote, NoPayload, int]). The constructor, create, update and delete are unchanged.\n  - read overloads: (self, key: Optional[Tuple[int, CompanyId]] = None) -> Optional[RequestVote]; (self, key: None = None, *, record: Literal[RequestVoteRecord.COUNT], request: int) -> int; (self, key: None = None, *, record: Literal[RequestVoteRecord.LINE_COUNTS], listing: ListingQuery) -> ListingCounts; (self, key: None = None, *, record: Literal[RequestVoteRecord.DATED_COUNT], listing: ListingQuery, since: datetime, until: datetime) -> int. Implementation: async def read(self, key: Optional[Tuple[int, CompanyId]] = None, **kwargs: Unpack[RequestVoteReadOptions]) -> Union[Optional[RequestVote], int, ListingCounts].\n  - list overloads: (self, query: Optional[int] = None) -> List[RequestVote]; (self, query: None = None, *, record: Literal[RequestVoteRecord.TALLY], requests: List[int], company: CompanyId) -> List[RequestVoteTally]; (self, query: None = None, *, record: Literal[RequestVoteRecord.LINE], listing: ListingQuery) -> List[RequestVote]. Implementation: async def list(self, query: Optional[int] = None, **kwargs: Unpack[RequestVoteListOptions]) -> Union[List[RequestVote], List[RequestVoteTally]].\n  - Former call -> new call:\n    - read_vote_count(request) -> read(record=RequestVoteRecord.COUNT, request=request)\n    - list_tallies(requests, company) -> list(record=RequestVoteRecord.TALLY, requests=requests, company=company)\n    - list_lines(query) -> list(record=RequestVoteRecord.LINE, listing=query)\n    - read_line_counts(query) -> read(record=RequestVoteRecord.LINE_COUNTS, listing=query)\n    - read_dated_count(query, since, until) -> read(record=RequestVoteRecord.DATED_COUNT, listing=query, since=since, until=until)",
    "wave": 3
  },
  {
    "id": "K35",
    "title": "BudgetRepository: its named methods become typed options",
    "agent": "implementer",
    "depends_on": [
      "K13",
      "K23"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/spend/budget.py",
      "backend/devops/src/erp_devops/storage/spend/internals/__init__.py",
      "backend/devops/src/erp_devops/storage/spend/internals/enums.py",
      "backend/devops/src/erp_devops/storage/spend/internals/budget/__init__.py",
      "backend/devops/src/erp_devops/storage/spend/internals/budget/read.py",
      "backend/devops/src/erp_devops/storage/spend/internals/budget/list.py"
    ],
    "brief": "Apply D602 to `BudgetRepository` (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md), with the internals/ layout and the common form pinned in the interface. Also follow docs/technical/architecture/service-and-repository-layers.md and AGENT.md.\n\nThe tuple key of a notice becomes four named options. The former named methods become private helpers with the same statements, including the `ON CONFLICT DO NOTHING` (criterion 5).\n\nThe services call the former names until K44 (TKT-19).\n\nInterface (the tests and the code meet on it): Common form of D602 for the repository below:\n- Each options class is class <Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).\n- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[<Options>].\n- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case <Enum>.<MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _<former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.\n- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_<x>s did, and an empty list returns [] with no statement.\n- With no key or query and no record, read returns None and list returns [], running no statement.\n- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.\nFolder backend/devops/src/erp_devops/storage/spend/:\n- internals/__init__.py and internals/budget/__init__.py (packages).\n- internals/enums.py: @unique class BudgetRecord(StrEnum): NOTICE = 'notice', NOTICE_COUNT = 'notice-count', REQUEST_NOTICE = 'request-notice'.\n- internals/budget/read.py: class BudgetReadOptions(TypedDict, total=False) with record: BudgetRecord; request: int; kind: BudgetNoticeKind; threshold_pct: int; amount_eur: Decimal.\n- internals/budget/list.py: class BudgetListOptions(TypedDict, total=False) with record: BudgetRecord; offset: int; limit: int; request: int.\n- budget.py: class BudgetRepository(SqlRepository[RequestBudget, int, RequestBudget, NoPayload, int]). The constructor, update and delete are unchanged.\n  - create overloads: (self, payload: RequestBudget) -> RequestBudget; (self, payload: BudgetNotice) -> BudgetNotice; (self, payload: List[BudgetNotice]) -> List[BudgetNotice]. Implementation: async def create(self, payload: Union[RequestBudget, BudgetNotice, List[BudgetNotice]]) -> Union[RequestBudget, BudgetNotice, List[BudgetNotice]].\n  - read overloads: (self, key: Optional[int] = None) -> Optional[RequestBudget]; (self, key: None = None, *, record: Literal[BudgetRecord.NOTICE], request: int, kind: BudgetNoticeKind, threshold_pct: int, amount_eur: Decimal) -> Optional[BudgetNotice]; (self, key: None = None, *, record: Literal[BudgetRecord.NOTICE_COUNT]) -> int. Implementation: async def read(self, key: Optional[int] = None, **kwargs: Unpack[BudgetReadOptions]) -> Union[Optional[RequestBudget], Optional[BudgetNotice], int].\n  - list overloads: (self, query: Optional[int] = None) -> List[RequestBudget]; (self, query: None = None, *, record: Literal[BudgetRecord.NOTICE], offset: int, limit: int) -> List[BudgetNotice]; (self, query: None = None, *, record: Literal[BudgetRecord.REQUEST_NOTICE], request: int) -> List[BudgetNotice]. Implementation: async def list(self, query: Optional[int] = None, **kwargs: Unpack[BudgetListOptions]) -> Union[List[RequestBudget], List[BudgetNotice]].\n  - Former call -> new call:\n    - create_notice(n) and create_notices(ns) -> create(n) and create(ns)\n    - read_notice((request, kind, threshold_pct, amount_eur)) -> read(record=BudgetRecord.NOTICE, request=request, kind=kind, threshold_pct=threshold_pct, amount_eur=amount_eur)\n    - list_notices((offset, limit)) -> list(record=BudgetRecord.NOTICE, offset=offset, limit=limit)\n    - read_notice_count() -> read(record=BudgetRecord.NOTICE_COUNT)\n    - list_request_notices(request) -> list(record=BudgetRecord.REQUEST_NOTICE, request=request)",
    "done_when": "`uv run --package devops pytest backend/devops/tests/storage/spend -n 2` passes. `uv run mypy backend/devops/src` reports no error in `storage/spend/`. ruff passes on it.",
    "interface": "Common form of D602 for the repository below:\n- Each options class is class <Name>(TypedDict, total=False), alone in its file, with its keys under Attributes:. 'record' is typed by the enum of the folder's internals/enums.py (@unique StrEnum, kebab-case values).\n- An overridden operation is its @overload stubs (async def, body ..., no docstring, no log), then the implementation, decorated @override. The implementation takes only self, its positional parameters (create: payload; read: key; update: key, change; delete: key; list: query) and **kwargs: Unpack[<Options>].\n- The implementation starts with one INFO 'Start ...' line, then match kwargs.get('record'): with case None: for the main record and one case <Enum>.<MEMBER>: per kind. Each case logs one INFO line naming its branch and awaits a private helper _<former method name>, which keeps the former body and runs the same SQL statements. The helper's former 'Start' INFO line becomes DEBUG.\n- create takes no option: a match payload: on the class of the payload picks what to create. A list creates several in one statement, as the former create_<x>s did, and an empty list returns [] with no statement.\n- With no key or query and no record, read returns None and list returns [], running no statement.\n- No *args, Any, object or Dict in a signature. The former public names are gone. Types not named here are those the module imports today.\nFolder backend/devops/src/erp_devops/storage/spend/:\n- internals/__init__.py and internals/budget/__init__.py (packages).\n- internals/enums.py: @unique class BudgetRecord(StrEnum): NOTICE = 'notice', NOTICE_COUNT = 'notice-count', REQUEST_NOTICE = 'request-notice'.\n- internals/budget/read.py: class BudgetReadOptions(TypedDict, total=False) with record: BudgetRecord; request: int; kind: BudgetNoticeKind; threshold_pct: int; amount_eur: Decimal.\n- internals/budget/list.py: class BudgetListOptions(TypedDict, total=False) with record: BudgetRecord; offset: int; limit: int; request: int.\n- budget.py: class BudgetRepository(SqlRepository[RequestBudget, int, RequestBudget, NoPayload, int]). The constructor, update and delete are unchanged.\n  - create overloads: (self, payload: RequestBudget) -> RequestBudget; (self, payload: BudgetNotice) -> BudgetNotice; (self, payload: List[BudgetNotice]) -> List[BudgetNotice]. Implementation: async def create(self, payload: Union[RequestBudget, BudgetNotice, List[BudgetNotice]]) -> Union[RequestBudget, BudgetNotice, List[BudgetNotice]].\n  - read overloads: (self, key: Optional[int] = None) -> Optional[RequestBudget]; (self, key: None = None, *, record: Literal[BudgetRecord.NOTICE], request: int, kind: BudgetNoticeKind, threshold_pct: int, amount_eur: Decimal) -> Optional[BudgetNotice]; (self, key: None = None, *, record: Literal[BudgetRecord.NOTICE_COUNT]) -> int. Implementation: async def read(self, key: Optional[int] = None, **kwargs: Unpack[BudgetReadOptions]) -> Union[Optional[RequestBudget], Optional[BudgetNotice], int].\n  - list overloads: (self, query: Optional[int] = None) -> List[RequestBudget]; (self, query: None = None, *, record: Literal[BudgetRecord.NOTICE], offset: int, limit: int) -> List[BudgetNotice]; (self, query: None = None, *, record: Literal[BudgetRecord.REQUEST_NOTICE], request: int) -> List[BudgetNotice]. Implementation: async def list(self, query: Optional[int] = None, **kwargs: Unpack[BudgetListOptions]) -> Union[List[RequestBudget], List[BudgetNotice]].\n  - Former call -> new call:\n    - create_notice(n) and create_notices(ns) -> create(n) and create(ns)\n    - read_notice((request, kind, threshold_pct, amount_eur)) -> read(record=BudgetRecord.NOTICE, request=request, kind=kind, threshold_pct=threshold_pct, amount_eur=amount_eur)\n    - list_notices((offset, limit)) -> list(record=BudgetRecord.NOTICE, offset=offset, limit=limit)\n    - read_notice_count() -> read(record=BudgetRecord.NOTICE_COUNT)\n    - list_request_notices(request) -> list(record=BudgetRecord.REQUEST_NOTICE, request=request)",
    "wave": 3
  },
  {
    "id": "K36",
    "title": "MeteringServerRepository on the erp_entities base, with the five names",
    "agent": "implementer",
    "depends_on": [
      "K14",
      "K22",
      "K24"
    ],
    "files": [
      "backend/shared/metering/src/erp_metering/storage/metering_server/metering_server.py",
      "backend/shared/metering/src/erp_metering/storage/metering_server/internals/__init__.py",
      "backend/shared/metering/src/erp_metering/storage/metering_server/internals/metering_server/__init__.py",
      "backend/shared/metering/src/erp_metering/storage/metering_server/internals/metering_server/read.py"
    ],
    "brief": "Apply D602's table for the shared libraries (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md: `check_budget` becomes `read`, `reserve` becomes `create`, `settle` becomes `update`, `release` becomes `delete`) to `MeteringServerRepository`. It now subclasses `erp_entities.storage.base.BaseRepository` (D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md).\n\n1. Rename the private `_unsupported(message, error)` to `_failure`, so that the base's `_unsupported(operation)` is kept.\n2. Make `list` an unsupported operation.\n3. Keep the routes, the statuses, the request-id header and the logs.\n\nDo not import `erp_entities.storage.internals`, which is private to its folder. The metering client is converted by K37 (TKT-19).\n\nInterface (the tests and the code meet on it): Folder backend/shared/metering/src/erp_metering/storage/metering_server/:\n- internals/__init__.py and internals/metering_server/__init__.py (packages).\n- internals/metering_server/read.py: class MeteringServerReadOptions(TypedDict, total=False) with paid_call: PaidCall.\n- metering_server.py: class MeteringServerRepository(BaseRepository[Union[BudgetCheck, Reservation, Settlement], RecordId, PaidCall, Settlement, NoPayload]), where BaseRepository is erp_entities.storage.base.BaseRepository. The constructor (http: httpx.AsyncClient, logger: Optional[Logger] = None), the ClassVars and _send are unchanged. The former private _unsupported(message, error) becomes _failure(self, message: str, error: Optional[Exception] = None) -> SEMeteringServerUnavailableError, so that the base's _unsupported(operation) is kept.\n  - async def create(self, payload: PaidCall) -> Reservation: the former reserve. It raises SEMeteringReservationRefusedError on 409 and SEMeteringServerUnavailableError otherwise.\n  - read overloads: (self, key: Optional[RecordId] = None) -> Optional[BudgetCheck], which returns None and sends no request when no paid_call is given (the key is not used: the server has no route that reads one reservation); (self, key: None = None, *, paid_call: PaidCall) -> BudgetCheck. Implementation, decorated @override: async def read(self, key: Optional[RecordId] = None, **kwargs: Unpack[MeteringServerReadOptions]) -> Optional[BudgetCheck]. This is the former check_budget. It raises SEMeteringServerUnavailableError.\n  - async def update(self, key: RecordId, change: Settlement) -> Settlement: the former settle, posting to RESERVATIONS_PATH/<key>/settlement. It raises SEMeteringServerUnavailableError.\n  - async def delete(self, key: RecordId) -> None: the former release. It raises SEMeteringServerUnavailableError.\n  - async def list(self, query: Optional[NoPayload] = None) -> List[Union[BudgetCheck, Reservation, Settlement]]: one INFO line, then raise self._unsupported('list').\n  - Former call -> new call: check_budget(c) -> read(paid_call=c); reserve(c) -> create(c); settle(s) -> update(s.reservation_id, s); release(r) -> delete(r).\nModule backend/shared/metering/src/erp_metering/service/metering/metering_client.py: MeteringClient keeps its methods and behaviour, and calls self.server.read(paid_call=...), create(...), update(reservation_id, Settlement(...)) and delete(reservation_id).",
    "done_when": "`uv run --package erp-metering pytest backend/shared/metering/tests/storage/metering_server -n 2` passes. `uv run mypy backend/shared/metering/src` reports no error in `storage/`. ruff passes.",
    "interface": "Folder backend/shared/metering/src/erp_metering/storage/metering_server/:\n- internals/__init__.py and internals/metering_server/__init__.py (packages).\n- internals/metering_server/read.py: class MeteringServerReadOptions(TypedDict, total=False) with paid_call: PaidCall.\n- metering_server.py: class MeteringServerRepository(BaseRepository[Union[BudgetCheck, Reservation, Settlement], RecordId, PaidCall, Settlement, NoPayload]), where BaseRepository is erp_entities.storage.base.BaseRepository. The constructor (http: httpx.AsyncClient, logger: Optional[Logger] = None), the ClassVars and _send are unchanged. The former private _unsupported(message, error) becomes _failure(self, message: str, error: Optional[Exception] = None) -> SEMeteringServerUnavailableError, so that the base's _unsupported(operation) is kept.\n  - async def create(self, payload: PaidCall) -> Reservation: the former reserve. It raises SEMeteringReservationRefusedError on 409 and SEMeteringServerUnavailableError otherwise.\n  - read overloads: (self, key: Optional[RecordId] = None) -> Optional[BudgetCheck], which returns None and sends no request when no paid_call is given (the key is not used: the server has no route that reads one reservation); (self, key: None = None, *, paid_call: PaidCall) -> BudgetCheck. Implementation, decorated @override: async def read(self, key: Optional[RecordId] = None, **kwargs: Unpack[MeteringServerReadOptions]) -> Optional[BudgetCheck]. This is the former check_budget. It raises SEMeteringServerUnavailableError.\n  - async def update(self, key: RecordId, change: Settlement) -> Settlement: the former settle, posting to RESERVATIONS_PATH/<key>/settlement. It raises SEMeteringServerUnavailableError.\n  - async def delete(self, key: RecordId) -> None: the former release. It raises SEMeteringServerUnavailableError.\n  - async def list(self, query: Optional[NoPayload] = None) -> List[Union[BudgetCheck, Reservation, Settlement]]: one INFO line, then raise self._unsupported('list').\n  - Former call -> new call: check_budget(c) -> read(paid_call=c); reserve(c) -> create(c); settle(s) -> update(s.reservation_id, s); release(r) -> delete(r).\nModule backend/shared/metering/src/erp_metering/service/metering/metering_client.py: MeteringClient keeps its methods and behaviour, and calls self.server.read(paid_call=...), create(...), update(reservation_id, Settlement(...)) and delete(reservation_id).",
    "wave": 3
  },
  {
    "id": "K38",
    "title": "CountryPackRepository on the erp_entities base, get becomes async read",
    "agent": "implementer",
    "depends_on": [
      "K15",
      "K22",
      "K24"
    ],
    "files": [
      "backend/shared/country-rules/src/erp_country_rules/storage/country_pack/country_pack.py"
    ],
    "brief": "Apply D602's table for the shared libraries (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md: `CountryPackRepository.get` becomes `read`, now `async`) and put the class on `erp_entities.storage.base.BaseRepository` (D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md).\n\nKeep the path-traversal check before any path is built, and the cache. The four other operations are unsupported: each logs its INFO line, then does `raise self._unsupported(...)`.\n\n`CountryRules` is converted by K39 (TKT-19).\n\nInterface (the tests and the code meet on it): Module backend/shared/country-rules/src/erp_country_rules/storage/country_pack/country_pack.py: class CountryPackRepository(BaseRepository[CountryPack, str, NoPayload, NoPayload, NoPayload]), where BaseRepository is erp_entities.storage.base.BaseRepository. The constructor (config: CountryRulesConfig, logger: Optional[Logger] = None), PACK_FILE_NAME, COUNTRY_PATTERN and packs are unchanged.\n- async def read(self, key: Optional[str] = None) -> CountryPack: the former get. It raises SECountryPackNotFoundError (when key is None, when key is not two ASCII letters, or when there is no pack file) and SECountryPackUnreadable.\n- async def create(self, payload: NoPayload) -> CountryPack; async def update(self, key: str, change: NoPayload) -> CountryPack; async def delete(self, key: str) -> None; async def list(self, query: Optional[NoPayload] = None) -> List[CountryPack]. Each is one INFO line, then raise self._unsupported('<name>') (SEOperationNotSupportedError).\nModule backend/shared/country-rules/src/erp_country_rules/service/country_rules/country_rules.py: class CountryRules, with an unchanged constructor. async def value(self, rule: str, country: str, date: datetime.date) -> Union[Money, Decimal] awaits self.repository.read(country) and raises SECountryPackNotFoundError, SECountryRuleNotFoundError and SECountryRuleNotInForceError, as before.",
    "done_when": "`uv run --package erp-country-rules pytest backend/shared/country-rules/tests/storage -n 2` passes. `uv run mypy backend/shared/country-rules/src` reports no error in `storage/`. ruff passes.",
    "interface": "Module backend/shared/country-rules/src/erp_country_rules/storage/country_pack/country_pack.py: class CountryPackRepository(BaseRepository[CountryPack, str, NoPayload, NoPayload, NoPayload]), where BaseRepository is erp_entities.storage.base.BaseRepository. The constructor (config: CountryRulesConfig, logger: Optional[Logger] = None), PACK_FILE_NAME, COUNTRY_PATTERN and packs are unchanged.\n- async def read(self, key: Optional[str] = None) -> CountryPack: the former get. It raises SECountryPackNotFoundError (when key is None, when key is not two ASCII letters, or when there is no pack file) and SECountryPackUnreadable.\n- async def create(self, payload: NoPayload) -> CountryPack; async def update(self, key: str, change: NoPayload) -> CountryPack; async def delete(self, key: str) -> None; async def list(self, query: Optional[NoPayload] = None) -> List[CountryPack]. Each is one INFO line, then raise self._unsupported('<name>') (SEOperationNotSupportedError).\nModule backend/shared/country-rules/src/erp_country_rules/service/country_rules/country_rules.py: class CountryRules, with an unchanged constructor. async def value(self, rule: str, country: str, date: datetime.date) -> Union[Money, Decimal] awaits self.repository.read(country) and raises SECountryPackNotFoundError, SECountryRuleNotFoundError and SECountryRuleNotInForceError, as before.",
    "wave": 3
  },
  {
    "id": "K37",
    "title": "MeteringClient calls the repository's five operations",
    "agent": "implementer",
    "depends_on": [
      "K14",
      "K36"
    ],
    "files": [
      "backend/shared/metering/src/erp_metering/service/metering/metering_client.py"
    ],
    "brief": "The services keep their named commands, and only their calls to the repositories change (D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md; D602: docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md).\n\nIn `MeteringClient`, replace `check_budget`, `reserve`, `settle` and `release` with the pinned calls. Keep every behaviour: the over-budget flag, the legal-duty path, and the release and settle that never raise.\n\nInterface (the tests and the code meet on it): Folder backend/shared/metering/src/erp_metering/storage/metering_server/:\n- internals/__init__.py and internals/metering_server/__init__.py (packages).\n- internals/metering_server/read.py: class MeteringServerReadOptions(TypedDict, total=False) with paid_call: PaidCall.\n- metering_server.py: class MeteringServerRepository(BaseRepository[Union[BudgetCheck, Reservation, Settlement], RecordId, PaidCall, Settlement, NoPayload]), where BaseRepository is erp_entities.storage.base.BaseRepository. The constructor (http: httpx.AsyncClient, logger: Optional[Logger] = None), the ClassVars and _send are unchanged. The former private _unsupported(message, error) becomes _failure(self, message: str, error: Optional[Exception] = None) -> SEMeteringServerUnavailableError, so that the base's _unsupported(operation) is kept.\n  - async def create(self, payload: PaidCall) -> Reservation: the former reserve. It raises SEMeteringReservationRefusedError on 409 and SEMeteringServerUnavailableError otherwise.\n  - read overloads: (self, key: Optional[RecordId] = None) -> Optional[BudgetCheck], which returns None and sends no request when no paid_call is given (the key is not used: the server has no route that reads one reservation); (self, key: None = None, *, paid_call: PaidCall) -> BudgetCheck. Implementation, decorated @override: async def read(self, key: Optional[RecordId] = None, **kwargs: Unpack[MeteringServerReadOptions]) -> Optional[BudgetCheck]. This is the former check_budget. It raises SEMeteringServerUnavailableError.\n  - async def update(self, key: RecordId, change: Settlement) -> Settlement: the former settle, posting to RESERVATIONS_PATH/<key>/settlement. It raises SEMeteringServerUnavailableError.\n  - async def delete(self, key: RecordId) -> None: the former release. It raises SEMeteringServerUnavailableError.\n  - async def list(self, query: Optional[NoPayload] = None) -> List[Union[BudgetCheck, Reservation, Settlement]]: one INFO line, then raise self._unsupported('list').\n  - Former call -> new call: check_budget(c) -> read(paid_call=c); reserve(c) -> create(c); settle(s) -> update(s.reservation_id, s); release(r) -> delete(r).\nModule backend/shared/metering/src/erp_metering/service/metering/metering_client.py: MeteringClient keeps its methods and behaviour, and calls self.server.read(paid_call=...), create(...), update(reservation_id, Settlement(...)) and delete(reservation_id).",
    "done_when": "`uv run --package erp-metering pytest backend/shared/metering/tests -n 2` passes, and `uv run mypy backend/shared/metering/src` reports no error.",
    "interface": "Folder backend/shared/metering/src/erp_metering/storage/metering_server/:\n- internals/__init__.py and internals/metering_server/__init__.py (packages).\n- internals/metering_server/read.py: class MeteringServerReadOptions(TypedDict, total=False) with paid_call: PaidCall.\n- metering_server.py: class MeteringServerRepository(BaseRepository[Union[BudgetCheck, Reservation, Settlement], RecordId, PaidCall, Settlement, NoPayload]), where BaseRepository is erp_entities.storage.base.BaseRepository. The constructor (http: httpx.AsyncClient, logger: Optional[Logger] = None), the ClassVars and _send are unchanged. The former private _unsupported(message, error) becomes _failure(self, message: str, error: Optional[Exception] = None) -> SEMeteringServerUnavailableError, so that the base's _unsupported(operation) is kept.\n  - async def create(self, payload: PaidCall) -> Reservation: the former reserve. It raises SEMeteringReservationRefusedError on 409 and SEMeteringServerUnavailableError otherwise.\n  - read overloads: (self, key: Optional[RecordId] = None) -> Optional[BudgetCheck], which returns None and sends no request when no paid_call is given (the key is not used: the server has no route that reads one reservation); (self, key: None = None, *, paid_call: PaidCall) -> BudgetCheck. Implementation, decorated @override: async def read(self, key: Optional[RecordId] = None, **kwargs: Unpack[MeteringServerReadOptions]) -> Optional[BudgetCheck]. This is the former check_budget. It raises SEMeteringServerUnavailableError.\n  - async def update(self, key: RecordId, change: Settlement) -> Settlement: the former settle, posting to RESERVATIONS_PATH/<key>/settlement. It raises SEMeteringServerUnavailableError.\n  - async def delete(self, key: RecordId) -> None: the former release. It raises SEMeteringServerUnavailableError.\n  - async def list(self, query: Optional[NoPayload] = None) -> List[Union[BudgetCheck, Reservation, Settlement]]: one INFO line, then raise self._unsupported('list').\n  - Former call -> new call: check_budget(c) -> read(paid_call=c); reserve(c) -> create(c); settle(s) -> update(s.reservation_id, s); release(r) -> delete(r).\nModule backend/shared/metering/src/erp_metering/service/metering/metering_client.py: MeteringClient keeps its methods and behaviour, and calls self.server.read(paid_call=...), create(...), update(reservation_id, Settlement(...)) and delete(reservation_id).",
    "wave": 4
  },
  {
    "id": "K39",
    "title": "CountryRules awaits the country pack read",
    "agent": "implementer",
    "depends_on": [
      "K15",
      "K38"
    ],
    "files": [
      "backend/shared/country-rules/src/erp_country_rules/service/country_rules/country_rules.py"
    ],
    "brief": "The repository's `read` is now `async` (D602: docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md), so `CountryRules.value` becomes `async def` and awaits `self.repository.read(country)`. It keeps its name, arguments, result and exceptions (D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md).\n\nIn the class, the async public method goes after the sync helpers. No caller outside the library's tests exists.\n\nInterface (the tests and the code meet on it): Module backend/shared/country-rules/src/erp_country_rules/storage/country_pack/country_pack.py: class CountryPackRepository(BaseRepository[CountryPack, str, NoPayload, NoPayload, NoPayload]), where BaseRepository is erp_entities.storage.base.BaseRepository. The constructor (config: CountryRulesConfig, logger: Optional[Logger] = None), PACK_FILE_NAME, COUNTRY_PATTERN and packs are unchanged.\n- async def read(self, key: Optional[str] = None) -> CountryPack: the former get. It raises SECountryPackNotFoundError (when key is None, when key is not two ASCII letters, or when there is no pack file) and SECountryPackUnreadable.\n- async def create(self, payload: NoPayload) -> CountryPack; async def update(self, key: str, change: NoPayload) -> CountryPack; async def delete(self, key: str) -> None; async def list(self, query: Optional[NoPayload] = None) -> List[CountryPack]. Each is one INFO line, then raise self._unsupported('<name>') (SEOperationNotSupportedError).\nModule backend/shared/country-rules/src/erp_country_rules/service/country_rules/country_rules.py: class CountryRules, with an unchanged constructor. async def value(self, rule: str, country: str, date: datetime.date) -> Union[Money, Decimal] awaits self.repository.read(country) and raises SECountryPackNotFoundError, SECountryRuleNotFoundError and SECountryRuleNotInForceError, as before.",
    "done_when": "`uv run --package erp-country-rules pytest backend/shared/country-rules/tests -n 2` passes, and `uv run mypy backend/shared/country-rules/src` reports no error.",
    "interface": "Module backend/shared/country-rules/src/erp_country_rules/storage/country_pack/country_pack.py: class CountryPackRepository(BaseRepository[CountryPack, str, NoPayload, NoPayload, NoPayload]), where BaseRepository is erp_entities.storage.base.BaseRepository. The constructor (config: CountryRulesConfig, logger: Optional[Logger] = None), PACK_FILE_NAME, COUNTRY_PATTERN and packs are unchanged.\n- async def read(self, key: Optional[str] = None) -> CountryPack: the former get. It raises SECountryPackNotFoundError (when key is None, when key is not two ASCII letters, or when there is no pack file) and SECountryPackUnreadable.\n- async def create(self, payload: NoPayload) -> CountryPack; async def update(self, key: str, change: NoPayload) -> CountryPack; async def delete(self, key: str) -> None; async def list(self, query: Optional[NoPayload] = None) -> List[CountryPack]. Each is one INFO line, then raise self._unsupported('<name>') (SEOperationNotSupportedError).\nModule backend/shared/country-rules/src/erp_country_rules/service/country_rules/country_rules.py: class CountryRules, with an unchanged constructor. async def value(self, rule: str, country: str, date: datetime.date) -> Union[Money, Decimal] awaits self.repository.read(country) and raises SECountryPackNotFoundError, SECountryRuleNotFoundError and SECountryRuleNotInForceError, as before.",
    "wave": 4
  },
  {
    "id": "K40",
    "title": "Agent, quality, cost and audit services call the repositories' new form",
    "agent": "implementer",
    "depends_on": [
      "K16",
      "K27",
      "K30"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/agent/devops_agent.py",
      "backend/devops/src/erp_devops/service/agent/quality.py",
      "backend/devops/src/erp_devops/service/spend/cost.py",
      "backend/devops/src/erp_devops/service/platform/audit.py"
    ],
    "brief": "The services keep their named commands, and only their calls to the repositories change (D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md; D602: docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md, 'The services keep their named commands').\n\nReplace each call of a former repository method with the pinned form, importing the enums from `internals/enums.py`: D602 lets the services import only that module of `internals/`. Change no service signature, no behaviour and no log. Acceptance criterion 6: the OpenAPI document stays unchanged.\n\nInterface (the tests and the code meet on it): The services keep their classes, methods and signatures: DevOpsAgentService (erp_devops/service/agent/devops_agent.py), the quality service (service/agent/quality.py), the cost service (service/spend/cost.py) and the audit service (service/platform/audit.py). Only their calls to the repositories change.\nEnums: from erp_devops.storage.agent.internals.enums import AgentRecord (COST, COST_TOTAL, QUALITY_TOTALS, REQUEST_COUNT, REQUEST_NUMBER, RIGHT); from erp_devops.storage.platform.internals.enums import AuditRecord (COUNT).\nFormer call -> new call on DevOpsAgentRepository:\n- create_right(right) -> create(right)\n- read_right((repository, permission)) -> read(record=AgentRecord.RIGHT, repository=repository, permission=permission)\n- list_rights(repository) -> list(record=AgentRecord.RIGHT, repository=repository)\n- list_request_numbers(offset, limit) -> list(record=AgentRecord.REQUEST_NUMBER, offset=offset, limit=limit)\n- read_request_count() -> read(record=AgentRecord.REQUEST_COUNT)\n- list_costs(requests, eur_per_usd) -> list(record=AgentRecord.COST, requests=requests, eur_per_usd=eur_per_usd)\n- read_cost_total(request, eur_per_usd) -> read(record=AgentRecord.COST_TOTAL, request=request, eur_per_usd=eur_per_usd)\n- list_quality_totals(period_from, period_to) -> list(record=AgentRecord.QUALITY_TOTALS, period_from=period_from, period_to=period_to)\nFormer call -> new call on AuditRepository:\n- create_entries(entries) -> create(entries)\n- read_count(query) -> read(record=AuditRecord.COUNT, query=query)",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/agent backend/devops/tests/service/spend/cost backend/devops/tests/service/platform backend/devops/tests/api/v1/agent -n 2` passes, and `uv run mypy backend/devops/src` reports no error in these four files.",
    "interface": "The services keep their classes, methods and signatures: DevOpsAgentService (erp_devops/service/agent/devops_agent.py), the quality service (service/agent/quality.py), the cost service (service/spend/cost.py) and the audit service (service/platform/audit.py). Only their calls to the repositories change.\nEnums: from erp_devops.storage.agent.internals.enums import AgentRecord (COST, COST_TOTAL, QUALITY_TOTALS, REQUEST_COUNT, REQUEST_NUMBER, RIGHT); from erp_devops.storage.platform.internals.enums import AuditRecord (COUNT).\nFormer call -> new call on DevOpsAgentRepository:\n- create_right(right) -> create(right)\n- read_right((repository, permission)) -> read(record=AgentRecord.RIGHT, repository=repository, permission=permission)\n- list_rights(repository) -> list(record=AgentRecord.RIGHT, repository=repository)\n- list_request_numbers(offset, limit) -> list(record=AgentRecord.REQUEST_NUMBER, offset=offset, limit=limit)\n- read_request_count() -> read(record=AgentRecord.REQUEST_COUNT)\n- list_costs(requests, eur_per_usd) -> list(record=AgentRecord.COST, requests=requests, eur_per_usd=eur_per_usd)\n- read_cost_total(request, eur_per_usd) -> read(record=AgentRecord.COST_TOTAL, request=request, eur_per_usd=eur_per_usd)\n- list_quality_totals(period_from, period_to) -> list(record=AgentRecord.QUALITY_TOTALS, period_from=period_from, period_to=period_to)\nFormer call -> new call on AuditRepository:\n- create_entries(entries) -> create(entries)\n- read_count(query) -> read(record=AuditRecord.COUNT, query=query)",
    "wave": 4
  },
  {
    "id": "K41",
    "title": "Copy service and refresh job call the repository's new form",
    "agent": "implementer",
    "depends_on": [
      "K17",
      "K28"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/copy/copy.py",
      "backend/devops/src/erp_devops/service/jobs/copy_refresh_job.py"
    ],
    "brief": "Only the calls to the repositories change (D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md; D602: docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md).\n\nReplace `read_part` and `create_copy_read` with the pinned forms, importing `CopyRecord` from `erp_devops.storage.copy.internals.enums`. Change no service signature, behaviour or log.\n\nInterface (the tests and the code meet on it): The copy service (erp_devops/service/copy/copy.py) and CopyRefreshJob (service/jobs/copy_refresh_job.py) keep their classes, methods and signatures. Only their calls to CopyRepository change.\nEnum: from erp_devops.storage.copy.internals.enums import CopyRecord (PART = 'part', READ = 'read'). Options: erp_devops.storage.copy.internals.copy.read.CopyReadOptions (record, run_id, tool, page).\nCopyRepository.read: implementation read(self, key: Optional[RecordId] = None, **kwargs: Unpack[CopyReadOptions]); overload for parts: read(self, key: None = None, *, record: Literal[CopyRecord.PART], run_id: RecordId, tool: CopyTool, page: Optional[str] = None) -> Optional[MaskedCopy].\nFormer call -> new call:\n- read_part(run_id, tool, page) -> read(record=CopyRecord.PART, run_id=run_id, tool=tool, page=page)\n- create_copy_read(read) -> create(read)\n- read_copy_read(run_id) -> read(record=CopyRecord.READ, run_id=run_id)\n- list_copy_reads(run_id) -> list(record=CopyRecord.READ, run_id=run_id)",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/copy backend/devops/tests/service/jobs backend/devops/tests/api/copy_mcp_server -n 2` passes, and `uv run mypy backend/devops/src` reports no error in these two files.",
    "interface": "The copy service (erp_devops/service/copy/copy.py) and CopyRefreshJob (service/jobs/copy_refresh_job.py) keep their classes, methods and signatures. Only their calls to CopyRepository change.\nEnum: from erp_devops.storage.copy.internals.enums import CopyRecord (PART = 'part', READ = 'read'). Options: erp_devops.storage.copy.internals.copy.read.CopyReadOptions (record, run_id, tool, page).\nCopyRepository.read: implementation read(self, key: Optional[RecordId] = None, **kwargs: Unpack[CopyReadOptions]); overload for parts: read(self, key: None = None, *, record: Literal[CopyRecord.PART], run_id: RecordId, tool: CopyTool, page: Optional[str] = None) -> Optional[MaskedCopy].\nFormer call -> new call:\n- read_part(run_id, tool, page) -> read(record=CopyRecord.PART, run_id=run_id, tool=tool, page=page)\n- create_copy_read(read) -> create(read)\n- read_copy_read(run_id) -> read(record=CopyRecord.READ, run_id=run_id)\n- list_copy_reads(run_id) -> list(record=CopyRecord.READ, run_id=run_id)",
    "wave": 4
  },
  {
    "id": "K42",
    "title": "GitHub services call the repositories' new form",
    "agent": "implementer",
    "depends_on": [
      "K18",
      "K29",
      "K32"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/github/user/feature.py",
      "backend/devops/src/erp_devops/service/github/user/ticket/ticket.py",
      "backend/devops/src/erp_devops/service/github/vulnerability_case.py"
    ],
    "brief": "Only the calls to the repositories change (D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md; D602: docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md).\n\nReplace the calls on `self.cases` and `self.requests` with the pinned forms, importing the enums from the `internals/enums.py` modules. `VulnerabilityCaseService.history` keeps its name: it is a named command of the service. Acceptance criterion 6: the OpenAPI document stays unchanged.\n\nInterface (the tests and the code meet on it): The services keep their classes, methods and signatures: VulnerabilityCaseService (erp_devops/service/github/vulnerability_case.py), the user feature service (service/github/user/feature.py) and the user ticket service (service/github/user/ticket/ticket.py). Only their calls to the repositories change.\nEnums: from erp_devops.storage.github.vulnerability.internals.enums import VulnerabilityCaseRecord (ALERTED, COUNTS, HISTORY, NOTICE); from erp_devops.storage.request.internals.enums import RequestRecord (FEATURE_FILING, TICKET_FILING, WAITING, ...).\nFormer call -> new call on VulnerabilityCaseRepository:\n- read_for_update(key) -> read(key, for_update=True)\n- read_counts(query) -> read(record=VulnerabilityCaseRecord.COUNTS, listing=query)\n- list_alerted(after, limit) -> list(record=VulnerabilityCaseRecord.ALERTED, after=after, limit=limit)\n- history(key) -> list(record=VulnerabilityCaseRecord.HISTORY, advisory=key)\n- create_notice(n) and create_notices(ns) -> create(n) and create(ns)\n- list_notices(advisory) -> list(record=VulnerabilityCaseRecord.NOTICE, advisory=advisory)\nFormer call -> new call on RequestRepository:\n- list_ticket_filings(tickets) -> list(record=RequestRecord.TICKET_FILING, tickets=tickets)\n- list_feature_filings(features) -> list(record=RequestRecord.FEATURE_FILING, features=features)\n- read_waiting() -> read(record=RequestRecord.WAITING)",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/github backend/devops/tests/api/v1/github -n 2` passes, and `uv run mypy backend/devops/src` reports no error in these three files.",
    "interface": "The services keep their classes, methods and signatures: VulnerabilityCaseService (erp_devops/service/github/vulnerability_case.py), the user feature service (service/github/user/feature.py) and the user ticket service (service/github/user/ticket/ticket.py). Only their calls to the repositories change.\nEnums: from erp_devops.storage.github.vulnerability.internals.enums import VulnerabilityCaseRecord (ALERTED, COUNTS, HISTORY, NOTICE); from erp_devops.storage.request.internals.enums import RequestRecord (FEATURE_FILING, TICKET_FILING, WAITING, ...).\nFormer call -> new call on VulnerabilityCaseRepository:\n- read_for_update(key) -> read(key, for_update=True)\n- read_counts(query) -> read(record=VulnerabilityCaseRecord.COUNTS, listing=query)\n- list_alerted(after, limit) -> list(record=VulnerabilityCaseRecord.ALERTED, after=after, limit=limit)\n- history(key) -> list(record=VulnerabilityCaseRecord.HISTORY, advisory=key)\n- create_notice(n) and create_notices(ns) -> create(n) and create(ns)\n- list_notices(advisory) -> list(record=VulnerabilityCaseRecord.NOTICE, advisory=advisory)\nFormer call -> new call on RequestRepository:\n- list_ticket_filings(tickets) -> list(record=RequestRecord.TICKET_FILING, tickets=tickets)\n- list_feature_filings(features) -> list(record=RequestRecord.FEATURE_FILING, features=features)\n- read_waiting() -> read(record=RequestRecord.WAITING)",
    "wave": 4
  },
  {
    "id": "K43",
    "title": "Request, status and vote services call the repositories' new form",
    "agent": "implementer",
    "depends_on": [
      "K19",
      "K32",
      "K33",
      "K34"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/request/request.py",
      "backend/devops/src/erp_devops/service/request/status.py",
      "backend/devops/src/erp_devops/service/request/vote.py"
    ],
    "brief": "Only the calls to the repositories change (D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md; D602: docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md).\n\nReplace each call of a former repository method on `self.requests`, `self.statuses` and `self.votes` with the pinned form, importing the three enums from `erp_devops.storage.request.internals.enums`. The services' own `list_notices`, `list_declined` and `list_comments` keep their names: they are named commands. Keep transactions, locks, behaviours and logs. Acceptance criterion 6: the OpenAPI document stays unchanged.\n\nInterface (the tests and the code meet on it): The services keep their classes, methods and signatures: the request service (erp_devops/service/request/request.py), RequestStatusService (service/request/status.py) and RequestVoteService (service/request/vote.py). Only their calls to the repositories change.\nEnums: from erp_devops.storage.request.internals.enums import RequestRecord, RequestStatusRecord, RequestVoteRecord.\nFormer call -> new call on RequestRepository:\n- read_counts(query) -> read(record=RequestRecord.COUNTS, listing=query)\n- read_reported(request, company) -> read(record=RequestRecord.REPORTED, request=request, company=company)\n- list_reporters(request) -> list(record=RequestRecord.REPORTER, request=request)\nFormer call -> new call on RequestStatusRepository:\n- read_for_update(key) -> read(key, for_update=True)\n- list_planned(release, after, limit) -> list(record=RequestStatusRecord.PLANNED, release=release, after=after, limit=limit)\n- list_declined(offset, limit) -> list(record=RequestStatusRecord.DECLINED, offset=offset, limit=limit)\n- read_declined_count() -> read(record=RequestStatusRecord.DECLINED_COUNT)\n- list_company_items(query) -> list(record=RequestStatusRecord.COMPANY_ITEM, listing=query)\n- read_company_counts(query) -> read(record=RequestStatusRecord.COMPANY_COUNTS, listing=query)\n- create_notice(n), create_notices(ns), create_webhook(w), create_webhooks(ws), create_comment(c), create_rating(r) and create_offer_choice(c) -> create(<same argument>)\n- list_notices(company, channel, offset, limit) -> list(record=RequestStatusRecord.NOTICE, company=company, channel=channel, offset=offset, limit=limit)\n- read_notice_count(company, channel) -> read(record=RequestStatusRecord.NOTICE_COUNT, company=company, channel=channel)\n- read_offer_notice(request, company) -> read(record=RequestStatusRecord.OFFER_NOTICE, request=request, company=company)\n- list_webhooks(request) -> list(record=RequestStatusRecord.WEBHOOK, request=request)\n- list_comments(request, company) -> list(record=RequestStatusRecord.COMMENT, request=request, company=company)\n- read_rating(request, company) -> read(record=RequestStatusRecord.RATING, request=request, company=company)\n- read_offer_choice(request, company) -> read(record=RequestStatusRecord.OFFER_CHOICE, request=request, company=company)\nFormer call -> new call on RequestVoteRepository:\n- read_vote_count(request) -> read(record=RequestVoteRecord.COUNT, request=request)\n- list_tallies(requests, company) -> list(record=RequestVoteRecord.TALLY, requests=requests, company=company)\n- list_lines(query) -> list(record=RequestVoteRecord.LINE, listing=query)\n- read_line_counts(query) -> read(record=RequestVoteRecord.LINE_COUNTS, listing=query)\n- read_dated_count(query, since, until) -> read(record=RequestVoteRecord.DATED_COUNT, listing=query, since=since, until=until)\nRequestStatusRepository.create implementation: async def create(self, payload: Union[RequestStatus, RequestNotice, List[RequestNotice], RequestWebhook, List[RequestWebhook], RequestComment, RequestRating, RequestOfferChoice]).",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/request backend/devops/tests/api/v1/request -n 2` passes, and `uv run mypy backend/devops/src` reports no error in these three files.",
    "interface": "The services keep their classes, methods and signatures: the request service (erp_devops/service/request/request.py), RequestStatusService (service/request/status.py) and RequestVoteService (service/request/vote.py). Only their calls to the repositories change.\nEnums: from erp_devops.storage.request.internals.enums import RequestRecord, RequestStatusRecord, RequestVoteRecord.\nFormer call -> new call on RequestRepository:\n- read_counts(query) -> read(record=RequestRecord.COUNTS, listing=query)\n- read_reported(request, company) -> read(record=RequestRecord.REPORTED, request=request, company=company)\n- list_reporters(request) -> list(record=RequestRecord.REPORTER, request=request)\nFormer call -> new call on RequestStatusRepository:\n- read_for_update(key) -> read(key, for_update=True)\n- list_planned(release, after, limit) -> list(record=RequestStatusRecord.PLANNED, release=release, after=after, limit=limit)\n- list_declined(offset, limit) -> list(record=RequestStatusRecord.DECLINED, offset=offset, limit=limit)\n- read_declined_count() -> read(record=RequestStatusRecord.DECLINED_COUNT)\n- list_company_items(query) -> list(record=RequestStatusRecord.COMPANY_ITEM, listing=query)\n- read_company_counts(query) -> read(record=RequestStatusRecord.COMPANY_COUNTS, listing=query)\n- create_notice(n), create_notices(ns), create_webhook(w), create_webhooks(ws), create_comment(c), create_rating(r) and create_offer_choice(c) -> create(<same argument>)\n- list_notices(company, channel, offset, limit) -> list(record=RequestStatusRecord.NOTICE, company=company, channel=channel, offset=offset, limit=limit)\n- read_notice_count(company, channel) -> read(record=RequestStatusRecord.NOTICE_COUNT, company=company, channel=channel)\n- read_offer_notice(request, company) -> read(record=RequestStatusRecord.OFFER_NOTICE, request=request, company=company)\n- list_webhooks(request) -> list(record=RequestStatusRecord.WEBHOOK, request=request)\n- list_comments(request, company) -> list(record=RequestStatusRecord.COMMENT, request=request, company=company)\n- read_rating(request, company) -> read(record=RequestStatusRecord.RATING, request=request, company=company)\n- read_offer_choice(request, company) -> read(record=RequestStatusRecord.OFFER_CHOICE, request=request, company=company)\nFormer call -> new call on RequestVoteRepository:\n- read_vote_count(request) -> read(record=RequestVoteRecord.COUNT, request=request)\n- list_tallies(requests, company) -> list(record=RequestVoteRecord.TALLY, requests=requests, company=company)\n- list_lines(query) -> list(record=RequestVoteRecord.LINE, listing=query)\n- read_line_counts(query) -> read(record=RequestVoteRecord.LINE_COUNTS, listing=query)\n- read_dated_count(query, since, until) -> read(record=RequestVoteRecord.DATED_COUNT, listing=query, since=since, until=until)\nRequestStatusRepository.create implementation: async def create(self, payload: Union[RequestStatus, RequestNotice, List[RequestNotice], RequestWebhook, List[RequestWebhook], RequestComment, RequestRating, RequestOfferChoice]).",
    "wave": 4
  },
  {
    "id": "K44",
    "title": "Budget service calls the repository's new form",
    "agent": "implementer",
    "depends_on": [
      "K20",
      "K35"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/spend/budget.py"
    ],
    "brief": "Only the calls to the repositories change (D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md; D602: docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md).\n\nReplace `list_request_notices`, `list_notices`, `read_notice_count` and `create_notices` on `self.budget_repository` with the pinned forms, importing `BudgetRecord` from `erp_devops.storage.spend.internals.enums`. `BudgetService.list_notices(page, size)` keeps its name and signature. Acceptance criterion 6: the OpenAPI document stays unchanged.\n\nInterface (the tests and the code meet on it): BudgetService (erp_devops/service/spend/budget.py) keeps its class, methods and signatures. Only its calls to BudgetRepository change.\nEnum: from erp_devops.storage.spend.internals.enums import BudgetRecord (NOTICE, NOTICE_COUNT, REQUEST_NOTICE).\nFormer call -> new call:\n- create_notice(n) and create_notices(ns) -> create(n) and create(ns)\n- read_notice((request, kind, threshold_pct, amount_eur)) -> read(record=BudgetRecord.NOTICE, request=request, kind=kind, threshold_pct=threshold_pct, amount_eur=amount_eur)\n- list_notices((offset, limit)) -> list(record=BudgetRecord.NOTICE, offset=offset, limit=limit)\n- read_notice_count() -> read(record=BudgetRecord.NOTICE_COUNT)\n- list_request_notices(request) -> list(record=BudgetRecord.REQUEST_NOTICE, request=request)",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/spend/budget backend/devops/tests/api/v1/spend -n 2` passes, and `uv run mypy backend/devops/src` reports no error in this file.",
    "interface": "BudgetService (erp_devops/service/spend/budget.py) keeps its class, methods and signatures. Only its calls to BudgetRepository change.\nEnum: from erp_devops.storage.spend.internals.enums import BudgetRecord (NOTICE, NOTICE_COUNT, REQUEST_NOTICE).\nFormer call -> new call:\n- create_notice(n) and create_notices(ns) -> create(n) and create(ns)\n- read_notice((request, kind, threshold_pct, amount_eur)) -> read(record=BudgetRecord.NOTICE, request=request, kind=kind, threshold_pct=threshold_pct, amount_eur=amount_eur)\n- list_notices((offset, limit)) -> list(record=BudgetRecord.NOTICE, offset=offset, limit=limit)\n- read_notice_count() -> read(record=BudgetRecord.NOTICE_COUNT)\n- list_request_notices(request) -> list(record=BudgetRecord.REQUEST_NOTICE, request=request)",
    "wave": 4
  },
  {
    "id": "K45",
    "title": "AGENT.md and the architecture pages state the five operations and their options",
    "agent": "doc-writer",
    "depends_on": [
      "K01",
      "K02",
      "K03",
      "K23",
      "K24",
      "K25",
      "K26",
      "K36",
      "K37",
      "K38",
      "K39",
      "K40",
      "K41",
      "K42",
      "K43",
      "K44"
    ],
    "files": [
      "AGENT.md",
      "docs/technical/architecture/service-and-repository-layers.md",
      "docs/technical/architecture/conventions.md",
      "docs/technical/architecture/repository-layout.md",
      "docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md"
    ],
    "brief": "D602 (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md, Consequences) says AGENT.md, the service and repository layers page and the conventions page are updated by T1.76 with the code. It also revises D581 (docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md) and completes D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md).\n\n1. `AGENT.md`, Layout and 'One service and one repository per entity': a repository's public methods are only `create`, `read`, `update`, `delete` and `list`. Its other records are typed options (`TypedDict` in `internals/<entity>/<operation>.py`, `record` enum in `internals/enums.py`, one `@overload` per kind of result). `internals/` is private to its folder, but for `enums.py`. Each overload stub has its own docstring (what that overload does, its `Args:` and `Returns:`), judged by the docstring completeness rule, and no log (the person's plan change of 2026-12-12; D602's Consequences say so).\n2. `docs/technical/architecture/service-and-repository-layers.md`: replace the paragraph on the other records as named methods with the options of the five operations, with D602's example and the bases' `RepositoryOptions`.\n3. `docs/technical/architecture/conventions.md`: add the four tests of `tests/conventions/repository_options/`, the overload exclusion of the log test, and the docstring completeness rule, which judges each overload stub and reports one without a docstring (ruff's `D418` is off in `pyproject.toml`). `AGENT.md`, 'Docstrings and comments', already states that rule: keep it.\n4. `docs/technical/architecture/repository-layout.md`: name the five operations of the bases, the `internals/` layout and D602.\n\nWrite in plain British English with no em dashes. State nothing D602 does not state. Read the code as delivered for the exact names.",
    "done_when": "`AGENT.md` and the three pages name D602, the five operations, the `internals/` layout and the four conventions tests, matching the code. `python3 .claude/scripts/docs/readmes.py check` and the docs link checks of `tests/` pass.",
    "interface": "",
    "wave": 5
  },
  {
    "id": "K46",
    "title": "The devops README and graph show the repositories' options",
    "agent": "doc-writer",
    "depends_on": [
      "K23",
      "K25",
      "K27",
      "K28",
      "K29",
      "K30",
      "K31",
      "K32",
      "K33",
      "K34",
      "K35",
      "K40",
      "K41",
      "K42",
      "K43",
      "K44"
    ],
    "files": [
      "backend/devops/README.md",
      "backend/devops/.graphify/graph.svg",
      "backend/devops/.graphify/GRAPH_REPORT.md"
    ],
    "brief": "TKT-29 (docs/harness/rules/tkt-29.md): the ticket changed the code of `backend/devops/`, so update its README with the `readme` skill (`.claude/skills/readme/`). The README must say that each repository has the five operations of D602 (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md), with its typed options and its `internals/` folders, and that the services keep their named commands (D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md). Update its Mermaid diagram if the storage layer is drawn.\n\nRedraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/devops`. The container READMEs (`backend/`) belong to no task.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/devops` prints nothing.",
    "interface": "",
    "wave": 5
  },
  {
    "id": "K47",
    "title": "READMEs and graphs of entities, metering, country-rules and platform",
    "agent": "doc-writer",
    "depends_on": [
      "K24",
      "K26",
      "K36",
      "K37",
      "K38",
      "K39"
    ],
    "files": [
      "backend/shared/entities/README.md",
      "backend/shared/entities/.graphify/graph.svg",
      "backend/shared/entities/.graphify/GRAPH_REPORT.md",
      "backend/shared/metering/README.md",
      "backend/shared/metering/.graphify/graph.svg",
      "backend/shared/metering/.graphify/GRAPH_REPORT.md",
      "backend/shared/country-rules/README.md",
      "backend/shared/country-rules/.graphify/graph.svg",
      "backend/shared/country-rules/.graphify/GRAPH_REPORT.md",
      "backend/platform/README.md",
      "backend/platform/.graphify/graph.svg",
      "backend/platform/.graphify/GRAPH_REPORT.md"
    ],
    "brief": "TKT-29 (docs/harness/rules/tkt-29.md): update the README of each folder whose code this ticket changed, with the `readme` skill.\n- `backend/shared/entities`: the bases take `**kwargs: Unpack[RepositoryOptions]`.\n- `backend/shared/metering`: `MeteringServerRepository` is on the `erp_entities` base, and `check_budget`, `reserve`, `settle` and `release` became `read`, `create`, `update` and `delete`.\n- `backend/shared/country-rules`: `CountryPackRepository.get` became async `read`, and `CountryRules.value` is async.\n- `backend/platform`: its repositories follow their base.\n\nAll of this is from D602 (docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md). Redraw each graph with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>`. The container READMEs (`backend/`, `backend/shared/`) belong to no task.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/shared/entities`, `--folder backend/shared/metering`, `--folder backend/shared/country-rules` and `--folder backend/platform` each print nothing.",
    "interface": "",
    "wave": 5
  }
]
```

</details>
