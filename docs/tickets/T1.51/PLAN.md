# T1.51: Every public method and endpoint takes and returns models, never JSON dictionaries, plan

**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [D590](../../specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md)
- [D588](../../specs/06-decisions/technical/d588-erp-models-grouped-by-entity.md)
- [the conventions page](../../technical/architecture/conventions.md)
- [📜 D587](../../specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md)
- [📜 D577](../../specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md)
- [📜 D585](../../specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md)
- [🏗️ Repository layout](../../technical/architecture/repository-layout.md)
<!-- /ticket:specs -->

## Summary

T1.51 applies D590 in 21 tasks. Wave 1 has 8 test-writers: the conventions scanner, the free-form RootModels, the request-body models, the devops endpoints' 422 and OpenAPI behaviour, the devops protocol classes, the devops repositories, the platform contract, and erp_config. Wave 2 builds the scanner (K09), the 7 free-form RootModels (K10), and the 5 body models with DevOpsAgentRun's schema mode and the "spend" request domain (K11). Wave 3 converts the 14 devops endpoints and RunProblemHandler and regenerates openapi-before.json (K12). It also converts the devops repositories and LogService (K14), platform's ContractRepository and ContractService.check (K15), and erp_config's EnvironmentOverrides.apply (K16). K13 then converts the MCP servers, A2aAgent.card and ToolRunner.input_schema. The last wave updates AGENT.md and the conventions page (K17) and the READMEs and graphs of devops, platform, erp_config and models (K18 to K21). No task touches a file of T1.36 or backend/models/importers.yaml, and every folder at 5 Python files gets a sub-folder (vulnerability_case/body/, tests/conventions/signatures/).

## Assumptions

- Starts after T1.49 is merged, as the roadmap row states; the site count (36) is recounted on the ticket's own base before planning.
- The roadmap row names no use case, business rule, entity, flow or budget, so none is linked; criteria cite D590.
- Private methods, the harness and the validators of erp_models are not covered (D590).
- Mapping[str, JsonValue] and aliases are covered; Dict[str, str] is not (D590).
- No new erp_models kind for protocol documents: A2A card and tool JSON Schema in schema/responses, MCP tool arguments in schema/requests, OpenAPI document in outputs/contract (D590); owner can name another.
- A2A and MCP endpoints keep the JSON-RPC envelope but card and call_tool are covered (D590).
- Domain folders and names of the new models are fixed by the plan.
- Files verified by reading only; check_ticket.py and spec_ids.py were not run in this step.
- The A2A agent card is a named RootModel like the other protocol documents, because its shape belongs to the A2A protocol and not to the service. D590 lists it only under placement.
- `tests/conventions/helpers.py` allows no `assistant` domain under `schema/responses`, so the A2A card and the tool JSON Schema go in `schema/responses/agent/` (`card.py`, `input_schema.py`), the agent domain they serve. The MCP tool arguments go in `schema/requests/assistant/tool_arguments.py` (`McpToolArguments`).
- The raw configuration is `configuration/raw.py` (`RawConfiguration`), because `erp_config` shares it across services. The logging configuration is `configuration/platform/logger.py` (`LoggerConfiguration`), beside the devops platform configuration. The OpenAPI document is `outputs/contract/document.py` (`OpenApiDocument`), and a company's live data is `records/copy/company/source.py` (`CompanySource`).
- `spend` is added to the `schema/requests` domain areas of `tests/conventions/helpers.py`, mirroring the service domains (D582), so that `BudgetSetting` can sit in `schema/requests/spend/budget/setting.py`.
- The three vulnerability-case bodies get their own models without `changed_by`, which comes from the role header, in a `body/` sub-folder, since `schema/requests/github/vulnerability_case/` holds 4 of 5 files. Each rule is written once: the body models hold the fields and validators, and the existing `VulnerabilityCaseCreation`, `VulnerabilityCaseChange` and `VulnerabilityCaseFix` subclass them, adding only `changed_by`; their former field exceptions are removed (the person's choice, 2026-12-10).
- Under a RootModel, `test_rejects_unknown_keys` refuses a mapping with a non-string key. Every free-form RootModel defaults to an empty mapping and turns None into it.
- The signature rule leaves out a `RootModel[Dict[str, JsonValue]]` base, because D590 says the root of a RootModel holds the free-form document. It also leaves out the `field_validator` and `model_validator` of the models.
- A refused body names its fields on every route, never the values sent: there is no route list, and `UNNAMED_BODIES` is removed. The customer, budget, rights and vulnerability-case bodies now name their fields too, where they named none before (the person's choice, 2026-12-10).
- A refused vote now names its body key `request_id` where the hand-written check named `request`. No test pins the old name, and the problem's status and code stay.
- A refused `POST /v1/agent-rights` body is now answered with the 422 problem `DEVOPS-REQUEST-01` in `application/problem+json`, where it used to be FastAPI's `{"detail": ...}` with the same 422 status, as the ticket's criterion 4 asks.
- `DevOpsAgentRun` gets `json_schema_mode_override="serialization"`. Its Decimal field would otherwise split its component into `-Input` and `-Output` once it is also a request body, which would change its response schema against criterion 7.
- `BudgetSetting` refuses a float, as the endpoint's hand-written check does today.
- `backend/models/importers.yaml` and the container READMEs (`backend/README.md`, `backend/shared/README.md`) belong to no task, because `ticket_tree.py integrate` redraws them (TKT-16, TKT-29). T1.36's pages `docs/technical/delivery/ci-cd-and-stages.md` and `docs/technical/operations/devops.md` are not touched.
- Platform's endpoints take no dictionary body, so `backend/platform/openapi.json` does not change. Only `backend/devops/tests/api/openapi-before.json` is regenerated.

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K06](#k06), [K07](#k07), [K08](#k08) | 8 of 8 |
| 2 | [K09](#k09), [K10](#k10), [K11](#k11) | 3 of 3 |
| 3 | [K12](#k12), [K14](#k14), [K15](#k15), [K16](#k16), [K21](#k21) | 5 of 5 |
| 4 | [K13](#k13), [K19](#k19), [K20](#k20) | 3 of 3 |
| 5 | [K17](#k17), [K18](#k18) | 2 of 2 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Tests of the D590 signature scanner (tests/conventions/signatures/) | 🧪 test-writer | none | [K09](#k09) |
| 1 | [K02](#k02) Tests of the free-form RootModels of erp_models | 🧪 test-writer | none | [K10](#k10) |
| 1 | [K03](#k03) Tests of the request-body models and of DevOpsAgentRun's schema mode | 🧪 test-writer | none | [K11](#k11) |
| 1 | [K04](#k04) API tests: typed request bodies, 422 problems and the OpenAPI request schemas of devops | 🧪 test-writer | none | [K12](#k12) |
| 1 | [K05](#k05) Tests of the devops protocol classes: MCP call_tool, A2A card, tool input schema | 🧪 test-writer | none | [K13](#k13) |
| 1 | [K06](#k06) Tests of the devops repositories on RawConfiguration and CompanySource | 🧪 test-writer | none | [K14](#k14) |
| 1 | [K07](#k07) Tests of platform's ContractRepository and ContractService.check on OpenApiDocument | 🧪 test-writer | none | [K15](#k15) |
| 1 | [K08](#k08) Tests of erp_config's EnvironmentOverrides.apply on RawConfiguration | 🧪 test-writer | none | [K16](#k16) |
| 2 | [K09](#k09) Implement SignatureScanner (tests/conventions/signatures/) | 🐍 implementer | [K01](#k01) | [K17](#k17) |
| 2 | [K10](#k10) Create the seven free-form RootModels of erp_models | 🐍 implementer | [K02](#k02) | [K14](#k14), [K15](#k15), [K16](#k16), [K21](#k21), [K13](#k13) |
| 2 | [K11](#k11) Create the request-body models, DevOpsAgentRun's schema mode and the spend request domain | 🐍 implementer | [K03](#k03) | [K12](#k12), [K21](#k21) |
| 3 | [K12](#k12) Type the 14 request bodies of devops, name the fields of a refused body, regenerate the OpenAPI snapshot | 🐍 implementer | [K04](#k04), [K11](#k11) | [K13](#k13), [K17](#k17), [K18](#k18) |
| 3 | [K14](#k14) Convert devops's ConfigurationRepository, CompanySourceRepository and LogService to models | 🐍 implementer | [K06](#k06), [K10](#k10) | [K17](#k17), [K18](#k18) |
| 3 | [K15](#k15) Convert platform's ContractRepository and ContractService.check to OpenApiDocument | 🐍 implementer | [K07](#k07), [K10](#k10) | [K19](#k19), [K17](#k17) |
| 3 | [K16](#k16) Convert erp_config's EnvironmentOverrides.apply to RawConfiguration | 🐍 implementer | [K08](#k08), [K10](#k10) | [K20](#k20), [K17](#k17) |
| 3 | [K21](#k21) README and graph of backend/models | 📝 doc-writer | [K10](#k10), [K11](#k11) | none |
| 4 | [K13](#k13) Convert the MCP servers, A2aAgent.card and ToolRunner.input_schema to models | 🐍 implementer | [K05](#k05), [K10](#k10), [K12](#k12) | [K17](#k17), [K18](#k18) |
| 4 | [K19](#k19) README and graph of backend/platform | 📝 doc-writer | [K15](#k15) | none |
| 4 | [K20](#k20) README and graph of backend/shared/config | 📝 doc-writer | [K16](#k16) | none |
| 5 | [K17](#k17) AGENT.md (Typing, Pydantic models) and the conventions page for D590 | 📝 doc-writer | [K09](#k09), [K12](#k12), [K13](#k13), [K14](#k14), [K15](#k15), [K16](#k16) | none |
| 5 | [K18](#k18) README and graph of backend/devops | 📝 doc-writer | [K12](#k12), [K13](#k13), [K14](#k14) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Tests of the D590 signature scanner (tests/conventions/signatures/)"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Tests of the free-form RootModels of erp_models"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Tests of the request-body models and of DevOpsAgentRun's schema mode"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>API tests: typed request bodies, 422 problems and the OpenAPI request schemas of devops"]:::test_writer
    K05["K05 · 🧪 test-writer<br/>Tests of the devops protocol classes: MCP call_tool, A2A card, tool input schema"]:::test_writer
    K06["K06 · 🧪 test-writer<br/>Tests of the devops repositories on RawConfiguration and CompanySource"]:::test_writer
    K07["K07 · 🧪 test-writer<br/>Tests of platform's ContractRepository and ContractService.check on OpenApiDocument"]:::test_writer
    K08["K08 · 🧪 test-writer<br/>Tests of erp_config's EnvironmentOverrides.apply on RawConfiguration"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K09["K09 · 🐍 implementer<br/>Implement SignatureScanner (tests/conventions/signatures/)"]:::implementer
    K10["K10 · 🐍 implementer<br/>Create the seven free-form RootModels of erp_models"]:::implementer
    K11["K11 · 🐍 implementer<br/>Create the request-body models, DevOpsAgentRun's schema mode and the spend request domain"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K12["K12 · 🐍 implementer<br/>Type the 14 request bodies of devops, name the fields of a refused body, regenerate the OpenAPI snapshot"]:::implementer
    K14["K14 · 🐍 implementer<br/>Convert devops's ConfigurationRepository, CompanySourceRepository and LogService to models"]:::implementer
    K15["K15 · 🐍 implementer<br/>Convert platform's ContractRepository and ContractService.check to OpenApiDocument"]:::implementer
    K16["K16 · 🐍 implementer<br/>Convert erp_config's EnvironmentOverrides.apply to RawConfiguration"]:::implementer
    K21["K21 · 📝 doc-writer<br/>README and graph of backend/models"]:::doc_writer
  end
  subgraph W4["Wave 4"]
    direction TB
    K13["K13 · 🐍 implementer<br/>Convert the MCP servers, A2aAgent.card and ToolRunner.input_schema to models"]:::implementer
    K19["K19 · 📝 doc-writer<br/>README and graph of backend/platform"]:::doc_writer
    K20["K20 · 📝 doc-writer<br/>README and graph of backend/shared/config"]:::doc_writer
  end
  subgraph W5["Wave 5"]
    direction TB
    K17["K17 · 📝 doc-writer<br/>AGENT.md (Typing, Pydantic models) and the conventions page for D590"]:::doc_writer
    K18["K18 · 📝 doc-writer<br/>README and graph of backend/devops"]:::doc_writer
  end
  K01 --> K09
  K02 --> K10
  K03 --> K11
  K04 --> K12
  K11 --> K12
  K06 --> K14
  K10 --> K14
  K07 --> K15
  K10 --> K15
  K08 --> K16
  K10 --> K16
  K10 --> K21
  K11 --> K21
  K05 --> K13
  K10 --> K13
  K12 --> K13
  K15 --> K19
  K16 --> K20
  K09 --> K17
  K12 --> K17
  K13 --> K17
  K14 --> K17
  K15 --> K17
  K16 --> K17
  K12 --> K18
  K13 --> K18
  K14 --> K18
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Tests of the D590 signature scanner (tests/conventions/signatures/)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K09](#k09) |

**Files** (only this task may change them in its wave):

- `tests/conventions/signatures/test_signature_scanner.py`
- `tests/conventions/signatures/test_signatures.py`

**Done when:** `uv run pytest tests/conventions/signatures --collect-only -q` collects every test with no import error. Once K09 has run, `uv run pytest tests/conventions/signatures/test_signature_scanner.py -n 2` passes.

**Brief:**

Write the tests of the new convention rule of D590 (docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md), which completes D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md) and extends D587 (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md). The rule is listed on docs/technical/architecture/conventions.md. `tests/conventions/` already holds 5 Python files, so the rule gets its own sub-folder, `tests/conventions/signatures/`, like `tests/conventions/responses/`. Read `tests/conventions/responses/test_response_scanner.py` and `test_responses.py` and copy their shape: a `write(root, files)` helper that builds a fixture tree under `tmp_path` with `pyproject.toml` and `backend/demo/Dockerfile`, and the source files under `backend/demo/src/erp_demo/`.

1. `test_signature_scanner.py`, class `TestSignatureScanner`. Give each breach its own fixture, and assert that the offender list of the right rule contains the expected name:
   - A public method that takes `Dict[str, JsonValue]`, one that returns it, one with `Optional[Dict[str, JsonValue]]`, one with `List[...]`, one with `Union[...]`, one with `Mapping[str, JsonValue]`, one with a string annotation, and one with a module-level alias `JsonObject = Dict[str, JsonValue]`. Each is reported by `methods_with_json_dictionaries`.
   - A FastAPI endpoint, a module-level `async def` decorated with `@router.post(...)`, whose body is `Annotated[Dict[str, JsonValue], Body()]`, and one that returns the dictionary. Both are reported by `endpoints_with_json_dictionaries`.
   - A class `class R(BaseRepository[Dict[str, JsonValue], str, NoPayload, NoPayload, NoPayload])`, reported by `bases_with_json_dictionaries`.
   - Clean cases that report nothing: a private method `_build` with the dictionary, a `@field_validator` and a `@model_validator` that take it, a `class Doc(RootModel[Dict[str, JsonValue]])` base, a method named in the `forced` allow-list passed to the constructor, a `Dict[str, str]` parameter, and a file that cannot be parsed. A file under `tests/` is not scanned.
   - Each list is sorted.
2. `test_signatures.py`, class `TestSignatures`. On the repository root, each of the three lists is `[]`. Use `FORCED_ANNOTATIONS` as the only allow-list, which is the constructor's default. This test passes only once K12 to K16 have converted the sites, and that is expected.

The tests must import and load before their hand-off (TKT-4). Use no docstrings, no banners and no import comments, and name each test as a sentence (AGENT.md, Tests).

Interface (the tests and the code meet on it): Module `tests/conventions/signatures/signature_scanner.py`. Class `SignatureScanner`, with no base class: the D590 rules read from a tree. It never raises, and it skips a file that cannot be read or parsed.
- `JSON_DICTIONARY_NAMES: ClassVar[FrozenSet[str]] = frozenset({"Dict", "dict", "Mapping"})`
- `ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset({"get", "post", "put", "patch", "delete", "head", "options", "api_route"})`
- `VALIDATOR_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({"field_validator", "model_validator"})`
- `FREE_FORM_BASES: ClassVar[FrozenSet[str]] = frozenset({"RootModel"})`
- `def __init__(self, root: Path, forced: Optional[FrozenSet[str]] = None) -> None`. `forced` defaults to `FORCED_ANNOTATIONS` of `tests/conventions/helpers.py`. Attributes `root` and `forced`.
- `def methods_with_json_dictionaries(self) -> List[str]`
- `def endpoints_with_json_dictionaries(self) -> List[str]`
- `def bases_with_json_dictionaries(self) -> List[str]`

Scope: the `src/` folders of `source_folders(root)` from `tests/conventions/helpers.py` under `backend/`, `plugins/` and `sdk/`, never `tests/`.

Each list holds the offenders, sorted, each as `"<posix path relative to root>:<line> <name>"`. The name is `Class.method` for a method, the function name for an endpoint, and the class name for a base.

An annotation is a JSON dictionary when `Dict`, `dict` or `Mapping` (bare or as `typing.X`) is subscripted with `[str, JsonValue]` anywhere inside it: alone, or within `Optional`, `List`, `Union`, `Annotated`, `Sequence` or any other subscript, a string annotation included. A name that a module-level alias of the same file binds to such an annotation also counts (`X = Dict[str, JsonValue]` or `X: TypeAlias = ...`).

- **Methods.** Every parameter and the return annotation of the methods of a class whose name does not start with `_`. A method decorated with `field_validator` or `model_validator`, or whose name is in `forced`, is skipped.
- **Endpoints.** The parameters and return annotation of a module-level `def` or `async def` decorated with `@<x>.<route method>(...)`.
- **Bases.** A base of a class subscripted with a JSON dictionary anywhere in its arguments, unless the base's name is in `FREE_FORM_BASES`.

Repository test: `SignatureScanner(<repository root>)`, whose three lists are `[]`.

### <a id="k02"></a>K02: Tests of the free-form RootModels of erp_models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K10](#k10) |

**Files** (only this task may change them in its wave):

- `backend/models/tests/configuration/test_raw.py`
- `backend/models/tests/configuration/platform/test_logger.py`
- `backend/models/tests/outputs/contract/test_document.py`
- `backend/models/tests/records/copy/company/test_source.py`
- `backend/models/tests/schema/requests/assistant/test_tool_arguments.py`
- `backend/models/tests/schema/responses/agent/test_card.py`
- `backend/models/tests/schema/responses/agent/test_input_schema.py`

**Done when:** `uv run --package erp-models pytest backend/models/tests --collect-only -q` collects the seven files. Once K10 has run, `uv run --package erp-models pytest backend/models/tests/configuration backend/models/tests/outputs/contract backend/models/tests/records/copy/company backend/models/tests/schema/requests/assistant backend/models/tests/schema/responses/agent -n 2` passes.

**Brief:**

D590 (docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md) makes each free-form JSON document a named `RootModel`, placed in the tree of D588 (docs/specs/06-decisions/technical/d588-erp-models-grouped-by-entity.md) and the kinds of docs/technical/architecture/repository-layout.md. Write one test file per model, mirroring its source path, each with one `Test<Model>` class holding the six tests of AGENT.md (Tests): `test_defaults`, `test_full_valid_construction`, `test_none_becomes_the_default`, `test_rejects_bad_values`, `test_rejects_unknown_keys` and `test_round_trip`. For a RootModel they mean the following:
- `test_defaults`: `Model().root == {}`.
- `test_full_valid_construction`: a nested document such as `{"a": 1, "b": {"c": [1, "x", None, True]}}` is kept as given.
- `test_none_becomes_the_default`: `Model(None).root == {}`.
- `test_rejects_bad_values`: parametrised on `[]`, `"text"`, `3`, `True`, each raising `SE<Model>InvalidRoot` through `pytest.raises`.
- `test_rejects_unknown_keys`: a mapping with a non-string key (`{1: "x"}`) raises `SE<Model>InvalidRoot`.
- `test_round_trip`: `model_validate(model.model_dump())` and `model_validate_json(model.model_dump_json())` give an equal model.

Also assert that each model is frozen. Import the exceptions from their package. Use no docstrings and no import comments. Read an existing test such as `backend/models/tests/schema/requests/assistant/test_tool_call.py` for the style. The tests must load before their hand-off (TKT-4).

Interface (the tests and the code meet on it): Every model below has the same shape:
- `class <Name>(RootModel[Dict[str, JsonValue]])` (pydantic), with `model_config = ConfigDict(frozen=True)`.
- `root: Dict[str, JsonValue] = Field(default_factory=dict, description=...)`.
- One `@field_validator("root", mode="before") def validate_root(cls, value: JsonValue) -> JsonValue`. It turns `None` into `{}`, returns a dict whose keys are all `str` unchanged, and raises `SE<Name>InvalidRoot` for anything else: a list, a str, a number, a bool, or a dict with a non-str key.
- Its exceptions file holds `SEInvalid<Name>Exception(Exception)` first, then `SE<Name>InvalidRoot(SEInvalid<Name>Exception)`. Both are re-exported by the `exceptions` package's `__init__.py` in a sorted `__all__`.

The models:
1. `erp_models.configuration.raw.RawConfiguration`: the raw configuration before validation. Exceptions from `erp_models.configuration.exceptions` (file `raw_configuration_exceptions.py`): `SEInvalidRawConfigurationException`, `SERawConfigurationInvalidRoot`.
2. `erp_models.configuration.platform.logger.LoggerConfiguration`: the logging configuration (`conf/logger.yaml`). Exceptions from `erp_models.configuration.platform.exceptions` (file `logger_configuration_exceptions.py`): `SEInvalidLoggerConfigurationException`, `SELoggerConfigurationInvalidRoot`.
3. `erp_models.outputs.contract.document.OpenApiDocument`: an OpenAPI document. Exceptions from `erp_models.outputs.contract.exceptions` (file `open_api_document_exceptions.py`): `SEInvalidOpenApiDocumentException`, `SEOpenApiDocumentInvalidRoot`.
4. `erp_models.records.copy.company.source.CompanySource`: a company's live data, as `CompanySourceRepository` reads it. Exceptions from `erp_models.records.copy.company.exceptions` (file `company_source_exceptions.py`): `SEInvalidCompanySourceException`, `SECompanySourceInvalidRoot`.
5. `erp_models.schema.requests.assistant.tool_arguments.McpToolArguments`: the arguments of one MCP tool call. Exceptions from `erp_models.schema.requests.assistant.exceptions` (file `mcp_tool_arguments_exceptions.py`): `SEInvalidMcpToolArgumentsException`, `SEMcpToolArgumentsInvalidRoot`.
6. `erp_models.schema.responses.agent.card.A2aAgentCard`: the A2A agent card. Exceptions from the new package `erp_models.schema.responses.agent.exceptions` (file `a2a_agent_card_exceptions.py`): `SEInvalidA2aAgentCardException`, `SEA2aAgentCardInvalidRoot`.
7. `erp_models.schema.responses.agent.input_schema.ToolInputSchema`: the JSON Schema of a tool's arguments. Exceptions from `erp_models.schema.responses.agent.exceptions` (file `tool_input_schema_exceptions.py`): `SEInvalidToolInputSchemaException`, `SEToolInputSchemaInvalidRoot`.

### <a id="k03"></a>K03: Tests of the request-body models and of DevOpsAgentRun's schema mode

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K11](#k11) |

**Files** (only this task may change them in its wave):

- `backend/models/tests/schema/requests/github/vulnerability_case/body/test_creation.py`
- `backend/models/tests/schema/requests/github/vulnerability_case/body/test_change.py`
- `backend/models/tests/schema/requests/github/vulnerability_case/body/test_fix.py`
- `backend/models/tests/schema/requests/request/vote/test_ballot.py`
- `backend/models/tests/schema/requests/spend/budget/test_setting.py`
- `backend/models/tests/records/agent/devops_agent/run/test_run.py`
- `backend/models/tests/schema/requests/github/vulnerability_case/test_creation.py`
- `backend/models/tests/schema/requests/github/vulnerability_case/test_change.py`
- `backend/models/tests/schema/requests/github/vulnerability_case/test_fix.py`

**Done when:** The six files are collected with no import error by `uv run --package erp-models pytest backend/models/tests --collect-only -q`. Once K11 has run, `uv run --package erp-models pytest backend/models/tests/schema/requests backend/models/tests/records/agent -n 2` passes.

**Brief:**

Under D590 (docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md), each endpoint takes its body as a model, and the checks it made by hand move into that model's validators. Five bodies need a new model in `schema/requests/<domain>/` (D588, docs/specs/06-decisions/technical/d588-erp-models-grouped-by-entity.md).

Write one `Test<Model>` per model, each with the six tests of AGENT.md (Tests). For a model without a default, follow the existing tests of such models, for example `backend/models/tests/schema/requests/copy/` and `backend/models/tests/schema/requests/github/vulnerability_case/test_creation.py`.

`backend/models/tests/schema/requests/github/vulnerability_case` already holds 4 of 5 files, so the three body tests go in its `body/` sub-folder. Cover these cases:
- **The vulnerability-case bodies** refuse a `changed_by` key and any unknown key with a pydantic `ValidationError`. They hold the field rules that `VulnerabilityCaseCreation`, `VulnerabilityCaseChange` and `VulnerabilityCaseFix` hold today, each raising the body's field exception.
- **The existing `test_creation.py`, `test_change.py` and `test_fix.py`** of `backend/models/tests/schema/requests/github/vulnerability_case`: update them to the subclasses. A bad field now raises the body's field exception (for example `SEVulnerabilityCaseCreationBodyInvalidAdvisory`), a bad `changed_by` still raises `SEVulnerabilityCaseCreationInvalidChangedBy`, and add a test that each model is a subclass of its body model and that `SEInvalidVulnerabilityCaseCreationException` is a subclass of `SEInvalidVulnerabilityCaseCreationBodyException` (same for Change and Fix). Keep the six tests of each class.
- **`VoteBallot`** refuses `True`, `"41"`, `0`, `-1` and `None` for `request_id` with `SEVoteBallotInvalidRequestId`, and an extra key with `ValidationError`.
- **`BudgetSetting`** accepts `12`, `"12.50"` and `" 7 "`, giving a `Decimal`. It refuses `True`, `1.5` (a float), `"abc"`, `None` and a list with `SEBudgetSettingInvalidAmountEur`, and an extra key with `ValidationError`.

In the existing `backend/models/tests/records/agent/devops_agent/run/test_run.py`, add a test that `DevOpsAgentRun.model_json_schema(mode="validation") == DevOpsAgentRun.model_json_schema(mode="serialization")`. This keeps its OpenAPI component named `DevOpsAgentRun` once it is also a request body. Keep the other tests of that file unchanged.

Import the exceptions from their packages. The tests must load before their hand-off (TKT-4).

Interface (the tests and the code meet on it): Each body model is `pydantic.BaseModel` with `model_config = ConfigDict(extra="forbid", validate_default=True, frozen=True)`. Every field has `Field(description=...)` and a `@field_validator(<field>, mode="before") def validate_<field>(cls, value: JsonValue) -> JsonValue` that raises the field's exception. Each exceptions file holds `SEInvalid<Model>Exception(Exception)` first, then the field exceptions sorted by name, all re-exported by its `exceptions` package in a sorted `__all__`.

1. `erp_models.schema.requests.github.vulnerability_case.body.creation.VulnerabilityCaseCreationBody`. Fields: `advisory: str` (a non-empty text, stripped), `severity: VulnerabilitySeverity` (from `erp_models.records.github.vulnerability_case.enums`, given as one of its values), `exploited: bool = False` (None becomes False, a non-bool is refused). No `changed_by`. Exceptions from `erp_models.schema.requests.github.vulnerability_case.body.exceptions` (file `vulnerability_case_creation_body_exceptions.py`): `SEInvalidVulnerabilityCaseCreationBodyException`, `SEVulnerabilityCaseCreationBodyInvalidAdvisory`, `SEVulnerabilityCaseCreationBodyInvalidExploited`, `SEVulnerabilityCaseCreationBodyInvalidSeverity`.
2. `erp_models.schema.requests.github.vulnerability_case.body.change.VulnerabilityCaseChangeBody`. Fields: `severity: Optional[VulnerabilitySeverity] = None` and `exploited: Optional[bool] = None`, with today's rules of `VulnerabilityCaseChange`. No `changed_by`. Exceptions (file `vulnerability_case_change_body_exceptions.py`): `SEInvalidVulnerabilityCaseChangeBodyException`, `SEVulnerabilityCaseChangeBodyInvalidExploited`, `SEVulnerabilityCaseChangeBodyInvalidSeverity`.
3. `erp_models.schema.requests.github.vulnerability_case.body.fix.VulnerabilityCaseFixBody`. Fields: `release: str` (matching `RELEASE_PATTERN: ClassVar[str] = r"^\d+\.\d+\.\d+$"`), `released_at: datetime` and `failing_test: str` (a non-empty text), with today's rules of `VulnerabilityCaseFix`. No `changed_by`. Exceptions (file `vulnerability_case_fix_body_exceptions.py`): `SEInvalidVulnerabilityCaseFixBodyException`, `SEVulnerabilityCaseFixBodyInvalidFailingTest`, `SEVulnerabilityCaseFixBodyInvalidRelease`, `SEVulnerabilityCaseFixBodyInvalidReleasedAt`.
   **No rule is written twice (the person's request, 2026-12-10).** Each field and its validator exists once, in the body model. The existing `VulnerabilityCaseCreation`, `VulnerabilityCaseChange` and `VulnerabilityCaseFix` (same modules as today) subclass their body model and add only `changed_by: str` with its `validate_changed_by`, keeping `extra="forbid"`, `validate_default=True` and `frozen=True`. Their exceptions files keep only the base and the `changed_by` exception: `SEInvalidVulnerabilityCaseCreationException(SEInvalidVulnerabilityCaseCreationBodyException)` and `SEVulnerabilityCaseCreationInvalidChangedBy`, and the same for `Change` and `Fix`. The former field exceptions of the three models (`SEVulnerabilityCaseCreationInvalidAdvisory`, `...InvalidSeverity`, `...InvalidExploited`, `SEVulnerabilityCaseChangeInvalidSeverity`, `...InvalidExploited`, `SEVulnerabilityCaseFixInvalidRelease`, `...InvalidReleasedAt`, `...InvalidFailingTest`) are removed: a bad field of `VulnerabilityCaseCreation` raises the body's field exception, which its base still catches through `SEInvalidVulnerabilityCaseCreationBodyException`.
4. `erp_models.schema.requests.request.vote.ballot.VoteBallot`. `REQUEST_ID_MIN: ClassVar[int] = 1`. Field `request_id: int`: a bool, a non-int (a str included) and a value below `REQUEST_ID_MIN` are refused. Exceptions from `erp_models.schema.requests.request.vote.exceptions` (file `vote_ballot_exceptions.py`): `SEInvalidVoteBallotException`, `SEVoteBallotInvalidRequestId`.
5. `erp_models.schema.requests.spend.budget.setting.BudgetSetting`. Field `amount_eur: Decimal`: an int or a str (stripped) parsed with `Decimal`. A bool, a float, None, any other type and an unparsable text are refused. Exceptions from `erp_models.schema.requests.spend.budget.exceptions` (file `budget_setting_exceptions.py`): `SEInvalidBudgetSettingException`, `SEBudgetSettingInvalidAmountEur`.
6. `erp_models.records.agent.devops_agent.run.run.DevOpsAgentRun` keeps every field and validator, and adds `json_schema_mode_override="serialization"` to its `model_config`. Its validation and serialization JSON schemas are then equal.

### <a id="k04"></a>K04: API tests: typed request bodies, 422 problems and the OpenAPI request schemas of devops

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K12](#k12) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/api/test_openapi.py`
- `backend/devops/tests/api/v1/agent/devops_agent/test_rights.py`
- `backend/devops/tests/api/v1/agent/devops_agent/test_run.py`
- `backend/devops/tests/api/v1/copy/test_copy.py`
- `backend/devops/tests/api/v1/github/vulnerability_case/test_create.py`
- `backend/devops/tests/api/v1/request/status/customer/test_rating.py`
- `backend/devops/tests/api/v1/request/status/customer/test_comments.py`
- `backend/devops/tests/api/v1/request/vote/test_votes.py`
- `backend/devops/tests/api/v1/spend/budget/test_budget.py`

**Done when:** `uv run --package erp-devops pytest backend/devops/tests/api --collect-only -q` collects with no error. Once K12 has run, `uv run --package erp-devops pytest backend/devops/tests/api -n 2` passes.

**Brief:**

D590 (docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md) gives each of the 14 endpoints that read their body as a dictionary a typed body. The HTTP contract stays (D585, docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md, and D587, docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md): every path, method, status, problem code, field name, tag, operationId and response schema. Only the request schemas are added. A refused body is still answered 422 with `DEVOPS-REQUEST-01`, in `application/problem+json`, and now names its fields on every route, never the values sent. Extend the existing tests, and add no new file to the folders at 5 of 5. Reuse each file's fixtures and helpers.

1. **`test_openapi.py`.** Add `REQUEST_BODIES`, the 14 operations with their body models, and a test that each operation has `requestBody.content["application/json"].schema` with a `$ref` whose last segment, minus an optional `-Input` suffix, is the model:
   - post `/v1/agent-runs`: `DevOpsAgentRun`
   - post `/v1/agent-runs/reads`: `ReadRequest`
   - post `/v1/agent-rights`: `RightChange`
   - post `/v1/copies`: `RefreshRequest`
   - post `/v1/vulnerability-cases`: `VulnerabilityCaseCreationBody`
   - patch `/v1/vulnerability-cases/{advisory}`: `VulnerabilityCaseChangeBody`
   - post `/v1/vulnerability-cases/{advisory}/confirmation`: `VulnerabilityCaseChangeBody`
   - post `/v1/vulnerability-cases/{advisory}/fix`: `VulnerabilityCaseFixBody`
   - post `/v1/request-statuses/github-events`: `GithubRequestEvent`
   - post `/v1/request-statuses/{request_id}/factory-offer/choice`: `OfferChoosing`
   - post `/v1/request-statuses/{request_id}/comments`: `CommentPosting`
   - put `/v1/request-statuses/{request_id}/rating`: `RatingGiving`
   - post `/v1/request-votes`: `VoteBallot`
   - put `/v1/requests/{request_id}/budget`: `BudgetSetting`

   Add a strict test that the response `$ref` of each `ENDPOINTS` row ends exactly in its model, with no `-Output` suffix. Add a test that no operation's request body is an untyped object (no schema without `$ref`). Keep the existing tests.
2. **Refused bodies and the fields they name.** Assert status 422, `body["code"] == "DEVOPS-REQUEST-01"` and the `application/problem+json` content type, and these fields:
   - `test_run.py`: an unknown key such as `{"unknown": 1}` names `["unknown"]`, and a missing `run_id` names `["run_id"]`.
   - `test_copy.py`: a missing `company_id` names `["company_id"]`.
   - `test_votes.py`: `{}`, `{"request_id": 0}`, `True` and `"forty-one"` each name `["request_id"]`, and an extra key names it.
   - `test_rights.py`: an invalid change is answered with the problem, `DEVOPS-REQUEST-01`, naming the fields at fault.
   - `test_budget.py`: `{"amount_eur": 1.5}` names `["amount_eur"]` and `{"amount_eur": 10, "extra": 1}` names `["extra"]`.
   - `test_rating.py` and `test_comments.py`: a refused customer body names its fields (for example `["rating"]`, `["text"]`) and never quotes what was sent.
   - `test_create.py`: a body with `changed_by` is refused naming `["changed_by"]`.

The tests must load before their hand-off (TKT-4), and pass once K12 has run.

Interface (the tests and the code meet on it): Endpoints of `erp_devops.api.v1`. Each keeps its path, method, decorator, tags, summary, response model and the other parameters listed in T1.49's interface. Only the body parameter changes type:
- `agent.devops_agent.record_run(payload: Annotated[DevOpsAgentRun, Body(description="The record of one agent run.")], service, budgets, logger) -> DevOpsAgentRun`
- `agent.devops_agent.authorise_read(payload: Annotated[ReadRequest, Body(description="The read an agent asks to make.")], response: Response, service, logger) -> AuditEntry`
- `agent.devops_agent.change_right(body: Annotated[RightChange, Body()], service, logger) -> DevOpsAgentRight`
- `copy.copy.refresh(payload: Annotated[RefreshRequest, Body(description="The company and run to copy.")], copies, logger) -> CopySummary`
- `github.vulnerability_case.create_case(request: Request, payload: Annotated[VulnerabilityCaseCreationBody, Body(description="The case to report.")], service, logger) -> VulnerabilityCaseItem`
- `github.vulnerability_case.change(request: Request, advisory: str, payload: Annotated[VulnerabilityCaseChangeBody, Body(description="The severity and the exploitation.")], service, logger) -> VulnerabilityCaseItem`
- `github.vulnerability_case.confirm(request: Request, advisory: str, payload: Annotated[VulnerabilityCaseChangeBody, Body(description="The severity and the exploitation.")], service, logger) -> VulnerabilityCaseItem`
- `github.vulnerability_case.record_fix(request: Request, advisory: str, payload: Annotated[VulnerabilityCaseFixBody, Body(description="The release, its time and the failing test.")], service, logger) -> VulnerabilityCaseItem`
- `request.status.record_event(payload: Annotated[GithubRequestEvent, Body(description="The GitHub event on a request.")], service, logger) -> List[RequestStatus]`
- `request.status.choose_factory_offer(company, request_id, payload: Annotated[OfferChoosing, Body(description="The choice: accepted or declined.")], service, logger) -> FactoryOffer`
- `request.status.add_comment(company, request_id, payload: Annotated[CommentPosting, Body(description="The comment: its text.")], service, logger) -> RequestComment`
- `request.status.rate(company, request_id, payload: Annotated[RatingGiving, Body(description="The rating, from 1 to 5.")], service, logger) -> RequestRating`
- `request.vote.cast(company, payload: Annotated[VoteBallot, Body(description="The vote: the number of the declined request.")], votes, logger) -> RequestVoteReceipt`
- `spend.budget.set_budget(request: Request, request_id, payload: Annotated[BudgetSetting, Body(description="The budget: its amount in euros.")], budgets, logger) -> BudgetVersion`

The vulnerability-case endpoints build `VulnerabilityCaseCreation`, `VulnerabilityCaseChange` and `VulnerabilityCaseFix` from the body and `changed_by` from the role header. `cast` builds `VoteCasting(request=payload.request_id, company=company)`. `set_budget` passes `payload.amount_eur`.

Models:
- `VulnerabilityCaseCreationBody`, `VulnerabilityCaseChangeBody` and `VulnerabilityCaseFixBody`, in `erp_models.schema.requests.github.vulnerability_case.body.{creation,change,fix}`, are the bodies without `changed_by`, with `extra="forbid"`.
- `VoteBallot` (`erp_models.schema.requests.request.vote.ballot`) has `request_id: int >= 1`, and raises `SEVoteBallotInvalidRequestId` under the base `SEInvalidVoteBallotException`.
- `BudgetSetting` (`erp_models.schema.requests.spend.budget.setting`) has `amount_eur: Decimal`, and raises `SEBudgetSettingInvalidAmountEur` under the base `SEInvalidBudgetSettingException`.
- `DevOpsAgentRun` has `json_schema_mode_override="serialization"`, so its component stays `DevOpsAgentRun`.

`erp_devops.api.exception_handlers.run_problem.RunProblemHandler(OperationProblemHandler)` gains:
- No route list: a `RequestValidationError` on any route names the sorted, distinct `str(loc[1])` of its errors whose `loc` starts with `"body"` and has a second item, and never a value that was sent (BR-F25-12). The answer has a `fields` key whenever at least one body field is named (the person's request, 2026-12-10).
- `UNNAMED_BODIES` is removed: a refused customer body (`CommentPosting`, `OfferChoosing`, `RatingGiving`) names its fields too, never their values.
- `FIELD_ERRORS` adds `SEInvalidVoteBallotException`, so a field is named after the class name, as `request_id`.
- `INVALID_REQUESTS` adds `SEInvalidRightChangeException`, `SEInvalidVulnerabilityCaseCreationBodyException`, `SEInvalidVulnerabilityCaseChangeBodyException`, `SEInvalidVulnerabilityCaseFixBodyException` (which also catch the errors of the three subclasses), `SEInvalidBudgetSettingException` and `SEInvalidVoteBallotException`.
- `async def handle_invalid(self, request: Request, error: Exception) -> JSONResponse` keeps its signature, status 422 and code `DEVOPS-REQUEST-01`. The naming of a pydantic `ValidationError` is unchanged, but for `UNNAMED_BODIES`, which is removed.

`backend/devops/tests/api/openapi-before.json` is regenerated, with only request bodies and their schemas added.

### <a id="k05"></a>K05: Tests of the devops protocol classes: MCP call_tool, A2A card, tool input schema

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K13](#k13) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/api/mcp_server/mcp_server_no_tool.py`
- `backend/devops/tests/api/mcp_server/test_mcp_server.py`
- `backend/devops/tests/api/a2a_agent/test_a2a_agent_card.py`
- `backend/devops/tests/api/tool_runner/test_tool_runner_schema.py`

**Done when:** `uv run --package erp-devops pytest backend/devops/tests/api/mcp_server backend/devops/tests/api/a2a_agent backend/devops/tests/api/tool_runner --collect-only -q` collects with no error. Once K13 has run, `uv run --package erp-devops pytest backend/devops/tests/api -n 2` passes.

**Brief:**

D590 (docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md) covers the public methods of the protocol classes. The three `call_tool(name, arguments)` take a `McpToolArguments`, `A2aAgent.card` returns an `A2aAgentCard`, and `ToolRunner.input_schema` returns a `ToolInputSchema`. Each is a RootModel of a free-form document. The A2A and MCP endpoints keep their JSON-RPC envelope, and the answers on the wire do not change.

- `mcp_server_no_tool.py`: change `NoToolServer.call_tool` to the new signature.
- `test_mcp_server.py`: add a test that calls a subclass's `call_tool` with a `McpToolArguments`.
- `test_a2a_agent_card.py`: keep the HTTP tests. Add one that `A2aAgent(runner).card("http://x/a2a/")` returns an `A2aAgentCard` whose `root` has `protocolVersion`, `name`, `url` and one skill per catalogued tool. Build the runner as the folder's helpers or conftest do.
- `test_tool_runner_schema.py`: read the schema through `.root`, assert the return is a `ToolInputSchema`, and keep the existing checks (`properties`, no `#/components/`).

The folders `a2a_agent` and `tool_runner` hold 5 of 5 files, so add no file there. The tests must load before their hand-off (TKT-4).

Interface (the tests and the code meet on it): Free-form models: `class <Name>(RootModel[Dict[str, JsonValue]])`, `model_config = ConfigDict(frozen=True)`, `root: Dict[str, JsonValue] = Field(default_factory=dict, ...)`. The `validate_root` validator turns None into `{}` and raises `SE<Name>InvalidRoot` for a non-mapping or a non-str key.
- `erp_models.schema.requests.assistant.tool_arguments.McpToolArguments` (exceptions in `erp_models.schema.requests.assistant.exceptions`: `SEInvalidMcpToolArgumentsException`, `SEMcpToolArgumentsInvalidRoot`)
- `erp_models.schema.responses.agent.card.A2aAgentCard` (exceptions in `erp_models.schema.responses.agent.exceptions`: `SEInvalidA2aAgentCardException`, `SEA2aAgentCardInvalidRoot`)
- `erp_models.schema.responses.agent.input_schema.ToolInputSchema` (exceptions in `erp_models.schema.responses.agent.exceptions`: `SEInvalidToolInputSchemaException`, `SEToolInputSchemaInvalidRoot`)

Classes:
- `erp_devops.api.mcp_server.mcp_server.McpServer(MountedApp)`: `@abstractmethod async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]`
- `erp_devops.api.assistant_mcp_server.assistant_mcp_server.AssistantMcpServer(McpServer)`: `async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]`. Its `serve` wraps the raw arguments in `McpToolArguments` before the call. The other members are unchanged.
- `erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer(McpServer)`: `async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]`, which passes `arguments.root` on to the MCP SDK. The other members are unchanged.
- `erp_devops.api.a2a_agent.a2a_agent.A2aAgent(MountedApp)`: `def card(self, url: str) -> A2aAgentCard`, with the same keys as today in `root`. `serve_card` answers `card.root` unchanged on the wire.
- `erp_devops.api.tool_runner.tool_runner.ToolRunner`: `def input_schema(self, tool: AssistantTool) -> ToolInputSchema`, with the same schema as today in `root`. `invoke` reads `.root`.

### <a id="k06"></a>K06: Tests of the devops repositories on RawConfiguration and CompanySource

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K14](#k14) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/storage/platform/configuration/test_configuration.py`
- `backend/devops/tests/storage/copy/company_source/test_reads.py`

**Done when:** `uv run --package erp-devops pytest backend/devops/tests/storage --collect-only -q` collects with no error. Once K14 has run, `uv run --package erp-devops pytest backend/devops/tests/storage backend/devops/tests/service -n 2` passes.

**Brief:**

Under D590 (docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md), a repository's record is a model. A free-form record is a named RootModel: the raw configuration in `configuration/` and a company's live data in `records/copy/company/`. Update the existing tests:
- `test_configuration.py`: `ConfigurationRepository(path).read(None)` returns a `RawConfiguration` whose `root` equals the mapping the tests expect today. An empty document gives `RawConfiguration()`. The error cases are unchanged.
- `test_reads.py`: `CompanySourceRepository(source).read("C-1")` returns a `CompanySource` whose `root` is the content, and `None` for an unknown company as today. The error cases are unchanged.

The unsupported-operation tests stay as they are. Keep the file shapes, and add no file to these folders. The tests must load before their hand-off (TKT-4).

Interface (the tests and the code meet on it): Free-form models: `class <Name>(RootModel[Dict[str, JsonValue]])`, `model_config = ConfigDict(frozen=True)`, `root: Dict[str, JsonValue] = Field(default_factory=dict, ...)`. The `validate_root` validator turns None into `{}` and raises `SE<Name>InvalidRoot` for a non-mapping or a non-str key.
- `erp_models.configuration.raw.RawConfiguration` (exceptions in `erp_models.configuration.exceptions`: `SEInvalidRawConfigurationException`, `SERawConfigurationInvalidRoot`)
- `erp_models.records.copy.company.source.CompanySource` (exceptions in `erp_models.records.copy.company.exceptions`: `SEInvalidCompanySourceException`, `SECompanySourceInvalidRoot`)
- `erp_models.configuration.platform.logger.LoggerConfiguration` (exceptions in `erp_models.configuration.platform.exceptions`: `SEInvalidLoggerConfigurationException`, `SELoggerConfigurationInvalidRoot`)

Classes:
- `erp_devops.storage.platform.configuration.ConfigurationRepository(BaseRepository[RawConfiguration, None, NoPayload, NoPayload, NoPayload])`: `__init__(self, path: Path, logger: Optional[Logger] = None)`. `async def create(self, payload: NoPayload) -> RawConfiguration`, `async def read(self, key: None) -> Optional[RawConfiguration]`, `async def update(self, key: None, change: NoPayload) -> RawConfiguration`, `async def list(self, query: NoPayload) -> List[RawConfiguration]` and `delete`. Every operation but `read` raises `SEOperationNotSupportedError`. `read` raises `SEConfigurationFileUnreadableError` as today.
- `erp_devops.storage.copy.company_source.CompanySourceRepository(BaseRepository[CompanySource, str, NoPayload, NoPayload, NoPayload])`: the same constructor. `async def read(self, key: str) -> Optional[CompanySource]`, and `create`, `update` and `list` typed on `CompanySource` and raising as today.
- `erp_devops.service.platform.log.LogService(BaseService[LoggerConfiguration, None, NoPayload, NoPayload, NoPayload])`: `async def create(self, payload: NoPayload) -> LoggerConfiguration`, `async def get(self, key: None) -> Optional[LoggerConfiguration]` and `async def update(self, key: None, change: NoPayload) -> LoggerConfiguration`. All of them raise `SEOperationNotSupportedError`. `configure()` is unchanged.
- `erp_devops.service.platform.configuration.ConfigurationService` validates `DevOpsConfig` from `RawConfiguration.root`, and its public API is unchanged.

### <a id="k07"></a>K07: Tests of platform's ContractRepository and ContractService.check on OpenApiDocument

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K15](#k15) |

**Files** (only this task may change them in its wave):

- `backend/platform/tests/storage/contract/contract/test_contract.py`
- `backend/platform/tests/service/contract/contract/test_contract.py`
- `backend/platform/tests/service/contract/contract/helpers.py`
- `backend/platform/tests/service/contract/contract/conftest.py`
- `backend/platform/tests/contracts/test_contract_baseline.py`
- `backend/platform/tests/contracts/test_real_document_changes.py`

**Done when:** `uv run --package erp-platform pytest backend/platform/tests --collect-only -q` collects with no error. Once K15 has run, `uv run --package erp-platform pytest backend/platform/tests -n 2` passes.

**Brief:**

Under D590 (docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md), the generated OpenAPI document that `ContractService.check` and `ContractRepository` handle is the RootModel `OpenApiDocument` in `outputs/contract/`, beside `ContractReport`. Update the tests:
- `ContractRepository().read(path)` returns an `OpenApiDocument` whose `root` is today's mapping, and its errors are unchanged.
- `ContractService.check(generated, document_path, baseline_path)` takes an `OpenApiDocument` and still returns the same `ContractReport` (stale, breaking changes) and raises the same errors.
- In `helpers.py`, `conftest.py` and the two files of `tests/contracts/`, wrap the documents they pass to `check` as `OpenApiDocument(...)`.

Keep the file shapes. The tests must load before their hand-off (TKT-4).

Interface (the tests and the code meet on it): Free-form model `erp_models.outputs.contract.document.OpenApiDocument(RootModel[Dict[str, JsonValue]])`: `model_config = ConfigDict(frozen=True)`, `root: Dict[str, JsonValue] = Field(default_factory=dict, ...)`. The `validate_root` validator turns None into `{}` and raises `SEOpenApiDocumentInvalidRoot` for a non-mapping or a non-str key. Exceptions in `erp_models.outputs.contract.exceptions`: `SEInvalidOpenApiDocumentException`, `SEOpenApiDocumentInvalidRoot`.

Classes:
- `erp_platform.storage.contract.contract.ContractRepository(BaseRepository[OpenApiDocument, Path, NoPayload, NoPayload, NoPayload])`: the constructor is unchanged. `async def read(self, key: Path) -> Optional[OpenApiDocument]`, `async def create(self, payload: NoPayload) -> OpenApiDocument`, `async def update(self, key: Path, change: NoPayload) -> OpenApiDocument` and `async def list(self, query: NoPayload) -> List[OpenApiDocument]`. The unsupported operations raise as today. `read` raises the same errors as today.
- `erp_platform.service.contract.contract.ContractService`: `async def check(self, generated: OpenApiDocument, document_path: Path, baseline_path: Optional[Path]) -> ContractReport`. It raises `SEOpenApiDocumentUnreadableError` as today. Stale means `committed != generated` as models.

### <a id="k08"></a>K08: Tests of erp_config's EnvironmentOverrides.apply on RawConfiguration

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K16](#k16) |

**Files** (only this task may change them in its wave):

- `backend/shared/config/tests/loading/test_environment_overrides.py`

**Done when:** `uv run --package erp-config pytest backend/shared/config/tests --collect-only -q` collects with no error. Once K16 has run, `uv run --package erp-config pytest backend/shared/config/tests -n 2` passes.

**Brief:**

Under D590 (docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md), the raw configuration before validation is the RootModel `RawConfiguration` in `configuration/`. In `test_environment_overrides.py`, make `a_config()` return a `RawConfiguration`. `apply` returns a new `RawConfiguration` whose `root` holds the overrides, and leaves its input unchanged. Keep every existing case: an override, its text conversion, a nested section, unknown variables ignored, no secret quoted and its errors. `variables()` is unchanged. The tests of `AppConfigLoader` keep passing unchanged, since its public API does not change. The tests must load before their hand-off (TKT-4).

Interface (the tests and the code meet on it): Free-form model `erp_models.configuration.raw.RawConfiguration(RootModel[Dict[str, JsonValue]])`: `model_config = ConfigDict(frozen=True)`, `root: Dict[str, JsonValue] = Field(default_factory=dict, ...)`. The `validate_root` validator turns None into `{}` and raises `SERawConfigurationInvalidRoot` for a non-mapping or a non-str key. Exceptions in `erp_models.configuration.exceptions`: `SEInvalidRawConfigurationException`, `SERawConfigurationInvalidRoot`.

Class `erp_config.loading.environment_overrides.EnvironmentOverrides`: the constructor `(prefix, environ, logger=None)` and `variables()` are unchanged. `def apply(self, data: RawConfiguration) -> RawConfiguration` returns a new model and raises the same exceptions as today. `erp_config.loading.app_config_loader.AppConfigLoader` keeps its public signatures and wraps its raw mapping in `RawConfiguration` before `apply`.

### <a id="k09"></a>K09: Implement SignatureScanner (tests/conventions/signatures/)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K01](#k01) | [K17](#k17) |

**Files** (only this task may change them in its wave):

- `tests/conventions/signatures/signature_scanner.py`

**Done when:** `uv run pytest tests/conventions/signatures/test_signature_scanner.py -n 2` passes, and `uv run ruff check tests/conventions/signatures` prints nothing. `test_signatures.py` passes once K12 to K16 are integrated.

**Brief:**

Implement the scanner of D590's rule (docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md). D590 completes D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md), and the rule is listed on docs/technical/architecture/conventions.md. Write `tests/conventions/signatures/signature_scanner.py` exactly to the interface, modelled on `tests/conventions/responses/response_scanner.py` and `tests/conventions/typing/annotation_scanner.py`: ast parsing, `source_folders` and `FORCED_ANNOTATIONS` from `tests/conventions/helpers.py`, and offenders returned as sorted texts.

These cases are not covered, as D590 assumes:
- private methods;
- the `field_validator` and `model_validator` of the models;
- the `RootModel[Dict[str, JsonValue]]` base of a free-form document;
- `tests/`;
- the harness.

Resolve the module-level aliases of each file. The test files are K01's: change none of them. If a test is wrong, report it in `blocked_by` (TKT-19).

Interface (the tests and the code meet on it): Module `tests/conventions/signatures/signature_scanner.py`. Class `SignatureScanner`, with no base class: the D590 rules read from a tree. It never raises, and it skips a file that cannot be read or parsed.
- `JSON_DICTIONARY_NAMES: ClassVar[FrozenSet[str]] = frozenset({"Dict", "dict", "Mapping"})`
- `ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset({"get", "post", "put", "patch", "delete", "head", "options", "api_route"})`
- `VALIDATOR_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({"field_validator", "model_validator"})`
- `FREE_FORM_BASES: ClassVar[FrozenSet[str]] = frozenset({"RootModel"})`
- `def __init__(self, root: Path, forced: Optional[FrozenSet[str]] = None) -> None`. `forced` defaults to `FORCED_ANNOTATIONS` of `tests/conventions/helpers.py`. Attributes `root` and `forced`.
- `def methods_with_json_dictionaries(self) -> List[str]`
- `def endpoints_with_json_dictionaries(self) -> List[str]`
- `def bases_with_json_dictionaries(self) -> List[str]`

Scope: the `src/` folders of `source_folders(root)` from `tests/conventions/helpers.py` under `backend/`, `plugins/` and `sdk/`, never `tests/`.

Each list holds the offenders, sorted, each as `"<posix path relative to root>:<line> <name>"`. The name is `Class.method` for a method, the function name for an endpoint, and the class name for a base.

An annotation is a JSON dictionary when `Dict`, `dict` or `Mapping` (bare or as `typing.X`) is subscripted with `[str, JsonValue]` anywhere inside it: alone, or within `Optional`, `List`, `Union`, `Annotated`, `Sequence` or any other subscript, a string annotation included. A name that a module-level alias of the same file binds to such an annotation also counts (`X = Dict[str, JsonValue]` or `X: TypeAlias = ...`).

- **Methods.** Every parameter and the return annotation of the methods of a class whose name does not start with `_`. A method decorated with `field_validator` or `model_validator`, or whose name is in `forced`, is skipped.
- **Endpoints.** The parameters and return annotation of a module-level `def` or `async def` decorated with `@<x>.<route method>(...)`.
- **Bases.** A base of a class subscripted with a JSON dictionary anywhere in its arguments, unless the base's name is in `FREE_FORM_BASES`.

Repository test: `SignatureScanner(<repository root>)`, whose three lists are `[]`.

### <a id="k10"></a>K10: Create the seven free-form RootModels of erp_models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K02](#k02) | [K14](#k14), [K15](#k15), [K16](#k16), [K21](#k21), [K13](#k13) |

**Files** (only this task may change them in its wave):

- `backend/models/src/erp_models/configuration/raw.py`
- `backend/models/src/erp_models/configuration/exceptions/raw_configuration_exceptions.py`
- `backend/models/src/erp_models/configuration/exceptions/__init__.py`
- `backend/models/src/erp_models/configuration/platform/logger.py`
- `backend/models/src/erp_models/configuration/platform/exceptions/logger_configuration_exceptions.py`
- `backend/models/src/erp_models/configuration/platform/exceptions/__init__.py`
- `backend/models/src/erp_models/outputs/contract/document.py`
- `backend/models/src/erp_models/outputs/contract/exceptions/open_api_document_exceptions.py`
- `backend/models/src/erp_models/outputs/contract/exceptions/__init__.py`
- `backend/models/src/erp_models/records/copy/company/source.py`
- `backend/models/src/erp_models/records/copy/company/exceptions/company_source_exceptions.py`
- `backend/models/src/erp_models/records/copy/company/exceptions/__init__.py`
- `backend/models/src/erp_models/schema/requests/assistant/tool_arguments.py`
- `backend/models/src/erp_models/schema/requests/assistant/exceptions/mcp_tool_arguments_exceptions.py`
- `backend/models/src/erp_models/schema/requests/assistant/exceptions/__init__.py`
- `backend/models/src/erp_models/schema/responses/agent/card.py`
- `backend/models/src/erp_models/schema/responses/agent/input_schema.py`
- `backend/models/src/erp_models/schema/responses/agent/exceptions/__init__.py`
- `backend/models/src/erp_models/schema/responses/agent/exceptions/a2a_agent_card_exceptions.py`
- `backend/models/src/erp_models/schema/responses/agent/exceptions/tool_input_schema_exceptions.py`

**Done when:** `uv run --package erp-models pytest backend/models/tests -n 2` passes, as do `uv run ruff check backend/models` and `uv run mypy backend/models/src`.

**Brief:**

Create the named RootModels of D590 (docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md) for the free-form JSON documents, placed in the tree of D588 (docs/specs/06-decisions/technical/d588-erp-models-grouped-by-entity.md) and the kinds of docs/technical/architecture/repository-layout.md.

Placement:
- The A2A card and the tool JSON Schema go in `schema/responses/agent/`, because `tests/conventions/helpers.py` lists no `assistant` domain under `schema/responses`.
- The MCP tool arguments go in `schema/requests/assistant/`.
- The OpenAPI document goes in `outputs/contract/`.
- The live company data goes in `records/copy/company/`.
- The raw configuration goes at `configuration/raw.py`, and the logger configuration at `configuration/platform/logger.py`.

Follow AGENT.md: one class per file, a Google docstring, `Field(description=...)`, and `validate_root` with `mode="before"`. `extra="forbid"` does not apply to a RootModel. The exceptions files open with their `SEInvalid<Model>Exception(Exception)` (not a `ValueError`, so Pydantic lets it through) and are re-exported in a sorted `__all__`. Messages follow the exception-and-log-messages skill: `Invalid root: {type(value).__name__}.` then `Must be a mapping with text keys.` Never quote the document. `erp_models` never logs.

No folder may go past 5 Python files. `backend/models/importers.yaml` is redrawn at integration, so leave it alone. K02's tests are fixed: report a wrong one in `blocked_by` (TKT-19).

Interface (the tests and the code meet on it): Every model below has the same shape:
- `class <Name>(RootModel[Dict[str, JsonValue]])` (pydantic), with `model_config = ConfigDict(frozen=True)`.
- `root: Dict[str, JsonValue] = Field(default_factory=dict, description=...)`.
- One `@field_validator("root", mode="before") def validate_root(cls, value: JsonValue) -> JsonValue`. It turns `None` into `{}`, returns a dict whose keys are all `str` unchanged, and raises `SE<Name>InvalidRoot` for anything else: a list, a str, a number, a bool, or a dict with a non-str key.
- Its exceptions file holds `SEInvalid<Name>Exception(Exception)` first, then `SE<Name>InvalidRoot(SEInvalid<Name>Exception)`. Both are re-exported by the `exceptions` package's `__init__.py` in a sorted `__all__`.

The models:
1. `erp_models.configuration.raw.RawConfiguration`: the raw configuration before validation. Exceptions from `erp_models.configuration.exceptions` (file `raw_configuration_exceptions.py`): `SEInvalidRawConfigurationException`, `SERawConfigurationInvalidRoot`.
2. `erp_models.configuration.platform.logger.LoggerConfiguration`: the logging configuration (`conf/logger.yaml`). Exceptions from `erp_models.configuration.platform.exceptions` (file `logger_configuration_exceptions.py`): `SEInvalidLoggerConfigurationException`, `SELoggerConfigurationInvalidRoot`.
3. `erp_models.outputs.contract.document.OpenApiDocument`: an OpenAPI document. Exceptions from `erp_models.outputs.contract.exceptions` (file `open_api_document_exceptions.py`): `SEInvalidOpenApiDocumentException`, `SEOpenApiDocumentInvalidRoot`.
4. `erp_models.records.copy.company.source.CompanySource`: a company's live data, as `CompanySourceRepository` reads it. Exceptions from `erp_models.records.copy.company.exceptions` (file `company_source_exceptions.py`): `SEInvalidCompanySourceException`, `SECompanySourceInvalidRoot`.
5. `erp_models.schema.requests.assistant.tool_arguments.McpToolArguments`: the arguments of one MCP tool call. Exceptions from `erp_models.schema.requests.assistant.exceptions` (file `mcp_tool_arguments_exceptions.py`): `SEInvalidMcpToolArgumentsException`, `SEMcpToolArgumentsInvalidRoot`.
6. `erp_models.schema.responses.agent.card.A2aAgentCard`: the A2A agent card. Exceptions from the new package `erp_models.schema.responses.agent.exceptions` (file `a2a_agent_card_exceptions.py`): `SEInvalidA2aAgentCardException`, `SEA2aAgentCardInvalidRoot`.
7. `erp_models.schema.responses.agent.input_schema.ToolInputSchema`: the JSON Schema of a tool's arguments. Exceptions from `erp_models.schema.responses.agent.exceptions` (file `tool_input_schema_exceptions.py`): `SEInvalidToolInputSchemaException`, `SEToolInputSchemaInvalidRoot`.

### <a id="k11"></a>K11: Create the request-body models, DevOpsAgentRun's schema mode and the spend request domain

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K03](#k03) | [K12](#k12), [K21](#k21) |

**Files** (only this task may change them in its wave):

- `backend/models/src/erp_models/schema/requests/github/vulnerability_case/body/__init__.py`
- `backend/models/src/erp_models/schema/requests/github/vulnerability_case/body/creation.py`
- `backend/models/src/erp_models/schema/requests/github/vulnerability_case/body/change.py`
- `backend/models/src/erp_models/schema/requests/github/vulnerability_case/body/fix.py`
- `backend/models/src/erp_models/schema/requests/github/vulnerability_case/body/exceptions/__init__.py`
- `backend/models/src/erp_models/schema/requests/github/vulnerability_case/body/exceptions/vulnerability_case_creation_body_exceptions.py`
- `backend/models/src/erp_models/schema/requests/github/vulnerability_case/body/exceptions/vulnerability_case_change_body_exceptions.py`
- `backend/models/src/erp_models/schema/requests/github/vulnerability_case/body/exceptions/vulnerability_case_fix_body_exceptions.py`
- `backend/models/src/erp_models/schema/requests/request/vote/ballot.py`
- `backend/models/src/erp_models/schema/requests/request/vote/exceptions/vote_ballot_exceptions.py`
- `backend/models/src/erp_models/schema/requests/request/vote/exceptions/__init__.py`
- `backend/models/src/erp_models/schema/requests/spend/__init__.py`
- `backend/models/src/erp_models/schema/requests/spend/budget/__init__.py`
- `backend/models/src/erp_models/schema/requests/spend/budget/setting.py`
- `backend/models/src/erp_models/schema/requests/spend/budget/exceptions/__init__.py`
- `backend/models/src/erp_models/schema/requests/spend/budget/exceptions/budget_setting_exceptions.py`
- `backend/models/src/erp_models/records/agent/devops_agent/run/run.py`
- `tests/conventions/helpers.py`
- `backend/models/src/erp_models/schema/requests/github/vulnerability_case/creation.py`
- `backend/models/src/erp_models/schema/requests/github/vulnerability_case/change.py`
- `backend/models/src/erp_models/schema/requests/github/vulnerability_case/fix.py`
- `backend/models/src/erp_models/schema/requests/github/vulnerability_case/exceptions/__init__.py`
- `backend/models/src/erp_models/schema/requests/github/vulnerability_case/exceptions/vulnerability_case_creation_exceptions.py`
- `backend/models/src/erp_models/schema/requests/github/vulnerability_case/exceptions/vulnerability_case_change_exceptions.py`
- `backend/models/src/erp_models/schema/requests/github/vulnerability_case/exceptions/vulnerability_case_fix_exceptions.py`

**Done when:** `uv run --package erp-models pytest backend/models/tests -n 2`, `uv run pytest tests/conventions -n 2 --deselect tests/conventions/signatures/test_signatures.py`, `uv run ruff check backend/models tests/conventions` and `uv run mypy backend/models/src` all pass.

**Brief:**

Create the request-body models that D590 (docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md) asks for where no existing model is the whole body, in `schema/requests/<domain>/` (D588, docs/specs/06-decisions/technical/d588-erp-models-grouped-by-entity.md).

- **The vulnerability-case bodies.** They carry no `changed_by`, which comes from the role header. They go in a `body/` sub-folder, because `schema/requests/github/vulnerability_case/` holds 4 of 5 files. Move the field validators of `creation.py`, `change.py` and `fix.py` into the body models, with the body's exceptions, and make the three existing models subclass their body model, keeping only `changed_by` and its validator. Never write a rule twice. Remove the former field exceptions from the three exceptions files and from `exceptions/__init__.py`, as the interface states. `run_problem.py` and `api/v1/github/vulnerability_case.py`, which import them, belong to K12.
- **`VoteBallot`** in `schema/requests/request/vote/ballot.py`.
- **`BudgetSetting`** in `schema/requests/spend/budget/setting.py`. It holds the checks `api/v1/spend/budget.py` makes by hand today: an int or text number, never a bool or a float.
- **`tests/conventions/helpers.py`.** Add `"spend"` to the `DOMAIN_AREAS` entry of `backend/models/src/erp_models/schema/requests` and `backend/models/tests/schema/requests`, so the new domain folder is allowed (D582). Change nothing else in that file.
- **`DevOpsAgentRun`.** Add `json_schema_mode_override="serialization"` to its `model_config`, and update its docstring's `model_config` line. Once the model is also a request body, its OpenAPI component keeps the name `DevOpsAgentRun` and its response schema stays unchanged (D590, criterion 7).

Follow AGENT.md: Pydantic models, Exceptions, Messages (`Invalid <field>: {value!r}.` then `Must be ...`), with one class per file and a Google docstring. No folder may go past 5 Python files. `importers.yaml` is redrawn at integration. K03's tests are fixed: report a wrong one in `blocked_by` (TKT-19).

Interface (the tests and the code meet on it): Each body model is `pydantic.BaseModel` with `model_config = ConfigDict(extra="forbid", validate_default=True, frozen=True)`. Every field has `Field(description=...)` and a `@field_validator(<field>, mode="before") def validate_<field>(cls, value: JsonValue) -> JsonValue` that raises the field's exception. Each exceptions file holds `SEInvalid<Model>Exception(Exception)` first, then the field exceptions sorted by name, all re-exported by its `exceptions` package in a sorted `__all__`.

1. `erp_models.schema.requests.github.vulnerability_case.body.creation.VulnerabilityCaseCreationBody`. Fields: `advisory: str` (a non-empty text, stripped), `severity: VulnerabilitySeverity` (from `erp_models.records.github.vulnerability_case.enums`, given as one of its values), `exploited: bool = False` (None becomes False, a non-bool is refused). No `changed_by`. Exceptions from `erp_models.schema.requests.github.vulnerability_case.body.exceptions` (file `vulnerability_case_creation_body_exceptions.py`): `SEInvalidVulnerabilityCaseCreationBodyException`, `SEVulnerabilityCaseCreationBodyInvalidAdvisory`, `SEVulnerabilityCaseCreationBodyInvalidExploited`, `SEVulnerabilityCaseCreationBodyInvalidSeverity`.
2. `erp_models.schema.requests.github.vulnerability_case.body.change.VulnerabilityCaseChangeBody`. Fields: `severity: Optional[VulnerabilitySeverity] = None` and `exploited: Optional[bool] = None`, with today's rules of `VulnerabilityCaseChange`. No `changed_by`. Exceptions (file `vulnerability_case_change_body_exceptions.py`): `SEInvalidVulnerabilityCaseChangeBodyException`, `SEVulnerabilityCaseChangeBodyInvalidExploited`, `SEVulnerabilityCaseChangeBodyInvalidSeverity`.
3. `erp_models.schema.requests.github.vulnerability_case.body.fix.VulnerabilityCaseFixBody`. Fields: `release: str` (matching `RELEASE_PATTERN: ClassVar[str] = r"^\d+\.\d+\.\d+$"`), `released_at: datetime` and `failing_test: str` (a non-empty text), with today's rules of `VulnerabilityCaseFix`. No `changed_by`. Exceptions (file `vulnerability_case_fix_body_exceptions.py`): `SEInvalidVulnerabilityCaseFixBodyException`, `SEVulnerabilityCaseFixBodyInvalidFailingTest`, `SEVulnerabilityCaseFixBodyInvalidRelease`, `SEVulnerabilityCaseFixBodyInvalidReleasedAt`.
   **No rule is written twice (the person's request, 2026-12-10).** Each field and its validator exists once, in the body model. The existing `VulnerabilityCaseCreation`, `VulnerabilityCaseChange` and `VulnerabilityCaseFix` (same modules as today) subclass their body model and add only `changed_by: str` with its `validate_changed_by`, keeping `extra="forbid"`, `validate_default=True` and `frozen=True`. Their exceptions files keep only the base and the `changed_by` exception: `SEInvalidVulnerabilityCaseCreationException(SEInvalidVulnerabilityCaseCreationBodyException)` and `SEVulnerabilityCaseCreationInvalidChangedBy`, and the same for `Change` and `Fix`. The former field exceptions of the three models (`SEVulnerabilityCaseCreationInvalidAdvisory`, `...InvalidSeverity`, `...InvalidExploited`, `SEVulnerabilityCaseChangeInvalidSeverity`, `...InvalidExploited`, `SEVulnerabilityCaseFixInvalidRelease`, `...InvalidReleasedAt`, `...InvalidFailingTest`) are removed: a bad field of `VulnerabilityCaseCreation` raises the body's field exception, which its base still catches through `SEInvalidVulnerabilityCaseCreationBodyException`.
4. `erp_models.schema.requests.request.vote.ballot.VoteBallot`. `REQUEST_ID_MIN: ClassVar[int] = 1`. Field `request_id: int`: a bool, a non-int (a str included) and a value below `REQUEST_ID_MIN` are refused. Exceptions from `erp_models.schema.requests.request.vote.exceptions` (file `vote_ballot_exceptions.py`): `SEInvalidVoteBallotException`, `SEVoteBallotInvalidRequestId`.
5. `erp_models.schema.requests.spend.budget.setting.BudgetSetting`. Field `amount_eur: Decimal`: an int or a str (stripped) parsed with `Decimal`. A bool, a float, None, any other type and an unparsable text are refused. Exceptions from `erp_models.schema.requests.spend.budget.exceptions` (file `budget_setting_exceptions.py`): `SEInvalidBudgetSettingException`, `SEBudgetSettingInvalidAmountEur`.
6. `erp_models.records.agent.devops_agent.run.run.DevOpsAgentRun` keeps every field and validator, and adds `json_schema_mode_override="serialization"` to its `model_config`. Its validation and serialization JSON schemas are then equal.

### <a id="k12"></a>K12: Type the 14 request bodies of devops, name the fields of a refused body, regenerate the OpenAPI snapshot

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K04](#k04), [K11](#k11) | [K13](#k13), [K17](#k17), [K18](#k18) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/v1/agent/devops_agent.py`
- `backend/devops/src/erp_devops/api/v1/copy/copy.py`
- `backend/devops/src/erp_devops/api/v1/github/vulnerability_case.py`
- `backend/devops/src/erp_devops/api/v1/request/status.py`
- `backend/devops/src/erp_devops/api/v1/request/vote.py`
- `backend/devops/src/erp_devops/api/v1/spend/budget.py`
- `backend/devops/src/erp_devops/api/exception_handlers/run_problem.py`
- `backend/devops/src/erp_devops/api/exception_handlers/problem.py`
- `backend/devops/tests/api/openapi-before.json`
- `backend/devops/tests/api/v1/helpers.py`
- `backend/devops/tests/api/v1/spend/cost/helpers.py`
- `backend/devops/tests/api/v1/github/vulnerability_case/helpers.py`

**Done when:** `uv run --package erp-devops pytest backend/devops/tests/api -n 2` passes, except a tool_runner failure reported in `blocked_by` for K13. `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` pass. `uv run pytest tests/conventions/signatures/test_signatures.py` shows no endpoint offender.

**Brief:**

Apply D590 (docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md) to the 14 endpoints that take their body as a `Dict[str, JsonValue]`. Keep the shape of D585 (docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md) and the answers of D587 (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md).

1. **The endpoints.** Each takes `payload: Annotated[<Model>, Body(...)]` (`body` for `change_right`), with the description kept, and FastAPI validates it before the endpoint runs.
   - Remove the hand-written checks: the `model_validate` calls, `sorted(payload)` and `list(payload)`, the `changed_by` refusals, and the try/except that turns a `ValidationError` into `HTTPException` or `RequestValidationError`. The models now hold them. Import the vulnerability-case exceptions K11 keeps (the bases and the `changed_by` ones) and the body ones; the former field exceptions are gone.
   - `change_right` keeps its 403 for `SEDevOpsAgentRightForbiddenError`.
   - The vulnerability-case endpoints build `VulnerabilityCaseCreation`, `VulnerabilityCaseChange` and `VulnerabilityCaseFix` from `payload.model_dump()` plus `changed_by` taken from the role header, as today.
   - `cast` builds `VoteCasting(request=payload.request_id, company=company)`.
   - `set_budget` passes `payload.amount_eur`.
   - Update the docstrings (Args, Raises and the Notes that described the in-endpoint validation). Every endpoint keeps its `INFO` log.
2. **`RunProblemHandler`.** Make the answer to a `RequestValidationError` name its body fields on every route, from the error's `loc` only, never from the body or a value. Remove `UNNAMED_BODIES` and its branch. Add the new exceptions to `FIELD_ERRORS` and `INVALID_REQUESTS` as the interface lists. Change `ProblemHandler` only if the private `_fields_of` needs the request. Keep `handle_invalid`'s public signature. No message of an exception may reach a body or a log (BR-F25-12).
3. **The OpenAPI snapshot.** Regenerate `backend/devops/tests/api/openapi-before.json` with `json.dumps(AppFactory(DevOpsConfig()).build().openapi(), indent=2, sort_keys=True)`. Check with `git diff` that only `requestBody` entries and new request schemas changed: no path, method, status, tag, `operationId` or response schema may change (D590 criterion 7). If a response component is renamed `-Output`, fix the model rather than the test, and report it in `blocked_by` if it is K11's file.

The tests of K04 and the existing tests of `backend/devops/tests/api/` are fixed. If `backend/devops/tests/api/tool_runner/` fails because `ToolRunner` does not resolve the new request `$ref`s, report it in `blocked_by` for K13 (TKT-19). Do not work around it.

Interface (the tests and the code meet on it): Endpoints of `erp_devops.api.v1`. Each keeps its path, method, decorator, tags, summary, response model and the other parameters listed in T1.49's interface. Only the body parameter changes type:
- `agent.devops_agent.record_run(payload: Annotated[DevOpsAgentRun, Body(description="The record of one agent run.")], service, budgets, logger) -> DevOpsAgentRun`
- `agent.devops_agent.authorise_read(payload: Annotated[ReadRequest, Body(description="The read an agent asks to make.")], response: Response, service, logger) -> AuditEntry`
- `agent.devops_agent.change_right(body: Annotated[RightChange, Body()], service, logger) -> DevOpsAgentRight`
- `copy.copy.refresh(payload: Annotated[RefreshRequest, Body(description="The company and run to copy.")], copies, logger) -> CopySummary`
- `github.vulnerability_case.create_case(request: Request, payload: Annotated[VulnerabilityCaseCreationBody, Body(description="The case to report.")], service, logger) -> VulnerabilityCaseItem`
- `github.vulnerability_case.change(request: Request, advisory: str, payload: Annotated[VulnerabilityCaseChangeBody, Body(description="The severity and the exploitation.")], service, logger) -> VulnerabilityCaseItem`
- `github.vulnerability_case.confirm(request: Request, advisory: str, payload: Annotated[VulnerabilityCaseChangeBody, Body(description="The severity and the exploitation.")], service, logger) -> VulnerabilityCaseItem`
- `github.vulnerability_case.record_fix(request: Request, advisory: str, payload: Annotated[VulnerabilityCaseFixBody, Body(description="The release, its time and the failing test.")], service, logger) -> VulnerabilityCaseItem`
- `request.status.record_event(payload: Annotated[GithubRequestEvent, Body(description="The GitHub event on a request.")], service, logger) -> List[RequestStatus]`
- `request.status.choose_factory_offer(company, request_id, payload: Annotated[OfferChoosing, Body(description="The choice: accepted or declined.")], service, logger) -> FactoryOffer`
- `request.status.add_comment(company, request_id, payload: Annotated[CommentPosting, Body(description="The comment: its text.")], service, logger) -> RequestComment`
- `request.status.rate(company, request_id, payload: Annotated[RatingGiving, Body(description="The rating, from 1 to 5.")], service, logger) -> RequestRating`
- `request.vote.cast(company, payload: Annotated[VoteBallot, Body(description="The vote: the number of the declined request.")], votes, logger) -> RequestVoteReceipt`
- `spend.budget.set_budget(request: Request, request_id, payload: Annotated[BudgetSetting, Body(description="The budget: its amount in euros.")], budgets, logger) -> BudgetVersion`

The vulnerability-case endpoints build `VulnerabilityCaseCreation`, `VulnerabilityCaseChange` and `VulnerabilityCaseFix` from the body and `changed_by` from the role header. `cast` builds `VoteCasting(request=payload.request_id, company=company)`. `set_budget` passes `payload.amount_eur`.

Models:
- `VulnerabilityCaseCreationBody`, `VulnerabilityCaseChangeBody` and `VulnerabilityCaseFixBody`, in `erp_models.schema.requests.github.vulnerability_case.body.{creation,change,fix}`, are the bodies without `changed_by`, with `extra="forbid"`.
- `VoteBallot` (`erp_models.schema.requests.request.vote.ballot`) has `request_id: int >= 1`, and raises `SEVoteBallotInvalidRequestId` under the base `SEInvalidVoteBallotException`.
- `BudgetSetting` (`erp_models.schema.requests.spend.budget.setting`) has `amount_eur: Decimal`, and raises `SEBudgetSettingInvalidAmountEur` under the base `SEInvalidBudgetSettingException`.
- `DevOpsAgentRun` has `json_schema_mode_override="serialization"`, so its component stays `DevOpsAgentRun`.

`erp_devops.api.exception_handlers.run_problem.RunProblemHandler(OperationProblemHandler)` gains:
- No route list: a `RequestValidationError` on any route names the sorted, distinct `str(loc[1])` of its errors whose `loc` starts with `"body"` and has a second item, and never a value that was sent (BR-F25-12). The answer has a `fields` key whenever at least one body field is named (the person's request, 2026-12-10).
- `UNNAMED_BODIES` is removed: a refused customer body (`CommentPosting`, `OfferChoosing`, `RatingGiving`) names its fields too, never their values.
- `FIELD_ERRORS` adds `SEInvalidVoteBallotException`, so a field is named after the class name, as `request_id`.
- `INVALID_REQUESTS` adds `SEInvalidRightChangeException`, `SEInvalidVulnerabilityCaseCreationBodyException`, `SEInvalidVulnerabilityCaseChangeBodyException`, `SEInvalidVulnerabilityCaseFixBodyException` (which also catch the errors of the three subclasses), `SEInvalidBudgetSettingException` and `SEInvalidVoteBallotException`.
- `async def handle_invalid(self, request: Request, error: Exception) -> JSONResponse` keeps its signature, status 422 and code `DEVOPS-REQUEST-01`. The naming of a pydantic `ValidationError` is unchanged, but for `UNNAMED_BODIES`, which is removed.

`backend/devops/tests/api/openapi-before.json` is regenerated, with only request bodies and their schemas added.

**Test helpers (plan change of 10 December 2026, approved by the person):** K12 also owns `backend/devops/tests/api/v1/helpers.py`, `backend/devops/tests/api/v1/spend/cost/helpers.py` and `backend/devops/tests/api/v1/github/vulnerability_case/helpers.py`. In each, `is_problem` accepts an optional `fields` key besides `PROBLEM_KEYS` (for example `sorted(key for key in body if key != "fields") == PROBLEM_KEYS`), and changes nothing else: the tests that expect `fields` assert it themselves.

### <a id="k14"></a>K14: Convert devops's ConfigurationRepository, CompanySourceRepository and LogService to models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K06](#k06), [K10](#k10) | [K17](#k17), [K18](#k18) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/platform/configuration.py`
- `backend/devops/src/erp_devops/storage/copy/company_source.py`
- `backend/devops/src/erp_devops/service/platform/log.py`
- `backend/devops/src/erp_devops/service/platform/configuration.py`
- `backend/devops/src/erp_devops/service/jobs/copy_refresh_job.py`

**Done when:** `uv run --package erp-devops pytest backend/devops/tests/storage backend/devops/tests/service -n 2` passes, as do `uv run ruff check backend/devops` and `uv run mypy backend/devops/src`.

**Brief:**

Under D590 (docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md), a repository's or service's record is a model, and a free-form one is a named RootModel. Type each generic base on the K10 model, which removes the `Dict[str, JsonValue]` type argument, and change the public `create`, `read`/`get`, `update` and `list` signatures:
- `ConfigurationRepository` returns `RawConfiguration(document)`.
- `CompanySourceRepository.read` returns `CompanySource(content)`.
- `LogService` is typed on `LoggerConfiguration`, and `configure()` is unchanged.
- `ConfigurationService` validates `DevOpsConfig.model_validate(raw.root)`.
- `CopyRefreshJob` reads `content.root` where it reads the live data.

Private helpers may keep dictionaries. Never log a document's content. Update the docstrings. K06's tests are fixed: report a wrong one in `blocked_by` (TKT-19).

Interface (the tests and the code meet on it): Free-form models: `class <Name>(RootModel[Dict[str, JsonValue]])`, `model_config = ConfigDict(frozen=True)`, `root: Dict[str, JsonValue] = Field(default_factory=dict, ...)`. The `validate_root` validator turns None into `{}` and raises `SE<Name>InvalidRoot` for a non-mapping or a non-str key.
- `erp_models.configuration.raw.RawConfiguration` (exceptions in `erp_models.configuration.exceptions`: `SEInvalidRawConfigurationException`, `SERawConfigurationInvalidRoot`)
- `erp_models.records.copy.company.source.CompanySource` (exceptions in `erp_models.records.copy.company.exceptions`: `SEInvalidCompanySourceException`, `SECompanySourceInvalidRoot`)
- `erp_models.configuration.platform.logger.LoggerConfiguration` (exceptions in `erp_models.configuration.platform.exceptions`: `SEInvalidLoggerConfigurationException`, `SELoggerConfigurationInvalidRoot`)

Classes:
- `erp_devops.storage.platform.configuration.ConfigurationRepository(BaseRepository[RawConfiguration, None, NoPayload, NoPayload, NoPayload])`: `__init__(self, path: Path, logger: Optional[Logger] = None)`. `async def create(self, payload: NoPayload) -> RawConfiguration`, `async def read(self, key: None) -> Optional[RawConfiguration]`, `async def update(self, key: None, change: NoPayload) -> RawConfiguration`, `async def list(self, query: NoPayload) -> List[RawConfiguration]` and `delete`. Every operation but `read` raises `SEOperationNotSupportedError`. `read` raises `SEConfigurationFileUnreadableError` as today.
- `erp_devops.storage.copy.company_source.CompanySourceRepository(BaseRepository[CompanySource, str, NoPayload, NoPayload, NoPayload])`: the same constructor. `async def read(self, key: str) -> Optional[CompanySource]`, and `create`, `update` and `list` typed on `CompanySource` and raising as today.
- `erp_devops.service.platform.log.LogService(BaseService[LoggerConfiguration, None, NoPayload, NoPayload, NoPayload])`: `async def create(self, payload: NoPayload) -> LoggerConfiguration`, `async def get(self, key: None) -> Optional[LoggerConfiguration]` and `async def update(self, key: None, change: NoPayload) -> LoggerConfiguration`. All of them raise `SEOperationNotSupportedError`. `configure()` is unchanged.
- `erp_devops.service.platform.configuration.ConfigurationService` validates `DevOpsConfig` from `RawConfiguration.root`, and its public API is unchanged.

### <a id="k15"></a>K15: Convert platform's ContractRepository and ContractService.check to OpenApiDocument

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K07](#k07), [K10](#k10) | [K19](#k19), [K17](#k17) |

**Files** (only this task may change them in its wave):

- `backend/platform/src/erp_platform/storage/contract/contract.py`
- `backend/platform/src/erp_platform/service/contract/contract.py`
- `backend/platform/tests/storage/contract/contract/test_unsupported_operations.py`

**Done when:** `uv run --package erp-platform pytest backend/platform/tests -n 2` passes, as do `uv run ruff check backend/platform` and `uv run mypy backend/platform/src`.

**Brief:**

Under D590 (docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md), the generated OpenAPI document is the RootModel `OpenApiDocument` of `outputs/contract/`. Type `ContractRepository`'s generic base and public methods on it: `read` returns `OpenApiDocument(document)`. `ContractService.check` takes `generated: OpenApiDocument`, compares the models, and passes `.root` to its private `_compare`. Errors, logs and `ContractReport` stay as they are. Platform's endpoints and its committed `backend/platform/openapi.json` do not change. If another file of `backend/platform/src` calls these methods, report it in `blocked_by` (TKT-19). Update the docstrings. K07's tests are fixed.

Interface (the tests and the code meet on it): Free-form model `erp_models.outputs.contract.document.OpenApiDocument(RootModel[Dict[str, JsonValue]])`: `model_config = ConfigDict(frozen=True)`, `root: Dict[str, JsonValue] = Field(default_factory=dict, ...)`. The `validate_root` validator turns None into `{}` and raises `SEOpenApiDocumentInvalidRoot` for a non-mapping or a non-str key. Exceptions in `erp_models.outputs.contract.exceptions`: `SEInvalidOpenApiDocumentException`, `SEOpenApiDocumentInvalidRoot`.

Classes:
- `erp_platform.storage.contract.contract.ContractRepository(BaseRepository[OpenApiDocument, Path, NoPayload, NoPayload, NoPayload])`: the constructor is unchanged. `async def read(self, key: Path) -> Optional[OpenApiDocument]`, `async def create(self, payload: NoPayload) -> OpenApiDocument`, `async def update(self, key: Path, change: NoPayload) -> OpenApiDocument` and `async def list(self, query: NoPayload) -> List[OpenApiDocument]`. The unsupported operations raise as today. `read` raises the same errors as today.
- `erp_platform.service.contract.contract.ContractService`: `async def check(self, generated: OpenApiDocument, document_path: Path, baseline_path: Optional[Path]) -> ContractReport`. It raises `SEOpenApiDocumentUnreadableError` as today. Stale means `committed != generated` as models.

**Contract test (plan change of 10 December 2026, approved by the person):** K15 also owns `backend/platform/tests/storage/contract/contract/test_unsupported_operations.py`. Its assertion on what `read` returns compares the model's `.root` with `self.DOCUMENT`, since `read` returns an `OpenApiDocument`; nothing else changes.

### <a id="k16"></a>K16: Convert erp_config's EnvironmentOverrides.apply to RawConfiguration

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K08](#k08), [K10](#k10) | [K20](#k20), [K17](#k17) |

**Files** (only this task may change them in its wave):

- `backend/shared/config/src/erp_config/loading/environment_overrides.py`
- `backend/shared/config/src/erp_config/loading/app_config_loader.py`

**Done when:** `uv run --package erp-config pytest backend/shared/config/tests -n 2` and `uv run --package erp-platform pytest backend/platform/tests/conf -n 2` pass, as do `uv run ruff check backend/shared/config` and `uv run mypy backend/shared/config/src`.

**Brief:**

Under D590 (docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md), the raw configuration before validation is the RootModel `RawConfiguration`. `EnvironmentOverrides.apply` takes and returns one, building a new model from a deep copy of `data.root` with the overrides, and never changes its input. `AppConfigLoader` wraps the YAML mapping as `RawConfiguration(...)` before `apply`, and validates its config class from `.root`. Its public API is unchanged. `erp_config` already depends on `erp-models`. Never log a configuration value. Update the docstrings. K08's tests are fixed: report a wrong one in `blocked_by` (TKT-19).

Interface (the tests and the code meet on it): Free-form model `erp_models.configuration.raw.RawConfiguration(RootModel[Dict[str, JsonValue]])`: `model_config = ConfigDict(frozen=True)`, `root: Dict[str, JsonValue] = Field(default_factory=dict, ...)`. The `validate_root` validator turns None into `{}` and raises `SERawConfigurationInvalidRoot` for a non-mapping or a non-str key. Exceptions in `erp_models.configuration.exceptions`: `SEInvalidRawConfigurationException`, `SERawConfigurationInvalidRoot`.

Class `erp_config.loading.environment_overrides.EnvironmentOverrides`: the constructor `(prefix, environ, logger=None)` and `variables()` are unchanged. `def apply(self, data: RawConfiguration) -> RawConfiguration` returns a new model and raises the same exceptions as today. `erp_config.loading.app_config_loader.AppConfigLoader` keeps its public signatures and wraps its raw mapping in `RawConfiguration` before `apply`.

### <a id="k21"></a>K21: README and graph of backend/models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 3 | [K10](#k10), [K11](#k11) | none |

**Files** (only this task may change them in its wave):

- `backend/models/README.md`
- `backend/models/.graphify/graph.svg`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/models` prints nothing.

**Brief:**

TKT-29 (docs/harness/rules/tkt-29.md): T1.51 adds models to `erp_models`. Update its README in the shape of the `readme` skill. List the free-form RootModels and where they sit (D590, docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md, and D588, docs/specs/06-decisions/technical/d588-erp-models-grouped-by-entity.md), the new request bodies (`schema/requests/github/vulnerability_case/body/`, `schema/requests/request/vote/ballot.py`, `schema/requests/spend/budget/setting.py`), and `DevOpsAgentRun`'s serialization schema mode. Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/models`. Do not edit `backend/models/importers.yaml` or `backend/README.md`.

### <a id="k13"></a>K13: Convert the MCP servers, A2aAgent.card and ToolRunner.input_schema to models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K05](#k05), [K10](#k10), [K12](#k12) | [K17](#k17), [K18](#k18) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/mcp_server/mcp_server.py`
- `backend/devops/src/erp_devops/api/assistant_mcp_server/assistant_mcp_server.py`
- `backend/devops/src/erp_devops/api/copy_mcp_server/copy_mcp_server.py`
- `backend/devops/src/erp_devops/api/a2a_agent/a2a_agent.py`
- `backend/devops/src/erp_devops/api/tool_runner/tool_runner.py`

**Done when:** `uv run --package erp-devops pytest backend/devops/tests/api -n 2` passes, as do `uv run ruff check backend/devops` and `uv run mypy backend/devops/src`.

**Brief:**

D590 (docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md) covers the public methods of the protocol classes: `call_tool` of the three MCP servers, `A2aAgent.card` and `ToolRunner.input_schema` take and return the free-form RootModels of K10. Their documents are kept in `root`. The JSON-RPC envelope and every answer on the wire stay as they are.
- `AssistantMcpServer.serve` wraps the raw arguments in `McpToolArguments`.
- `CopyMcpServer.call_tool` passes `arguments.root` on to the MCP SDK.
- `list_tools` and `ToolRunner.invoke` read `input_schema(tool).root`.
- `serve_card` answers `card.root`.

Private helpers may keep their dictionaries. Since K12, request bodies are `$ref`s to components, so `input_schema` must inline them like the other references (`REF_PREFIX`, `DEFS_PREFIX`), with no `#/components/` left. Update the docstrings, and log at each level that applies (AGENT.md, Logging). K05's tests are fixed: report a wrong one in `blocked_by` (TKT-19).

Interface (the tests and the code meet on it): Free-form models: `class <Name>(RootModel[Dict[str, JsonValue]])`, `model_config = ConfigDict(frozen=True)`, `root: Dict[str, JsonValue] = Field(default_factory=dict, ...)`. The `validate_root` validator turns None into `{}` and raises `SE<Name>InvalidRoot` for a non-mapping or a non-str key.
- `erp_models.schema.requests.assistant.tool_arguments.McpToolArguments` (exceptions in `erp_models.schema.requests.assistant.exceptions`: `SEInvalidMcpToolArgumentsException`, `SEMcpToolArgumentsInvalidRoot`)
- `erp_models.schema.responses.agent.card.A2aAgentCard` (exceptions in `erp_models.schema.responses.agent.exceptions`: `SEInvalidA2aAgentCardException`, `SEA2aAgentCardInvalidRoot`)
- `erp_models.schema.responses.agent.input_schema.ToolInputSchema` (exceptions in `erp_models.schema.responses.agent.exceptions`: `SEInvalidToolInputSchemaException`, `SEToolInputSchemaInvalidRoot`)

Classes:
- `erp_devops.api.mcp_server.mcp_server.McpServer(MountedApp)`: `@abstractmethod async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]`
- `erp_devops.api.assistant_mcp_server.assistant_mcp_server.AssistantMcpServer(McpServer)`: `async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]`. Its `serve` wraps the raw arguments in `McpToolArguments` before the call. The other members are unchanged.
- `erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer(McpServer)`: `async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]`, which passes `arguments.root` on to the MCP SDK. The other members are unchanged.
- `erp_devops.api.a2a_agent.a2a_agent.A2aAgent(MountedApp)`: `def card(self, url: str) -> A2aAgentCard`, with the same keys as today in `root`. `serve_card` answers `card.root` unchanged on the wire.
- `erp_devops.api.tool_runner.tool_runner.ToolRunner`: `def input_schema(self, tool: AssistantTool) -> ToolInputSchema`, with the same schema as today in `root`. `invoke` reads `.root`.

### <a id="k19"></a>K19: README and graph of backend/platform

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 4 | [K15](#k15) | none |

**Files** (only this task may change them in its wave):

- `backend/platform/README.md`
- `backend/platform/.graphify/graph.svg`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/platform` prints nothing.

**Brief:**

TKT-29 (docs/harness/rules/tkt-29.md): T1.51 changes `backend/platform`'s contract check. Update its README in the shape of the `readme` skill: `ContractRepository` reads, and `ContractService.check` takes, an `OpenApiDocument` RootModel of `erp_models.outputs.contract`, as D590 (docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md) states. Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/platform`. Leave the container READMEs alone.

### <a id="k20"></a>K20: README and graph of backend/shared/config

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 4 | [K16](#k16) | none |

**Files** (only this task may change them in its wave):

- `backend/shared/config/README.md`
- `backend/shared/config/.graphify/graph.svg`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/shared/config` prints nothing.

**Brief:**

TKT-29 (docs/harness/rules/tkt-29.md): T1.51 changes `erp_config`. Update its README in the shape of the `readme` skill: `EnvironmentOverrides.apply` takes and returns a `RawConfiguration` RootModel of `erp_models.configuration.raw`, as D590 (docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md) states. Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/config`. Do not edit `backend/shared/README.md`, a container that integration redraws.

### <a id="k17"></a>K17: AGENT.md (Typing, Pydantic models) and the conventions page for D590

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 5 | [K09](#k09), [K12](#k12), [K13](#k13), [K14](#k14), [K15](#k15), [K16](#k16) | none |

**Files** (only this task may change them in its wave):

- `AGENT.md`
- `docs/technical/architecture/conventions.md`

**Done when:** `uv run pytest tests/conventions -n 2` passes, `tests/conventions/signatures/test_signatures.py` included. AGENT.md and docs/technical/architecture/conventions.md state the D590 rule with a working link to D590.

**Brief:**

D590 (docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md), under Consequences, asks T1.51 to update AGENT.md's Typing and Pydantic models sections and the conventions page.

- **AGENT.md, Typing.** Add a bullet. No public method of a class and no FastAPI endpoint, in `backend/`, `plugins/` or `sdk/`, takes or returns `Dict[str, JsonValue]` (or `Mapping`, or an alias of either), alone or nested, nor types a generic base class with it. It takes a model of `erp_models` instead. Link D590 and say that it completes D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md).
- **AGENT.md, Pydantic models.** Add these points:
  - An endpoint takes its body as `payload: Annotated[<Model>, Body(...)]`, and its checks are the model's validators.
  - A repository's record is a model of `records/<domain>/`.
  - A free-form JSON document is a named `RootModel` whose `root` is the dictionary, with a `root` description and validator and no `extra="forbid"`. Name the placements of this ticket: `configuration/raw.py`, `configuration/platform/logger.py`, `outputs/contract/document.py`, `records/copy/company/source.py`, `schema/requests/assistant/tool_arguments.py`, and `schema/responses/agent/card.py` and `input_schema.py`.
- **docs/technical/architecture/conventions.md.** Add a bullet after the D587 one: a public method or an endpoint that takes or returns `Dict[str, JsonValue]`, alone or nested, and a generic base class typed with it. Private methods, the validators of `erp_models`, the `RootModel` bases, `tests/` and the harness are left out, and `FORCED_ANNOTATIONS` is the only allow-list. It is checked by `tests/conventions/signatures/`, which holds the signature scanner, as D590 says.

Use plain British English with no em dashes, and keep each page's style. Do not touch T1.36's pages (`docs/technical/delivery/ci-cd-and-stages.md`, `docs/technical/operations/devops.md`) or `docs/specs/`.

### <a id="k18"></a>K18: README and graph of backend/devops

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 5 | [K12](#k12), [K13](#k13), [K14](#k14) | none |

**Files** (only this task may change them in its wave):

- `backend/devops/README.md`
- `backend/devops/.graphify/graph.svg`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/devops` prints nothing.

**Brief:**

TKT-29 (docs/harness/rules/tkt-29.md): T1.51 changes the code of `backend/devops`, so update its README in the shape of the `readme` skill (`.claude/skills/readme/`). Say that the endpoints take typed request bodies whose models hold their checks, and that a refused body is answered 422 with `DEVOPS-REQUEST-01`, naming its fields on every route, never the values sent. Say that the MCP servers, the A2A card, the tool runner, the configuration and company-source repositories and `LogService` take and return models of `erp_models`, as D590 (docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md) states. Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/devops`. Do not edit the container READMEs (`backend/README.md`), which integration redraws.

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Tests of the D590 signature scanner (tests/conventions/signatures/)",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/conventions/signatures/test_signature_scanner.py",
      "tests/conventions/signatures/test_signatures.py"
    ],
    "brief": "Write the tests of the new convention rule of D590 (docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md), which completes D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md) and extends D587 (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md). The rule is listed on docs/technical/architecture/conventions.md. `tests/conventions/` already holds 5 Python files, so the rule gets its own sub-folder, `tests/conventions/signatures/`, like `tests/conventions/responses/`. Read `tests/conventions/responses/test_response_scanner.py` and `test_responses.py` and copy their shape: a `write(root, files)` helper that builds a fixture tree under `tmp_path` with `pyproject.toml` and `backend/demo/Dockerfile`, and the source files under `backend/demo/src/erp_demo/`.\n\n1. `test_signature_scanner.py`, class `TestSignatureScanner`. Give each breach its own fixture, and assert that the offender list of the right rule contains the expected name:\n   - A public method that takes `Dict[str, JsonValue]`, one that returns it, one with `Optional[Dict[str, JsonValue]]`, one with `List[...]`, one with `Union[...]`, one with `Mapping[str, JsonValue]`, one with a string annotation, and one with a module-level alias `JsonObject = Dict[str, JsonValue]`. Each is reported by `methods_with_json_dictionaries`.\n   - A FastAPI endpoint, a module-level `async def` decorated with `@router.post(...)`, whose body is `Annotated[Dict[str, JsonValue], Body()]`, and one that returns the dictionary. Both are reported by `endpoints_with_json_dictionaries`.\n   - A class `class R(BaseRepository[Dict[str, JsonValue], str, NoPayload, NoPayload, NoPayload])`, reported by `bases_with_json_dictionaries`.\n   - Clean cases that report nothing: a private method `_build` with the dictionary, a `@field_validator` and a `@model_validator` that take it, a `class Doc(RootModel[Dict[str, JsonValue]])` base, a method named in the `forced` allow-list passed to the constructor, a `Dict[str, str]` parameter, and a file that cannot be parsed. A file under `tests/` is not scanned.\n   - Each list is sorted.\n2. `test_signatures.py`, class `TestSignatures`. On the repository root, each of the three lists is `[]`. Use `FORCED_ANNOTATIONS` as the only allow-list, which is the constructor's default. This test passes only once K12 to K16 have converted the sites, and that is expected.\n\nThe tests must import and load before their hand-off (TKT-4). Use no docstrings, no banners and no import comments, and name each test as a sentence (AGENT.md, Tests).\n\nInterface (the tests and the code meet on it): Module `tests/conventions/signatures/signature_scanner.py`. Class `SignatureScanner`, with no base class: the D590 rules read from a tree. It never raises, and it skips a file that cannot be read or parsed.\n- `JSON_DICTIONARY_NAMES: ClassVar[FrozenSet[str]] = frozenset({\"Dict\", \"dict\", \"Mapping\"})`\n- `ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"get\", \"post\", \"put\", \"patch\", \"delete\", \"head\", \"options\", \"api_route\"})`\n- `VALIDATOR_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({\"field_validator\", \"model_validator\"})`\n- `FREE_FORM_BASES: ClassVar[FrozenSet[str]] = frozenset({\"RootModel\"})`\n- `def __init__(self, root: Path, forced: Optional[FrozenSet[str]] = None) -> None`. `forced` defaults to `FORCED_ANNOTATIONS` of `tests/conventions/helpers.py`. Attributes `root` and `forced`.\n- `def methods_with_json_dictionaries(self) -> List[str]`\n- `def endpoints_with_json_dictionaries(self) -> List[str]`\n- `def bases_with_json_dictionaries(self) -> List[str]`\n\nScope: the `src/` folders of `source_folders(root)` from `tests/conventions/helpers.py` under `backend/`, `plugins/` and `sdk/`, never `tests/`.\n\nEach list holds the offenders, sorted, each as `\"<posix path relative to root>:<line> <name>\"`. The name is `Class.method` for a method, the function name for an endpoint, and the class name for a base.\n\nAn annotation is a JSON dictionary when `Dict`, `dict` or `Mapping` (bare or as `typing.X`) is subscripted with `[str, JsonValue]` anywhere inside it: alone, or within `Optional`, `List`, `Union`, `Annotated`, `Sequence` or any other subscript, a string annotation included. A name that a module-level alias of the same file binds to such an annotation also counts (`X = Dict[str, JsonValue]` or `X: TypeAlias = ...`).\n\n- **Methods.** Every parameter and the return annotation of the methods of a class whose name does not start with `_`. A method decorated with `field_validator` or `model_validator`, or whose name is in `forced`, is skipped.\n- **Endpoints.** The parameters and return annotation of a module-level `def` or `async def` decorated with `@<x>.<route method>(...)`.\n- **Bases.** A base of a class subscripted with a JSON dictionary anywhere in its arguments, unless the base's name is in `FREE_FORM_BASES`.\n\nRepository test: `SignatureScanner(<repository root>)`, whose three lists are `[]`.",
    "done_when": "`uv run pytest tests/conventions/signatures --collect-only -q` collects every test with no import error. Once K09 has run, `uv run pytest tests/conventions/signatures/test_signature_scanner.py -n 2` passes.",
    "interface": "Module `tests/conventions/signatures/signature_scanner.py`. Class `SignatureScanner`, with no base class: the D590 rules read from a tree. It never raises, and it skips a file that cannot be read or parsed.\n- `JSON_DICTIONARY_NAMES: ClassVar[FrozenSet[str]] = frozenset({\"Dict\", \"dict\", \"Mapping\"})`\n- `ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"get\", \"post\", \"put\", \"patch\", \"delete\", \"head\", \"options\", \"api_route\"})`\n- `VALIDATOR_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({\"field_validator\", \"model_validator\"})`\n- `FREE_FORM_BASES: ClassVar[FrozenSet[str]] = frozenset({\"RootModel\"})`\n- `def __init__(self, root: Path, forced: Optional[FrozenSet[str]] = None) -> None`. `forced` defaults to `FORCED_ANNOTATIONS` of `tests/conventions/helpers.py`. Attributes `root` and `forced`.\n- `def methods_with_json_dictionaries(self) -> List[str]`\n- `def endpoints_with_json_dictionaries(self) -> List[str]`\n- `def bases_with_json_dictionaries(self) -> List[str]`\n\nScope: the `src/` folders of `source_folders(root)` from `tests/conventions/helpers.py` under `backend/`, `plugins/` and `sdk/`, never `tests/`.\n\nEach list holds the offenders, sorted, each as `\"<posix path relative to root>:<line> <name>\"`. The name is `Class.method` for a method, the function name for an endpoint, and the class name for a base.\n\nAn annotation is a JSON dictionary when `Dict`, `dict` or `Mapping` (bare or as `typing.X`) is subscripted with `[str, JsonValue]` anywhere inside it: alone, or within `Optional`, `List`, `Union`, `Annotated`, `Sequence` or any other subscript, a string annotation included. A name that a module-level alias of the same file binds to such an annotation also counts (`X = Dict[str, JsonValue]` or `X: TypeAlias = ...`).\n\n- **Methods.** Every parameter and the return annotation of the methods of a class whose name does not start with `_`. A method decorated with `field_validator` or `model_validator`, or whose name is in `forced`, is skipped.\n- **Endpoints.** The parameters and return annotation of a module-level `def` or `async def` decorated with `@<x>.<route method>(...)`.\n- **Bases.** A base of a class subscripted with a JSON dictionary anywhere in its arguments, unless the base's name is in `FREE_FORM_BASES`.\n\nRepository test: `SignatureScanner(<repository root>)`, whose three lists are `[]`.",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Tests of the free-form RootModels of erp_models",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/models/tests/configuration/test_raw.py",
      "backend/models/tests/configuration/platform/test_logger.py",
      "backend/models/tests/outputs/contract/test_document.py",
      "backend/models/tests/records/copy/company/test_source.py",
      "backend/models/tests/schema/requests/assistant/test_tool_arguments.py",
      "backend/models/tests/schema/responses/agent/test_card.py",
      "backend/models/tests/schema/responses/agent/test_input_schema.py"
    ],
    "brief": "D590 (docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md) makes each free-form JSON document a named `RootModel`, placed in the tree of D588 (docs/specs/06-decisions/technical/d588-erp-models-grouped-by-entity.md) and the kinds of docs/technical/architecture/repository-layout.md. Write one test file per model, mirroring its source path, each with one `Test<Model>` class holding the six tests of AGENT.md (Tests): `test_defaults`, `test_full_valid_construction`, `test_none_becomes_the_default`, `test_rejects_bad_values`, `test_rejects_unknown_keys` and `test_round_trip`. For a RootModel they mean the following:\n- `test_defaults`: `Model().root == {}`.\n- `test_full_valid_construction`: a nested document such as `{\"a\": 1, \"b\": {\"c\": [1, \"x\", None, True]}}` is kept as given.\n- `test_none_becomes_the_default`: `Model(None).root == {}`.\n- `test_rejects_bad_values`: parametrised on `[]`, `\"text\"`, `3`, `True`, each raising `SE<Model>InvalidRoot` through `pytest.raises`.\n- `test_rejects_unknown_keys`: a mapping with a non-string key (`{1: \"x\"}`) raises `SE<Model>InvalidRoot`.\n- `test_round_trip`: `model_validate(model.model_dump())` and `model_validate_json(model.model_dump_json())` give an equal model.\n\nAlso assert that each model is frozen. Import the exceptions from their package. Use no docstrings and no import comments. Read an existing test such as `backend/models/tests/schema/requests/assistant/test_tool_call.py` for the style. The tests must load before their hand-off (TKT-4).\n\nInterface (the tests and the code meet on it): Every model below has the same shape:\n- `class <Name>(RootModel[Dict[str, JsonValue]])` (pydantic), with `model_config = ConfigDict(frozen=True)`.\n- `root: Dict[str, JsonValue] = Field(default_factory=dict, description=...)`.\n- One `@field_validator(\"root\", mode=\"before\") def validate_root(cls, value: JsonValue) -> JsonValue`. It turns `None` into `{}`, returns a dict whose keys are all `str` unchanged, and raises `SE<Name>InvalidRoot` for anything else: a list, a str, a number, a bool, or a dict with a non-str key.\n- Its exceptions file holds `SEInvalid<Name>Exception(Exception)` first, then `SE<Name>InvalidRoot(SEInvalid<Name>Exception)`. Both are re-exported by the `exceptions` package's `__init__.py` in a sorted `__all__`.\n\nThe models:\n1. `erp_models.configuration.raw.RawConfiguration`: the raw configuration before validation. Exceptions from `erp_models.configuration.exceptions` (file `raw_configuration_exceptions.py`): `SEInvalidRawConfigurationException`, `SERawConfigurationInvalidRoot`.\n2. `erp_models.configuration.platform.logger.LoggerConfiguration`: the logging configuration (`conf/logger.yaml`). Exceptions from `erp_models.configuration.platform.exceptions` (file `logger_configuration_exceptions.py`): `SEInvalidLoggerConfigurationException`, `SELoggerConfigurationInvalidRoot`.\n3. `erp_models.outputs.contract.document.OpenApiDocument`: an OpenAPI document. Exceptions from `erp_models.outputs.contract.exceptions` (file `open_api_document_exceptions.py`): `SEInvalidOpenApiDocumentException`, `SEOpenApiDocumentInvalidRoot`.\n4. `erp_models.records.copy.company.source.CompanySource`: a company's live data, as `CompanySourceRepository` reads it. Exceptions from `erp_models.records.copy.company.exceptions` (file `company_source_exceptions.py`): `SEInvalidCompanySourceException`, `SECompanySourceInvalidRoot`.\n5. `erp_models.schema.requests.assistant.tool_arguments.McpToolArguments`: the arguments of one MCP tool call. Exceptions from `erp_models.schema.requests.assistant.exceptions` (file `mcp_tool_arguments_exceptions.py`): `SEInvalidMcpToolArgumentsException`, `SEMcpToolArgumentsInvalidRoot`.\n6. `erp_models.schema.responses.agent.card.A2aAgentCard`: the A2A agent card. Exceptions from the new package `erp_models.schema.responses.agent.exceptions` (file `a2a_agent_card_exceptions.py`): `SEInvalidA2aAgentCardException`, `SEA2aAgentCardInvalidRoot`.\n7. `erp_models.schema.responses.agent.input_schema.ToolInputSchema`: the JSON Schema of a tool's arguments. Exceptions from `erp_models.schema.responses.agent.exceptions` (file `tool_input_schema_exceptions.py`): `SEInvalidToolInputSchemaException`, `SEToolInputSchemaInvalidRoot`.",
    "done_when": "`uv run --package erp-models pytest backend/models/tests --collect-only -q` collects the seven files. Once K10 has run, `uv run --package erp-models pytest backend/models/tests/configuration backend/models/tests/outputs/contract backend/models/tests/records/copy/company backend/models/tests/schema/requests/assistant backend/models/tests/schema/responses/agent -n 2` passes.",
    "interface": "Every model below has the same shape:\n- `class <Name>(RootModel[Dict[str, JsonValue]])` (pydantic), with `model_config = ConfigDict(frozen=True)`.\n- `root: Dict[str, JsonValue] = Field(default_factory=dict, description=...)`.\n- One `@field_validator(\"root\", mode=\"before\") def validate_root(cls, value: JsonValue) -> JsonValue`. It turns `None` into `{}`, returns a dict whose keys are all `str` unchanged, and raises `SE<Name>InvalidRoot` for anything else: a list, a str, a number, a bool, or a dict with a non-str key.\n- Its exceptions file holds `SEInvalid<Name>Exception(Exception)` first, then `SE<Name>InvalidRoot(SEInvalid<Name>Exception)`. Both are re-exported by the `exceptions` package's `__init__.py` in a sorted `__all__`.\n\nThe models:\n1. `erp_models.configuration.raw.RawConfiguration`: the raw configuration before validation. Exceptions from `erp_models.configuration.exceptions` (file `raw_configuration_exceptions.py`): `SEInvalidRawConfigurationException`, `SERawConfigurationInvalidRoot`.\n2. `erp_models.configuration.platform.logger.LoggerConfiguration`: the logging configuration (`conf/logger.yaml`). Exceptions from `erp_models.configuration.platform.exceptions` (file `logger_configuration_exceptions.py`): `SEInvalidLoggerConfigurationException`, `SELoggerConfigurationInvalidRoot`.\n3. `erp_models.outputs.contract.document.OpenApiDocument`: an OpenAPI document. Exceptions from `erp_models.outputs.contract.exceptions` (file `open_api_document_exceptions.py`): `SEInvalidOpenApiDocumentException`, `SEOpenApiDocumentInvalidRoot`.\n4. `erp_models.records.copy.company.source.CompanySource`: a company's live data, as `CompanySourceRepository` reads it. Exceptions from `erp_models.records.copy.company.exceptions` (file `company_source_exceptions.py`): `SEInvalidCompanySourceException`, `SECompanySourceInvalidRoot`.\n5. `erp_models.schema.requests.assistant.tool_arguments.McpToolArguments`: the arguments of one MCP tool call. Exceptions from `erp_models.schema.requests.assistant.exceptions` (file `mcp_tool_arguments_exceptions.py`): `SEInvalidMcpToolArgumentsException`, `SEMcpToolArgumentsInvalidRoot`.\n6. `erp_models.schema.responses.agent.card.A2aAgentCard`: the A2A agent card. Exceptions from the new package `erp_models.schema.responses.agent.exceptions` (file `a2a_agent_card_exceptions.py`): `SEInvalidA2aAgentCardException`, `SEA2aAgentCardInvalidRoot`.\n7. `erp_models.schema.responses.agent.input_schema.ToolInputSchema`: the JSON Schema of a tool's arguments. Exceptions from `erp_models.schema.responses.agent.exceptions` (file `tool_input_schema_exceptions.py`): `SEInvalidToolInputSchemaException`, `SEToolInputSchemaInvalidRoot`.",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Tests of the request-body models and of DevOpsAgentRun's schema mode",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/models/tests/schema/requests/github/vulnerability_case/body/test_creation.py",
      "backend/models/tests/schema/requests/github/vulnerability_case/body/test_change.py",
      "backend/models/tests/schema/requests/github/vulnerability_case/body/test_fix.py",
      "backend/models/tests/schema/requests/request/vote/test_ballot.py",
      "backend/models/tests/schema/requests/spend/budget/test_setting.py",
      "backend/models/tests/records/agent/devops_agent/run/test_run.py",
      "backend/models/tests/schema/requests/github/vulnerability_case/test_creation.py",
      "backend/models/tests/schema/requests/github/vulnerability_case/test_change.py",
      "backend/models/tests/schema/requests/github/vulnerability_case/test_fix.py"
    ],
    "brief": "Under D590 (docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md), each endpoint takes its body as a model, and the checks it made by hand move into that model's validators. Five bodies need a new model in `schema/requests/<domain>/` (D588, docs/specs/06-decisions/technical/d588-erp-models-grouped-by-entity.md).\n\nWrite one `Test<Model>` per model, each with the six tests of AGENT.md (Tests). For a model without a default, follow the existing tests of such models, for example `backend/models/tests/schema/requests/copy/` and `backend/models/tests/schema/requests/github/vulnerability_case/test_creation.py`.\n\n`backend/models/tests/schema/requests/github/vulnerability_case` already holds 4 of 5 files, so the three body tests go in its `body/` sub-folder. Cover these cases:\n- **The vulnerability-case bodies** refuse a `changed_by` key and any unknown key with a pydantic `ValidationError`. They hold the field rules that `VulnerabilityCaseCreation`, `VulnerabilityCaseChange` and `VulnerabilityCaseFix` hold today, each raising the body's field exception.\n- **The existing `test_creation.py`, `test_change.py` and `test_fix.py`** of `backend/models/tests/schema/requests/github/vulnerability_case`: update them to the subclasses. A bad field now raises the body's field exception (for example `SEVulnerabilityCaseCreationBodyInvalidAdvisory`), a bad `changed_by` still raises `SEVulnerabilityCaseCreationInvalidChangedBy`, and add a test that each model is a subclass of its body model and that `SEInvalidVulnerabilityCaseCreationException` is a subclass of `SEInvalidVulnerabilityCaseCreationBodyException` (same for Change and Fix). Keep the six tests of each class.\n- **`VoteBallot`** refuses `True`, `\"41\"`, `0`, `-1` and `None` for `request_id` with `SEVoteBallotInvalidRequestId`, and an extra key with `ValidationError`.\n- **`BudgetSetting`** accepts `12`, `\"12.50\"` and `\" 7 \"`, giving a `Decimal`. It refuses `True`, `1.5` (a float), `\"abc\"`, `None` and a list with `SEBudgetSettingInvalidAmountEur`, and an extra key with `ValidationError`.\n\nIn the existing `backend/models/tests/records/agent/devops_agent/run/test_run.py`, add a test that `DevOpsAgentRun.model_json_schema(mode=\"validation\") == DevOpsAgentRun.model_json_schema(mode=\"serialization\")`. This keeps its OpenAPI component named `DevOpsAgentRun` once it is also a request body. Keep the other tests of that file unchanged.\n\nImport the exceptions from their packages. The tests must load before their hand-off (TKT-4).\n\nInterface (the tests and the code meet on it): Each body model is `pydantic.BaseModel` with `model_config = ConfigDict(extra=\"forbid\", validate_default=True, frozen=True)`. Every field has `Field(description=...)` and a `@field_validator(<field>, mode=\"before\") def validate_<field>(cls, value: JsonValue) -> JsonValue` that raises the field's exception. Each exceptions file holds `SEInvalid<Model>Exception(Exception)` first, then the field exceptions sorted by name, all re-exported by its `exceptions` package in a sorted `__all__`.\n\n1. `erp_models.schema.requests.github.vulnerability_case.body.creation.VulnerabilityCaseCreationBody`. Fields: `advisory: str` (a non-empty text, stripped), `severity: VulnerabilitySeverity` (from `erp_models.records.github.vulnerability_case.enums`, given as one of its values), `exploited: bool = False` (None becomes False, a non-bool is refused). No `changed_by`. Exceptions from `erp_models.schema.requests.github.vulnerability_case.body.exceptions` (file `vulnerability_case_creation_body_exceptions.py`): `SEInvalidVulnerabilityCaseCreationBodyException`, `SEVulnerabilityCaseCreationBodyInvalidAdvisory`, `SEVulnerabilityCaseCreationBodyInvalidExploited`, `SEVulnerabilityCaseCreationBodyInvalidSeverity`.\n2. `erp_models.schema.requests.github.vulnerability_case.body.change.VulnerabilityCaseChangeBody`. Fields: `severity: Optional[VulnerabilitySeverity] = None` and `exploited: Optional[bool] = None`, with today's rules of `VulnerabilityCaseChange`. No `changed_by`. Exceptions (file `vulnerability_case_change_body_exceptions.py`): `SEInvalidVulnerabilityCaseChangeBodyException`, `SEVulnerabilityCaseChangeBodyInvalidExploited`, `SEVulnerabilityCaseChangeBodyInvalidSeverity`.\n3. `erp_models.schema.requests.github.vulnerability_case.body.fix.VulnerabilityCaseFixBody`. Fields: `release: str` (matching `RELEASE_PATTERN: ClassVar[str] = r\"^\\d+\\.\\d+\\.\\d+$\"`), `released_at: datetime` and `failing_test: str` (a non-empty text), with today's rules of `VulnerabilityCaseFix`. No `changed_by`. Exceptions (file `vulnerability_case_fix_body_exceptions.py`): `SEInvalidVulnerabilityCaseFixBodyException`, `SEVulnerabilityCaseFixBodyInvalidFailingTest`, `SEVulnerabilityCaseFixBodyInvalidRelease`, `SEVulnerabilityCaseFixBodyInvalidReleasedAt`.\n   **No rule is written twice (the person's request, 2026-12-10).** Each field and its validator exists once, in the body model. The existing `VulnerabilityCaseCreation`, `VulnerabilityCaseChange` and `VulnerabilityCaseFix` (same modules as today) subclass their body model and add only `changed_by: str` with its `validate_changed_by`, keeping `extra=\"forbid\"`, `validate_default=True` and `frozen=True`. Their exceptions files keep only the base and the `changed_by` exception: `SEInvalidVulnerabilityCaseCreationException(SEInvalidVulnerabilityCaseCreationBodyException)` and `SEVulnerabilityCaseCreationInvalidChangedBy`, and the same for `Change` and `Fix`. The former field exceptions of the three models (`SEVulnerabilityCaseCreationInvalidAdvisory`, `...InvalidSeverity`, `...InvalidExploited`, `SEVulnerabilityCaseChangeInvalidSeverity`, `...InvalidExploited`, `SEVulnerabilityCaseFixInvalidRelease`, `...InvalidReleasedAt`, `...InvalidFailingTest`) are removed: a bad field of `VulnerabilityCaseCreation` raises the body's field exception, which its base still catches through `SEInvalidVulnerabilityCaseCreationBodyException`.\n4. `erp_models.schema.requests.request.vote.ballot.VoteBallot`. `REQUEST_ID_MIN: ClassVar[int] = 1`. Field `request_id: int`: a bool, a non-int (a str included) and a value below `REQUEST_ID_MIN` are refused. Exceptions from `erp_models.schema.requests.request.vote.exceptions` (file `vote_ballot_exceptions.py`): `SEInvalidVoteBallotException`, `SEVoteBallotInvalidRequestId`.\n5. `erp_models.schema.requests.spend.budget.setting.BudgetSetting`. Field `amount_eur: Decimal`: an int or a str (stripped) parsed with `Decimal`. A bool, a float, None, any other type and an unparsable text are refused. Exceptions from `erp_models.schema.requests.spend.budget.exceptions` (file `budget_setting_exceptions.py`): `SEInvalidBudgetSettingException`, `SEBudgetSettingInvalidAmountEur`.\n6. `erp_models.records.agent.devops_agent.run.run.DevOpsAgentRun` keeps every field and validator, and adds `json_schema_mode_override=\"serialization\"` to its `model_config`. Its validation and serialization JSON schemas are then equal.",
    "done_when": "The six files are collected with no import error by `uv run --package erp-models pytest backend/models/tests --collect-only -q`. Once K11 has run, `uv run --package erp-models pytest backend/models/tests/schema/requests backend/models/tests/records/agent -n 2` passes.",
    "interface": "Each body model is `pydantic.BaseModel` with `model_config = ConfigDict(extra=\"forbid\", validate_default=True, frozen=True)`. Every field has `Field(description=...)` and a `@field_validator(<field>, mode=\"before\") def validate_<field>(cls, value: JsonValue) -> JsonValue` that raises the field's exception. Each exceptions file holds `SEInvalid<Model>Exception(Exception)` first, then the field exceptions sorted by name, all re-exported by its `exceptions` package in a sorted `__all__`.\n\n1. `erp_models.schema.requests.github.vulnerability_case.body.creation.VulnerabilityCaseCreationBody`. Fields: `advisory: str` (a non-empty text, stripped), `severity: VulnerabilitySeverity` (from `erp_models.records.github.vulnerability_case.enums`, given as one of its values), `exploited: bool = False` (None becomes False, a non-bool is refused). No `changed_by`. Exceptions from `erp_models.schema.requests.github.vulnerability_case.body.exceptions` (file `vulnerability_case_creation_body_exceptions.py`): `SEInvalidVulnerabilityCaseCreationBodyException`, `SEVulnerabilityCaseCreationBodyInvalidAdvisory`, `SEVulnerabilityCaseCreationBodyInvalidExploited`, `SEVulnerabilityCaseCreationBodyInvalidSeverity`.\n2. `erp_models.schema.requests.github.vulnerability_case.body.change.VulnerabilityCaseChangeBody`. Fields: `severity: Optional[VulnerabilitySeverity] = None` and `exploited: Optional[bool] = None`, with today's rules of `VulnerabilityCaseChange`. No `changed_by`. Exceptions (file `vulnerability_case_change_body_exceptions.py`): `SEInvalidVulnerabilityCaseChangeBodyException`, `SEVulnerabilityCaseChangeBodyInvalidExploited`, `SEVulnerabilityCaseChangeBodyInvalidSeverity`.\n3. `erp_models.schema.requests.github.vulnerability_case.body.fix.VulnerabilityCaseFixBody`. Fields: `release: str` (matching `RELEASE_PATTERN: ClassVar[str] = r\"^\\d+\\.\\d+\\.\\d+$\"`), `released_at: datetime` and `failing_test: str` (a non-empty text), with today's rules of `VulnerabilityCaseFix`. No `changed_by`. Exceptions (file `vulnerability_case_fix_body_exceptions.py`): `SEInvalidVulnerabilityCaseFixBodyException`, `SEVulnerabilityCaseFixBodyInvalidFailingTest`, `SEVulnerabilityCaseFixBodyInvalidRelease`, `SEVulnerabilityCaseFixBodyInvalidReleasedAt`.\n   **No rule is written twice (the person's request, 2026-12-10).** Each field and its validator exists once, in the body model. The existing `VulnerabilityCaseCreation`, `VulnerabilityCaseChange` and `VulnerabilityCaseFix` (same modules as today) subclass their body model and add only `changed_by: str` with its `validate_changed_by`, keeping `extra=\"forbid\"`, `validate_default=True` and `frozen=True`. Their exceptions files keep only the base and the `changed_by` exception: `SEInvalidVulnerabilityCaseCreationException(SEInvalidVulnerabilityCaseCreationBodyException)` and `SEVulnerabilityCaseCreationInvalidChangedBy`, and the same for `Change` and `Fix`. The former field exceptions of the three models (`SEVulnerabilityCaseCreationInvalidAdvisory`, `...InvalidSeverity`, `...InvalidExploited`, `SEVulnerabilityCaseChangeInvalidSeverity`, `...InvalidExploited`, `SEVulnerabilityCaseFixInvalidRelease`, `...InvalidReleasedAt`, `...InvalidFailingTest`) are removed: a bad field of `VulnerabilityCaseCreation` raises the body's field exception, which its base still catches through `SEInvalidVulnerabilityCaseCreationBodyException`.\n4. `erp_models.schema.requests.request.vote.ballot.VoteBallot`. `REQUEST_ID_MIN: ClassVar[int] = 1`. Field `request_id: int`: a bool, a non-int (a str included) and a value below `REQUEST_ID_MIN` are refused. Exceptions from `erp_models.schema.requests.request.vote.exceptions` (file `vote_ballot_exceptions.py`): `SEInvalidVoteBallotException`, `SEVoteBallotInvalidRequestId`.\n5. `erp_models.schema.requests.spend.budget.setting.BudgetSetting`. Field `amount_eur: Decimal`: an int or a str (stripped) parsed with `Decimal`. A bool, a float, None, any other type and an unparsable text are refused. Exceptions from `erp_models.schema.requests.spend.budget.exceptions` (file `budget_setting_exceptions.py`): `SEInvalidBudgetSettingException`, `SEBudgetSettingInvalidAmountEur`.\n6. `erp_models.records.agent.devops_agent.run.run.DevOpsAgentRun` keeps every field and validator, and adds `json_schema_mode_override=\"serialization\"` to its `model_config`. Its validation and serialization JSON schemas are then equal.",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "API tests: typed request bodies, 422 problems and the OpenAPI request schemas of devops",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/api/test_openapi.py",
      "backend/devops/tests/api/v1/agent/devops_agent/test_rights.py",
      "backend/devops/tests/api/v1/agent/devops_agent/test_run.py",
      "backend/devops/tests/api/v1/copy/test_copy.py",
      "backend/devops/tests/api/v1/github/vulnerability_case/test_create.py",
      "backend/devops/tests/api/v1/request/status/customer/test_rating.py",
      "backend/devops/tests/api/v1/request/status/customer/test_comments.py",
      "backend/devops/tests/api/v1/request/vote/test_votes.py",
      "backend/devops/tests/api/v1/spend/budget/test_budget.py"
    ],
    "brief": "D590 (docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md) gives each of the 14 endpoints that read their body as a dictionary a typed body. The HTTP contract stays (D585, docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md, and D587, docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md): every path, method, status, problem code, field name, tag, operationId and response schema. Only the request schemas are added. A refused body is still answered 422 with `DEVOPS-REQUEST-01`, in `application/problem+json`, and now names its fields on every route, never the values sent. Extend the existing tests, and add no new file to the folders at 5 of 5. Reuse each file's fixtures and helpers.\n\n1. **`test_openapi.py`.** Add `REQUEST_BODIES`, the 14 operations with their body models, and a test that each operation has `requestBody.content[\"application/json\"].schema` with a `$ref` whose last segment, minus an optional `-Input` suffix, is the model:\n   - post `/v1/agent-runs`: `DevOpsAgentRun`\n   - post `/v1/agent-runs/reads`: `ReadRequest`\n   - post `/v1/agent-rights`: `RightChange`\n   - post `/v1/copies`: `RefreshRequest`\n   - post `/v1/vulnerability-cases`: `VulnerabilityCaseCreationBody`\n   - patch `/v1/vulnerability-cases/{advisory}`: `VulnerabilityCaseChangeBody`\n   - post `/v1/vulnerability-cases/{advisory}/confirmation`: `VulnerabilityCaseChangeBody`\n   - post `/v1/vulnerability-cases/{advisory}/fix`: `VulnerabilityCaseFixBody`\n   - post `/v1/request-statuses/github-events`: `GithubRequestEvent`\n   - post `/v1/request-statuses/{request_id}/factory-offer/choice`: `OfferChoosing`\n   - post `/v1/request-statuses/{request_id}/comments`: `CommentPosting`\n   - put `/v1/request-statuses/{request_id}/rating`: `RatingGiving`\n   - post `/v1/request-votes`: `VoteBallot`\n   - put `/v1/requests/{request_id}/budget`: `BudgetSetting`\n\n   Add a strict test that the response `$ref` of each `ENDPOINTS` row ends exactly in its model, with no `-Output` suffix. Add a test that no operation's request body is an untyped object (no schema without `$ref`). Keep the existing tests.\n2. **Refused bodies and the fields they name.** Assert status 422, `body[\"code\"] == \"DEVOPS-REQUEST-01\"` and the `application/problem+json` content type, and these fields:\n   - `test_run.py`: an unknown key such as `{\"unknown\": 1}` names `[\"unknown\"]`, and a missing `run_id` names `[\"run_id\"]`.\n   - `test_copy.py`: a missing `company_id` names `[\"company_id\"]`.\n   - `test_votes.py`: `{}`, `{\"request_id\": 0}`, `True` and `\"forty-one\"` each name `[\"request_id\"]`, and an extra key names it.\n   - `test_rights.py`: an invalid change is answered with the problem, `DEVOPS-REQUEST-01`, naming the fields at fault.\n   - `test_budget.py`: `{\"amount_eur\": 1.5}` names `[\"amount_eur\"]` and `{\"amount_eur\": 10, \"extra\": 1}` names `[\"extra\"]`.\n   - `test_rating.py` and `test_comments.py`: a refused customer body names its fields (for example `[\"rating\"]`, `[\"text\"]`) and never quotes what was sent.\n   - `test_create.py`: a body with `changed_by` is refused naming `[\"changed_by\"]`.\n\nThe tests must load before their hand-off (TKT-4), and pass once K12 has run.\n\nInterface (the tests and the code meet on it): Endpoints of `erp_devops.api.v1`. Each keeps its path, method, decorator, tags, summary, response model and the other parameters listed in T1.49's interface. Only the body parameter changes type:\n- `agent.devops_agent.record_run(payload: Annotated[DevOpsAgentRun, Body(description=\"The record of one agent run.\")], service, budgets, logger) -> DevOpsAgentRun`\n- `agent.devops_agent.authorise_read(payload: Annotated[ReadRequest, Body(description=\"The read an agent asks to make.\")], response: Response, service, logger) -> AuditEntry`\n- `agent.devops_agent.change_right(body: Annotated[RightChange, Body()], service, logger) -> DevOpsAgentRight`\n- `copy.copy.refresh(payload: Annotated[RefreshRequest, Body(description=\"The company and run to copy.\")], copies, logger) -> CopySummary`\n- `github.vulnerability_case.create_case(request: Request, payload: Annotated[VulnerabilityCaseCreationBody, Body(description=\"The case to report.\")], service, logger) -> VulnerabilityCaseItem`\n- `github.vulnerability_case.change(request: Request, advisory: str, payload: Annotated[VulnerabilityCaseChangeBody, Body(description=\"The severity and the exploitation.\")], service, logger) -> VulnerabilityCaseItem`\n- `github.vulnerability_case.confirm(request: Request, advisory: str, payload: Annotated[VulnerabilityCaseChangeBody, Body(description=\"The severity and the exploitation.\")], service, logger) -> VulnerabilityCaseItem`\n- `github.vulnerability_case.record_fix(request: Request, advisory: str, payload: Annotated[VulnerabilityCaseFixBody, Body(description=\"The release, its time and the failing test.\")], service, logger) -> VulnerabilityCaseItem`\n- `request.status.record_event(payload: Annotated[GithubRequestEvent, Body(description=\"The GitHub event on a request.\")], service, logger) -> List[RequestStatus]`\n- `request.status.choose_factory_offer(company, request_id, payload: Annotated[OfferChoosing, Body(description=\"The choice: accepted or declined.\")], service, logger) -> FactoryOffer`\n- `request.status.add_comment(company, request_id, payload: Annotated[CommentPosting, Body(description=\"The comment: its text.\")], service, logger) -> RequestComment`\n- `request.status.rate(company, request_id, payload: Annotated[RatingGiving, Body(description=\"The rating, from 1 to 5.\")], service, logger) -> RequestRating`\n- `request.vote.cast(company, payload: Annotated[VoteBallot, Body(description=\"The vote: the number of the declined request.\")], votes, logger) -> RequestVoteReceipt`\n- `spend.budget.set_budget(request: Request, request_id, payload: Annotated[BudgetSetting, Body(description=\"The budget: its amount in euros.\")], budgets, logger) -> BudgetVersion`\n\nThe vulnerability-case endpoints build `VulnerabilityCaseCreation`, `VulnerabilityCaseChange` and `VulnerabilityCaseFix` from the body and `changed_by` from the role header. `cast` builds `VoteCasting(request=payload.request_id, company=company)`. `set_budget` passes `payload.amount_eur`.\n\nModels:\n- `VulnerabilityCaseCreationBody`, `VulnerabilityCaseChangeBody` and `VulnerabilityCaseFixBody`, in `erp_models.schema.requests.github.vulnerability_case.body.{creation,change,fix}`, are the bodies without `changed_by`, with `extra=\"forbid\"`.\n- `VoteBallot` (`erp_models.schema.requests.request.vote.ballot`) has `request_id: int >= 1`, and raises `SEVoteBallotInvalidRequestId` under the base `SEInvalidVoteBallotException`.\n- `BudgetSetting` (`erp_models.schema.requests.spend.budget.setting`) has `amount_eur: Decimal`, and raises `SEBudgetSettingInvalidAmountEur` under the base `SEInvalidBudgetSettingException`.\n- `DevOpsAgentRun` has `json_schema_mode_override=\"serialization\"`, so its component stays `DevOpsAgentRun`.\n\n`erp_devops.api.exception_handlers.run_problem.RunProblemHandler(OperationProblemHandler)` gains:\n- No route list: a `RequestValidationError` on any route names the sorted, distinct `str(loc[1])` of its errors whose `loc` starts with `\"body\"` and has a second item, and never a value that was sent (BR-F25-12). The answer has a `fields` key whenever at least one body field is named (the person's request, 2026-12-10).\n- `UNNAMED_BODIES` is removed: a refused customer body (`CommentPosting`, `OfferChoosing`, `RatingGiving`) names its fields too, never their values.\n- `FIELD_ERRORS` adds `SEInvalidVoteBallotException`, so a field is named after the class name, as `request_id`.\n- `INVALID_REQUESTS` adds `SEInvalidRightChangeException`, `SEInvalidVulnerabilityCaseCreationBodyException`, `SEInvalidVulnerabilityCaseChangeBodyException`, `SEInvalidVulnerabilityCaseFixBodyException` (which also catch the errors of the three subclasses), `SEInvalidBudgetSettingException` and `SEInvalidVoteBallotException`.\n- `async def handle_invalid(self, request: Request, error: Exception) -> JSONResponse` keeps its signature, status 422 and code `DEVOPS-REQUEST-01`. The naming of a pydantic `ValidationError` is unchanged, but for `UNNAMED_BODIES`, which is removed.\n\n`backend/devops/tests/api/openapi-before.json` is regenerated, with only request bodies and their schemas added.",
    "done_when": "`uv run --package erp-devops pytest backend/devops/tests/api --collect-only -q` collects with no error. Once K12 has run, `uv run --package erp-devops pytest backend/devops/tests/api -n 2` passes.",
    "interface": "Endpoints of `erp_devops.api.v1`. Each keeps its path, method, decorator, tags, summary, response model and the other parameters listed in T1.49's interface. Only the body parameter changes type:\n- `agent.devops_agent.record_run(payload: Annotated[DevOpsAgentRun, Body(description=\"The record of one agent run.\")], service, budgets, logger) -> DevOpsAgentRun`\n- `agent.devops_agent.authorise_read(payload: Annotated[ReadRequest, Body(description=\"The read an agent asks to make.\")], response: Response, service, logger) -> AuditEntry`\n- `agent.devops_agent.change_right(body: Annotated[RightChange, Body()], service, logger) -> DevOpsAgentRight`\n- `copy.copy.refresh(payload: Annotated[RefreshRequest, Body(description=\"The company and run to copy.\")], copies, logger) -> CopySummary`\n- `github.vulnerability_case.create_case(request: Request, payload: Annotated[VulnerabilityCaseCreationBody, Body(description=\"The case to report.\")], service, logger) -> VulnerabilityCaseItem`\n- `github.vulnerability_case.change(request: Request, advisory: str, payload: Annotated[VulnerabilityCaseChangeBody, Body(description=\"The severity and the exploitation.\")], service, logger) -> VulnerabilityCaseItem`\n- `github.vulnerability_case.confirm(request: Request, advisory: str, payload: Annotated[VulnerabilityCaseChangeBody, Body(description=\"The severity and the exploitation.\")], service, logger) -> VulnerabilityCaseItem`\n- `github.vulnerability_case.record_fix(request: Request, advisory: str, payload: Annotated[VulnerabilityCaseFixBody, Body(description=\"The release, its time and the failing test.\")], service, logger) -> VulnerabilityCaseItem`\n- `request.status.record_event(payload: Annotated[GithubRequestEvent, Body(description=\"The GitHub event on a request.\")], service, logger) -> List[RequestStatus]`\n- `request.status.choose_factory_offer(company, request_id, payload: Annotated[OfferChoosing, Body(description=\"The choice: accepted or declined.\")], service, logger) -> FactoryOffer`\n- `request.status.add_comment(company, request_id, payload: Annotated[CommentPosting, Body(description=\"The comment: its text.\")], service, logger) -> RequestComment`\n- `request.status.rate(company, request_id, payload: Annotated[RatingGiving, Body(description=\"The rating, from 1 to 5.\")], service, logger) -> RequestRating`\n- `request.vote.cast(company, payload: Annotated[VoteBallot, Body(description=\"The vote: the number of the declined request.\")], votes, logger) -> RequestVoteReceipt`\n- `spend.budget.set_budget(request: Request, request_id, payload: Annotated[BudgetSetting, Body(description=\"The budget: its amount in euros.\")], budgets, logger) -> BudgetVersion`\n\nThe vulnerability-case endpoints build `VulnerabilityCaseCreation`, `VulnerabilityCaseChange` and `VulnerabilityCaseFix` from the body and `changed_by` from the role header. `cast` builds `VoteCasting(request=payload.request_id, company=company)`. `set_budget` passes `payload.amount_eur`.\n\nModels:\n- `VulnerabilityCaseCreationBody`, `VulnerabilityCaseChangeBody` and `VulnerabilityCaseFixBody`, in `erp_models.schema.requests.github.vulnerability_case.body.{creation,change,fix}`, are the bodies without `changed_by`, with `extra=\"forbid\"`.\n- `VoteBallot` (`erp_models.schema.requests.request.vote.ballot`) has `request_id: int >= 1`, and raises `SEVoteBallotInvalidRequestId` under the base `SEInvalidVoteBallotException`.\n- `BudgetSetting` (`erp_models.schema.requests.spend.budget.setting`) has `amount_eur: Decimal`, and raises `SEBudgetSettingInvalidAmountEur` under the base `SEInvalidBudgetSettingException`.\n- `DevOpsAgentRun` has `json_schema_mode_override=\"serialization\"`, so its component stays `DevOpsAgentRun`.\n\n`erp_devops.api.exception_handlers.run_problem.RunProblemHandler(OperationProblemHandler)` gains:\n- No route list: a `RequestValidationError` on any route names the sorted, distinct `str(loc[1])` of its errors whose `loc` starts with `\"body\"` and has a second item, and never a value that was sent (BR-F25-12). The answer has a `fields` key whenever at least one body field is named (the person's request, 2026-12-10).\n- `UNNAMED_BODIES` is removed: a refused customer body (`CommentPosting`, `OfferChoosing`, `RatingGiving`) names its fields too, never their values.\n- `FIELD_ERRORS` adds `SEInvalidVoteBallotException`, so a field is named after the class name, as `request_id`.\n- `INVALID_REQUESTS` adds `SEInvalidRightChangeException`, `SEInvalidVulnerabilityCaseCreationBodyException`, `SEInvalidVulnerabilityCaseChangeBodyException`, `SEInvalidVulnerabilityCaseFixBodyException` (which also catch the errors of the three subclasses), `SEInvalidBudgetSettingException` and `SEInvalidVoteBallotException`.\n- `async def handle_invalid(self, request: Request, error: Exception) -> JSONResponse` keeps its signature, status 422 and code `DEVOPS-REQUEST-01`. The naming of a pydantic `ValidationError` is unchanged, but for `UNNAMED_BODIES`, which is removed.\n\n`backend/devops/tests/api/openapi-before.json` is regenerated, with only request bodies and their schemas added.",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "Tests of the devops protocol classes: MCP call_tool, A2A card, tool input schema",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/api/mcp_server/mcp_server_no_tool.py",
      "backend/devops/tests/api/mcp_server/test_mcp_server.py",
      "backend/devops/tests/api/a2a_agent/test_a2a_agent_card.py",
      "backend/devops/tests/api/tool_runner/test_tool_runner_schema.py"
    ],
    "brief": "D590 (docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md) covers the public methods of the protocol classes. The three `call_tool(name, arguments)` take a `McpToolArguments`, `A2aAgent.card` returns an `A2aAgentCard`, and `ToolRunner.input_schema` returns a `ToolInputSchema`. Each is a RootModel of a free-form document. The A2A and MCP endpoints keep their JSON-RPC envelope, and the answers on the wire do not change.\n\n- `mcp_server_no_tool.py`: change `NoToolServer.call_tool` to the new signature.\n- `test_mcp_server.py`: add a test that calls a subclass's `call_tool` with a `McpToolArguments`.\n- `test_a2a_agent_card.py`: keep the HTTP tests. Add one that `A2aAgent(runner).card(\"http://x/a2a/\")` returns an `A2aAgentCard` whose `root` has `protocolVersion`, `name`, `url` and one skill per catalogued tool. Build the runner as the folder's helpers or conftest do.\n- `test_tool_runner_schema.py`: read the schema through `.root`, assert the return is a `ToolInputSchema`, and keep the existing checks (`properties`, no `#/components/`).\n\nThe folders `a2a_agent` and `tool_runner` hold 5 of 5 files, so add no file there. The tests must load before their hand-off (TKT-4).\n\nInterface (the tests and the code meet on it): Free-form models: `class <Name>(RootModel[Dict[str, JsonValue]])`, `model_config = ConfigDict(frozen=True)`, `root: Dict[str, JsonValue] = Field(default_factory=dict, ...)`. The `validate_root` validator turns None into `{}` and raises `SE<Name>InvalidRoot` for a non-mapping or a non-str key.\n- `erp_models.schema.requests.assistant.tool_arguments.McpToolArguments` (exceptions in `erp_models.schema.requests.assistant.exceptions`: `SEInvalidMcpToolArgumentsException`, `SEMcpToolArgumentsInvalidRoot`)\n- `erp_models.schema.responses.agent.card.A2aAgentCard` (exceptions in `erp_models.schema.responses.agent.exceptions`: `SEInvalidA2aAgentCardException`, `SEA2aAgentCardInvalidRoot`)\n- `erp_models.schema.responses.agent.input_schema.ToolInputSchema` (exceptions in `erp_models.schema.responses.agent.exceptions`: `SEInvalidToolInputSchemaException`, `SEToolInputSchemaInvalidRoot`)\n\nClasses:\n- `erp_devops.api.mcp_server.mcp_server.McpServer(MountedApp)`: `@abstractmethod async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]`\n- `erp_devops.api.assistant_mcp_server.assistant_mcp_server.AssistantMcpServer(McpServer)`: `async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]`. Its `serve` wraps the raw arguments in `McpToolArguments` before the call. The other members are unchanged.\n- `erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer(McpServer)`: `async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]`, which passes `arguments.root` on to the MCP SDK. The other members are unchanged.\n- `erp_devops.api.a2a_agent.a2a_agent.A2aAgent(MountedApp)`: `def card(self, url: str) -> A2aAgentCard`, with the same keys as today in `root`. `serve_card` answers `card.root` unchanged on the wire.\n- `erp_devops.api.tool_runner.tool_runner.ToolRunner`: `def input_schema(self, tool: AssistantTool) -> ToolInputSchema`, with the same schema as today in `root`. `invoke` reads `.root`.",
    "done_when": "`uv run --package erp-devops pytest backend/devops/tests/api/mcp_server backend/devops/tests/api/a2a_agent backend/devops/tests/api/tool_runner --collect-only -q` collects with no error. Once K13 has run, `uv run --package erp-devops pytest backend/devops/tests/api -n 2` passes.",
    "interface": "Free-form models: `class <Name>(RootModel[Dict[str, JsonValue]])`, `model_config = ConfigDict(frozen=True)`, `root: Dict[str, JsonValue] = Field(default_factory=dict, ...)`. The `validate_root` validator turns None into `{}` and raises `SE<Name>InvalidRoot` for a non-mapping or a non-str key.\n- `erp_models.schema.requests.assistant.tool_arguments.McpToolArguments` (exceptions in `erp_models.schema.requests.assistant.exceptions`: `SEInvalidMcpToolArgumentsException`, `SEMcpToolArgumentsInvalidRoot`)\n- `erp_models.schema.responses.agent.card.A2aAgentCard` (exceptions in `erp_models.schema.responses.agent.exceptions`: `SEInvalidA2aAgentCardException`, `SEA2aAgentCardInvalidRoot`)\n- `erp_models.schema.responses.agent.input_schema.ToolInputSchema` (exceptions in `erp_models.schema.responses.agent.exceptions`: `SEInvalidToolInputSchemaException`, `SEToolInputSchemaInvalidRoot`)\n\nClasses:\n- `erp_devops.api.mcp_server.mcp_server.McpServer(MountedApp)`: `@abstractmethod async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]`\n- `erp_devops.api.assistant_mcp_server.assistant_mcp_server.AssistantMcpServer(McpServer)`: `async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]`. Its `serve` wraps the raw arguments in `McpToolArguments` before the call. The other members are unchanged.\n- `erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer(McpServer)`: `async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]`, which passes `arguments.root` on to the MCP SDK. The other members are unchanged.\n- `erp_devops.api.a2a_agent.a2a_agent.A2aAgent(MountedApp)`: `def card(self, url: str) -> A2aAgentCard`, with the same keys as today in `root`. `serve_card` answers `card.root` unchanged on the wire.\n- `erp_devops.api.tool_runner.tool_runner.ToolRunner`: `def input_schema(self, tool: AssistantTool) -> ToolInputSchema`, with the same schema as today in `root`. `invoke` reads `.root`.",
    "wave": 1
  },
  {
    "id": "K06",
    "title": "Tests of the devops repositories on RawConfiguration and CompanySource",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/storage/platform/configuration/test_configuration.py",
      "backend/devops/tests/storage/copy/company_source/test_reads.py"
    ],
    "brief": "Under D590 (docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md), a repository's record is a model. A free-form record is a named RootModel: the raw configuration in `configuration/` and a company's live data in `records/copy/company/`. Update the existing tests:\n- `test_configuration.py`: `ConfigurationRepository(path).read(None)` returns a `RawConfiguration` whose `root` equals the mapping the tests expect today. An empty document gives `RawConfiguration()`. The error cases are unchanged.\n- `test_reads.py`: `CompanySourceRepository(source).read(\"C-1\")` returns a `CompanySource` whose `root` is the content, and `None` for an unknown company as today. The error cases are unchanged.\n\nThe unsupported-operation tests stay as they are. Keep the file shapes, and add no file to these folders. The tests must load before their hand-off (TKT-4).\n\nInterface (the tests and the code meet on it): Free-form models: `class <Name>(RootModel[Dict[str, JsonValue]])`, `model_config = ConfigDict(frozen=True)`, `root: Dict[str, JsonValue] = Field(default_factory=dict, ...)`. The `validate_root` validator turns None into `{}` and raises `SE<Name>InvalidRoot` for a non-mapping or a non-str key.\n- `erp_models.configuration.raw.RawConfiguration` (exceptions in `erp_models.configuration.exceptions`: `SEInvalidRawConfigurationException`, `SERawConfigurationInvalidRoot`)\n- `erp_models.records.copy.company.source.CompanySource` (exceptions in `erp_models.records.copy.company.exceptions`: `SEInvalidCompanySourceException`, `SECompanySourceInvalidRoot`)\n- `erp_models.configuration.platform.logger.LoggerConfiguration` (exceptions in `erp_models.configuration.platform.exceptions`: `SEInvalidLoggerConfigurationException`, `SELoggerConfigurationInvalidRoot`)\n\nClasses:\n- `erp_devops.storage.platform.configuration.ConfigurationRepository(BaseRepository[RawConfiguration, None, NoPayload, NoPayload, NoPayload])`: `__init__(self, path: Path, logger: Optional[Logger] = None)`. `async def create(self, payload: NoPayload) -> RawConfiguration`, `async def read(self, key: None) -> Optional[RawConfiguration]`, `async def update(self, key: None, change: NoPayload) -> RawConfiguration`, `async def list(self, query: NoPayload) -> List[RawConfiguration]` and `delete`. Every operation but `read` raises `SEOperationNotSupportedError`. `read` raises `SEConfigurationFileUnreadableError` as today.\n- `erp_devops.storage.copy.company_source.CompanySourceRepository(BaseRepository[CompanySource, str, NoPayload, NoPayload, NoPayload])`: the same constructor. `async def read(self, key: str) -> Optional[CompanySource]`, and `create`, `update` and `list` typed on `CompanySource` and raising as today.\n- `erp_devops.service.platform.log.LogService(BaseService[LoggerConfiguration, None, NoPayload, NoPayload, NoPayload])`: `async def create(self, payload: NoPayload) -> LoggerConfiguration`, `async def get(self, key: None) -> Optional[LoggerConfiguration]` and `async def update(self, key: None, change: NoPayload) -> LoggerConfiguration`. All of them raise `SEOperationNotSupportedError`. `configure()` is unchanged.\n- `erp_devops.service.platform.configuration.ConfigurationService` validates `DevOpsConfig` from `RawConfiguration.root`, and its public API is unchanged.",
    "done_when": "`uv run --package erp-devops pytest backend/devops/tests/storage --collect-only -q` collects with no error. Once K14 has run, `uv run --package erp-devops pytest backend/devops/tests/storage backend/devops/tests/service -n 2` passes.",
    "interface": "Free-form models: `class <Name>(RootModel[Dict[str, JsonValue]])`, `model_config = ConfigDict(frozen=True)`, `root: Dict[str, JsonValue] = Field(default_factory=dict, ...)`. The `validate_root` validator turns None into `{}` and raises `SE<Name>InvalidRoot` for a non-mapping or a non-str key.\n- `erp_models.configuration.raw.RawConfiguration` (exceptions in `erp_models.configuration.exceptions`: `SEInvalidRawConfigurationException`, `SERawConfigurationInvalidRoot`)\n- `erp_models.records.copy.company.source.CompanySource` (exceptions in `erp_models.records.copy.company.exceptions`: `SEInvalidCompanySourceException`, `SECompanySourceInvalidRoot`)\n- `erp_models.configuration.platform.logger.LoggerConfiguration` (exceptions in `erp_models.configuration.platform.exceptions`: `SEInvalidLoggerConfigurationException`, `SELoggerConfigurationInvalidRoot`)\n\nClasses:\n- `erp_devops.storage.platform.configuration.ConfigurationRepository(BaseRepository[RawConfiguration, None, NoPayload, NoPayload, NoPayload])`: `__init__(self, path: Path, logger: Optional[Logger] = None)`. `async def create(self, payload: NoPayload) -> RawConfiguration`, `async def read(self, key: None) -> Optional[RawConfiguration]`, `async def update(self, key: None, change: NoPayload) -> RawConfiguration`, `async def list(self, query: NoPayload) -> List[RawConfiguration]` and `delete`. Every operation but `read` raises `SEOperationNotSupportedError`. `read` raises `SEConfigurationFileUnreadableError` as today.\n- `erp_devops.storage.copy.company_source.CompanySourceRepository(BaseRepository[CompanySource, str, NoPayload, NoPayload, NoPayload])`: the same constructor. `async def read(self, key: str) -> Optional[CompanySource]`, and `create`, `update` and `list` typed on `CompanySource` and raising as today.\n- `erp_devops.service.platform.log.LogService(BaseService[LoggerConfiguration, None, NoPayload, NoPayload, NoPayload])`: `async def create(self, payload: NoPayload) -> LoggerConfiguration`, `async def get(self, key: None) -> Optional[LoggerConfiguration]` and `async def update(self, key: None, change: NoPayload) -> LoggerConfiguration`. All of them raise `SEOperationNotSupportedError`. `configure()` is unchanged.\n- `erp_devops.service.platform.configuration.ConfigurationService` validates `DevOpsConfig` from `RawConfiguration.root`, and its public API is unchanged.",
    "wave": 1
  },
  {
    "id": "K07",
    "title": "Tests of platform's ContractRepository and ContractService.check on OpenApiDocument",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/platform/tests/storage/contract/contract/test_contract.py",
      "backend/platform/tests/service/contract/contract/test_contract.py",
      "backend/platform/tests/service/contract/contract/helpers.py",
      "backend/platform/tests/service/contract/contract/conftest.py",
      "backend/platform/tests/contracts/test_contract_baseline.py",
      "backend/platform/tests/contracts/test_real_document_changes.py"
    ],
    "brief": "Under D590 (docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md), the generated OpenAPI document that `ContractService.check` and `ContractRepository` handle is the RootModel `OpenApiDocument` in `outputs/contract/`, beside `ContractReport`. Update the tests:\n- `ContractRepository().read(path)` returns an `OpenApiDocument` whose `root` is today's mapping, and its errors are unchanged.\n- `ContractService.check(generated, document_path, baseline_path)` takes an `OpenApiDocument` and still returns the same `ContractReport` (stale, breaking changes) and raises the same errors.\n- In `helpers.py`, `conftest.py` and the two files of `tests/contracts/`, wrap the documents they pass to `check` as `OpenApiDocument(...)`.\n\nKeep the file shapes. The tests must load before their hand-off (TKT-4).\n\nInterface (the tests and the code meet on it): Free-form model `erp_models.outputs.contract.document.OpenApiDocument(RootModel[Dict[str, JsonValue]])`: `model_config = ConfigDict(frozen=True)`, `root: Dict[str, JsonValue] = Field(default_factory=dict, ...)`. The `validate_root` validator turns None into `{}` and raises `SEOpenApiDocumentInvalidRoot` for a non-mapping or a non-str key. Exceptions in `erp_models.outputs.contract.exceptions`: `SEInvalidOpenApiDocumentException`, `SEOpenApiDocumentInvalidRoot`.\n\nClasses:\n- `erp_platform.storage.contract.contract.ContractRepository(BaseRepository[OpenApiDocument, Path, NoPayload, NoPayload, NoPayload])`: the constructor is unchanged. `async def read(self, key: Path) -> Optional[OpenApiDocument]`, `async def create(self, payload: NoPayload) -> OpenApiDocument`, `async def update(self, key: Path, change: NoPayload) -> OpenApiDocument` and `async def list(self, query: NoPayload) -> List[OpenApiDocument]`. The unsupported operations raise as today. `read` raises the same errors as today.\n- `erp_platform.service.contract.contract.ContractService`: `async def check(self, generated: OpenApiDocument, document_path: Path, baseline_path: Optional[Path]) -> ContractReport`. It raises `SEOpenApiDocumentUnreadableError` as today. Stale means `committed != generated` as models.",
    "done_when": "`uv run --package erp-platform pytest backend/platform/tests --collect-only -q` collects with no error. Once K15 has run, `uv run --package erp-platform pytest backend/platform/tests -n 2` passes.",
    "interface": "Free-form model `erp_models.outputs.contract.document.OpenApiDocument(RootModel[Dict[str, JsonValue]])`: `model_config = ConfigDict(frozen=True)`, `root: Dict[str, JsonValue] = Field(default_factory=dict, ...)`. The `validate_root` validator turns None into `{}` and raises `SEOpenApiDocumentInvalidRoot` for a non-mapping or a non-str key. Exceptions in `erp_models.outputs.contract.exceptions`: `SEInvalidOpenApiDocumentException`, `SEOpenApiDocumentInvalidRoot`.\n\nClasses:\n- `erp_platform.storage.contract.contract.ContractRepository(BaseRepository[OpenApiDocument, Path, NoPayload, NoPayload, NoPayload])`: the constructor is unchanged. `async def read(self, key: Path) -> Optional[OpenApiDocument]`, `async def create(self, payload: NoPayload) -> OpenApiDocument`, `async def update(self, key: Path, change: NoPayload) -> OpenApiDocument` and `async def list(self, query: NoPayload) -> List[OpenApiDocument]`. The unsupported operations raise as today. `read` raises the same errors as today.\n- `erp_platform.service.contract.contract.ContractService`: `async def check(self, generated: OpenApiDocument, document_path: Path, baseline_path: Optional[Path]) -> ContractReport`. It raises `SEOpenApiDocumentUnreadableError` as today. Stale means `committed != generated` as models.",
    "wave": 1
  },
  {
    "id": "K08",
    "title": "Tests of erp_config's EnvironmentOverrides.apply on RawConfiguration",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/shared/config/tests/loading/test_environment_overrides.py"
    ],
    "brief": "Under D590 (docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md), the raw configuration before validation is the RootModel `RawConfiguration` in `configuration/`. In `test_environment_overrides.py`, make `a_config()` return a `RawConfiguration`. `apply` returns a new `RawConfiguration` whose `root` holds the overrides, and leaves its input unchanged. Keep every existing case: an override, its text conversion, a nested section, unknown variables ignored, no secret quoted and its errors. `variables()` is unchanged. The tests of `AppConfigLoader` keep passing unchanged, since its public API does not change. The tests must load before their hand-off (TKT-4).\n\nInterface (the tests and the code meet on it): Free-form model `erp_models.configuration.raw.RawConfiguration(RootModel[Dict[str, JsonValue]])`: `model_config = ConfigDict(frozen=True)`, `root: Dict[str, JsonValue] = Field(default_factory=dict, ...)`. The `validate_root` validator turns None into `{}` and raises `SERawConfigurationInvalidRoot` for a non-mapping or a non-str key. Exceptions in `erp_models.configuration.exceptions`: `SEInvalidRawConfigurationException`, `SERawConfigurationInvalidRoot`.\n\nClass `erp_config.loading.environment_overrides.EnvironmentOverrides`: the constructor `(prefix, environ, logger=None)` and `variables()` are unchanged. `def apply(self, data: RawConfiguration) -> RawConfiguration` returns a new model and raises the same exceptions as today. `erp_config.loading.app_config_loader.AppConfigLoader` keeps its public signatures and wraps its raw mapping in `RawConfiguration` before `apply`.",
    "done_when": "`uv run --package erp-config pytest backend/shared/config/tests --collect-only -q` collects with no error. Once K16 has run, `uv run --package erp-config pytest backend/shared/config/tests -n 2` passes.",
    "interface": "Free-form model `erp_models.configuration.raw.RawConfiguration(RootModel[Dict[str, JsonValue]])`: `model_config = ConfigDict(frozen=True)`, `root: Dict[str, JsonValue] = Field(default_factory=dict, ...)`. The `validate_root` validator turns None into `{}` and raises `SERawConfigurationInvalidRoot` for a non-mapping or a non-str key. Exceptions in `erp_models.configuration.exceptions`: `SEInvalidRawConfigurationException`, `SERawConfigurationInvalidRoot`.\n\nClass `erp_config.loading.environment_overrides.EnvironmentOverrides`: the constructor `(prefix, environ, logger=None)` and `variables()` are unchanged. `def apply(self, data: RawConfiguration) -> RawConfiguration` returns a new model and raises the same exceptions as today. `erp_config.loading.app_config_loader.AppConfigLoader` keeps its public signatures and wraps its raw mapping in `RawConfiguration` before `apply`.",
    "wave": 1
  },
  {
    "id": "K09",
    "title": "Implement SignatureScanner (tests/conventions/signatures/)",
    "agent": "implementer",
    "depends_on": [
      "K01"
    ],
    "files": [
      "tests/conventions/signatures/signature_scanner.py"
    ],
    "brief": "Implement the scanner of D590's rule (docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md). D590 completes D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md), and the rule is listed on docs/technical/architecture/conventions.md. Write `tests/conventions/signatures/signature_scanner.py` exactly to the interface, modelled on `tests/conventions/responses/response_scanner.py` and `tests/conventions/typing/annotation_scanner.py`: ast parsing, `source_folders` and `FORCED_ANNOTATIONS` from `tests/conventions/helpers.py`, and offenders returned as sorted texts.\n\nThese cases are not covered, as D590 assumes:\n- private methods;\n- the `field_validator` and `model_validator` of the models;\n- the `RootModel[Dict[str, JsonValue]]` base of a free-form document;\n- `tests/`;\n- the harness.\n\nResolve the module-level aliases of each file. The test files are K01's: change none of them. If a test is wrong, report it in `blocked_by` (TKT-19).\n\nInterface (the tests and the code meet on it): Module `tests/conventions/signatures/signature_scanner.py`. Class `SignatureScanner`, with no base class: the D590 rules read from a tree. It never raises, and it skips a file that cannot be read or parsed.\n- `JSON_DICTIONARY_NAMES: ClassVar[FrozenSet[str]] = frozenset({\"Dict\", \"dict\", \"Mapping\"})`\n- `ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"get\", \"post\", \"put\", \"patch\", \"delete\", \"head\", \"options\", \"api_route\"})`\n- `VALIDATOR_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({\"field_validator\", \"model_validator\"})`\n- `FREE_FORM_BASES: ClassVar[FrozenSet[str]] = frozenset({\"RootModel\"})`\n- `def __init__(self, root: Path, forced: Optional[FrozenSet[str]] = None) -> None`. `forced` defaults to `FORCED_ANNOTATIONS` of `tests/conventions/helpers.py`. Attributes `root` and `forced`.\n- `def methods_with_json_dictionaries(self) -> List[str]`\n- `def endpoints_with_json_dictionaries(self) -> List[str]`\n- `def bases_with_json_dictionaries(self) -> List[str]`\n\nScope: the `src/` folders of `source_folders(root)` from `tests/conventions/helpers.py` under `backend/`, `plugins/` and `sdk/`, never `tests/`.\n\nEach list holds the offenders, sorted, each as `\"<posix path relative to root>:<line> <name>\"`. The name is `Class.method` for a method, the function name for an endpoint, and the class name for a base.\n\nAn annotation is a JSON dictionary when `Dict`, `dict` or `Mapping` (bare or as `typing.X`) is subscripted with `[str, JsonValue]` anywhere inside it: alone, or within `Optional`, `List`, `Union`, `Annotated`, `Sequence` or any other subscript, a string annotation included. A name that a module-level alias of the same file binds to such an annotation also counts (`X = Dict[str, JsonValue]` or `X: TypeAlias = ...`).\n\n- **Methods.** Every parameter and the return annotation of the methods of a class whose name does not start with `_`. A method decorated with `field_validator` or `model_validator`, or whose name is in `forced`, is skipped.\n- **Endpoints.** The parameters and return annotation of a module-level `def` or `async def` decorated with `@<x>.<route method>(...)`.\n- **Bases.** A base of a class subscripted with a JSON dictionary anywhere in its arguments, unless the base's name is in `FREE_FORM_BASES`.\n\nRepository test: `SignatureScanner(<repository root>)`, whose three lists are `[]`.",
    "done_when": "`uv run pytest tests/conventions/signatures/test_signature_scanner.py -n 2` passes, and `uv run ruff check tests/conventions/signatures` prints nothing. `test_signatures.py` passes once K12 to K16 are integrated.",
    "interface": "Module `tests/conventions/signatures/signature_scanner.py`. Class `SignatureScanner`, with no base class: the D590 rules read from a tree. It never raises, and it skips a file that cannot be read or parsed.\n- `JSON_DICTIONARY_NAMES: ClassVar[FrozenSet[str]] = frozenset({\"Dict\", \"dict\", \"Mapping\"})`\n- `ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"get\", \"post\", \"put\", \"patch\", \"delete\", \"head\", \"options\", \"api_route\"})`\n- `VALIDATOR_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({\"field_validator\", \"model_validator\"})`\n- `FREE_FORM_BASES: ClassVar[FrozenSet[str]] = frozenset({\"RootModel\"})`\n- `def __init__(self, root: Path, forced: Optional[FrozenSet[str]] = None) -> None`. `forced` defaults to `FORCED_ANNOTATIONS` of `tests/conventions/helpers.py`. Attributes `root` and `forced`.\n- `def methods_with_json_dictionaries(self) -> List[str]`\n- `def endpoints_with_json_dictionaries(self) -> List[str]`\n- `def bases_with_json_dictionaries(self) -> List[str]`\n\nScope: the `src/` folders of `source_folders(root)` from `tests/conventions/helpers.py` under `backend/`, `plugins/` and `sdk/`, never `tests/`.\n\nEach list holds the offenders, sorted, each as `\"<posix path relative to root>:<line> <name>\"`. The name is `Class.method` for a method, the function name for an endpoint, and the class name for a base.\n\nAn annotation is a JSON dictionary when `Dict`, `dict` or `Mapping` (bare or as `typing.X`) is subscripted with `[str, JsonValue]` anywhere inside it: alone, or within `Optional`, `List`, `Union`, `Annotated`, `Sequence` or any other subscript, a string annotation included. A name that a module-level alias of the same file binds to such an annotation also counts (`X = Dict[str, JsonValue]` or `X: TypeAlias = ...`).\n\n- **Methods.** Every parameter and the return annotation of the methods of a class whose name does not start with `_`. A method decorated with `field_validator` or `model_validator`, or whose name is in `forced`, is skipped.\n- **Endpoints.** The parameters and return annotation of a module-level `def` or `async def` decorated with `@<x>.<route method>(...)`.\n- **Bases.** A base of a class subscripted with a JSON dictionary anywhere in its arguments, unless the base's name is in `FREE_FORM_BASES`.\n\nRepository test: `SignatureScanner(<repository root>)`, whose three lists are `[]`.",
    "wave": 2
  },
  {
    "id": "K10",
    "title": "Create the seven free-form RootModels of erp_models",
    "agent": "implementer",
    "depends_on": [
      "K02"
    ],
    "files": [
      "backend/models/src/erp_models/configuration/raw.py",
      "backend/models/src/erp_models/configuration/exceptions/raw_configuration_exceptions.py",
      "backend/models/src/erp_models/configuration/exceptions/__init__.py",
      "backend/models/src/erp_models/configuration/platform/logger.py",
      "backend/models/src/erp_models/configuration/platform/exceptions/logger_configuration_exceptions.py",
      "backend/models/src/erp_models/configuration/platform/exceptions/__init__.py",
      "backend/models/src/erp_models/outputs/contract/document.py",
      "backend/models/src/erp_models/outputs/contract/exceptions/open_api_document_exceptions.py",
      "backend/models/src/erp_models/outputs/contract/exceptions/__init__.py",
      "backend/models/src/erp_models/records/copy/company/source.py",
      "backend/models/src/erp_models/records/copy/company/exceptions/company_source_exceptions.py",
      "backend/models/src/erp_models/records/copy/company/exceptions/__init__.py",
      "backend/models/src/erp_models/schema/requests/assistant/tool_arguments.py",
      "backend/models/src/erp_models/schema/requests/assistant/exceptions/mcp_tool_arguments_exceptions.py",
      "backend/models/src/erp_models/schema/requests/assistant/exceptions/__init__.py",
      "backend/models/src/erp_models/schema/responses/agent/card.py",
      "backend/models/src/erp_models/schema/responses/agent/input_schema.py",
      "backend/models/src/erp_models/schema/responses/agent/exceptions/__init__.py",
      "backend/models/src/erp_models/schema/responses/agent/exceptions/a2a_agent_card_exceptions.py",
      "backend/models/src/erp_models/schema/responses/agent/exceptions/tool_input_schema_exceptions.py"
    ],
    "brief": "Create the named RootModels of D590 (docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md) for the free-form JSON documents, placed in the tree of D588 (docs/specs/06-decisions/technical/d588-erp-models-grouped-by-entity.md) and the kinds of docs/technical/architecture/repository-layout.md.\n\nPlacement:\n- The A2A card and the tool JSON Schema go in `schema/responses/agent/`, because `tests/conventions/helpers.py` lists no `assistant` domain under `schema/responses`.\n- The MCP tool arguments go in `schema/requests/assistant/`.\n- The OpenAPI document goes in `outputs/contract/`.\n- The live company data goes in `records/copy/company/`.\n- The raw configuration goes at `configuration/raw.py`, and the logger configuration at `configuration/platform/logger.py`.\n\nFollow AGENT.md: one class per file, a Google docstring, `Field(description=...)`, and `validate_root` with `mode=\"before\"`. `extra=\"forbid\"` does not apply to a RootModel. The exceptions files open with their `SEInvalid<Model>Exception(Exception)` (not a `ValueError`, so Pydantic lets it through) and are re-exported in a sorted `__all__`. Messages follow the exception-and-log-messages skill: `Invalid root: {type(value).__name__}.` then `Must be a mapping with text keys.` Never quote the document. `erp_models` never logs.\n\nNo folder may go past 5 Python files. `backend/models/importers.yaml` is redrawn at integration, so leave it alone. K02's tests are fixed: report a wrong one in `blocked_by` (TKT-19).\n\nInterface (the tests and the code meet on it): Every model below has the same shape:\n- `class <Name>(RootModel[Dict[str, JsonValue]])` (pydantic), with `model_config = ConfigDict(frozen=True)`.\n- `root: Dict[str, JsonValue] = Field(default_factory=dict, description=...)`.\n- One `@field_validator(\"root\", mode=\"before\") def validate_root(cls, value: JsonValue) -> JsonValue`. It turns `None` into `{}`, returns a dict whose keys are all `str` unchanged, and raises `SE<Name>InvalidRoot` for anything else: a list, a str, a number, a bool, or a dict with a non-str key.\n- Its exceptions file holds `SEInvalid<Name>Exception(Exception)` first, then `SE<Name>InvalidRoot(SEInvalid<Name>Exception)`. Both are re-exported by the `exceptions` package's `__init__.py` in a sorted `__all__`.\n\nThe models:\n1. `erp_models.configuration.raw.RawConfiguration`: the raw configuration before validation. Exceptions from `erp_models.configuration.exceptions` (file `raw_configuration_exceptions.py`): `SEInvalidRawConfigurationException`, `SERawConfigurationInvalidRoot`.\n2. `erp_models.configuration.platform.logger.LoggerConfiguration`: the logging configuration (`conf/logger.yaml`). Exceptions from `erp_models.configuration.platform.exceptions` (file `logger_configuration_exceptions.py`): `SEInvalidLoggerConfigurationException`, `SELoggerConfigurationInvalidRoot`.\n3. `erp_models.outputs.contract.document.OpenApiDocument`: an OpenAPI document. Exceptions from `erp_models.outputs.contract.exceptions` (file `open_api_document_exceptions.py`): `SEInvalidOpenApiDocumentException`, `SEOpenApiDocumentInvalidRoot`.\n4. `erp_models.records.copy.company.source.CompanySource`: a company's live data, as `CompanySourceRepository` reads it. Exceptions from `erp_models.records.copy.company.exceptions` (file `company_source_exceptions.py`): `SEInvalidCompanySourceException`, `SECompanySourceInvalidRoot`.\n5. `erp_models.schema.requests.assistant.tool_arguments.McpToolArguments`: the arguments of one MCP tool call. Exceptions from `erp_models.schema.requests.assistant.exceptions` (file `mcp_tool_arguments_exceptions.py`): `SEInvalidMcpToolArgumentsException`, `SEMcpToolArgumentsInvalidRoot`.\n6. `erp_models.schema.responses.agent.card.A2aAgentCard`: the A2A agent card. Exceptions from the new package `erp_models.schema.responses.agent.exceptions` (file `a2a_agent_card_exceptions.py`): `SEInvalidA2aAgentCardException`, `SEA2aAgentCardInvalidRoot`.\n7. `erp_models.schema.responses.agent.input_schema.ToolInputSchema`: the JSON Schema of a tool's arguments. Exceptions from `erp_models.schema.responses.agent.exceptions` (file `tool_input_schema_exceptions.py`): `SEInvalidToolInputSchemaException`, `SEToolInputSchemaInvalidRoot`.",
    "done_when": "`uv run --package erp-models pytest backend/models/tests -n 2` passes, as do `uv run ruff check backend/models` and `uv run mypy backend/models/src`.",
    "interface": "Every model below has the same shape:\n- `class <Name>(RootModel[Dict[str, JsonValue]])` (pydantic), with `model_config = ConfigDict(frozen=True)`.\n- `root: Dict[str, JsonValue] = Field(default_factory=dict, description=...)`.\n- One `@field_validator(\"root\", mode=\"before\") def validate_root(cls, value: JsonValue) -> JsonValue`. It turns `None` into `{}`, returns a dict whose keys are all `str` unchanged, and raises `SE<Name>InvalidRoot` for anything else: a list, a str, a number, a bool, or a dict with a non-str key.\n- Its exceptions file holds `SEInvalid<Name>Exception(Exception)` first, then `SE<Name>InvalidRoot(SEInvalid<Name>Exception)`. Both are re-exported by the `exceptions` package's `__init__.py` in a sorted `__all__`.\n\nThe models:\n1. `erp_models.configuration.raw.RawConfiguration`: the raw configuration before validation. Exceptions from `erp_models.configuration.exceptions` (file `raw_configuration_exceptions.py`): `SEInvalidRawConfigurationException`, `SERawConfigurationInvalidRoot`.\n2. `erp_models.configuration.platform.logger.LoggerConfiguration`: the logging configuration (`conf/logger.yaml`). Exceptions from `erp_models.configuration.platform.exceptions` (file `logger_configuration_exceptions.py`): `SEInvalidLoggerConfigurationException`, `SELoggerConfigurationInvalidRoot`.\n3. `erp_models.outputs.contract.document.OpenApiDocument`: an OpenAPI document. Exceptions from `erp_models.outputs.contract.exceptions` (file `open_api_document_exceptions.py`): `SEInvalidOpenApiDocumentException`, `SEOpenApiDocumentInvalidRoot`.\n4. `erp_models.records.copy.company.source.CompanySource`: a company's live data, as `CompanySourceRepository` reads it. Exceptions from `erp_models.records.copy.company.exceptions` (file `company_source_exceptions.py`): `SEInvalidCompanySourceException`, `SECompanySourceInvalidRoot`.\n5. `erp_models.schema.requests.assistant.tool_arguments.McpToolArguments`: the arguments of one MCP tool call. Exceptions from `erp_models.schema.requests.assistant.exceptions` (file `mcp_tool_arguments_exceptions.py`): `SEInvalidMcpToolArgumentsException`, `SEMcpToolArgumentsInvalidRoot`.\n6. `erp_models.schema.responses.agent.card.A2aAgentCard`: the A2A agent card. Exceptions from the new package `erp_models.schema.responses.agent.exceptions` (file `a2a_agent_card_exceptions.py`): `SEInvalidA2aAgentCardException`, `SEA2aAgentCardInvalidRoot`.\n7. `erp_models.schema.responses.agent.input_schema.ToolInputSchema`: the JSON Schema of a tool's arguments. Exceptions from `erp_models.schema.responses.agent.exceptions` (file `tool_input_schema_exceptions.py`): `SEInvalidToolInputSchemaException`, `SEToolInputSchemaInvalidRoot`.",
    "wave": 2
  },
  {
    "id": "K11",
    "title": "Create the request-body models, DevOpsAgentRun's schema mode and the spend request domain",
    "agent": "implementer",
    "depends_on": [
      "K03"
    ],
    "files": [
      "backend/models/src/erp_models/schema/requests/github/vulnerability_case/body/__init__.py",
      "backend/models/src/erp_models/schema/requests/github/vulnerability_case/body/creation.py",
      "backend/models/src/erp_models/schema/requests/github/vulnerability_case/body/change.py",
      "backend/models/src/erp_models/schema/requests/github/vulnerability_case/body/fix.py",
      "backend/models/src/erp_models/schema/requests/github/vulnerability_case/body/exceptions/__init__.py",
      "backend/models/src/erp_models/schema/requests/github/vulnerability_case/body/exceptions/vulnerability_case_creation_body_exceptions.py",
      "backend/models/src/erp_models/schema/requests/github/vulnerability_case/body/exceptions/vulnerability_case_change_body_exceptions.py",
      "backend/models/src/erp_models/schema/requests/github/vulnerability_case/body/exceptions/vulnerability_case_fix_body_exceptions.py",
      "backend/models/src/erp_models/schema/requests/request/vote/ballot.py",
      "backend/models/src/erp_models/schema/requests/request/vote/exceptions/vote_ballot_exceptions.py",
      "backend/models/src/erp_models/schema/requests/request/vote/exceptions/__init__.py",
      "backend/models/src/erp_models/schema/requests/spend/__init__.py",
      "backend/models/src/erp_models/schema/requests/spend/budget/__init__.py",
      "backend/models/src/erp_models/schema/requests/spend/budget/setting.py",
      "backend/models/src/erp_models/schema/requests/spend/budget/exceptions/__init__.py",
      "backend/models/src/erp_models/schema/requests/spend/budget/exceptions/budget_setting_exceptions.py",
      "backend/models/src/erp_models/records/agent/devops_agent/run/run.py",
      "tests/conventions/helpers.py",
      "backend/models/src/erp_models/schema/requests/github/vulnerability_case/creation.py",
      "backend/models/src/erp_models/schema/requests/github/vulnerability_case/change.py",
      "backend/models/src/erp_models/schema/requests/github/vulnerability_case/fix.py",
      "backend/models/src/erp_models/schema/requests/github/vulnerability_case/exceptions/__init__.py",
      "backend/models/src/erp_models/schema/requests/github/vulnerability_case/exceptions/vulnerability_case_creation_exceptions.py",
      "backend/models/src/erp_models/schema/requests/github/vulnerability_case/exceptions/vulnerability_case_change_exceptions.py",
      "backend/models/src/erp_models/schema/requests/github/vulnerability_case/exceptions/vulnerability_case_fix_exceptions.py"
    ],
    "brief": "Create the request-body models that D590 (docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md) asks for where no existing model is the whole body, in `schema/requests/<domain>/` (D588, docs/specs/06-decisions/technical/d588-erp-models-grouped-by-entity.md).\n\n- **The vulnerability-case bodies.** They carry no `changed_by`, which comes from the role header. They go in a `body/` sub-folder, because `schema/requests/github/vulnerability_case/` holds 4 of 5 files. Move the field validators of `creation.py`, `change.py` and `fix.py` into the body models, with the body's exceptions, and make the three existing models subclass their body model, keeping only `changed_by` and its validator. Never write a rule twice. Remove the former field exceptions from the three exceptions files and from `exceptions/__init__.py`, as the interface states. `run_problem.py` and `api/v1/github/vulnerability_case.py`, which import them, belong to K12.\n- **`VoteBallot`** in `schema/requests/request/vote/ballot.py`.\n- **`BudgetSetting`** in `schema/requests/spend/budget/setting.py`. It holds the checks `api/v1/spend/budget.py` makes by hand today: an int or text number, never a bool or a float.\n- **`tests/conventions/helpers.py`.** Add `\"spend\"` to the `DOMAIN_AREAS` entry of `backend/models/src/erp_models/schema/requests` and `backend/models/tests/schema/requests`, so the new domain folder is allowed (D582). Change nothing else in that file.\n- **`DevOpsAgentRun`.** Add `json_schema_mode_override=\"serialization\"` to its `model_config`, and update its docstring's `model_config` line. Once the model is also a request body, its OpenAPI component keeps the name `DevOpsAgentRun` and its response schema stays unchanged (D590, criterion 7).\n\nFollow AGENT.md: Pydantic models, Exceptions, Messages (`Invalid <field>: {value!r}.` then `Must be ...`), with one class per file and a Google docstring. No folder may go past 5 Python files. `importers.yaml` is redrawn at integration. K03's tests are fixed: report a wrong one in `blocked_by` (TKT-19).\n\nInterface (the tests and the code meet on it): Each body model is `pydantic.BaseModel` with `model_config = ConfigDict(extra=\"forbid\", validate_default=True, frozen=True)`. Every field has `Field(description=...)` and a `@field_validator(<field>, mode=\"before\") def validate_<field>(cls, value: JsonValue) -> JsonValue` that raises the field's exception. Each exceptions file holds `SEInvalid<Model>Exception(Exception)` first, then the field exceptions sorted by name, all re-exported by its `exceptions` package in a sorted `__all__`.\n\n1. `erp_models.schema.requests.github.vulnerability_case.body.creation.VulnerabilityCaseCreationBody`. Fields: `advisory: str` (a non-empty text, stripped), `severity: VulnerabilitySeverity` (from `erp_models.records.github.vulnerability_case.enums`, given as one of its values), `exploited: bool = False` (None becomes False, a non-bool is refused). No `changed_by`. Exceptions from `erp_models.schema.requests.github.vulnerability_case.body.exceptions` (file `vulnerability_case_creation_body_exceptions.py`): `SEInvalidVulnerabilityCaseCreationBodyException`, `SEVulnerabilityCaseCreationBodyInvalidAdvisory`, `SEVulnerabilityCaseCreationBodyInvalidExploited`, `SEVulnerabilityCaseCreationBodyInvalidSeverity`.\n2. `erp_models.schema.requests.github.vulnerability_case.body.change.VulnerabilityCaseChangeBody`. Fields: `severity: Optional[VulnerabilitySeverity] = None` and `exploited: Optional[bool] = None`, with today's rules of `VulnerabilityCaseChange`. No `changed_by`. Exceptions (file `vulnerability_case_change_body_exceptions.py`): `SEInvalidVulnerabilityCaseChangeBodyException`, `SEVulnerabilityCaseChangeBodyInvalidExploited`, `SEVulnerabilityCaseChangeBodyInvalidSeverity`.\n3. `erp_models.schema.requests.github.vulnerability_case.body.fix.VulnerabilityCaseFixBody`. Fields: `release: str` (matching `RELEASE_PATTERN: ClassVar[str] = r\"^\\d+\\.\\d+\\.\\d+$\"`), `released_at: datetime` and `failing_test: str` (a non-empty text), with today's rules of `VulnerabilityCaseFix`. No `changed_by`. Exceptions (file `vulnerability_case_fix_body_exceptions.py`): `SEInvalidVulnerabilityCaseFixBodyException`, `SEVulnerabilityCaseFixBodyInvalidFailingTest`, `SEVulnerabilityCaseFixBodyInvalidRelease`, `SEVulnerabilityCaseFixBodyInvalidReleasedAt`.\n   **No rule is written twice (the person's request, 2026-12-10).** Each field and its validator exists once, in the body model. The existing `VulnerabilityCaseCreation`, `VulnerabilityCaseChange` and `VulnerabilityCaseFix` (same modules as today) subclass their body model and add only `changed_by: str` with its `validate_changed_by`, keeping `extra=\"forbid\"`, `validate_default=True` and `frozen=True`. Their exceptions files keep only the base and the `changed_by` exception: `SEInvalidVulnerabilityCaseCreationException(SEInvalidVulnerabilityCaseCreationBodyException)` and `SEVulnerabilityCaseCreationInvalidChangedBy`, and the same for `Change` and `Fix`. The former field exceptions of the three models (`SEVulnerabilityCaseCreationInvalidAdvisory`, `...InvalidSeverity`, `...InvalidExploited`, `SEVulnerabilityCaseChangeInvalidSeverity`, `...InvalidExploited`, `SEVulnerabilityCaseFixInvalidRelease`, `...InvalidReleasedAt`, `...InvalidFailingTest`) are removed: a bad field of `VulnerabilityCaseCreation` raises the body's field exception, which its base still catches through `SEInvalidVulnerabilityCaseCreationBodyException`.\n4. `erp_models.schema.requests.request.vote.ballot.VoteBallot`. `REQUEST_ID_MIN: ClassVar[int] = 1`. Field `request_id: int`: a bool, a non-int (a str included) and a value below `REQUEST_ID_MIN` are refused. Exceptions from `erp_models.schema.requests.request.vote.exceptions` (file `vote_ballot_exceptions.py`): `SEInvalidVoteBallotException`, `SEVoteBallotInvalidRequestId`.\n5. `erp_models.schema.requests.spend.budget.setting.BudgetSetting`. Field `amount_eur: Decimal`: an int or a str (stripped) parsed with `Decimal`. A bool, a float, None, any other type and an unparsable text are refused. Exceptions from `erp_models.schema.requests.spend.budget.exceptions` (file `budget_setting_exceptions.py`): `SEInvalidBudgetSettingException`, `SEBudgetSettingInvalidAmountEur`.\n6. `erp_models.records.agent.devops_agent.run.run.DevOpsAgentRun` keeps every field and validator, and adds `json_schema_mode_override=\"serialization\"` to its `model_config`. Its validation and serialization JSON schemas are then equal.",
    "done_when": "`uv run --package erp-models pytest backend/models/tests -n 2`, `uv run pytest tests/conventions -n 2 --deselect tests/conventions/signatures/test_signatures.py`, `uv run ruff check backend/models tests/conventions` and `uv run mypy backend/models/src` all pass.",
    "interface": "Each body model is `pydantic.BaseModel` with `model_config = ConfigDict(extra=\"forbid\", validate_default=True, frozen=True)`. Every field has `Field(description=...)` and a `@field_validator(<field>, mode=\"before\") def validate_<field>(cls, value: JsonValue) -> JsonValue` that raises the field's exception. Each exceptions file holds `SEInvalid<Model>Exception(Exception)` first, then the field exceptions sorted by name, all re-exported by its `exceptions` package in a sorted `__all__`.\n\n1. `erp_models.schema.requests.github.vulnerability_case.body.creation.VulnerabilityCaseCreationBody`. Fields: `advisory: str` (a non-empty text, stripped), `severity: VulnerabilitySeverity` (from `erp_models.records.github.vulnerability_case.enums`, given as one of its values), `exploited: bool = False` (None becomes False, a non-bool is refused). No `changed_by`. Exceptions from `erp_models.schema.requests.github.vulnerability_case.body.exceptions` (file `vulnerability_case_creation_body_exceptions.py`): `SEInvalidVulnerabilityCaseCreationBodyException`, `SEVulnerabilityCaseCreationBodyInvalidAdvisory`, `SEVulnerabilityCaseCreationBodyInvalidExploited`, `SEVulnerabilityCaseCreationBodyInvalidSeverity`.\n2. `erp_models.schema.requests.github.vulnerability_case.body.change.VulnerabilityCaseChangeBody`. Fields: `severity: Optional[VulnerabilitySeverity] = None` and `exploited: Optional[bool] = None`, with today's rules of `VulnerabilityCaseChange`. No `changed_by`. Exceptions (file `vulnerability_case_change_body_exceptions.py`): `SEInvalidVulnerabilityCaseChangeBodyException`, `SEVulnerabilityCaseChangeBodyInvalidExploited`, `SEVulnerabilityCaseChangeBodyInvalidSeverity`.\n3. `erp_models.schema.requests.github.vulnerability_case.body.fix.VulnerabilityCaseFixBody`. Fields: `release: str` (matching `RELEASE_PATTERN: ClassVar[str] = r\"^\\d+\\.\\d+\\.\\d+$\"`), `released_at: datetime` and `failing_test: str` (a non-empty text), with today's rules of `VulnerabilityCaseFix`. No `changed_by`. Exceptions (file `vulnerability_case_fix_body_exceptions.py`): `SEInvalidVulnerabilityCaseFixBodyException`, `SEVulnerabilityCaseFixBodyInvalidFailingTest`, `SEVulnerabilityCaseFixBodyInvalidRelease`, `SEVulnerabilityCaseFixBodyInvalidReleasedAt`.\n   **No rule is written twice (the person's request, 2026-12-10).** Each field and its validator exists once, in the body model. The existing `VulnerabilityCaseCreation`, `VulnerabilityCaseChange` and `VulnerabilityCaseFix` (same modules as today) subclass their body model and add only `changed_by: str` with its `validate_changed_by`, keeping `extra=\"forbid\"`, `validate_default=True` and `frozen=True`. Their exceptions files keep only the base and the `changed_by` exception: `SEInvalidVulnerabilityCaseCreationException(SEInvalidVulnerabilityCaseCreationBodyException)` and `SEVulnerabilityCaseCreationInvalidChangedBy`, and the same for `Change` and `Fix`. The former field exceptions of the three models (`SEVulnerabilityCaseCreationInvalidAdvisory`, `...InvalidSeverity`, `...InvalidExploited`, `SEVulnerabilityCaseChangeInvalidSeverity`, `...InvalidExploited`, `SEVulnerabilityCaseFixInvalidRelease`, `...InvalidReleasedAt`, `...InvalidFailingTest`) are removed: a bad field of `VulnerabilityCaseCreation` raises the body's field exception, which its base still catches through `SEInvalidVulnerabilityCaseCreationBodyException`.\n4. `erp_models.schema.requests.request.vote.ballot.VoteBallot`. `REQUEST_ID_MIN: ClassVar[int] = 1`. Field `request_id: int`: a bool, a non-int (a str included) and a value below `REQUEST_ID_MIN` are refused. Exceptions from `erp_models.schema.requests.request.vote.exceptions` (file `vote_ballot_exceptions.py`): `SEInvalidVoteBallotException`, `SEVoteBallotInvalidRequestId`.\n5. `erp_models.schema.requests.spend.budget.setting.BudgetSetting`. Field `amount_eur: Decimal`: an int or a str (stripped) parsed with `Decimal`. A bool, a float, None, any other type and an unparsable text are refused. Exceptions from `erp_models.schema.requests.spend.budget.exceptions` (file `budget_setting_exceptions.py`): `SEInvalidBudgetSettingException`, `SEBudgetSettingInvalidAmountEur`.\n6. `erp_models.records.agent.devops_agent.run.run.DevOpsAgentRun` keeps every field and validator, and adds `json_schema_mode_override=\"serialization\"` to its `model_config`. Its validation and serialization JSON schemas are then equal.",
    "wave": 2
  },
  {
    "id": "K12",
    "title": "Type the 14 request bodies of devops, name the fields of a refused body, regenerate the OpenAPI snapshot",
    "agent": "implementer",
    "depends_on": [
      "K04",
      "K11"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/v1/agent/devops_agent.py",
      "backend/devops/src/erp_devops/api/v1/copy/copy.py",
      "backend/devops/src/erp_devops/api/v1/github/vulnerability_case.py",
      "backend/devops/src/erp_devops/api/v1/request/status.py",
      "backend/devops/src/erp_devops/api/v1/request/vote.py",
      "backend/devops/src/erp_devops/api/v1/spend/budget.py",
      "backend/devops/src/erp_devops/api/exception_handlers/run_problem.py",
      "backend/devops/src/erp_devops/api/exception_handlers/problem.py",
      "backend/devops/tests/api/openapi-before.json",
      "backend/devops/tests/api/v1/helpers.py",
      "backend/devops/tests/api/v1/spend/cost/helpers.py",
      "backend/devops/tests/api/v1/github/vulnerability_case/helpers.py"
    ],
    "brief": "Apply D590 (docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md) to the 14 endpoints that take their body as a `Dict[str, JsonValue]`. Keep the shape of D585 (docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md) and the answers of D587 (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md).\n\n1. **The endpoints.** Each takes `payload: Annotated[<Model>, Body(...)]` (`body` for `change_right`), with the description kept, and FastAPI validates it before the endpoint runs.\n   - Remove the hand-written checks: the `model_validate` calls, `sorted(payload)` and `list(payload)`, the `changed_by` refusals, and the try/except that turns a `ValidationError` into `HTTPException` or `RequestValidationError`. The models now hold them. Import the vulnerability-case exceptions K11 keeps (the bases and the `changed_by` ones) and the body ones; the former field exceptions are gone.\n   - `change_right` keeps its 403 for `SEDevOpsAgentRightForbiddenError`.\n   - The vulnerability-case endpoints build `VulnerabilityCaseCreation`, `VulnerabilityCaseChange` and `VulnerabilityCaseFix` from `payload.model_dump()` plus `changed_by` taken from the role header, as today.\n   - `cast` builds `VoteCasting(request=payload.request_id, company=company)`.\n   - `set_budget` passes `payload.amount_eur`.\n   - Update the docstrings (Args, Raises and the Notes that described the in-endpoint validation). Every endpoint keeps its `INFO` log.\n2. **`RunProblemHandler`.** Make the answer to a `RequestValidationError` name its body fields on every route, from the error's `loc` only, never from the body or a value. Remove `UNNAMED_BODIES` and its branch. Add the new exceptions to `FIELD_ERRORS` and `INVALID_REQUESTS` as the interface lists. Change `ProblemHandler` only if the private `_fields_of` needs the request. Keep `handle_invalid`'s public signature. No message of an exception may reach a body or a log (BR-F25-12).\n3. **The OpenAPI snapshot.** Regenerate `backend/devops/tests/api/openapi-before.json` with `json.dumps(AppFactory(DevOpsConfig()).build().openapi(), indent=2, sort_keys=True)`. Check with `git diff` that only `requestBody` entries and new request schemas changed: no path, method, status, tag, `operationId` or response schema may change (D590 criterion 7). If a response component is renamed `-Output`, fix the model rather than the test, and report it in `blocked_by` if it is K11's file.\n\nThe tests of K04 and the existing tests of `backend/devops/tests/api/` are fixed. If `backend/devops/tests/api/tool_runner/` fails because `ToolRunner` does not resolve the new request `$ref`s, report it in `blocked_by` for K13 (TKT-19). Do not work around it.\n\nInterface (the tests and the code meet on it): Endpoints of `erp_devops.api.v1`. Each keeps its path, method, decorator, tags, summary, response model and the other parameters listed in T1.49's interface. Only the body parameter changes type:\n- `agent.devops_agent.record_run(payload: Annotated[DevOpsAgentRun, Body(description=\"The record of one agent run.\")], service, budgets, logger) -> DevOpsAgentRun`\n- `agent.devops_agent.authorise_read(payload: Annotated[ReadRequest, Body(description=\"The read an agent asks to make.\")], response: Response, service, logger) -> AuditEntry`\n- `agent.devops_agent.change_right(body: Annotated[RightChange, Body()], service, logger) -> DevOpsAgentRight`\n- `copy.copy.refresh(payload: Annotated[RefreshRequest, Body(description=\"The company and run to copy.\")], copies, logger) -> CopySummary`\n- `github.vulnerability_case.create_case(request: Request, payload: Annotated[VulnerabilityCaseCreationBody, Body(description=\"The case to report.\")], service, logger) -> VulnerabilityCaseItem`\n- `github.vulnerability_case.change(request: Request, advisory: str, payload: Annotated[VulnerabilityCaseChangeBody, Body(description=\"The severity and the exploitation.\")], service, logger) -> VulnerabilityCaseItem`\n- `github.vulnerability_case.confirm(request: Request, advisory: str, payload: Annotated[VulnerabilityCaseChangeBody, Body(description=\"The severity and the exploitation.\")], service, logger) -> VulnerabilityCaseItem`\n- `github.vulnerability_case.record_fix(request: Request, advisory: str, payload: Annotated[VulnerabilityCaseFixBody, Body(description=\"The release, its time and the failing test.\")], service, logger) -> VulnerabilityCaseItem`\n- `request.status.record_event(payload: Annotated[GithubRequestEvent, Body(description=\"The GitHub event on a request.\")], service, logger) -> List[RequestStatus]`\n- `request.status.choose_factory_offer(company, request_id, payload: Annotated[OfferChoosing, Body(description=\"The choice: accepted or declined.\")], service, logger) -> FactoryOffer`\n- `request.status.add_comment(company, request_id, payload: Annotated[CommentPosting, Body(description=\"The comment: its text.\")], service, logger) -> RequestComment`\n- `request.status.rate(company, request_id, payload: Annotated[RatingGiving, Body(description=\"The rating, from 1 to 5.\")], service, logger) -> RequestRating`\n- `request.vote.cast(company, payload: Annotated[VoteBallot, Body(description=\"The vote: the number of the declined request.\")], votes, logger) -> RequestVoteReceipt`\n- `spend.budget.set_budget(request: Request, request_id, payload: Annotated[BudgetSetting, Body(description=\"The budget: its amount in euros.\")], budgets, logger) -> BudgetVersion`\n\nThe vulnerability-case endpoints build `VulnerabilityCaseCreation`, `VulnerabilityCaseChange` and `VulnerabilityCaseFix` from the body and `changed_by` from the role header. `cast` builds `VoteCasting(request=payload.request_id, company=company)`. `set_budget` passes `payload.amount_eur`.\n\nModels:\n- `VulnerabilityCaseCreationBody`, `VulnerabilityCaseChangeBody` and `VulnerabilityCaseFixBody`, in `erp_models.schema.requests.github.vulnerability_case.body.{creation,change,fix}`, are the bodies without `changed_by`, with `extra=\"forbid\"`.\n- `VoteBallot` (`erp_models.schema.requests.request.vote.ballot`) has `request_id: int >= 1`, and raises `SEVoteBallotInvalidRequestId` under the base `SEInvalidVoteBallotException`.\n- `BudgetSetting` (`erp_models.schema.requests.spend.budget.setting`) has `amount_eur: Decimal`, and raises `SEBudgetSettingInvalidAmountEur` under the base `SEInvalidBudgetSettingException`.\n- `DevOpsAgentRun` has `json_schema_mode_override=\"serialization\"`, so its component stays `DevOpsAgentRun`.\n\n`erp_devops.api.exception_handlers.run_problem.RunProblemHandler(OperationProblemHandler)` gains:\n- No route list: a `RequestValidationError` on any route names the sorted, distinct `str(loc[1])` of its errors whose `loc` starts with `\"body\"` and has a second item, and never a value that was sent (BR-F25-12). The answer has a `fields` key whenever at least one body field is named (the person's request, 2026-12-10).\n- `UNNAMED_BODIES` is removed: a refused customer body (`CommentPosting`, `OfferChoosing`, `RatingGiving`) names its fields too, never their values.\n- `FIELD_ERRORS` adds `SEInvalidVoteBallotException`, so a field is named after the class name, as `request_id`.\n- `INVALID_REQUESTS` adds `SEInvalidRightChangeException`, `SEInvalidVulnerabilityCaseCreationBodyException`, `SEInvalidVulnerabilityCaseChangeBodyException`, `SEInvalidVulnerabilityCaseFixBodyException` (which also catch the errors of the three subclasses), `SEInvalidBudgetSettingException` and `SEInvalidVoteBallotException`.\n- `async def handle_invalid(self, request: Request, error: Exception) -> JSONResponse` keeps its signature, status 422 and code `DEVOPS-REQUEST-01`. The naming of a pydantic `ValidationError` is unchanged, but for `UNNAMED_BODIES`, which is removed.\n\n`backend/devops/tests/api/openapi-before.json` is regenerated, with only request bodies and their schemas added.\n\n**Test helpers (plan change of 10 December 2026, approved by the person):** K12 also owns `backend/devops/tests/api/v1/helpers.py`, `backend/devops/tests/api/v1/spend/cost/helpers.py` and `backend/devops/tests/api/v1/github/vulnerability_case/helpers.py`. In each, `is_problem` accepts an optional `fields` key besides `PROBLEM_KEYS` (for example `sorted(key for key in body if key != \"fields\") == PROBLEM_KEYS`), and changes nothing else: the tests that expect `fields` assert it themselves.",
    "done_when": "`uv run --package erp-devops pytest backend/devops/tests/api -n 2` passes, except a tool_runner failure reported in `blocked_by` for K13. `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` pass. `uv run pytest tests/conventions/signatures/test_signatures.py` shows no endpoint offender.",
    "interface": "Endpoints of `erp_devops.api.v1`. Each keeps its path, method, decorator, tags, summary, response model and the other parameters listed in T1.49's interface. Only the body parameter changes type:\n- `agent.devops_agent.record_run(payload: Annotated[DevOpsAgentRun, Body(description=\"The record of one agent run.\")], service, budgets, logger) -> DevOpsAgentRun`\n- `agent.devops_agent.authorise_read(payload: Annotated[ReadRequest, Body(description=\"The read an agent asks to make.\")], response: Response, service, logger) -> AuditEntry`\n- `agent.devops_agent.change_right(body: Annotated[RightChange, Body()], service, logger) -> DevOpsAgentRight`\n- `copy.copy.refresh(payload: Annotated[RefreshRequest, Body(description=\"The company and run to copy.\")], copies, logger) -> CopySummary`\n- `github.vulnerability_case.create_case(request: Request, payload: Annotated[VulnerabilityCaseCreationBody, Body(description=\"The case to report.\")], service, logger) -> VulnerabilityCaseItem`\n- `github.vulnerability_case.change(request: Request, advisory: str, payload: Annotated[VulnerabilityCaseChangeBody, Body(description=\"The severity and the exploitation.\")], service, logger) -> VulnerabilityCaseItem`\n- `github.vulnerability_case.confirm(request: Request, advisory: str, payload: Annotated[VulnerabilityCaseChangeBody, Body(description=\"The severity and the exploitation.\")], service, logger) -> VulnerabilityCaseItem`\n- `github.vulnerability_case.record_fix(request: Request, advisory: str, payload: Annotated[VulnerabilityCaseFixBody, Body(description=\"The release, its time and the failing test.\")], service, logger) -> VulnerabilityCaseItem`\n- `request.status.record_event(payload: Annotated[GithubRequestEvent, Body(description=\"The GitHub event on a request.\")], service, logger) -> List[RequestStatus]`\n- `request.status.choose_factory_offer(company, request_id, payload: Annotated[OfferChoosing, Body(description=\"The choice: accepted or declined.\")], service, logger) -> FactoryOffer`\n- `request.status.add_comment(company, request_id, payload: Annotated[CommentPosting, Body(description=\"The comment: its text.\")], service, logger) -> RequestComment`\n- `request.status.rate(company, request_id, payload: Annotated[RatingGiving, Body(description=\"The rating, from 1 to 5.\")], service, logger) -> RequestRating`\n- `request.vote.cast(company, payload: Annotated[VoteBallot, Body(description=\"The vote: the number of the declined request.\")], votes, logger) -> RequestVoteReceipt`\n- `spend.budget.set_budget(request: Request, request_id, payload: Annotated[BudgetSetting, Body(description=\"The budget: its amount in euros.\")], budgets, logger) -> BudgetVersion`\n\nThe vulnerability-case endpoints build `VulnerabilityCaseCreation`, `VulnerabilityCaseChange` and `VulnerabilityCaseFix` from the body and `changed_by` from the role header. `cast` builds `VoteCasting(request=payload.request_id, company=company)`. `set_budget` passes `payload.amount_eur`.\n\nModels:\n- `VulnerabilityCaseCreationBody`, `VulnerabilityCaseChangeBody` and `VulnerabilityCaseFixBody`, in `erp_models.schema.requests.github.vulnerability_case.body.{creation,change,fix}`, are the bodies without `changed_by`, with `extra=\"forbid\"`.\n- `VoteBallot` (`erp_models.schema.requests.request.vote.ballot`) has `request_id: int >= 1`, and raises `SEVoteBallotInvalidRequestId` under the base `SEInvalidVoteBallotException`.\n- `BudgetSetting` (`erp_models.schema.requests.spend.budget.setting`) has `amount_eur: Decimal`, and raises `SEBudgetSettingInvalidAmountEur` under the base `SEInvalidBudgetSettingException`.\n- `DevOpsAgentRun` has `json_schema_mode_override=\"serialization\"`, so its component stays `DevOpsAgentRun`.\n\n`erp_devops.api.exception_handlers.run_problem.RunProblemHandler(OperationProblemHandler)` gains:\n- No route list: a `RequestValidationError` on any route names the sorted, distinct `str(loc[1])` of its errors whose `loc` starts with `\"body\"` and has a second item, and never a value that was sent (BR-F25-12). The answer has a `fields` key whenever at least one body field is named (the person's request, 2026-12-10).\n- `UNNAMED_BODIES` is removed: a refused customer body (`CommentPosting`, `OfferChoosing`, `RatingGiving`) names its fields too, never their values.\n- `FIELD_ERRORS` adds `SEInvalidVoteBallotException`, so a field is named after the class name, as `request_id`.\n- `INVALID_REQUESTS` adds `SEInvalidRightChangeException`, `SEInvalidVulnerabilityCaseCreationBodyException`, `SEInvalidVulnerabilityCaseChangeBodyException`, `SEInvalidVulnerabilityCaseFixBodyException` (which also catch the errors of the three subclasses), `SEInvalidBudgetSettingException` and `SEInvalidVoteBallotException`.\n- `async def handle_invalid(self, request: Request, error: Exception) -> JSONResponse` keeps its signature, status 422 and code `DEVOPS-REQUEST-01`. The naming of a pydantic `ValidationError` is unchanged, but for `UNNAMED_BODIES`, which is removed.\n\n`backend/devops/tests/api/openapi-before.json` is regenerated, with only request bodies and their schemas added.",
    "wave": 3
  },
  {
    "id": "K14",
    "title": "Convert devops's ConfigurationRepository, CompanySourceRepository and LogService to models",
    "agent": "implementer",
    "depends_on": [
      "K06",
      "K10"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/platform/configuration.py",
      "backend/devops/src/erp_devops/storage/copy/company_source.py",
      "backend/devops/src/erp_devops/service/platform/log.py",
      "backend/devops/src/erp_devops/service/platform/configuration.py",
      "backend/devops/src/erp_devops/service/jobs/copy_refresh_job.py"
    ],
    "brief": "Under D590 (docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md), a repository's or service's record is a model, and a free-form one is a named RootModel. Type each generic base on the K10 model, which removes the `Dict[str, JsonValue]` type argument, and change the public `create`, `read`/`get`, `update` and `list` signatures:\n- `ConfigurationRepository` returns `RawConfiguration(document)`.\n- `CompanySourceRepository.read` returns `CompanySource(content)`.\n- `LogService` is typed on `LoggerConfiguration`, and `configure()` is unchanged.\n- `ConfigurationService` validates `DevOpsConfig.model_validate(raw.root)`.\n- `CopyRefreshJob` reads `content.root` where it reads the live data.\n\nPrivate helpers may keep dictionaries. Never log a document's content. Update the docstrings. K06's tests are fixed: report a wrong one in `blocked_by` (TKT-19).\n\nInterface (the tests and the code meet on it): Free-form models: `class <Name>(RootModel[Dict[str, JsonValue]])`, `model_config = ConfigDict(frozen=True)`, `root: Dict[str, JsonValue] = Field(default_factory=dict, ...)`. The `validate_root` validator turns None into `{}` and raises `SE<Name>InvalidRoot` for a non-mapping or a non-str key.\n- `erp_models.configuration.raw.RawConfiguration` (exceptions in `erp_models.configuration.exceptions`: `SEInvalidRawConfigurationException`, `SERawConfigurationInvalidRoot`)\n- `erp_models.records.copy.company.source.CompanySource` (exceptions in `erp_models.records.copy.company.exceptions`: `SEInvalidCompanySourceException`, `SECompanySourceInvalidRoot`)\n- `erp_models.configuration.platform.logger.LoggerConfiguration` (exceptions in `erp_models.configuration.platform.exceptions`: `SEInvalidLoggerConfigurationException`, `SELoggerConfigurationInvalidRoot`)\n\nClasses:\n- `erp_devops.storage.platform.configuration.ConfigurationRepository(BaseRepository[RawConfiguration, None, NoPayload, NoPayload, NoPayload])`: `__init__(self, path: Path, logger: Optional[Logger] = None)`. `async def create(self, payload: NoPayload) -> RawConfiguration`, `async def read(self, key: None) -> Optional[RawConfiguration]`, `async def update(self, key: None, change: NoPayload) -> RawConfiguration`, `async def list(self, query: NoPayload) -> List[RawConfiguration]` and `delete`. Every operation but `read` raises `SEOperationNotSupportedError`. `read` raises `SEConfigurationFileUnreadableError` as today.\n- `erp_devops.storage.copy.company_source.CompanySourceRepository(BaseRepository[CompanySource, str, NoPayload, NoPayload, NoPayload])`: the same constructor. `async def read(self, key: str) -> Optional[CompanySource]`, and `create`, `update` and `list` typed on `CompanySource` and raising as today.\n- `erp_devops.service.platform.log.LogService(BaseService[LoggerConfiguration, None, NoPayload, NoPayload, NoPayload])`: `async def create(self, payload: NoPayload) -> LoggerConfiguration`, `async def get(self, key: None) -> Optional[LoggerConfiguration]` and `async def update(self, key: None, change: NoPayload) -> LoggerConfiguration`. All of them raise `SEOperationNotSupportedError`. `configure()` is unchanged.\n- `erp_devops.service.platform.configuration.ConfigurationService` validates `DevOpsConfig` from `RawConfiguration.root`, and its public API is unchanged.",
    "done_when": "`uv run --package erp-devops pytest backend/devops/tests/storage backend/devops/tests/service -n 2` passes, as do `uv run ruff check backend/devops` and `uv run mypy backend/devops/src`.",
    "interface": "Free-form models: `class <Name>(RootModel[Dict[str, JsonValue]])`, `model_config = ConfigDict(frozen=True)`, `root: Dict[str, JsonValue] = Field(default_factory=dict, ...)`. The `validate_root` validator turns None into `{}` and raises `SE<Name>InvalidRoot` for a non-mapping or a non-str key.\n- `erp_models.configuration.raw.RawConfiguration` (exceptions in `erp_models.configuration.exceptions`: `SEInvalidRawConfigurationException`, `SERawConfigurationInvalidRoot`)\n- `erp_models.records.copy.company.source.CompanySource` (exceptions in `erp_models.records.copy.company.exceptions`: `SEInvalidCompanySourceException`, `SECompanySourceInvalidRoot`)\n- `erp_models.configuration.platform.logger.LoggerConfiguration` (exceptions in `erp_models.configuration.platform.exceptions`: `SEInvalidLoggerConfigurationException`, `SELoggerConfigurationInvalidRoot`)\n\nClasses:\n- `erp_devops.storage.platform.configuration.ConfigurationRepository(BaseRepository[RawConfiguration, None, NoPayload, NoPayload, NoPayload])`: `__init__(self, path: Path, logger: Optional[Logger] = None)`. `async def create(self, payload: NoPayload) -> RawConfiguration`, `async def read(self, key: None) -> Optional[RawConfiguration]`, `async def update(self, key: None, change: NoPayload) -> RawConfiguration`, `async def list(self, query: NoPayload) -> List[RawConfiguration]` and `delete`. Every operation but `read` raises `SEOperationNotSupportedError`. `read` raises `SEConfigurationFileUnreadableError` as today.\n- `erp_devops.storage.copy.company_source.CompanySourceRepository(BaseRepository[CompanySource, str, NoPayload, NoPayload, NoPayload])`: the same constructor. `async def read(self, key: str) -> Optional[CompanySource]`, and `create`, `update` and `list` typed on `CompanySource` and raising as today.\n- `erp_devops.service.platform.log.LogService(BaseService[LoggerConfiguration, None, NoPayload, NoPayload, NoPayload])`: `async def create(self, payload: NoPayload) -> LoggerConfiguration`, `async def get(self, key: None) -> Optional[LoggerConfiguration]` and `async def update(self, key: None, change: NoPayload) -> LoggerConfiguration`. All of them raise `SEOperationNotSupportedError`. `configure()` is unchanged.\n- `erp_devops.service.platform.configuration.ConfigurationService` validates `DevOpsConfig` from `RawConfiguration.root`, and its public API is unchanged.",
    "wave": 3
  },
  {
    "id": "K15",
    "title": "Convert platform's ContractRepository and ContractService.check to OpenApiDocument",
    "agent": "implementer",
    "depends_on": [
      "K07",
      "K10"
    ],
    "files": [
      "backend/platform/src/erp_platform/storage/contract/contract.py",
      "backend/platform/src/erp_platform/service/contract/contract.py",
      "backend/platform/tests/storage/contract/contract/test_unsupported_operations.py"
    ],
    "brief": "Under D590 (docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md), the generated OpenAPI document is the RootModel `OpenApiDocument` of `outputs/contract/`. Type `ContractRepository`'s generic base and public methods on it: `read` returns `OpenApiDocument(document)`. `ContractService.check` takes `generated: OpenApiDocument`, compares the models, and passes `.root` to its private `_compare`. Errors, logs and `ContractReport` stay as they are. Platform's endpoints and its committed `backend/platform/openapi.json` do not change. If another file of `backend/platform/src` calls these methods, report it in `blocked_by` (TKT-19). Update the docstrings. K07's tests are fixed.\n\nInterface (the tests and the code meet on it): Free-form model `erp_models.outputs.contract.document.OpenApiDocument(RootModel[Dict[str, JsonValue]])`: `model_config = ConfigDict(frozen=True)`, `root: Dict[str, JsonValue] = Field(default_factory=dict, ...)`. The `validate_root` validator turns None into `{}` and raises `SEOpenApiDocumentInvalidRoot` for a non-mapping or a non-str key. Exceptions in `erp_models.outputs.contract.exceptions`: `SEInvalidOpenApiDocumentException`, `SEOpenApiDocumentInvalidRoot`.\n\nClasses:\n- `erp_platform.storage.contract.contract.ContractRepository(BaseRepository[OpenApiDocument, Path, NoPayload, NoPayload, NoPayload])`: the constructor is unchanged. `async def read(self, key: Path) -> Optional[OpenApiDocument]`, `async def create(self, payload: NoPayload) -> OpenApiDocument`, `async def update(self, key: Path, change: NoPayload) -> OpenApiDocument` and `async def list(self, query: NoPayload) -> List[OpenApiDocument]`. The unsupported operations raise as today. `read` raises the same errors as today.\n- `erp_platform.service.contract.contract.ContractService`: `async def check(self, generated: OpenApiDocument, document_path: Path, baseline_path: Optional[Path]) -> ContractReport`. It raises `SEOpenApiDocumentUnreadableError` as today. Stale means `committed != generated` as models.\n\n**Contract test (plan change of 10 December 2026, approved by the person):** K15 also owns `backend/platform/tests/storage/contract/contract/test_unsupported_operations.py`. Its assertion on what `read` returns compares the model's `.root` with `self.DOCUMENT`, since `read` returns an `OpenApiDocument`; nothing else changes.",
    "done_when": "`uv run --package erp-platform pytest backend/platform/tests -n 2` passes, as do `uv run ruff check backend/platform` and `uv run mypy backend/platform/src`.",
    "interface": "Free-form model `erp_models.outputs.contract.document.OpenApiDocument(RootModel[Dict[str, JsonValue]])`: `model_config = ConfigDict(frozen=True)`, `root: Dict[str, JsonValue] = Field(default_factory=dict, ...)`. The `validate_root` validator turns None into `{}` and raises `SEOpenApiDocumentInvalidRoot` for a non-mapping or a non-str key. Exceptions in `erp_models.outputs.contract.exceptions`: `SEInvalidOpenApiDocumentException`, `SEOpenApiDocumentInvalidRoot`.\n\nClasses:\n- `erp_platform.storage.contract.contract.ContractRepository(BaseRepository[OpenApiDocument, Path, NoPayload, NoPayload, NoPayload])`: the constructor is unchanged. `async def read(self, key: Path) -> Optional[OpenApiDocument]`, `async def create(self, payload: NoPayload) -> OpenApiDocument`, `async def update(self, key: Path, change: NoPayload) -> OpenApiDocument` and `async def list(self, query: NoPayload) -> List[OpenApiDocument]`. The unsupported operations raise as today. `read` raises the same errors as today.\n- `erp_platform.service.contract.contract.ContractService`: `async def check(self, generated: OpenApiDocument, document_path: Path, baseline_path: Optional[Path]) -> ContractReport`. It raises `SEOpenApiDocumentUnreadableError` as today. Stale means `committed != generated` as models.",
    "wave": 3
  },
  {
    "id": "K16",
    "title": "Convert erp_config's EnvironmentOverrides.apply to RawConfiguration",
    "agent": "implementer",
    "depends_on": [
      "K08",
      "K10"
    ],
    "files": [
      "backend/shared/config/src/erp_config/loading/environment_overrides.py",
      "backend/shared/config/src/erp_config/loading/app_config_loader.py"
    ],
    "brief": "Under D590 (docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md), the raw configuration before validation is the RootModel `RawConfiguration`. `EnvironmentOverrides.apply` takes and returns one, building a new model from a deep copy of `data.root` with the overrides, and never changes its input. `AppConfigLoader` wraps the YAML mapping as `RawConfiguration(...)` before `apply`, and validates its config class from `.root`. Its public API is unchanged. `erp_config` already depends on `erp-models`. Never log a configuration value. Update the docstrings. K08's tests are fixed: report a wrong one in `blocked_by` (TKT-19).\n\nInterface (the tests and the code meet on it): Free-form model `erp_models.configuration.raw.RawConfiguration(RootModel[Dict[str, JsonValue]])`: `model_config = ConfigDict(frozen=True)`, `root: Dict[str, JsonValue] = Field(default_factory=dict, ...)`. The `validate_root` validator turns None into `{}` and raises `SERawConfigurationInvalidRoot` for a non-mapping or a non-str key. Exceptions in `erp_models.configuration.exceptions`: `SEInvalidRawConfigurationException`, `SERawConfigurationInvalidRoot`.\n\nClass `erp_config.loading.environment_overrides.EnvironmentOverrides`: the constructor `(prefix, environ, logger=None)` and `variables()` are unchanged. `def apply(self, data: RawConfiguration) -> RawConfiguration` returns a new model and raises the same exceptions as today. `erp_config.loading.app_config_loader.AppConfigLoader` keeps its public signatures and wraps its raw mapping in `RawConfiguration` before `apply`.",
    "done_when": "`uv run --package erp-config pytest backend/shared/config/tests -n 2` and `uv run --package erp-platform pytest backend/platform/tests/conf -n 2` pass, as do `uv run ruff check backend/shared/config` and `uv run mypy backend/shared/config/src`.",
    "interface": "Free-form model `erp_models.configuration.raw.RawConfiguration(RootModel[Dict[str, JsonValue]])`: `model_config = ConfigDict(frozen=True)`, `root: Dict[str, JsonValue] = Field(default_factory=dict, ...)`. The `validate_root` validator turns None into `{}` and raises `SERawConfigurationInvalidRoot` for a non-mapping or a non-str key. Exceptions in `erp_models.configuration.exceptions`: `SEInvalidRawConfigurationException`, `SERawConfigurationInvalidRoot`.\n\nClass `erp_config.loading.environment_overrides.EnvironmentOverrides`: the constructor `(prefix, environ, logger=None)` and `variables()` are unchanged. `def apply(self, data: RawConfiguration) -> RawConfiguration` returns a new model and raises the same exceptions as today. `erp_config.loading.app_config_loader.AppConfigLoader` keeps its public signatures and wraps its raw mapping in `RawConfiguration` before `apply`.",
    "wave": 3
  },
  {
    "id": "K21",
    "title": "README and graph of backend/models",
    "agent": "doc-writer",
    "depends_on": [
      "K10",
      "K11"
    ],
    "files": [
      "backend/models/README.md",
      "backend/models/.graphify/graph.svg"
    ],
    "brief": "TKT-29 (docs/harness/rules/tkt-29.md): T1.51 adds models to `erp_models`. Update its README in the shape of the `readme` skill. List the free-form RootModels and where they sit (D590, docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md, and D588, docs/specs/06-decisions/technical/d588-erp-models-grouped-by-entity.md), the new request bodies (`schema/requests/github/vulnerability_case/body/`, `schema/requests/request/vote/ballot.py`, `schema/requests/spend/budget/setting.py`), and `DevOpsAgentRun`'s serialization schema mode. Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/models`. Do not edit `backend/models/importers.yaml` or `backend/README.md`.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/models` prints nothing.",
    "interface": "",
    "wave": 3
  },
  {
    "id": "K13",
    "title": "Convert the MCP servers, A2aAgent.card and ToolRunner.input_schema to models",
    "agent": "implementer",
    "depends_on": [
      "K05",
      "K10",
      "K12"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/mcp_server/mcp_server.py",
      "backend/devops/src/erp_devops/api/assistant_mcp_server/assistant_mcp_server.py",
      "backend/devops/src/erp_devops/api/copy_mcp_server/copy_mcp_server.py",
      "backend/devops/src/erp_devops/api/a2a_agent/a2a_agent.py",
      "backend/devops/src/erp_devops/api/tool_runner/tool_runner.py"
    ],
    "brief": "D590 (docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md) covers the public methods of the protocol classes: `call_tool` of the three MCP servers, `A2aAgent.card` and `ToolRunner.input_schema` take and return the free-form RootModels of K10. Their documents are kept in `root`. The JSON-RPC envelope and every answer on the wire stay as they are.\n- `AssistantMcpServer.serve` wraps the raw arguments in `McpToolArguments`.\n- `CopyMcpServer.call_tool` passes `arguments.root` on to the MCP SDK.\n- `list_tools` and `ToolRunner.invoke` read `input_schema(tool).root`.\n- `serve_card` answers `card.root`.\n\nPrivate helpers may keep their dictionaries. Since K12, request bodies are `$ref`s to components, so `input_schema` must inline them like the other references (`REF_PREFIX`, `DEFS_PREFIX`), with no `#/components/` left. Update the docstrings, and log at each level that applies (AGENT.md, Logging). K05's tests are fixed: report a wrong one in `blocked_by` (TKT-19).\n\nInterface (the tests and the code meet on it): Free-form models: `class <Name>(RootModel[Dict[str, JsonValue]])`, `model_config = ConfigDict(frozen=True)`, `root: Dict[str, JsonValue] = Field(default_factory=dict, ...)`. The `validate_root` validator turns None into `{}` and raises `SE<Name>InvalidRoot` for a non-mapping or a non-str key.\n- `erp_models.schema.requests.assistant.tool_arguments.McpToolArguments` (exceptions in `erp_models.schema.requests.assistant.exceptions`: `SEInvalidMcpToolArgumentsException`, `SEMcpToolArgumentsInvalidRoot`)\n- `erp_models.schema.responses.agent.card.A2aAgentCard` (exceptions in `erp_models.schema.responses.agent.exceptions`: `SEInvalidA2aAgentCardException`, `SEA2aAgentCardInvalidRoot`)\n- `erp_models.schema.responses.agent.input_schema.ToolInputSchema` (exceptions in `erp_models.schema.responses.agent.exceptions`: `SEInvalidToolInputSchemaException`, `SEToolInputSchemaInvalidRoot`)\n\nClasses:\n- `erp_devops.api.mcp_server.mcp_server.McpServer(MountedApp)`: `@abstractmethod async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]`\n- `erp_devops.api.assistant_mcp_server.assistant_mcp_server.AssistantMcpServer(McpServer)`: `async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]`. Its `serve` wraps the raw arguments in `McpToolArguments` before the call. The other members are unchanged.\n- `erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer(McpServer)`: `async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]`, which passes `arguments.root` on to the MCP SDK. The other members are unchanged.\n- `erp_devops.api.a2a_agent.a2a_agent.A2aAgent(MountedApp)`: `def card(self, url: str) -> A2aAgentCard`, with the same keys as today in `root`. `serve_card` answers `card.root` unchanged on the wire.\n- `erp_devops.api.tool_runner.tool_runner.ToolRunner`: `def input_schema(self, tool: AssistantTool) -> ToolInputSchema`, with the same schema as today in `root`. `invoke` reads `.root`.",
    "done_when": "`uv run --package erp-devops pytest backend/devops/tests/api -n 2` passes, as do `uv run ruff check backend/devops` and `uv run mypy backend/devops/src`.",
    "interface": "Free-form models: `class <Name>(RootModel[Dict[str, JsonValue]])`, `model_config = ConfigDict(frozen=True)`, `root: Dict[str, JsonValue] = Field(default_factory=dict, ...)`. The `validate_root` validator turns None into `{}` and raises `SE<Name>InvalidRoot` for a non-mapping or a non-str key.\n- `erp_models.schema.requests.assistant.tool_arguments.McpToolArguments` (exceptions in `erp_models.schema.requests.assistant.exceptions`: `SEInvalidMcpToolArgumentsException`, `SEMcpToolArgumentsInvalidRoot`)\n- `erp_models.schema.responses.agent.card.A2aAgentCard` (exceptions in `erp_models.schema.responses.agent.exceptions`: `SEInvalidA2aAgentCardException`, `SEA2aAgentCardInvalidRoot`)\n- `erp_models.schema.responses.agent.input_schema.ToolInputSchema` (exceptions in `erp_models.schema.responses.agent.exceptions`: `SEInvalidToolInputSchemaException`, `SEToolInputSchemaInvalidRoot`)\n\nClasses:\n- `erp_devops.api.mcp_server.mcp_server.McpServer(MountedApp)`: `@abstractmethod async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]`\n- `erp_devops.api.assistant_mcp_server.assistant_mcp_server.AssistantMcpServer(McpServer)`: `async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]`. Its `serve` wraps the raw arguments in `McpToolArguments` before the call. The other members are unchanged.\n- `erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer(McpServer)`: `async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]`, which passes `arguments.root` on to the MCP SDK. The other members are unchanged.\n- `erp_devops.api.a2a_agent.a2a_agent.A2aAgent(MountedApp)`: `def card(self, url: str) -> A2aAgentCard`, with the same keys as today in `root`. `serve_card` answers `card.root` unchanged on the wire.\n- `erp_devops.api.tool_runner.tool_runner.ToolRunner`: `def input_schema(self, tool: AssistantTool) -> ToolInputSchema`, with the same schema as today in `root`. `invoke` reads `.root`.",
    "wave": 4
  },
  {
    "id": "K19",
    "title": "README and graph of backend/platform",
    "agent": "doc-writer",
    "depends_on": [
      "K15"
    ],
    "files": [
      "backend/platform/README.md",
      "backend/platform/.graphify/graph.svg"
    ],
    "brief": "TKT-29 (docs/harness/rules/tkt-29.md): T1.51 changes `backend/platform`'s contract check. Update its README in the shape of the `readme` skill: `ContractRepository` reads, and `ContractService.check` takes, an `OpenApiDocument` RootModel of `erp_models.outputs.contract`, as D590 (docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md) states. Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/platform`. Leave the container READMEs alone.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/platform` prints nothing.",
    "interface": "",
    "wave": 4
  },
  {
    "id": "K20",
    "title": "README and graph of backend/shared/config",
    "agent": "doc-writer",
    "depends_on": [
      "K16"
    ],
    "files": [
      "backend/shared/config/README.md",
      "backend/shared/config/.graphify/graph.svg"
    ],
    "brief": "TKT-29 (docs/harness/rules/tkt-29.md): T1.51 changes `erp_config`. Update its README in the shape of the `readme` skill: `EnvironmentOverrides.apply` takes and returns a `RawConfiguration` RootModel of `erp_models.configuration.raw`, as D590 (docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md) states. Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/config`. Do not edit `backend/shared/README.md`, a container that integration redraws.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/shared/config` prints nothing.",
    "interface": "",
    "wave": 4
  },
  {
    "id": "K17",
    "title": "AGENT.md (Typing, Pydantic models) and the conventions page for D590",
    "agent": "doc-writer",
    "depends_on": [
      "K09",
      "K12",
      "K13",
      "K14",
      "K15",
      "K16"
    ],
    "files": [
      "AGENT.md",
      "docs/technical/architecture/conventions.md"
    ],
    "brief": "D590 (docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md), under Consequences, asks T1.51 to update AGENT.md's Typing and Pydantic models sections and the conventions page.\n\n- **AGENT.md, Typing.** Add a bullet. No public method of a class and no FastAPI endpoint, in `backend/`, `plugins/` or `sdk/`, takes or returns `Dict[str, JsonValue]` (or `Mapping`, or an alias of either), alone or nested, nor types a generic base class with it. It takes a model of `erp_models` instead. Link D590 and say that it completes D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md).\n- **AGENT.md, Pydantic models.** Add these points:\n  - An endpoint takes its body as `payload: Annotated[<Model>, Body(...)]`, and its checks are the model's validators.\n  - A repository's record is a model of `records/<domain>/`.\n  - A free-form JSON document is a named `RootModel` whose `root` is the dictionary, with a `root` description and validator and no `extra=\"forbid\"`. Name the placements of this ticket: `configuration/raw.py`, `configuration/platform/logger.py`, `outputs/contract/document.py`, `records/copy/company/source.py`, `schema/requests/assistant/tool_arguments.py`, and `schema/responses/agent/card.py` and `input_schema.py`.\n- **docs/technical/architecture/conventions.md.** Add a bullet after the D587 one: a public method or an endpoint that takes or returns `Dict[str, JsonValue]`, alone or nested, and a generic base class typed with it. Private methods, the validators of `erp_models`, the `RootModel` bases, `tests/` and the harness are left out, and `FORCED_ANNOTATIONS` is the only allow-list. It is checked by `tests/conventions/signatures/`, which holds the signature scanner, as D590 says.\n\nUse plain British English with no em dashes, and keep each page's style. Do not touch T1.36's pages (`docs/technical/delivery/ci-cd-and-stages.md`, `docs/technical/operations/devops.md`) or `docs/specs/`.",
    "done_when": "`uv run pytest tests/conventions -n 2` passes, `tests/conventions/signatures/test_signatures.py` included. AGENT.md and docs/technical/architecture/conventions.md state the D590 rule with a working link to D590.",
    "interface": "",
    "wave": 5
  },
  {
    "id": "K18",
    "title": "README and graph of backend/devops",
    "agent": "doc-writer",
    "depends_on": [
      "K12",
      "K13",
      "K14"
    ],
    "files": [
      "backend/devops/README.md",
      "backend/devops/.graphify/graph.svg"
    ],
    "brief": "TKT-29 (docs/harness/rules/tkt-29.md): T1.51 changes the code of `backend/devops`, so update its README in the shape of the `readme` skill (`.claude/skills/readme/`). Say that the endpoints take typed request bodies whose models hold their checks, and that a refused body is answered 422 with `DEVOPS-REQUEST-01`, naming its fields on every route, never the values sent. Say that the MCP servers, the A2A card, the tool runner, the configuration and company-source repositories and `LogService` take and return models of `erp_models`, as D590 (docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md) states. Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/devops`. Do not edit the container READMEs (`backend/README.md`), which integration redraws.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/devops` prints nothing.",
    "interface": "",
    "wave": 5
  }
]
```

</details>
