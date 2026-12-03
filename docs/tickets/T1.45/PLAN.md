# T1.45 plan: Logs everywhere but in the Pydantic models

**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)
- [Rules a test enforces](../../technical/architecture/conventions.md)
- [The service and repository layers](../../technical/architecture/service-and-repository-layers.md)
- [Operations](../../technical/operations/operations.md#logs)
<!-- /ticket:specs -->

## Summary

T1.45 in five waves. Wave 1: three test-writer tasks for the three new rules of tests/conventions/, in a new folder tests/conventions/logs/ (tests/conventions/loggers/ already holds 4 of 5 files): a public endpoint that logs nothing at INFO, a raise with no ERROR log before it, and a function of more than one statement that logs nothing. Wave 2: one implementer writes the LogScanner base and its three scanners against the same interface. Wave 3: sixteen implementer tasks fix what the scanners report, one folder group each, and two doc-writer tasks run beside them. The implementer groups are the devops api, the devops service in two halves, the devops storage, the devops entities and lifecycle, platform with the nine shared libraries in three groups, and erp_harness and erp_ci in eight groups. One doc-writer task updates AGENT.md's Logging section and conventions.md; the other updates the service-and-repository and operations pages. Wave 4: four doc-writer tasks redraw the READMEs and graphs of the code folders that changed. Each fix task is done when a check running all three scanners on its own folders prints nothing. plugins/ and sdk/ have no source yet and get no task.

## Assumptions

- The roadmap names no use case, business rule, entity, flow or requirement for this ticket: the acceptance criteria cite D576, which settles it.
- The roadmap row names no screen and no budget, and its area has no frontend/, so the ticket touches neither.
- The specifications do not number the three new tests, name their folders or list the exempt kinds: the ticket takes as exempt the Pydantic models, tests, one-line getters and predicates, data holders and per-event code only.
- Criteria 1 to 8 split the deliverables of the roadmap row, as no page numbers them.
- A function of more than one statement is read as one whose body, its docstring left out, holds more than one statement.
- A command file's thin __main__ block and an __init__ are taken as exempt from the silent-function test, having one statement at most.
- The three new tests go in a new folder, tests/conventions/logs/, with one sub-folder per rule (endpoint_logs/, raise_logs/, silent_functions/) and a shared base, LogScanner. tests/conventions/loggers/ already holds 4 of 5 Python files, and tests/conventions/ holds 5 of 5.
- Endpoints are found in two ways. One is a module-level function under a service's api/ decorated with a route method of a router, as EndpointScanner of T1.44 does. The other is a method that a router class registers with add_api_route(path, self.<method>), as BudgetsRouter, CopiesRouter, CostsRouter and QualityRouter do.
- A log call is a call <receiver>.<level>(...) whose receiver, written as source, ends with 'logger' (logger, self.logger). The endpoint rule wants an 'info' call. The raise rule wants an 'error', 'exception' or 'critical' call as an earlier statement of the same block as the raise.
- A bare raise counts as a raise, so it needs its ERROR log too, which is the strictest reading of 'ERROR just before each raise'. raise self._unsupported(...) is left out: T1.44 fixes that body, and the helper logs at ERROR and returns the error (docs/technical/architecture/service-and-repository-layers.md).
- Data holders, which stay silent, are taken to be classes decorated @dataclass and subclasses of NamedTuple, TypedDict, Protocol, Enum/StrEnum/IntEnum, BaseModel/RootModel or an exception (a base ending in Error or Exception, or a class named SE...). Every models/ package (erp_models, devops models/, the harness models/ packages) and every tests/ folder is left out.
- The specifications give no marker for 'code that runs for every event'. The plan uses a Notes: bullet in the function's docstring that starts with 'Runs for every event', in line with AGENT.md's rule that a reason belongs in Notes:. It is visible to the reviewer, and K21 writes it down in AGENT.md.
- As the ticket's last assumption reads, __init__ methods are left out of the silent-function rule, and so are @abstractmethod and @overload functions. A one-line getter or predicate is a body of one statement once its docstring is left out.
- Every harness file is judged, because the TKT-33 backlog in pyproject.toml is empty. The harness command files are thin: the only code in them is their __main__ block, which holds no function, so no task owns them. Files placed directly in erp_harness/ or erp_ci/ outside the listed sub-packages are assumed to hold no function. K04 reports any breach in a folder that no task owns.
- plugins/ has no package and sdk/ has no src/ yet, so no task changes them. qa/ is its own uv project outside the ticket's areas and is not scanned.
- The fix tasks change no test. A logger parameter added last with a default of None keeps every caller and test working. For the harness, logs reach stderr only through HarnessCommand.main at ERP_HARNESS_LOG_LEVEL (WARNING by default). A refusal a command or hook prints itself is logged at INFO, so its stdout, and its default stderr on success, do not change (criterion 6).
- AGENT.md is a root document, not a specification, so a doc-writer task (K21) updates it along with docs/technical/architecture/conventions.md.
- The container READMEs (backend/README.md, backend/shared/README.md) and their .graphify folders belong to no task: ticket_tree.py integrate redraws them (TKT-16, TKT-29). The .claude/ and .github/ folders have no README under the README rule, so the harness fix tasks have no README task.
- The repository-level tests test_endpoint_logs.py, test_raise_logs.py and test_silent_functions.py fail until wave 3 ends. Each fix task proves its part with the three scanners run on its own folders, and the three tests pass once every task of wave 3 is integrated.

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03) | 3 of 3 |
| 2 | [K04](#k04) | 1 of 1 |
| 3 | [K05](#k05), [K06](#k06), [K07](#k07), [K08](#k08), [K09](#k09), [K10](#k10), [K11](#k11), [K12](#k12), [K13](#k13), [K14](#k14), [K15](#k15), [K16](#k16), [K17](#k17), [K18](#k18), [K19](#k19), [K20](#k20), [K21](#k21), [K22](#k22), [K27](#k27) | 8 of 19 |
| 4 | [K23](#k23), [K24](#k24), [K25](#k25), [K26](#k26), [K28](#k28), [K29](#k29) | 6 of 6 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Tests of the endpoint-log rule: every endpoint logs at INFO | 🧪 test-writer | none | [K04](#k04) |
| 1 | [K02](#k02) Tests of the raise-log rule: an ERROR log before each raise | 🧪 test-writer | none | [K04](#k04) |
| 1 | [K03](#k03) Tests of the silent-function rule: a function of more than one statement logs | 🧪 test-writer | none | [K04](#k04), [K29](#k29) |
| 2 | [K04](#k04) LogScanner base and the endpoint-log, raise-log and silent-function scanners | 🐍 implementer | [K01](#k01), [K02](#k02), [K03](#k03) | [K05](#k05), [K06](#k06), [K07](#k07), [K08](#k08), [K09](#k09), [K10](#k10), [K11](#k11), [K12](#k12), [K13](#k13), [K14](#k14), [K15](#k15), [K16](#k16), [K17](#k17), [K18](#k18), [K19](#k19), [K20](#k20), [K21](#k21), [K22](#k22), [K27](#k27) |
| 3 | [K05](#k05) devops api: every endpoint logs at INFO, every function logs, an ERROR before each raise | 🐍 implementer | [K04](#k04) | [K23](#k23) |
| 3 | [K06](#k06) devops service, first half: every function logs, an ERROR before each raise | 🐍 implementer | [K04](#k04) | [K23](#k23) |
| 3 | [K07](#k07) devops service, second half: every function logs, an ERROR before each raise | 🐍 implementer | [K04](#k04) | [K23](#k23) |
| 3 | [K08](#k08) devops storage: every function logs, an ERROR before each raise | 🐍 implementer | [K04](#k04) | [K23](#k23) |
| 3 | [K09](#k09) devops entities and lifecycle: every function logs, an ERROR before each raise | 🐍 implementer | [K04](#k04) | [K23](#k23) |
| 3 | [K10](#k10) platform service, config and context libraries: endpoints at INFO, every function logs, an ERROR before each raise | 🐍 implementer | [K04](#k04) | [K24](#k24) |
| 3 | [K11](#k11) entities, lifecycle, logging and metering libraries: every function logs, an ERROR before each raise | 🐍 implementer | [K04](#k04) | [K25](#k25) |
| 3 | [K12](#k12) outbox, testing and country-rules libraries: every function logs, an ERROR before each raise | 🐍 implementer | [K04](#k04) | [K26](#k26) |
| 3 | [K13](#k13) Harness erp_harness/tickets: every function logs, an ERROR before each raise, stdout unchanged | 🐍 implementer | [K04](#k04) | none |
| 3 | [K14](#k14) Harness erp_harness/reports: every function logs, an ERROR before each raise, stdout unchanged | 🐍 implementer | [K04](#k04) | none |
| 3 | [K15](#k15) Harness erp_harness/plans, specs and markdown: every function logs, an ERROR before each raise, stdout unchanged | 🐍 implementer | [K04](#k04) | none |
| 3 | [K16](#k16) Harness erp_harness/team, repair and contracts: every function logs, an ERROR before each raise, stdout unchanged | 🐍 implementer | [K04](#k04) | none |
| 3 | [K17](#k17) Harness erp_harness/checks, verification and hooks: every function logs, an ERROR before each raise, stdout unchanged | 🐍 implementer | [K04](#k04) | none |
| 3 | [K18](#k18) Harness erp_harness/docs, github, layout and commands: every function logs, an ERROR before each raise, stdout unchanged | 🐍 implementer | [K04](#k04) | none |
| 3 | [K19](#k19) CI erp_ci agents, api, changes, commands, contracts, feature_study, github: every function logs, an ERROR before each raise | 🐍 implementer | [K04](#k04) | none |
| 3 | [K20](#k20) CI erp_ci pulls, releases, repository, runs, specs, triage: every function logs, an ERROR before each raise | 🐍 implementer | [K04](#k04) | [K28](#k28), [K29](#k29) |
| 3 | [K21](#k21) AGENT.md Logging and Rules a test enforces: the three log rules | 📝 doc-writer | [K04](#k04) | none |
| 3 | [K22](#k22) Design pages: the logs of the service and repository layers and of Operations | 📝 doc-writer | [K04](#k04) | none |
| 4 | [K23](#k23) README and graph of backend/devops after its logs | 📝 doc-writer | [K05](#k05), [K06](#k06), [K07](#k07), [K08](#k08), [K09](#k09) | none |
| 4 | [K24](#k24) READMEs and graphs of backend/platform, shared/config and shared/context after their logs | 📝 doc-writer | [K10](#k10) | none |
| 4 | [K25](#k25) READMEs and graphs of shared entities, lifecycle, logging and metering after their logs | 📝 doc-writer | [K11](#k11) | none |
| 4 | [K26](#k26) READMEs and graphs of shared outbox, testing and country-rules after their logs | 📝 doc-writer | [K12](#k12) | none |
| 3 | [K27](#k27) CI erp_ci agent_fix, bugs, revisions, spec_checks: every function logs, an ERROR before each raise | 🐍 implementer | [K04](#k04) | none |
| 4 | [K28](#k28) CI command test: an error of the script logs its ERROR line before its message on stderr | 🐍 implementer | [K20](#k20) | none |
| 4 | [K29](#k29) Harness code develop gained since the plan, and the OpenAPI export refusal: every function logs, one line on stderr | 🐍 implementer | [K03](#k03), [K20](#k20) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Tests of the endpoint-log rule: every endpoint logs at INFO"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Tests of the raise-log rule: an ERROR log before each raise"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Tests of the silent-function rule: a function of more than one statement logs"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K04["K04 · 🐍 implementer<br/>LogScanner base and the endpoint-log, raise-log and silent-function scanners"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K05["K05 · 🐍 implementer<br/>devops api: every endpoint logs at INFO, every function logs, an ERROR before each raise"]:::implementer
    K06["K06 · 🐍 implementer<br/>devops service, first half: every function logs, an ERROR before each raise"]:::implementer
    K07["K07 · 🐍 implementer<br/>devops service, second half: every function logs, an ERROR before each raise"]:::implementer
    K08["K08 · 🐍 implementer<br/>devops storage: every function logs, an ERROR before each raise"]:::implementer
    K09["K09 · 🐍 implementer<br/>devops entities and lifecycle: every function logs, an ERROR before each raise"]:::implementer
    K10["K10 · 🐍 implementer<br/>platform service, config and context libraries: endpoints at INFO, every function logs, an ERROR before each raise"]:::implementer
    K11["K11 · 🐍 implementer<br/>entities, lifecycle, logging and metering libraries: every function logs, an ERROR before each raise"]:::implementer
    K12["K12 · 🐍 implementer<br/>outbox, testing and country-rules libraries: every function logs, an ERROR before each raise"]:::implementer
    K13["K13 · 🐍 implementer<br/>Harness erp_harness/tickets: every function logs, an ERROR before each raise, stdout unchanged"]:::implementer
    K14["K14 · 🐍 implementer<br/>Harness erp_harness/reports: every function logs, an ERROR before each raise, stdout unchanged"]:::implementer
    K15["K15 · 🐍 implementer<br/>Harness erp_harness/plans, specs and markdown: every function logs, an ERROR before each raise, stdout unchanged"]:::implementer
    K16["K16 · 🐍 implementer<br/>Harness erp_harness/team, repair and contracts: every function logs, an ERROR before each raise, stdout unchanged"]:::implementer
    K17["K17 · 🐍 implementer<br/>Harness erp_harness/checks, verification and hooks: every function logs, an ERROR before each raise, stdout unchanged"]:::implementer
    K18["K18 · 🐍 implementer<br/>Harness erp_harness/docs, github, layout and commands: every function logs, an ERROR before each raise, stdout unchanged"]:::implementer
    K19["K19 · 🐍 implementer<br/>CI erp_ci agents, api, changes, commands, contracts, feature_study, github: every function logs, an ERROR before each raise"]:::implementer
    K20["K20 · 🐍 implementer<br/>CI erp_ci pulls, releases, repository, runs, specs, triage: every function logs, an ERROR before each raise"]:::implementer
    K21["K21 · 📝 doc-writer<br/>AGENT.md Logging and Rules a test enforces: the three log rules"]:::doc_writer
    K22["K22 · 📝 doc-writer<br/>Design pages: the logs of the service and repository layers and of Operations"]:::doc_writer
    K27["K27 · 🐍 implementer<br/>CI erp_ci agent_fix, bugs, revisions, spec_checks: every function logs, an ERROR before each raise"]:::implementer
  end
  subgraph W4["Wave 4"]
    direction TB
    K23["K23 · 📝 doc-writer<br/>README and graph of backend/devops after its logs"]:::doc_writer
    K24["K24 · 📝 doc-writer<br/>READMEs and graphs of backend/platform, shared/config and shared/context after their logs"]:::doc_writer
    K25["K25 · 📝 doc-writer<br/>READMEs and graphs of shared entities, lifecycle, logging and metering after their logs"]:::doc_writer
    K26["K26 · 📝 doc-writer<br/>READMEs and graphs of shared outbox, testing and country-rules after their logs"]:::doc_writer
    K28["K28 · 🐍 implementer<br/>CI command test: an error of the script logs its ERROR line before its message on stderr"]:::implementer
    K29["K29 · 🐍 implementer<br/>Harness code develop gained since the plan, and the OpenAPI export refusal: every function logs, one line on stderr"]:::implementer
  end
  K01 --> K04
  K02 --> K04
  K03 --> K04
  K04 --> K05
  K04 --> K06
  K04 --> K07
  K04 --> K08
  K04 --> K09
  K04 --> K10
  K04 --> K11
  K04 --> K12
  K04 --> K13
  K04 --> K14
  K04 --> K15
  K04 --> K16
  K04 --> K17
  K04 --> K18
  K04 --> K19
  K04 --> K20
  K04 --> K21
  K04 --> K22
  K05 --> K23
  K06 --> K23
  K07 --> K23
  K08 --> K23
  K09 --> K23
  K10 --> K24
  K11 --> K25
  K12 --> K26
  K04 --> K27
  K20 --> K28
  K03 --> K29
  K20 --> K29
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Tests of the endpoint-log rule: every endpoint logs at INFO

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K04](#k04) |

**Files** (only this task may change them in its wave):

- `tests/conventions/logs/endpoint_logs/test_endpoint_log_scanner.py`
- `tests/conventions/logs/endpoint_logs/test_endpoint_logs.py`
- `tests/conventions/logs/endpoint_logs/helpers.py`

**Done when:** `uv run ruff check tests/conventions/logs/endpoint_logs` and `uv run ruff format --check` on the files pass; `uv run --all-packages pytest --collect-only -q tests/conventions/logs/endpoint_logs` fails only because tests.conventions.logs.endpoint_logs.endpoint_log_scanner (or tests.conventions.logs.log_scanner) does not exist yet.

**Brief:**

Ticket T1.45 (docs/tickets/T1.45/TICKET.md), acceptance criterion 1. Rule from D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, "Logs everywhere but in the Pydantic models": every endpoint of api/ logs at INFO what it did) and AGENT.md#logging. The list of rules is docs/technical/architecture/conventions.md. Write the tests first, against the pinned interface (EndpointLogScanner and its LogScanner base); the scanner does not exist yet. Follow the shape of tests/conventions/endpoints/test_endpoint_scanner.py and tests/conventions/endpoints/test_endpoints.py: no __init__.py, no docstrings, one Test&lt;Subject> class per file, test names written as sentences, and fixture-building helpers in helpers.py (imported by their full path, tests.conventions.logs.endpoint_logs.helpers).

1) test_endpoint_log_scanner.py, class TestEndpointLogScanner: build tmp_path trees with backend/&lt;svc>/Dockerfile and backend/&lt;svc>/src/&lt;pkg>/api/v1/&lt;x>.py, and assert breaches(). Cover these cases: a decorated module-level endpoint with no logger.info is reported; one with logger.info passes; one with self.logger.info inside a nested if passes; one that only logs at debug or error is reported; a method registered with router.add_api_route("/x", self.handler, ...) or endpoint=self.handler, with no self.logger.info, is reported, and passes once it has one; a method not registered is ignored; a file outside api/ is ignored; a backend folder without a Dockerfile is ignored; the breach text is exactly "&lt;rel path>:&lt;line> &lt;qualified name>: the endpoint logs nothing at INFO"; the output is sorted; breaches(under=...) keeps only the paths under that prefix; a file that does not parse is skipped. Use pytest.mark.parametrize for cases of one behaviour.

2) test_endpoint_logs.py, class TestEndpointLogs: test_every_endpoint_of_the_repository_logs_at_info asserts EndpointLogScanner(ROOT).breaches() == [] (ROOT from tests.conventions.helpers). It fails until wave 3; that is expected.

Prove that the files load: `uv run --all-packages pytest --collect-only -q <your files>`. The only expected error is the import of tests.conventions.logs.endpoint_logs.endpoint_log_scanner, which does not exist yet. Report it.

Interface (the tests and the code meet on it): New folder tests/conventions/logs/ (tests folders hold no __init__.py; tests/conventions/loggers/ is at 4 of 5 files, so nothing is added there). Standard library only (ast, abc, pathlib, typing). One class per file. Each scanner reads a repository tree and returns its breaches. Nothing is raised, and a file that cannot be read or parsed is skipped.

Module tests/conventions/logs/log_scanner.py:

class LogScanner(ABC):
    LOG_METHODS: ClassVar[FrozenSet[str]] = frozenset({"debug", "info", "warning", "error", "exception", "critical"})
    ERROR_METHODS: ClassVar[FrozenSet[str]] = frozenset({"error", "exception", "critical"})
    LOGGER_SUFFIX: ClassVar[str] = "logger"
    SKIPPED_PARTS: ClassVar[FrozenSet[str]] = frozenset({"models", "tests"})
    DATA_HOLDER_BASES: ClassVar[FrozenSet[str]] = frozenset({"NamedTuple", "TypedDict", "Protocol", "Enum", "StrEnum", "IntEnum", "BaseModel", "RootModel", "Exception", "BaseException"})
    def __init__(self, root: Path) -> None   # stores self.root
    @abstractmethod
    def breaches(self, under: str = "") -> List[str]

Shared meaning (the private helpers are free):
- Scanned files (RaiseLogScanner, SilentFunctionScanner): every *.py under tests.conventions.helpers.source_folders(root), plus tests.conventions.harness.harness_files.HarnessFiles(root).converted(). Every file whose path relative to root has a part in SKIPPED_PARTS or in tests.conventions.helpers.SKIPPED_FOLDERS is left out. This leaves out erp_models (backend/models/...), the devops models/ package and the harness models/ packages.
- A log call is an ast.Call whose func is an ast.Attribute with attr in the requested method set, and whose ast.unparse(func.value) ends with LOGGER_SUFFIX: logger.info(...), self.logger.error(...).
- A data-holder class is one decorated @dataclass, @dataclass(...) or @dataclasses.dataclass; or one with a base (an ast.Name id or an ast.Attribute attr, a subscript read by its value) that is in DATA_HOLDER_BASES or whose name ends in "Error" or "Exception"; or one whose own name starts with "SE".
- A decorator's name is an ast.Name id, an ast.Attribute attr, or the func of an ast.Call read the same way.
- breaches(under): one text "&lt;posix path relative to root>:&lt;line> &lt;qualified name>: &lt;reason>" per breach, sorted, only for files whose relative posix path starts with under ("" means every file). The qualified name is "Class.method" (nested classes joined by dots) or "function". &lt;line> is the line of the def, and for the raise rule the line of the raise.

Module tests/conventions/logs/endpoint_logs/endpoint_log_scanner.py:

class EndpointLogScanner(LogScanner):
    ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset({"get", "post", "put", "patch", "delete", "head", "options", "api_route", "websocket"})
    REGISTER_METHOD: ClassVar[str] = "add_api_route"
    def breaches(self, under: str = "") -> List[str]

- Files: every *.py under &lt;service>/src/&lt;pkg>/api/ of each service of tests.conventions.helpers.service_folders(root) (a folder backend/&lt;name>/ holding a Dockerfile).
- An endpoint is either (a) a module-level function decorated @&lt;name>.&lt;one of ROUTE_METHODS>(...), or (b) a method of a class of such a file that is named as self.&lt;method> in the second positional argument, or in the endpoint= keyword, of a call &lt;x>.add_api_route(...) inside that class.
- Breach: an endpoint whose body holds no log call with the method "info" anywhere. Reason: "the endpoint logs nothing at INFO".

Module tests/conventions/logs/raise_logs/raise_log_scanner.py:

class RaiseLogScanner(LogScanner):
    UNSUPPORTED_HELPER: ClassVar[str] = "_unsupported"
    EXEMPT_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({"abstractmethod"})
    def breaches(self, under: str = "") -> List[str]

- Breach: a raise statement (a bare raise included) inside a function or method of a scanned file, when no earlier statement of the statement list that holds the raise is an expression statement whose value is a log call with a method of ERROR_METHODS. That statement list is a function body, an if/else, a for/while/else, a with, a try body, an except handler, an else, a finally or a match case body. Reason: "the raise has no ERROR log before it".
- Left out: raise self._unsupported(...) (the helper logs at ERROR and returns the error, the D578 shape of T1.44); the raises of a function decorated with a name in EXEMPT_DECORATORS; every method of a data-holder class.

Module tests/conventions/logs/silent_functions/silent_function_scanner.py:

class SilentFunctionScanner(LogScanner):
    PER_EVENT_MARK: ClassVar[str] = "Runs for every event"
    EXEMPT_NAMES: ClassVar[FrozenSet[str]] = frozenset({"__init__"})
    EXEMPT_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({"abstractmethod", "overload"})
    def breaches(self, under: str = "") -> List[str]

- Breach: a function or method (def or async def, at module level or in a class at any depth) of a scanned file whose body, its leading docstring left out, holds more than one top-level statement and holds no log call of LOG_METHODS anywhere in it. Reason: "the function of &lt;n> statements logs nothing", where &lt;n> is that count.
- Left out: a function named in EXEMPT_NAMES; a function decorated with a name in EXEMPT_DECORATORS; every method of a data-holder class; a function whose docstring contains PER_EVENT_MARK. That last one is code that runs for every event, with its outcome logged one level up, marked by a Notes: bullet "- Runs for every event: &lt;where its outcome is logged>."

Repository tests: test_endpoint_logs.py, test_raise_logs.py and test_silent_functions.py each assert &lt;Scanner>(ROOT).breaches() == [], with ROOT from tests.conventions.helpers.

### <a id="k02"></a>K02: Tests of the raise-log rule: an ERROR log before each raise

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K04](#k04) |

**Files** (only this task may change them in its wave):

- `tests/conventions/logs/raise_logs/test_raise_log_scanner.py`
- `tests/conventions/logs/raise_logs/test_raise_logs.py`
- `tests/conventions/logs/raise_logs/helpers.py`

**Done when:** `uv run ruff check tests/conventions/logs/raise_logs` and `uv run ruff format --check` on the files pass; `uv run --all-packages pytest --collect-only -q tests/conventions/logs/raise_logs` fails only because tests.conventions.logs.raise_logs.raise_log_scanner (or tests.conventions.logs.log_scanner) does not exist yet.

**Brief:**

Ticket T1.45 (docs/tickets/T1.45/TICKET.md), acceptance criterion 2. Rule from D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md: "ERROR just before each raise", "Tests of tests/conventions/ enforce ... the ERROR before a raise") and AGENT.md#logging and #exceptions ("Outside models, log at ERROR just before raising"). Also docs/technical/architecture/service-and-repository-layers.md, for the _unsupported shape that is left out. Write the tests first, against the pinned interface (RaiseLogScanner and its LogScanner base); the scanner does not exist yet. Follow the shape of tests/conventions/endpoints/test_endpoint_scanner.py: no __init__.py, no docstrings, one Test&lt;Subject> class per file, test names written as sentences, and fixture helpers in helpers.py (tests.conventions.logs.raise_logs.helpers).

1) test_raise_log_scanner.py, class TestRaiseLogScanner: build tmp_path trees with a package backend/shared/&lt;lib>/src/&lt;pkg>/&lt;x>.py, and a harness file .claude/scripts/erp_harness/&lt;sub>/&lt;x>.py with a pyproject.toml whose per-file ignores are empty. Cover these cases: a raise with no log before it is reported; self.logger.error(...) then raise passes; logger.exception(...) and self.logger.critical(...) also pass; a warning or info log before the raise is reported; an error log after the raise, or in another block (outside the if that holds the raise), is reported; a log in an except handler before raise ... from error passes; a bare raise with no log is reported; raise self._unsupported("create") is left out; a raise in an @abstractmethod is left out; a raise in a method of a @dataclass, a NamedTuple, a class whose base ends in Error or Exception, or a class named SE... is left out; files under a models/ part, under backend/models/ or under a tests/ part are left out; the harness file is scanned; the breach text is exactly "&lt;rel path>:&lt;line of the raise> &lt;qualified name>: the raise has no ERROR log before it"; the output is sorted; under= filters by prefix; a file that does not parse is skipped. Use parametrize for cases of one behaviour.

2) test_raise_logs.py, class TestRaiseLogs: test_every_raise_of_the_repository_has_an_error_log_before_it asserts RaiseLogScanner(ROOT).breaches() == []. It fails until wave 3; that is expected.

Prove that the files load: `uv run --all-packages pytest --collect-only -q <your files>`. The only expected error is the import of the scanner module, which does not exist yet.

Interface (the tests and the code meet on it): New folder tests/conventions/logs/ (tests folders hold no __init__.py; tests/conventions/loggers/ is at 4 of 5 files, so nothing is added there). Standard library only (ast, abc, pathlib, typing). One class per file. Each scanner reads a repository tree and returns its breaches. Nothing is raised, and a file that cannot be read or parsed is skipped.

Module tests/conventions/logs/log_scanner.py:

class LogScanner(ABC):
    LOG_METHODS: ClassVar[FrozenSet[str]] = frozenset({"debug", "info", "warning", "error", "exception", "critical"})
    ERROR_METHODS: ClassVar[FrozenSet[str]] = frozenset({"error", "exception", "critical"})
    LOGGER_SUFFIX: ClassVar[str] = "logger"
    SKIPPED_PARTS: ClassVar[FrozenSet[str]] = frozenset({"models", "tests"})
    DATA_HOLDER_BASES: ClassVar[FrozenSet[str]] = frozenset({"NamedTuple", "TypedDict", "Protocol", "Enum", "StrEnum", "IntEnum", "BaseModel", "RootModel", "Exception", "BaseException"})
    def __init__(self, root: Path) -> None   # stores self.root
    @abstractmethod
    def breaches(self, under: str = "") -> List[str]

Shared meaning (the private helpers are free):
- Scanned files (RaiseLogScanner, SilentFunctionScanner): every *.py under tests.conventions.helpers.source_folders(root), plus tests.conventions.harness.harness_files.HarnessFiles(root).converted(). Every file whose path relative to root has a part in SKIPPED_PARTS or in tests.conventions.helpers.SKIPPED_FOLDERS is left out. This leaves out erp_models (backend/models/...), the devops models/ package and the harness models/ packages.
- A log call is an ast.Call whose func is an ast.Attribute with attr in the requested method set, and whose ast.unparse(func.value) ends with LOGGER_SUFFIX: logger.info(...), self.logger.error(...).
- A data-holder class is one decorated @dataclass, @dataclass(...) or @dataclasses.dataclass; or one with a base (an ast.Name id or an ast.Attribute attr, a subscript read by its value) that is in DATA_HOLDER_BASES or whose name ends in "Error" or "Exception"; or one whose own name starts with "SE".
- A decorator's name is an ast.Name id, an ast.Attribute attr, or the func of an ast.Call read the same way.
- breaches(under): one text "&lt;posix path relative to root>:&lt;line> &lt;qualified name>: &lt;reason>" per breach, sorted, only for files whose relative posix path starts with under ("" means every file). The qualified name is "Class.method" (nested classes joined by dots) or "function". &lt;line> is the line of the def, and for the raise rule the line of the raise.

Module tests/conventions/logs/endpoint_logs/endpoint_log_scanner.py:

class EndpointLogScanner(LogScanner):
    ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset({"get", "post", "put", "patch", "delete", "head", "options", "api_route", "websocket"})
    REGISTER_METHOD: ClassVar[str] = "add_api_route"
    def breaches(self, under: str = "") -> List[str]

- Files: every *.py under &lt;service>/src/&lt;pkg>/api/ of each service of tests.conventions.helpers.service_folders(root) (a folder backend/&lt;name>/ holding a Dockerfile).
- An endpoint is either (a) a module-level function decorated @&lt;name>.&lt;one of ROUTE_METHODS>(...), or (b) a method of a class of such a file that is named as self.&lt;method> in the second positional argument, or in the endpoint= keyword, of a call &lt;x>.add_api_route(...) inside that class.
- Breach: an endpoint whose body holds no log call with the method "info" anywhere. Reason: "the endpoint logs nothing at INFO".

Module tests/conventions/logs/raise_logs/raise_log_scanner.py:

class RaiseLogScanner(LogScanner):
    UNSUPPORTED_HELPER: ClassVar[str] = "_unsupported"
    EXEMPT_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({"abstractmethod"})
    def breaches(self, under: str = "") -> List[str]

- Breach: a raise statement (a bare raise included) inside a function or method of a scanned file, when no earlier statement of the statement list that holds the raise is an expression statement whose value is a log call with a method of ERROR_METHODS. That statement list is a function body, an if/else, a for/while/else, a with, a try body, an except handler, an else, a finally or a match case body. Reason: "the raise has no ERROR log before it".
- Left out: raise self._unsupported(...) (the helper logs at ERROR and returns the error, the D578 shape of T1.44); the raises of a function decorated with a name in EXEMPT_DECORATORS; every method of a data-holder class.

Module tests/conventions/logs/silent_functions/silent_function_scanner.py:

class SilentFunctionScanner(LogScanner):
    PER_EVENT_MARK: ClassVar[str] = "Runs for every event"
    EXEMPT_NAMES: ClassVar[FrozenSet[str]] = frozenset({"__init__"})
    EXEMPT_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({"abstractmethod", "overload"})
    def breaches(self, under: str = "") -> List[str]

- Breach: a function or method (def or async def, at module level or in a class at any depth) of a scanned file whose body, its leading docstring left out, holds more than one top-level statement and holds no log call of LOG_METHODS anywhere in it. Reason: "the function of &lt;n> statements logs nothing", where &lt;n> is that count.
- Left out: a function named in EXEMPT_NAMES; a function decorated with a name in EXEMPT_DECORATORS; every method of a data-holder class; a function whose docstring contains PER_EVENT_MARK. That last one is code that runs for every event, with its outcome logged one level up, marked by a Notes: bullet "- Runs for every event: &lt;where its outcome is logged>."

Repository tests: test_endpoint_logs.py, test_raise_logs.py and test_silent_functions.py each assert &lt;Scanner>(ROOT).breaches() == [], with ROOT from tests.conventions.helpers.

### <a id="k03"></a>K03: Tests of the silent-function rule: a function of more than one statement logs

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K04](#k04), [K29](#k29) |

**Files** (only this task may change them in its wave):

- `tests/conventions/logs/silent_functions/test_silent_function_scanner.py`
- `tests/conventions/logs/silent_functions/test_silent_functions.py`
- `tests/conventions/logs/silent_functions/helpers.py`

**Done when:** `uv run ruff check tests/conventions/logs/silent_functions` and `uv run ruff format --check` on the files pass; `uv run --all-packages pytest --collect-only -q tests/conventions/logs/silent_functions` fails only because tests.conventions.logs.silent_functions.silent_function_scanner (or tests.conventions.logs.log_scanner) does not exist yet.

**Brief:**

Ticket T1.45 (docs/tickets/T1.45/TICKET.md), acceptance criteria 3 and 5. Rule from D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md: "refuse a function of more than one statement that logs nothing"; Pydantic models, one-line getters and predicates, data holders and per-event code stay silent) and AGENT.md#logging. Write the tests first, against the pinned interface (SilentFunctionScanner and its LogScanner base); the scanner does not exist yet. Follow the shape of tests/conventions/endpoints/test_endpoint_scanner.py: no __init__.py, no docstrings, one Test&lt;Subject> class per file, test names written as sentences, and fixture helpers in helpers.py (tests.conventions.logs.silent_functions.helpers).

1) test_silent_function_scanner.py, class TestSilentFunctionScanner: build tmp_path trees with a package backend/shared/&lt;lib>/src/&lt;pkg>/&lt;x>.py, a service backend/&lt;svc>/Dockerfile + src/&lt;pkg>/service/&lt;x>.py, and a harness file .claude/scripts/erp_harness/&lt;sub>/&lt;x>.py (with a pyproject.toml whose per-file ignores are empty). Cover these cases: a two-statement method with no log is reported with "the function of 2 statements logs nothing"; the same with self.logger.debug(...) anywhere, even in a nested block, passes; a module-level function and an async method are scanned; a docstring plus one statement passes (the docstring does not count); a one-line getter or @property passes; __init__ with several statements passes; @abstractmethod and @overload pass; methods of a @dataclass, a NamedTuple, a TypedDict, a Protocol, a StrEnum, a BaseModel, a class whose base ends in Error or Exception, or a class named SE... pass; a function whose docstring holds "Runs for every event" passes; files under backend/models/, under a models/ part or under a tests/ part are left out (Pydantic models never log, criterion 5); the harness file is scanned; the text is exactly "&lt;rel path>:&lt;line of def> &lt;Class.method>: the function of &lt;n> statements logs nothing"; the output is sorted; under= filters by prefix; a file that does not parse is skipped. Use parametrize for cases of one behaviour.

2) test_silent_functions.py, class TestSilentFunctions: test_no_function_of_the_repository_is_silent asserts SilentFunctionScanner(ROOT).breaches() == []. It fails until wave 3; that is expected.

Prove that the files load: `uv run --all-packages pytest --collect-only -q <your files>`. The only expected error is the import of the scanner module, which does not exist yet.

Interface (the tests and the code meet on it): New folder tests/conventions/logs/ (tests folders hold no __init__.py; tests/conventions/loggers/ is at 4 of 5 files, so nothing is added there). Standard library only (ast, abc, pathlib, typing). One class per file. Each scanner reads a repository tree and returns its breaches. Nothing is raised, and a file that cannot be read or parsed is skipped.

Module tests/conventions/logs/log_scanner.py:

class LogScanner(ABC):
    LOG_METHODS: ClassVar[FrozenSet[str]] = frozenset({"debug", "info", "warning", "error", "exception", "critical"})
    ERROR_METHODS: ClassVar[FrozenSet[str]] = frozenset({"error", "exception", "critical"})
    LOGGER_SUFFIX: ClassVar[str] = "logger"
    SKIPPED_PARTS: ClassVar[FrozenSet[str]] = frozenset({"models", "tests"})
    DATA_HOLDER_BASES: ClassVar[FrozenSet[str]] = frozenset({"NamedTuple", "TypedDict", "Protocol", "Enum", "StrEnum", "IntEnum", "BaseModel", "RootModel", "Exception", "BaseException"})
    def __init__(self, root: Path) -> None   # stores self.root
    @abstractmethod
    def breaches(self, under: str = "") -> List[str]

Shared meaning (the private helpers are free):
- Scanned files (RaiseLogScanner, SilentFunctionScanner): every *.py under tests.conventions.helpers.source_folders(root), plus tests.conventions.harness.harness_files.HarnessFiles(root).converted(). Every file whose path relative to root has a part in SKIPPED_PARTS or in tests.conventions.helpers.SKIPPED_FOLDERS is left out. This leaves out erp_models (backend/models/...), the devops models/ package and the harness models/ packages.
- A log call is an ast.Call whose func is an ast.Attribute with attr in the requested method set, and whose ast.unparse(func.value) ends with LOGGER_SUFFIX: logger.info(...), self.logger.error(...).
- A data-holder class is one decorated @dataclass, @dataclass(...) or @dataclasses.dataclass; or one with a base (an ast.Name id or an ast.Attribute attr, a subscript read by its value) that is in DATA_HOLDER_BASES or whose name ends in "Error" or "Exception"; or one whose own name starts with "SE".
- A decorator's name is an ast.Name id, an ast.Attribute attr, or the func of an ast.Call read the same way.
- breaches(under): one text "&lt;posix path relative to root>:&lt;line> &lt;qualified name>: &lt;reason>" per breach, sorted, only for files whose relative posix path starts with under ("" means every file). The qualified name is "Class.method" (nested classes joined by dots) or "function". &lt;line> is the line of the def, and for the raise rule the line of the raise.

Module tests/conventions/logs/endpoint_logs/endpoint_log_scanner.py:

class EndpointLogScanner(LogScanner):
    ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset({"get", "post", "put", "patch", "delete", "head", "options", "api_route", "websocket"})
    REGISTER_METHOD: ClassVar[str] = "add_api_route"
    def breaches(self, under: str = "") -> List[str]

- Files: every *.py under &lt;service>/src/&lt;pkg>/api/ of each service of tests.conventions.helpers.service_folders(root) (a folder backend/&lt;name>/ holding a Dockerfile).
- An endpoint is either (a) a module-level function decorated @&lt;name>.&lt;one of ROUTE_METHODS>(...), or (b) a method of a class of such a file that is named as self.&lt;method> in the second positional argument, or in the endpoint= keyword, of a call &lt;x>.add_api_route(...) inside that class.
- Breach: an endpoint whose body holds no log call with the method "info" anywhere. Reason: "the endpoint logs nothing at INFO".

Module tests/conventions/logs/raise_logs/raise_log_scanner.py:

class RaiseLogScanner(LogScanner):
    UNSUPPORTED_HELPER: ClassVar[str] = "_unsupported"
    EXEMPT_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({"abstractmethod"})
    def breaches(self, under: str = "") -> List[str]

- Breach: a raise statement (a bare raise included) inside a function or method of a scanned file, when no earlier statement of the statement list that holds the raise is an expression statement whose value is a log call with a method of ERROR_METHODS. That statement list is a function body, an if/else, a for/while/else, a with, a try body, an except handler, an else, a finally or a match case body. Reason: "the raise has no ERROR log before it".
- Left out: raise self._unsupported(...) (the helper logs at ERROR and returns the error, the D578 shape of T1.44); the raises of a function decorated with a name in EXEMPT_DECORATORS; every method of a data-holder class.

Module tests/conventions/logs/silent_functions/silent_function_scanner.py:

class SilentFunctionScanner(LogScanner):
    PER_EVENT_MARK: ClassVar[str] = "Runs for every event"
    EXEMPT_NAMES: ClassVar[FrozenSet[str]] = frozenset({"__init__"})
    EXEMPT_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({"abstractmethod", "overload"})
    def breaches(self, under: str = "") -> List[str]

- Breach: a function or method (def or async def, at module level or in a class at any depth) of a scanned file whose body, its leading docstring left out, holds more than one top-level statement and holds no log call of LOG_METHODS anywhere in it. Reason: "the function of &lt;n> statements logs nothing", where &lt;n> is that count.
- Left out: a function named in EXEMPT_NAMES; a function decorated with a name in EXEMPT_DECORATORS; every method of a data-holder class; a function whose docstring contains PER_EVENT_MARK. That last one is code that runs for every event, with its outcome logged one level up, marked by a Notes: bullet "- Runs for every event: &lt;where its outcome is logged>."

Repository tests: test_endpoint_logs.py, test_raise_logs.py and test_silent_functions.py each assert &lt;Scanner>(ROOT).breaches() == [], with ROOT from tests.conventions.helpers.

### <a id="k04"></a>K04: LogScanner base and the endpoint-log, raise-log and silent-function scanners

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K01](#k01), [K02](#k02), [K03](#k03) | [K05](#k05), [K06](#k06), [K07](#k07), [K08](#k08), [K09](#k09), [K10](#k10), [K11](#k11), [K12](#k12), [K13](#k13), [K14](#k14), [K15](#k15), [K16](#k16), [K17](#k17), [K18](#k18), [K19](#k19), [K20](#k20), [K21](#k21), [K22](#k22), [K27](#k27) |

**Files** (only this task may change them in its wave):

- `tests/conventions/logs/log_scanner.py`
- `tests/conventions/logs/endpoint_logs/endpoint_log_scanner.py`
- `tests/conventions/logs/raise_logs/raise_log_scanner.py`
- `tests/conventions/logs/silent_functions/silent_function_scanner.py`

**Done when:** `uv run pytest tests/conventions/logs/endpoint_logs/test_endpoint_log_scanner.py tests/conventions/logs/raise_logs/test_raise_log_scanner.py tests/conventions/logs/silent_functions/test_silent_function_scanner.py -n 2` passes; `uv run ruff check tests/conventions/logs` passes; `uv run pytest tests/conventions/test_structure.py -n 2` passes (folder limit, one class per file).

**Brief:**

Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criteria 1 to 3. Rules from D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, "Logs everywhere but in the Pydantic models") and AGENT.md#logging; the list of rules is docs/technical/architecture/conventions.md. Implement exactly the pinned interface, with the standard library only (ast), in the shape of the other scanners of tests/conventions/ (tests/conventions/endpoints/endpoint_scanner.py, tests/conventions/loggers/logger_argument_scanner.py). Write a Google docstring on each class and method, list every ClassVar under Attributes:, use the two method banners (private helpers first), and put no code at module level. Reuse tests.conventions.helpers (source_folders, service_folders, SKIPPED_FOLDERS) and tests.conventions.harness.harness_files.HarnessFiles; never import a product package. The three subclasses share their file walking, log-call detection and data-holder detection through LogScanner; each overrides breaches(under). Do not change any product file, and no test written by K01 to K03: the breaches found on the repository are fixed by K05 to K20, so test_endpoint_logs.py, test_raise_logs.py and test_silent_functions.py are expected to fail until then. Report the number of breaches each scanner finds on the repository, by top-level folder (backend/devops/src/erp_devops/&lt;layer>, backend/platform, backend/shared/&lt;lib>, .claude/scripts/erp_harness/&lt;sub>, .github/scripts/erp_ci/&lt;sub>). Also report any breach in a folder that no task of wave 3 owns.

Interface (the tests and the code meet on it): New folder tests/conventions/logs/ (tests folders hold no __init__.py; tests/conventions/loggers/ is at 4 of 5 files, so nothing is added there). Standard library only (ast, abc, pathlib, typing). One class per file. Each scanner reads a repository tree and returns its breaches. Nothing is raised, and a file that cannot be read or parsed is skipped.

Module tests/conventions/logs/log_scanner.py:

class LogScanner(ABC):
    LOG_METHODS: ClassVar[FrozenSet[str]] = frozenset({"debug", "info", "warning", "error", "exception", "critical"})
    ERROR_METHODS: ClassVar[FrozenSet[str]] = frozenset({"error", "exception", "critical"})
    LOGGER_SUFFIX: ClassVar[str] = "logger"
    SKIPPED_PARTS: ClassVar[FrozenSet[str]] = frozenset({"models", "tests"})
    DATA_HOLDER_BASES: ClassVar[FrozenSet[str]] = frozenset({"NamedTuple", "TypedDict", "Protocol", "Enum", "StrEnum", "IntEnum", "BaseModel", "RootModel", "Exception", "BaseException"})
    def __init__(self, root: Path) -> None   # stores self.root
    @abstractmethod
    def breaches(self, under: str = "") -> List[str]

Shared meaning (the private helpers are free):
- Scanned files (RaiseLogScanner, SilentFunctionScanner): every *.py under tests.conventions.helpers.source_folders(root), plus tests.conventions.harness.harness_files.HarnessFiles(root).converted(). Every file whose path relative to root has a part in SKIPPED_PARTS or in tests.conventions.helpers.SKIPPED_FOLDERS is left out. This leaves out erp_models (backend/models/...), the devops models/ package and the harness models/ packages.
- A log call is an ast.Call whose func is an ast.Attribute with attr in the requested method set, and whose ast.unparse(func.value) ends with LOGGER_SUFFIX: logger.info(...), self.logger.error(...).
- A data-holder class is one decorated @dataclass, @dataclass(...) or @dataclasses.dataclass; or one with a base (an ast.Name id or an ast.Attribute attr, a subscript read by its value) that is in DATA_HOLDER_BASES or whose name ends in "Error" or "Exception"; or one whose own name starts with "SE".
- A decorator's name is an ast.Name id, an ast.Attribute attr, or the func of an ast.Call read the same way.
- breaches(under): one text "&lt;posix path relative to root>:&lt;line> &lt;qualified name>: &lt;reason>" per breach, sorted, only for files whose relative posix path starts with under ("" means every file). The qualified name is "Class.method" (nested classes joined by dots) or "function". &lt;line> is the line of the def, and for the raise rule the line of the raise.

Module tests/conventions/logs/endpoint_logs/endpoint_log_scanner.py:

class EndpointLogScanner(LogScanner):
    ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset({"get", "post", "put", "patch", "delete", "head", "options", "api_route", "websocket"})
    REGISTER_METHOD: ClassVar[str] = "add_api_route"
    def breaches(self, under: str = "") -> List[str]

- Files: every *.py under &lt;service>/src/&lt;pkg>/api/ of each service of tests.conventions.helpers.service_folders(root) (a folder backend/&lt;name>/ holding a Dockerfile).
- An endpoint is either (a) a module-level function decorated @&lt;name>.&lt;one of ROUTE_METHODS>(...), or (b) a method of a class of such a file that is named as self.&lt;method> in the second positional argument, or in the endpoint= keyword, of a call &lt;x>.add_api_route(...) inside that class.
- Breach: an endpoint whose body holds no log call with the method "info" anywhere. Reason: "the endpoint logs nothing at INFO".

Module tests/conventions/logs/raise_logs/raise_log_scanner.py:

class RaiseLogScanner(LogScanner):
    UNSUPPORTED_HELPER: ClassVar[str] = "_unsupported"
    EXEMPT_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({"abstractmethod"})
    def breaches(self, under: str = "") -> List[str]

- Breach: a raise statement (a bare raise included) inside a function or method of a scanned file, when no earlier statement of the statement list that holds the raise is an expression statement whose value is a log call with a method of ERROR_METHODS. That statement list is a function body, an if/else, a for/while/else, a with, a try body, an except handler, an else, a finally or a match case body. Reason: "the raise has no ERROR log before it".
- Left out: raise self._unsupported(...) (the helper logs at ERROR and returns the error, the D578 shape of T1.44); the raises of a function decorated with a name in EXEMPT_DECORATORS; every method of a data-holder class.

Module tests/conventions/logs/silent_functions/silent_function_scanner.py:

class SilentFunctionScanner(LogScanner):
    PER_EVENT_MARK: ClassVar[str] = "Runs for every event"
    EXEMPT_NAMES: ClassVar[FrozenSet[str]] = frozenset({"__init__"})
    EXEMPT_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({"abstractmethod", "overload"})
    def breaches(self, under: str = "") -> List[str]

- Breach: a function or method (def or async def, at module level or in a class at any depth) of a scanned file whose body, its leading docstring left out, holds more than one top-level statement and holds no log call of LOG_METHODS anywhere in it. Reason: "the function of &lt;n> statements logs nothing", where &lt;n> is that count.
- Left out: a function named in EXEMPT_NAMES; a function decorated with a name in EXEMPT_DECORATORS; every method of a data-holder class; a function whose docstring contains PER_EVENT_MARK. That last one is code that runs for every event, with its outcome logged one level up, marked by a Notes: bullet "- Runs for every event: &lt;where its outcome is logged>."

Repository tests: test_endpoint_logs.py, test_raise_logs.py and test_silent_functions.py each assert &lt;Scanner>(ROOT).breaches() == [], with ROOT from tests.conventions.helpers.

### <a id="k05"></a>K05: devops api: every endpoint logs at INFO, every function logs, an ERROR before each raise

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K04](#k04) | [K23](#k23) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/`

**Done when:** `uv run python -c "import sys; from tests.conventions.helpers import ROOT; from tests.conventions.logs.endpoint_logs.endpoint_log_scanner import EndpointLogScanner as E; from tests.conventions.logs.raise_logs.raise_log_scanner import RaiseLogScanner as R; from tests.conventions.logs.silent_functions.silent_function_scanner import SilentFunctionScanner as S; found = [b for c in (E, R, S) for f in sys.argv[1:] for b in c(ROOT).breaches(f)]; print('\n'.join(found)); sys.exit(1 if found else 0)" backend/devops/src/erp_devops/api/` prints nothing and exits 0; `uv run ruff check backend/devops/src/erp_devops/api` passes; `uv run mypy backend/devops/src` passes; `uv run --package devops pytest backend/devops/tests/api -n 2` passes.

**Brief:**

Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criteria 1, 2 and 4. Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, "Logs everywhere but in the Pydantic models") and AGENT.md#logging, #exceptions and #messages (use the exception-and-log-messages skill) to the folder you own, backend/devops/src/erp_devops/api/. Every endpoint logs at INFO, at least once, what it did, so that each request can be traced: the module-level endpoints of api/v1/ through their `logger: Annotated[Logger, Depends(get_logger)]` parameter (add it where it is missing; get_logger is in api/dependencies.py), and the methods that the ResourceRouter classes register with add_api_route through self.logger. Every other function or method of more than one statement logs: DEBUG for decisions, INFO for what it did, WARNING for a degraded result it recovers from, and ERROR just before each raise. Classes log through self.logger: a class that logs takes `logger: Optional[Logger] = None` as its last __init__ parameter and sets `self.logger = logger if logger else getLogger(__name__)`, or passes it last to super().__init__. Use lazy %-arguments, never an f-string, and never log a secret or a typed value (log type(error).__name__ when an error may quote one). Only what D576 exempts stays silent: one-line getters and predicates, data holders, and code that runs for every event. Mark that last kind with a Notes: bullet "- Runs for every event: &lt;where its outcome is logged>." and log its outcome one level up. Find the work with the scanners of K04: run the done_when log check and fix each line it prints. Keep docstrings complete (an Args: entry for a new parameter; endpoint docstrings keep their \f line). Change no behaviour, no response, no test, and no file outside your folder; report anything that blocks you as blocked_by. Format only the files you edited.

### <a id="k06"></a>K06: devops service, first half: every function logs, an ERROR before each raise

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K04](#k04) | [K23](#k23) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/assemblies/`
- `backend/devops/src/erp_devops/service/audit/`
- `backend/devops/src/erp_devops/service/budget/`
- `backend/devops/src/erp_devops/service/configuration/`
- `backend/devops/src/erp_devops/service/copy/`
- `backend/devops/src/erp_devops/service/copy_read/`
- `backend/devops/src/erp_devops/service/cost/`
- `backend/devops/src/erp_devops/service/devops_agent_rights/`
- `backend/devops/src/erp_devops/service/devops_agent_run/`
- `backend/devops/src/erp_devops/service/devops_config/`
- `backend/devops/src/erp_devops/service/evaluation_set_builder/`
- `backend/devops/src/erp_devops/service/factories/`
- `backend/devops/src/erp_devops/service/health/`
- `backend/devops/src/erp_devops/service/health_data_guard/`

**Done when:** `uv run python -c "import sys; from tests.conventions.helpers import ROOT; from tests.conventions.logs.endpoint_logs.endpoint_log_scanner import EndpointLogScanner as E; from tests.conventions.logs.raise_logs.raise_log_scanner import RaiseLogScanner as R; from tests.conventions.logs.silent_functions.silent_function_scanner import SilentFunctionScanner as S; found = [b for c in (E, R, S) for f in sys.argv[1:] for b in c(ROOT).breaches(f)]; print('\n'.join(found)); sys.exit(1 if found else 0)" backend/devops/src/erp_devops/service/assemblies/ backend/devops/src/erp_devops/service/audit/ backend/devops/src/erp_devops/service/budget/ backend/devops/src/erp_devops/service/configuration/ backend/devops/src/erp_devops/service/copy/ backend/devops/src/erp_devops/service/copy_read/ backend/devops/src/erp_devops/service/cost/ backend/devops/src/erp_devops/service/devops_agent_rights/ backend/devops/src/erp_devops/service/devops_agent_run/ backend/devops/src/erp_devops/service/devops_config/ backend/devops/src/erp_devops/service/evaluation_set_builder/ backend/devops/src/erp_devops/service/factories/ backend/devops/src/erp_devops/service/health/ backend/devops/src/erp_devops/service/health_data_guard/` prints nothing and exits 0; `uv run ruff check backend/devops/src/erp_devops/service` passes; `uv run mypy backend/devops/src` passes; `uv run --package devops pytest backend/devops/tests/service -n 2` passes.

**Brief:**

Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criteria 2 and 4. Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, "Logs everywhere but in the Pydantic models"), AGENT.md#logging, #exceptions and #messages (use the exception-and-log-messages skill), and docs/technical/architecture/service-and-repository-layers.md (services take their logger last and log the unsupported operation at ERROR) to the folders you own: the service/ sub-folders listed in files. Every function or method of more than one statement logs: DEBUG for decisions, INFO for what it did, WARNING for a degraded result it recovers from, and ERROR just before each raise. Classes log through self.logger: a class that logs takes `logger: Optional[Logger] = None` as its last __init__ parameter and sets `self.logger = logger if logger else getLogger(__name__)`, or passes it last to super().__init__. Use lazy %-arguments, never an f-string, and never log a secret or a typed value (log type(error).__name__ when an error may quote one). Only what D576 exempts stays silent: one-line getters and predicates, data holders, and code that runs for every event. Mark that last kind with a Notes: bullet "- Runs for every event: &lt;where its outcome is logged>." and log its outcome one level up. Find the work with the scanners of K04: run the done_when log check and fix each line it prints. Keep docstrings complete (an Args: entry for a new logger parameter). Change no behaviour, no return value, no test, and no file outside your folders; report anything that blocks you as blocked_by. Format only the files you edited.

### <a id="k07"></a>K07: devops service, second half: every function logs, an ERROR before each raise

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K04](#k04) | [K23](#k23) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/intake/`
- `backend/devops/src/erp_devops/service/jobs/`
- `backend/devops/src/erp_devops/service/kpi_calculator/`
- `backend/devops/src/erp_devops/service/log/`
- `backend/devops/src/erp_devops/service/masker/`
- `backend/devops/src/erp_devops/service/quality/`
- `backend/devops/src/erp_devops/service/read/`
- `backend/devops/src/erp_devops/service/request/`
- `backend/devops/src/erp_devops/service/run_admission/`
- `backend/devops/src/erp_devops/service/screenshot/`
- `backend/devops/src/erp_devops/service/ticket_draft/`
- `backend/devops/src/erp_devops/service/triage/`
- `backend/devops/src/erp_devops/service/user_feature/`
- `backend/devops/src/erp_devops/service/user_ticket/`

**Done when:** `uv run python -c "import sys; from tests.conventions.helpers import ROOT; from tests.conventions.logs.endpoint_logs.endpoint_log_scanner import EndpointLogScanner as E; from tests.conventions.logs.raise_logs.raise_log_scanner import RaiseLogScanner as R; from tests.conventions.logs.silent_functions.silent_function_scanner import SilentFunctionScanner as S; found = [b for c in (E, R, S) for f in sys.argv[1:] for b in c(ROOT).breaches(f)]; print('\n'.join(found)); sys.exit(1 if found else 0)" backend/devops/src/erp_devops/service/intake/ backend/devops/src/erp_devops/service/jobs/ backend/devops/src/erp_devops/service/kpi_calculator/ backend/devops/src/erp_devops/service/log/ backend/devops/src/erp_devops/service/masker/ backend/devops/src/erp_devops/service/quality/ backend/devops/src/erp_devops/service/read/ backend/devops/src/erp_devops/service/request/ backend/devops/src/erp_devops/service/run_admission/ backend/devops/src/erp_devops/service/screenshot/ backend/devops/src/erp_devops/service/ticket_draft/ backend/devops/src/erp_devops/service/triage/ backend/devops/src/erp_devops/service/user_feature/ backend/devops/src/erp_devops/service/user_ticket/` prints nothing and exits 0; `uv run ruff check backend/devops/src/erp_devops/service` passes; `uv run mypy backend/devops/src` passes; `uv run --package devops pytest backend/devops/tests/service -n 2` passes.

**Brief:**

Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criteria 2 and 4. Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, "Logs everywhere but in the Pydantic models"), AGENT.md#logging, #exceptions and #messages (use the exception-and-log-messages skill), and docs/technical/architecture/service-and-repository-layers.md (services take their logger last and log the unsupported operation at ERROR) to the folders you own: the service/ sub-folders listed in files. Every function or method of more than one statement logs: DEBUG for decisions, INFO for what it did, WARNING for a degraded result it recovers from, and ERROR just before each raise. Classes log through self.logger: a class that logs takes `logger: Optional[Logger] = None` as its last __init__ parameter and sets `self.logger = logger if logger else getLogger(__name__)`, or passes it last to super().__init__. Use lazy %-arguments, never an f-string, and never log a secret or a typed value (log type(error).__name__ when an error may quote one). The masker and the health-data guard handle personal data, so never log the values they mask. Only what D576 exempts stays silent: one-line getters and predicates, data holders, and code that runs for every event. Mark that last kind with a Notes: bullet "- Runs for every event: &lt;where its outcome is logged>." and log its outcome one level up. Find the work with the scanners of K04: run the done_when log check and fix each line it prints. Keep docstrings complete. Change no behaviour, no return value, no test, and no file outside your folders; report anything that blocks you as blocked_by. Format only the files you edited.

### <a id="k08"></a>K08: devops storage: every function logs, an ERROR before each raise

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K04](#k04) | [K23](#k23) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/`

**Done when:** `uv run python -c "import sys; from tests.conventions.helpers import ROOT; from tests.conventions.logs.endpoint_logs.endpoint_log_scanner import EndpointLogScanner as E; from tests.conventions.logs.raise_logs.raise_log_scanner import RaiseLogScanner as R; from tests.conventions.logs.silent_functions.silent_function_scanner import SilentFunctionScanner as S; found = [b for c in (E, R, S) for f in sys.argv[1:] for b in c(ROOT).breaches(f)]; print('\n'.join(found)); sys.exit(1 if found else 0)" backend/devops/src/erp_devops/storage/` prints nothing and exits 0; `uv run ruff check backend/devops/src/erp_devops/storage` passes; `uv run mypy backend/devops/src` passes; `uv run --package devops pytest backend/devops/tests/storage -n 2` passes.

**Brief:**

Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criteria 2 and 4. Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, "Logs everywhere but in the Pydantic models"), AGENT.md#logging, #exceptions and #messages (use the exception-and-log-messages skill), and docs/technical/architecture/service-and-repository-layers.md (repositories take their logger last and log the unsupported operation at ERROR) to backend/devops/src/erp_devops/storage/. Every function or method of more than one statement logs: DEBUG for decisions, INFO for what it did, WARNING for a degraded result it recovers from, and ERROR just before each raise. Classes log through self.logger: a class that logs takes `logger: Optional[Logger] = None` as its last __init__ parameter and sets `self.logger = logger if logger else getLogger(__name__)`, or passes it last to super().__init__. Use lazy %-arguments, never an f-string, and never log a secret or a typed value: the secret store and the GitHub token code must never log a token. Log type(error).__name__ when an error may quote one. Only what D576 exempts stays silent: one-line getters and predicates, data holders, and code that runs for every event (for example a per-line JSON-lines parse). Mark that last kind with a Notes: bullet "- Runs for every event: &lt;where its outcome is logged>." and log its outcome one level up. Find the work with the scanners of K04: run the done_when log check and fix each line it prints. Keep docstrings complete. Change no behaviour, no return value, no test, and no file outside your folder; report anything that blocks you as blocked_by. Format only the files you edited.

### <a id="k09"></a>K09: devops entities and lifecycle: every function logs, an ERROR before each raise

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K04](#k04) | [K23](#k23) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/entities/`
- `backend/devops/src/erp_devops/lifecycle/`

**Done when:** `uv run python -c "import sys; from tests.conventions.helpers import ROOT; from tests.conventions.logs.endpoint_logs.endpoint_log_scanner import EndpointLogScanner as E; from tests.conventions.logs.raise_logs.raise_log_scanner import RaiseLogScanner as R; from tests.conventions.logs.silent_functions.silent_function_scanner import SilentFunctionScanner as S; found = [b for c in (E, R, S) for f in sys.argv[1:] for b in c(ROOT).breaches(f)]; print('\n'.join(found)); sys.exit(1 if found else 0)" backend/devops/src/erp_devops/entities/ backend/devops/src/erp_devops/lifecycle/` prints nothing and exits 0; `uv run ruff check backend/devops/src/erp_devops/entities backend/devops/src/erp_devops/lifecycle` passes; `uv run mypy backend/devops/src` passes; `uv run --package devops pytest backend/devops/tests/entities -n 2` and `uv run --package devops pytest backend/devops/tests/lifecycle -n 2` pass (for each folder that exists).

**Brief:**

Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criteria 2 and 4. Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, "Logs everywhere but in the Pydantic models"), AGENT.md#logging, #exceptions and #messages (use the exception-and-log-messages skill), and docs/technical/architecture/service-and-repository-layers.md (the bases' _unsupported helper logs at ERROR and returns the error) to backend/devops/src/erp_devops/entities/ and backend/devops/src/erp_devops/lifecycle/. The devops copy of the entities and lifecycle bases is deliberate (D578, D388): keep it, and only add the logs. Every function or method of more than one statement logs: DEBUG for decisions, INFO for what it did, WARNING for a degraded result it recovers from, and ERROR just before each raise. Classes log through self.logger, the logger last in __init__ as AGENT.md#logging says. Use lazy %-arguments, never an f-string, and no secret or typed value. Abstract methods stay as they are. Only what D576 exempts stays silent: one-line getters and predicates, data holders, and code that runs for every event. Mark that last kind with a Notes: bullet "- Runs for every event: &lt;where its outcome is logged>." Find the work with the scanners of K04: run the done_when log check and fix each line it prints. Keep docstrings complete. Change no behaviour, no test, and no file outside your folders; report anything that blocks you as blocked_by. Format only the files you edited.

### <a id="k10"></a>K10: platform service, config and context libraries: endpoints at INFO, every function logs, an ERROR before each raise

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K04](#k04) | [K24](#k24) |

**Files** (only this task may change them in its wave):

- `backend/platform/src/erp_platform/`
- `backend/shared/config/src/`
- `backend/shared/context/src/`

**Done when:** `uv run python -c "import sys; from tests.conventions.helpers import ROOT; from tests.conventions.logs.endpoint_logs.endpoint_log_scanner import EndpointLogScanner as E; from tests.conventions.logs.raise_logs.raise_log_scanner import RaiseLogScanner as R; from tests.conventions.logs.silent_functions.silent_function_scanner import SilentFunctionScanner as S; found = [b for c in (E, R, S) for f in sys.argv[1:] for b in c(ROOT).breaches(f)]; print('\n'.join(found)); sys.exit(1 if found else 0)" backend/platform/src/ backend/shared/config/src/ backend/shared/context/src/` prints nothing and exits 0; `uv run ruff check backend/platform/src backend/shared/config/src backend/shared/context/src` passes; `uv run mypy backend/platform/src backend/shared/config/src backend/shared/context/src` passes; `uv run --all-packages pytest backend/platform/tests -n 2`, `uv run --all-packages pytest backend/shared/config/tests -n 2` and `uv run --all-packages pytest backend/shared/context/tests -n 2` pass.

**Brief:**

Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criteria 1, 2 and 4. Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, "Logs everywhere but in the Pydantic models"), AGENT.md#logging, #exceptions and #messages (use the exception-and-log-messages skill), and docs/technical/architecture/service-and-repository-layers.md to backend/platform/src/erp_platform/, backend/shared/config/src/ and backend/shared/context/src/. Every endpoint of erp_platform/api/v1/ (health among them) logs at INFO what it did: add `logger: Annotated[Logger, Depends(get_logger)]` through api/dependencies.py where there is none. Write a get_logger provider in that file if it lacks one, as the devops service's does. Every other function or method of more than one statement logs: DEBUG for decisions, INFO for what it did, WARNING for a degraded result it recovers from, and ERROR just before each raise. Classes log through self.logger, the logger last in __init__ (`logger: Optional[Logger] = None`, `self.logger = logger if logger else getLogger(__name__)`). Use lazy %-arguments, never an f-string, and never log a secret or a typed value: the configuration loader must never log a secret or a *_key value. Only what D576 exempts stays silent: one-line getters and predicates, data holders, and code that runs for every event. Mark that last kind with a Notes: bullet "- Runs for every event: &lt;where its outcome is logged>." Find the work with the scanners of K04: run the done_when log check and fix each line it prints. Keep docstrings complete; endpoint docstrings keep their \f line. Change no behaviour, no response, no test, and no file outside your folders; report anything that blocks you as blocked_by. Format only the files you edited.

### <a id="k11"></a>K11: entities, lifecycle, logging and metering libraries: every function logs, an ERROR before each raise

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K04](#k04) | [K25](#k25) |

**Files** (only this task may change them in its wave):

- `backend/shared/entities/src/`
- `backend/shared/lifecycle/src/`
- `backend/shared/logging/src/`
- `backend/shared/metering/src/`

**Done when:** `uv run python -c "import sys; from tests.conventions.helpers import ROOT; from tests.conventions.logs.endpoint_logs.endpoint_log_scanner import EndpointLogScanner as E; from tests.conventions.logs.raise_logs.raise_log_scanner import RaiseLogScanner as R; from tests.conventions.logs.silent_functions.silent_function_scanner import SilentFunctionScanner as S; found = [b for c in (E, R, S) for f in sys.argv[1:] for b in c(ROOT).breaches(f)]; print('\n'.join(found)); sys.exit(1 if found else 0)" backend/shared/entities/src/ backend/shared/lifecycle/src/ backend/shared/logging/src/ backend/shared/metering/src/` prints nothing and exits 0; `uv run ruff check` and `uv run mypy` pass on those four src folders; `uv run --all-packages pytest backend/shared/<lib>/tests -n 2` passes for entities, lifecycle, logging and metering, one folder at a time.

**Brief:**

Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criteria 2 and 4. Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, "Logs everywhere but in the Pydantic models"), AGENT.md#logging, #exceptions and #messages (use the exception-and-log-messages skill), and docs/technical/architecture/service-and-repository-layers.md (erp_entities' BaseService and BaseRepository; _unsupported logs at ERROR and returns the error) to backend/shared/entities/src/, backend/shared/lifecycle/src/, backend/shared/logging/src/ and backend/shared/metering/src/. Every function or method of more than one statement logs: DEBUG for decisions, INFO for what it did, WARNING for a degraded result it recovers from, and ERROR just before each raise. Classes log through self.logger, the logger last in __init__ (`logger: Optional[Logger] = None`, `self.logger = logger if logger else getLogger(__name__)`, or passed last to super().__init__). Use lazy %-arguments, never an f-string, and no secret or typed value. In erp_logging, never log from inside a handler or a formatter's per-record code: that would recurse. That code runs for every event, so mark it with a Notes: bullet "- Runs for every event: &lt;where its outcome is logged>." and keep it silent. Log the configuration's outcome once, after it is applied. Abstract methods stay as they are. Only what D576 exempts stays silent: one-line getters and predicates, data holders, and per-event code. Find the work with the scanners of K04: run the done_when log check and fix each line it prints. Keep docstrings complete. Change no behaviour, no test, and no file outside your folders; report anything that blocks you as blocked_by. Format only the files you edited.

### <a id="k12"></a>K12: outbox, testing and country-rules libraries: every function logs, an ERROR before each raise

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K04](#k04) | [K26](#k26) |

**Files** (only this task may change them in its wave):

- `backend/shared/outbox/src/`
- `backend/shared/testing/src/`
- `backend/shared/country-rules/src/`

**Done when:** `uv run python -c "import sys; from tests.conventions.helpers import ROOT; from tests.conventions.logs.endpoint_logs.endpoint_log_scanner import EndpointLogScanner as E; from tests.conventions.logs.raise_logs.raise_log_scanner import RaiseLogScanner as R; from tests.conventions.logs.silent_functions.silent_function_scanner import SilentFunctionScanner as S; found = [b for c in (E, R, S) for f in sys.argv[1:] for b in c(ROOT).breaches(f)]; print('\n'.join(found)); sys.exit(1 if found else 0)" backend/shared/outbox/src/ backend/shared/testing/src/ backend/shared/country-rules/src/` prints nothing and exits 0; `uv run ruff check` and `uv run mypy` pass on those three src folders; `uv run --all-packages pytest backend/shared/<lib>/tests -n 2` passes for outbox, testing and country-rules, one folder at a time.

**Brief:**

Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criteria 2 and 4. Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, "Logs everywhere but in the Pydantic models"), AGENT.md#logging, #exceptions and #messages (use the exception-and-log-messages skill), and docs/technical/architecture/service-and-repository-layers.md to backend/shared/outbox/src/, backend/shared/testing/src/ and backend/shared/country-rules/src/. Every function or method of more than one statement logs: DEBUG for decisions, INFO for what it did, WARNING for a degraded result it recovers from, and ERROR just before each raise. Classes log through self.logger, the logger last in __init__ (`logger: Optional[Logger] = None`, `self.logger = logger if logger else getLogger(__name__)`, or passed last to super().__init__). Use lazy %-arguments, never an f-string, and no secret or typed value. The outbox relay's per-event code (one event read, encoded or published) runs for every event: mark it with a Notes: bullet "- Runs for every event: &lt;where its outcome is logged>." and log each batch's outcome one level up. Only what D576 exempts stays silent: one-line getters and predicates, data holders, and per-event code. Find the work with the scanners of K04: run the done_when log check and fix each line it prints. Keep docstrings complete. Change no behaviour, no test, and no file outside your folders; report anything that blocks you as blocked_by. Format only the files you edited.

### <a id="k13"></a>K13: Harness erp_harness/tickets: every function logs, an ERROR before each raise, stdout unchanged

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K04](#k04) | none |

**Files** (only this task may change them in its wave):

- `.claude/scripts/erp_harness/tickets/`

**Done when:** `uv run python -c "import sys; from tests.conventions.helpers import ROOT; from tests.conventions.logs.endpoint_logs.endpoint_log_scanner import EndpointLogScanner as E; from tests.conventions.logs.raise_logs.raise_log_scanner import RaiseLogScanner as R; from tests.conventions.logs.silent_functions.silent_function_scanner import SilentFunctionScanner as S; found = [b for c in (E, R, S) for f in sys.argv[1:] for b in c(ROOT).breaches(f)]; print('\n'.join(found)); sys.exit(1 if found else 0)" .claude/scripts/erp_harness/tickets/` prints nothing and exits 0; `uv run ruff check .claude/scripts/erp_harness/tickets` passes; `uv run pytest tests/conventions/harness tests/conventions/docstrings -n 2` passes; the folders of tests/harness/ that test erp_harness.tickets pass unchanged, run one folder at a time with `uv run pytest tests/harness/<folder> -n 2`.

**Brief:**

Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criteria 2, 4 and 6. Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, "Logs everywhere but in the Pydantic models"), AGENT.md#logging, #exceptions, #messages (use the exception-and-log-messages skill) and AGENT.md#harness-code (TKT-33, docs/harness/rules/tkt-33.md) to .claude/scripts/erp_harness/tickets/. Its models/ packages are data holders and stay silent. Every function or method of more than one statement logs: DEBUG for decisions, INFO for what it did, WARNING for a degraded result it recovers from, and ERROR just before each raise. Classes log through self.logger: a class that logs takes `logger: Optional[Logger] = None` last in __init__ and sets `self.logger = logger if logger else getLogger(__name__)`, or passes it last to super().__init__. Use the standard library's logging only, with lazy %-arguments, never an f-string, and no secret or typed value. **The harness keeps its stdout** (criterion 6): never print a log, never add a handler, never call basicConfig. Commands log through HarnessCommand.main, which sends logs to stderr at ERP_HARNESS_LOG_LEVEL (WARNING by default). A refusal that a command prints itself is logged at INFO. Keep WARNING and ERROR for real degradations and failures, so that the default stderr of a successful run stays as it was. Only what D576 exempts stays silent: one-line getters and predicates, data holders, and code that runs for every event. Mark that last kind with a Notes: bullet "- Runs for every event: &lt;where its outcome is logged>." Find the work with the scanners of K04: run the done_when log check and fix each line it prints. Keep every docstring complete (an Args: entry for a new logger parameter). Change no behaviour, no printed output and no test; the tests of tests/harness/ must pass unchanged. Change no file outside your folder; report anything that blocks you as blocked_by. Format only the files you edited.

### <a id="k14"></a>K14: Harness erp_harness/reports: every function logs, an ERROR before each raise, stdout unchanged

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K04](#k04) | none |

**Files** (only this task may change them in its wave):

- `.claude/scripts/erp_harness/reports/`

**Done when:** `uv run python -c "import sys; from tests.conventions.helpers import ROOT; from tests.conventions.logs.endpoint_logs.endpoint_log_scanner import EndpointLogScanner as E; from tests.conventions.logs.raise_logs.raise_log_scanner import RaiseLogScanner as R; from tests.conventions.logs.silent_functions.silent_function_scanner import SilentFunctionScanner as S; found = [b for c in (E, R, S) for f in sys.argv[1:] for b in c(ROOT).breaches(f)]; print('\n'.join(found)); sys.exit(1 if found else 0)" .claude/scripts/erp_harness/reports/` prints nothing and exits 0; `uv run ruff check .claude/scripts/erp_harness/reports` passes; `uv run pytest tests/conventions/harness tests/conventions/docstrings -n 2` passes; the folders of tests/harness/ that test erp_harness.reports pass unchanged, run one folder at a time.

**Brief:**

Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criteria 2, 4 and 6. Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, "Logs everywhere but in the Pydantic models"), AGENT.md#logging, #exceptions, #messages (use the exception-and-log-messages skill) and AGENT.md#harness-code (TKT-33, docs/harness/rules/tkt-33.md) to .claude/scripts/erp_harness/reports/. Its models/ packages are data holders and stay silent. Every function or method of more than one statement logs: DEBUG for decisions, INFO for what it did, WARNING for a degraded result it recovers from, and ERROR just before each raise. Classes log through self.logger, the logger last in __init__ (`logger: Optional[Logger] = None`, `self.logger = logger if logger else getLogger(__name__)`, or passed last to super().__init__). Use standard-library logging, lazy %-arguments, never an f-string, and no secret or typed value. **The harness keeps its stdout** (criterion 6). The progress reports, the status line and the gantt pages print what tests and the Monitor tool parse: never print a log, never add a handler, never call basicConfig. Logs reach stderr only through HarnessCommand.main at ERP_HARNESS_LOG_LEVEL (WARNING by default). Keep WARNING and ERROR for real degradations and failures. Per-transcript-line and per-event parsing runs for every event: mark it with a Notes: bullet "- Runs for every event: &lt;where its outcome is logged>." and log the outcome one level up. Only what D576 exempts stays silent: one-line getters and predicates, data holders, and per-event code. Find the work with the scanners of K04: run the done_when log check and fix each line it prints. Keep every docstring complete. Change no behaviour, no printed output and no test; report anything that blocks you as blocked_by. Format only the files you edited.

### <a id="k15"></a>K15: Harness erp_harness/plans, specs and markdown: every function logs, an ERROR before each raise, stdout unchanged

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K04](#k04) | none |

**Files** (only this task may change them in its wave):

- `.claude/scripts/erp_harness/plans/`
- `.claude/scripts/erp_harness/specs/`
- `.claude/scripts/erp_harness/markdown/`

**Done when:** `uv run python -c "import sys; from tests.conventions.helpers import ROOT; from tests.conventions.logs.endpoint_logs.endpoint_log_scanner import EndpointLogScanner as E; from tests.conventions.logs.raise_logs.raise_log_scanner import RaiseLogScanner as R; from tests.conventions.logs.silent_functions.silent_function_scanner import SilentFunctionScanner as S; found = [b for c in (E, R, S) for f in sys.argv[1:] for b in c(ROOT).breaches(f)]; print('\n'.join(found)); sys.exit(1 if found else 0)" .claude/scripts/erp_harness/plans/ .claude/scripts/erp_harness/specs/ .claude/scripts/erp_harness/markdown/` prints nothing and exits 0; `uv run ruff check` passes on the three folders; `uv run pytest tests/conventions/harness tests/conventions/docstrings -n 2` passes; the folders of tests/harness/ that test these packages pass unchanged, run one folder at a time.

**Brief:**

Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criteria 2, 4 and 6. Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, "Logs everywhere but in the Pydantic models"), AGENT.md#logging, #exceptions, #messages (use the exception-and-log-messages skill) and AGENT.md#harness-code (TKT-33, docs/harness/rules/tkt-33.md) to .claude/scripts/erp_harness/plans/, specs/ and markdown/. Their models/ packages are data holders and stay silent. Every function or method of more than one statement logs: DEBUG for decisions, INFO for what it did, WARNING for a degraded result it recovers from, and ERROR just before each raise. Classes log through self.logger, the logger last in __init__ (`logger: Optional[Logger] = None`, `self.logger = logger if logger else getLogger(__name__)`, or passed last to super().__init__). Use standard-library logging, lazy %-arguments, never an f-string, and no secret or typed value. **The harness keeps its stdout** (criterion 6). check_plan, plan.py and the spec checks print what workflows parse: never print a log, never add a handler, never call basicConfig. Logs reach stderr only through HarnessCommand.main at ERP_HARNESS_LOG_LEVEL (WARNING by default). Keep WARNING and ERROR for real degradations and failures. Per-line markdown parsing runs for every event: mark it with a Notes: bullet "- Runs for every event: &lt;where its outcome is logged>." and log the outcome one level up. Only what D576 exempts stays silent: one-line getters and predicates, data holders, and per-event code. Find the work with the scanners of K04: run the done_when log check and fix each line it prints. Keep every docstring complete. Change no behaviour, no printed output and no test; report anything that blocks you as blocked_by. Format only the files you edited.

### <a id="k16"></a>K16: Harness erp_harness/team, repair and contracts: every function logs, an ERROR before each raise, stdout unchanged

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K04](#k04) | none |

**Files** (only this task may change them in its wave):

- `.claude/scripts/erp_harness/team/`
- `.claude/scripts/erp_harness/repair/`
- `.claude/scripts/erp_harness/contracts/`

**Done when:** `uv run python -c "import sys; from tests.conventions.helpers import ROOT; from tests.conventions.logs.endpoint_logs.endpoint_log_scanner import EndpointLogScanner as E; from tests.conventions.logs.raise_logs.raise_log_scanner import RaiseLogScanner as R; from tests.conventions.logs.silent_functions.silent_function_scanner import SilentFunctionScanner as S; found = [b for c in (E, R, S) for f in sys.argv[1:] for b in c(ROOT).breaches(f)]; print('\n'.join(found)); sys.exit(1 if found else 0)" .claude/scripts/erp_harness/team/ .claude/scripts/erp_harness/repair/ .claude/scripts/erp_harness/contracts/` prints nothing and exits 0; `uv run ruff check` passes on the three folders; `uv run pytest tests/conventions/harness tests/conventions/docstrings -n 2` passes; the folders of tests/harness/ that test these packages pass unchanged, run one folder at a time.

**Brief:**

Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criteria 2, 4 and 6. Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, "Logs everywhere but in the Pydantic models"), AGENT.md#logging, #exceptions, #messages (use the exception-and-log-messages skill) and AGENT.md#harness-code (TKT-33, docs/harness/rules/tkt-33.md) to .claude/scripts/erp_harness/team/, repair/ and contracts/. Their models/ packages are data holders and stay silent. Every function or method of more than one statement logs: DEBUG for decisions, INFO for what it did, WARNING for a degraded result it recovers from, and ERROR just before each raise. Classes log through self.logger, the logger last in __init__ (`logger: Optional[Logger] = None`, `self.logger = logger if logger else getLogger(__name__)`, or passed last to super().__init__). Use standard-library logging, lazy %-arguments, never an f-string, and no secret or typed value: never log a token or credential that git or gh may handle. **The harness keeps its stdout** (criterion 6): never print a log, never add a handler, never call basicConfig. Logs reach stderr only through HarnessCommand.main at ERP_HARNESS_LOG_LEVEL (WARNING by default). Keep WARNING and ERROR for real degradations and failures. Only what D576 exempts stays silent: one-line getters and predicates, data holders, and code that runs for every event. Mark that last kind with a Notes: bullet "- Runs for every event: &lt;where its outcome is logged>." Find the work with the scanners of K04: run the done_when log check and fix each line it prints. Keep every docstring complete. Change no behaviour, no printed output and no test; report anything that blocks you as blocked_by. Format only the files you edited.

### <a id="k17"></a>K17: Harness erp_harness/checks, verification and hooks: every function logs, an ERROR before each raise, stdout unchanged

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K04](#k04) | none |

**Files** (only this task may change them in its wave):

- `.claude/scripts/erp_harness/checks/`
- `.claude/scripts/erp_harness/verification/`
- `.claude/scripts/erp_harness/hooks/`

**Done when:** `uv run python -c "import sys; from tests.conventions.helpers import ROOT; from tests.conventions.logs.endpoint_logs.endpoint_log_scanner import EndpointLogScanner as E; from tests.conventions.logs.raise_logs.raise_log_scanner import RaiseLogScanner as R; from tests.conventions.logs.silent_functions.silent_function_scanner import SilentFunctionScanner as S; found = [b for c in (E, R, S) for f in sys.argv[1:] for b in c(ROOT).breaches(f)]; print('\n'.join(found)); sys.exit(1 if found else 0)" .claude/scripts/erp_harness/checks/ .claude/scripts/erp_harness/verification/ .claude/scripts/erp_harness/hooks/` prints nothing and exits 0; `uv run ruff check` passes on the three folders; `uv run pytest tests/conventions/harness tests/conventions/docstrings -n 2` passes; the folders of tests/harness/ that test these packages (check_touched, format_edited, guard_* and checks among them) pass unchanged, run one folder at a time.

**Brief:**

Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criteria 2, 4 and 6. Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, "Logs everywhere but in the Pydantic models"), AGENT.md#logging, #exceptions, #messages (use the exception-and-log-messages skill) and AGENT.md#harness-code (TKT-33, docs/harness/rules/tkt-33.md) to .claude/scripts/erp_harness/checks/, verification/ and hooks/. Their models/ packages are data holders and stay silent. Every function or method of more than one statement logs: DEBUG for decisions, INFO for what it did, WARNING for a degraded result it recovers from, and ERROR just before each raise. Classes log through self.logger, the logger last in __init__ (`logger: Optional[Logger] = None`, `self.logger = logger if logger else getLogger(__name__)`, or passed last to super().__init__). Use standard-library logging, lazy %-arguments, never an f-string, and no secret or typed value. **The harness keeps its stdout, and the hooks keep their messages** (criterion 6). Claude Code reads a hook's stdout and stderr, so never print a log, never add a handler and never call basicConfig. A refusal that a hook or a command prints itself is logged at INFO, so that it does not reach stderr at the default WARNING level of ERP_HARNESS_LOG_LEVEL. Keep WARNING and ERROR for real failures. Only what D576 exempts stays silent: one-line getters and predicates, data holders, and code that runs for every event. Mark that last kind with a Notes: bullet "- Runs for every event: &lt;where its outcome is logged>." Find the work with the scanners of K04: run the done_when log check and fix each line it prints. Keep every docstring complete. Change no behaviour, no printed output and no test; report anything that blocks you as blocked_by. Format only the files you edited.

### <a id="k18"></a>K18: Harness erp_harness/docs, github, layout and commands: every function logs, an ERROR before each raise, stdout unchanged

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K04](#k04) | none |

**Files** (only this task may change them in its wave):

- `.claude/scripts/erp_harness/docs/`
- `.claude/scripts/erp_harness/github/`
- `.claude/scripts/erp_harness/layout/`
- `.claude/scripts/erp_harness/commands/`

**Done when:** `uv run python -c "import sys; from tests.conventions.helpers import ROOT; from tests.conventions.logs.endpoint_logs.endpoint_log_scanner import EndpointLogScanner as E; from tests.conventions.logs.raise_logs.raise_log_scanner import RaiseLogScanner as R; from tests.conventions.logs.silent_functions.silent_function_scanner import SilentFunctionScanner as S; found = [b for c in (E, R, S) for f in sys.argv[1:] for b in c(ROOT).breaches(f)]; print('\n'.join(found)); sys.exit(1 if found else 0)" .claude/scripts/erp_harness/docs/ .claude/scripts/erp_harness/github/ .claude/scripts/erp_harness/layout/ .claude/scripts/erp_harness/commands/` prints nothing and exits 0; `uv run ruff check` passes on the four folders; `uv run pytest tests/conventions/harness tests/conventions/docstrings -n 2` passes; the folders of tests/harness/ that test these packages (docs, layout, github among them) pass unchanged, run one folder at a time.

**Brief:**

Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criteria 2, 4 and 6. Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, "Logs everywhere but in the Pydantic models"), AGENT.md#logging, #exceptions, #messages (use the exception-and-log-messages skill) and AGENT.md#harness-code (TKT-33, docs/harness/rules/tkt-33.md) to .claude/scripts/erp_harness/docs/, github/, layout/ and commands/. Their models/ packages are data holders and stay silent. commands/harness_command.py holds HarnessCommand.main, which routes the logs to stderr at ERP_HARNESS_LOG_LEVEL (WARNING by default). Keep that routing exactly, and keep the configuration of logging there and nowhere else. Every function or method of more than one statement logs: DEBUG for decisions, INFO for what it did, WARNING for a degraded result it recovers from, and ERROR just before each raise. Classes log through self.logger, the logger last in __init__ (`logger: Optional[Logger] = None`, `self.logger = logger if logger else getLogger(__name__)`, or passed last to super().__init__). Use standard-library logging, lazy %-arguments, never an f-string, and no secret or typed value: never log a GitHub token. **The harness keeps its stdout** (criterion 6): never print a log, never add another handler. Keep WARNING and ERROR for real failures. Only what D576 exempts stays silent: one-line getters and predicates, data holders, and code that runs for every event. Mark that last kind with a Notes: bullet "- Runs for every event: &lt;where its outcome is logged>." Find the work with the scanners of K04: run the done_when log check and fix each line it prints. Keep every docstring complete. Change no behaviour, no printed output and no test; report anything that blocks you as blocked_by. Format only the files you edited.

### <a id="k19"></a>K19: CI erp_ci agents, api, changes, commands, contracts, feature_study, github: every function logs, an ERROR before each raise

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K04](#k04) | none |

**Files** (only this task may change them in its wave):

- `.github/scripts/erp_ci/agents/`
- `.github/scripts/erp_ci/api/`
- `.github/scripts/erp_ci/changes/`
- `.github/scripts/erp_ci/commands/`
- `.github/scripts/erp_ci/contracts/`
- `.github/scripts/erp_ci/feature_study/`
- `.github/scripts/erp_ci/github/`

**Done when:** `uv run python -c "import sys; from tests.conventions.helpers import ROOT; from tests.conventions.logs.endpoint_logs.endpoint_log_scanner import EndpointLogScanner as E; from tests.conventions.logs.raise_logs.raise_log_scanner import RaiseLogScanner as R; from tests.conventions.logs.silent_functions.silent_function_scanner import SilentFunctionScanner as S; found = [b for c in (E, R, S) for f in sys.argv[1:] for b in c(ROOT).breaches(f)]; print('\n'.join(found)); sys.exit(1 if found else 0)" .github/scripts/erp_ci/agents/ .github/scripts/erp_ci/api/ .github/scripts/erp_ci/changes/ .github/scripts/erp_ci/commands/ .github/scripts/erp_ci/contracts/ .github/scripts/erp_ci/feature_study/ .github/scripts/erp_ci/github/` prints nothing and exits 0; `uv run ruff check` passes on those folders; `uv run pytest tests/conventions/harness tests/conventions/docstrings -n 2` passes; the folders of tests/ci/ that test these packages pass unchanged, run one folder at a time.

**Brief:**

Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criteria 2, 4 and 6. Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, "Logs everywhere but in the Pydantic models"), AGENT.md#logging, #exceptions, #messages (use the exception-and-log-messages skill) and AGENT.md#harness-code (TKT-33, docs/harness/rules/tkt-33.md) to the erp_ci folders listed in files. Their models/ packages are data holders and stay silent. Every function or method of more than one statement logs: DEBUG for decisions, INFO for what it did, WARNING for a degraded result it recovers from, and ERROR just before each raise. Classes log through self.logger, the logger last in __init__ (`logger: Optional[Logger] = None`, `self.logger = logger if logger else getLogger(__name__)`, or passed last to super().__init__). Use standard-library logging, lazy %-arguments, never an f-string, and no secret or typed value: never log a GitHub token or an API key. **The CI scripts keep their stdout**, which workflows parse (criterion 6). Never print a log, never add a handler, never call basicConfig; logs reach stderr through the erp_ci command base the way HarnessCommand.main does. Keep WARNING and ERROR for real failures. Only what D576 exempts stays silent: one-line getters and predicates, data holders, and code that runs for every event. Mark that last kind with a Notes: bullet "- Runs for every event: &lt;where its outcome is logged>." Find the work with the scanners of K04: run the done_when log check and fix each line it prints. Keep every docstring complete. Change no behaviour, no printed output and no test; report anything that blocks you as blocked_by. Format only the files you edited.

### <a id="k20"></a>K20: CI erp_ci pulls, releases, repository, runs, specs, triage: every function logs, an ERROR before each raise

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K04](#k04) | [K28](#k28), [K29](#k29) |

**Files** (only this task may change them in its wave):

- `.github/scripts/erp_ci/pulls/`
- `.github/scripts/erp_ci/releases/`
- `.github/scripts/erp_ci/repository/`
- `.github/scripts/erp_ci/runs/`
- `.github/scripts/erp_ci/specs/`
- `.github/scripts/erp_ci/triage/`

**Done when:** `uv run python -c "import sys; from tests.conventions.helpers import ROOT; from tests.conventions.logs.endpoint_logs.endpoint_log_scanner import EndpointLogScanner as E; from tests.conventions.logs.raise_logs.raise_log_scanner import RaiseLogScanner as R; from tests.conventions.logs.silent_functions.silent_function_scanner import SilentFunctionScanner as S; found = [b for c in (E, R, S) for f in sys.argv[1:] for b in c(ROOT).breaches(f)]; print('\n'.join(found)); sys.exit(1 if found else 0)" .github/scripts/erp_ci/pulls/ .github/scripts/erp_ci/releases/ .github/scripts/erp_ci/repository/ .github/scripts/erp_ci/runs/ .github/scripts/erp_ci/specs/ .github/scripts/erp_ci/triage/` prints nothing and exits 0; `uv run ruff check` passes on those folders; `uv run pytest tests/conventions/harness tests/conventions/docstrings -n 2` passes; the folders of tests/ci/ that test these packages pass unchanged, run one folder at a time.

**Brief:**

Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criteria 2, 4 and 6. Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, "Logs everywhere but in the Pydantic models"), AGENT.md#logging, #exceptions, #messages (use the exception-and-log-messages skill) and AGENT.md#harness-code (TKT-33, docs/harness/rules/tkt-33.md) to the erp_ci folders listed in files. Their models/ packages are data holders and stay silent. Every function or method of more than one statement logs: DEBUG for decisions, INFO for what it did, WARNING for a degraded result it recovers from, and ERROR just before each raise. Classes log through self.logger, the logger last in __init__ (`logger: Optional[Logger] = None`, `self.logger = logger if logger else getLogger(__name__)`, or passed last to super().__init__). Use standard-library logging, lazy %-arguments, never an f-string, and no secret or typed value: never log a GitHub token. **The CI scripts keep their stdout**, which workflows parse (criterion 6). Never print a log, never add a handler, never call basicConfig. Keep WARNING and ERROR for real failures. Only what D576 exempts stays silent: one-line getters and predicates, data holders, and code that runs for every event. Mark that last kind with a Notes: bullet "- Runs for every event: &lt;where its outcome is logged>." Find the work with the scanners of K04: run the done_when log check and fix each line it prints. Keep every docstring complete. Change no behaviour, no printed output and no test; report anything that blocks you as blocked_by. Format only the files you edited.

### <a id="k21"></a>K21: AGENT.md Logging and Rules a test enforces: the three log rules

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 3 | [K04](#k04) | none |

**Files** (only this task may change them in its wave):

- `AGENT.md`
- `docs/technical/architecture/conventions.md`

**Done when:** AGENT.md#logging states the endpoint rule, the level of each kind of log and the exempt kinds; docs/technical/architecture/conventions.md lists the three new tests with links to AGENT.md#logging; `python3 .claude/scripts/docs/readmes.py check` prints nothing new for these files and no link of the two files is broken.

**Brief:**

Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criterion 7. From D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, "Logs everywhere but in the Pydantic models") and the scanners of K04 (tests/conventions/logs/), update two files. (1) AGENT.md, section Logging (AGENT.md#logging): state that every endpoint of an api/ layer logs at INFO, at least once, what it did, so that each request can be traced; keep the level table (DEBUG decisions, INFO what was done, WARNING a degraded result recovered from, ERROR just before each raise); state that every other function or method of backend/, plugins/, sdk/ and the harness logs, through the logger its class takes; and list the exempt kinds. The exempt kinds are: the Pydantic models and every models/ package, tests, one-line getters and predicates (a body of one statement, its docstring left out), constructors (__init__), abstract methods, data holders (dataclasses, NamedTuple, TypedDict, Protocol, enums, exceptions), and code that runs for every event, marked by a Notes: bullet "- Runs for every event: &lt;where its outcome is logged>." with its outcome logged one level up. Mention that raise self._unsupported(...) is covered by the helper's ERROR log, and that the harness logs to stderr at ERP_HARNESS_LOG_LEVEL so that its stdout never changes. Keep the file's style: plain British English, no em dash, nothing invented beyond D576 and the scanners. (2) docs/technical/architecture/conventions.md: add three bullets in the list of what tests/conventions/ fails on, each linking ../../../AGENT.md#logging. They are an endpoint of an api/ layer with no INFO log; a raise with no ERROR log before it in its block; and a function of more than one statement that logs nothing, the exempt kinds left out. Do not edit docs/specs/.

### <a id="k22"></a>K22: Design pages: the logs of the service and repository layers and of Operations

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 3 | [K04](#k04) | none |

**Files** (only this task may change them in its wave):

- `docs/technical/architecture/service-and-repository-layers.md`
- `docs/technical/operations/operations.md`

**Done when:** Both pages state the log rule consistently with AGENT.md#logging and link the conventions page; their existing anchors (#logs) are kept, and no link of the two pages is broken.

**Brief:**

Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criterion 7 ("the design pages that describe the logs kept consistent"). From D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, "Logs everywhere but in the Pydantic models") and AGENT.md#logging, update two pages. (1) docs/technical/architecture/service-and-repository-layers.md: say that every service and repository method logs (DEBUG decisions, INFO what it did, WARNING a degraded result, ERROR just before a raise); that _unsupported logs at ERROR and returns the error, so that raise self._unsupported(...) needs no log of its own; and that tests/conventions/logs/ checks it, linking docs/technical/architecture/conventions.md. (2) docs/technical/operations/operations.md, section Logs (#logs): say that each request leaves at least one INFO line from its endpoint, that every failure leaves an ERROR line before it is raised, that Pydantic models never log, and that the harness tools log to stderr at ERP_HARNESS_LOG_LEVEL (WARNING by default), so that their stdout is unchanged. Keep each page's existing structure and anchors. Write plain British English with no em dash, and state nothing that D576, AGENT.md or the scanners do not state. Do not edit docs/specs/.

### <a id="k23"></a>K23: README and graph of backend/devops after its logs

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 4 | [K05](#k05), [K06](#k06), [K07](#k07), [K08](#k08), [K09](#k09) | none |

**Files** (only this task may change them in its wave):

- `backend/devops/README.md`
- `backend/devops/.graphify/`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/devops` prints nothing.

**Brief:**

Ticket T1.45 (docs/tickets/T1.45/TICKET.md), TKT-29 (docs/harness/rules/tkt-29.md) and AGENT.md#readmes. The code of backend/devops changed: every endpoint now logs at INFO, every function logs, and an ERROR comes before each raise (D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md). Update backend/devops/README.md with the readme skill (.claude/skills/readme/). Say in How it works or Configuration how the service logs: what each level holds, that each request leaves one INFO line, the coloured console and logs/ from conf/logger.yaml, and that no secret is logged. Redraw its graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/devops`. Leave the container READMEs (backend/README.md) and their .graphify alone: ticket_tree.py integrate redraws them.

### <a id="k24"></a>K24: READMEs and graphs of backend/platform, shared/config and shared/context after their logs

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 4 | [K10](#k10) | none |

**Files** (only this task may change them in its wave):

- `backend/platform/README.md`
- `backend/platform/.graphify/`
- `backend/shared/config/README.md`
- `backend/shared/config/.graphify/`
- `backend/shared/context/README.md`
- `backend/shared/context/.graphify/`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/platform`, `--folder backend/shared/config` and `--folder backend/shared/context` print nothing.

**Brief:**

Ticket T1.45 (docs/tickets/T1.45/TICKET.md), TKT-29 (docs/harness/rules/tkt-29.md) and AGENT.md#readmes. K10 added logs to backend/platform, backend/shared/config and backend/shared/context (D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md: endpoints at INFO, every function logs, an ERROR before each raise). For each of these folders whose code changed, update its README.md with the readme skill (.claude/skills/readme/): one sentence on how it logs where How it works describes the mechanism, and no secret logged. Then redraw its graph with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>`. Leave the container READMEs (backend/README.md, backend/shared/README.md) and their .graphify alone: ticket_tree.py integrate redraws them.

### <a id="k25"></a>K25: READMEs and graphs of shared entities, lifecycle, logging and metering after their logs

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 4 | [K11](#k11) | none |

**Files** (only this task may change them in its wave):

- `backend/shared/entities/README.md`
- `backend/shared/entities/.graphify/`
- `backend/shared/lifecycle/README.md`
- `backend/shared/lifecycle/.graphify/`
- `backend/shared/logging/README.md`
- `backend/shared/logging/.graphify/`
- `backend/shared/metering/README.md`
- `backend/shared/metering/.graphify/`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/shared/<lib>` prints nothing for entities, lifecycle, logging and metering.

**Brief:**

Ticket T1.45 (docs/tickets/T1.45/TICKET.md), TKT-29 (docs/harness/rules/tkt-29.md) and AGENT.md#readmes. K11 added logs to backend/shared/entities, lifecycle, logging and metering (D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md: every function logs, an ERROR before each raise). For each of these folders whose code changed, update its README.md with the readme skill (.claude/skills/readme/), and redraw its graph with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>`. In backend/shared/logging/README.md, state the level of each kind of log and the exempt kinds as AGENT.md#logging now states them. In backend/shared/entities/README.md, state that _unsupported logs at ERROR and returns the error. Leave the container README backend/shared/README.md and its .graphify alone.

### <a id="k26"></a>K26: READMEs and graphs of shared outbox, testing and country-rules after their logs

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 4 | [K12](#k12) | none |

**Files** (only this task may change them in its wave):

- `backend/shared/outbox/README.md`
- `backend/shared/outbox/.graphify/`
- `backend/shared/testing/README.md`
- `backend/shared/testing/.graphify/`
- `backend/shared/country-rules/README.md`
- `backend/shared/country-rules/.graphify/`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/shared/<lib>` prints nothing for outbox, testing and country-rules.

**Brief:**

Ticket T1.45 (docs/tickets/T1.45/TICKET.md), TKT-29 (docs/harness/rules/tkt-29.md) and AGENT.md#readmes. K12 added logs to backend/shared/outbox, testing and country-rules (D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md: every function logs, an ERROR before each raise, per-event code silent with its outcome logged one level up). For each of these folders whose code changed, update its README.md with the readme skill (.claude/skills/readme/). For the outbox, say that the relay logs each batch rather than each event. Redraw each graph with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>`. Leave the container README backend/shared/README.md and its .graphify alone.

### <a id="k27"></a>K27: CI erp_ci agent_fix, bugs, revisions, spec_checks: every function logs, an ERROR before each raise

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K04](#k04) | none |

**Files** (only this task may change them in its wave):

- `.github/scripts/erp_ci/agent_fix/`
- `.github/scripts/erp_ci/bugs/`
- `.github/scripts/erp_ci/revisions/`
- `.github/scripts/erp_ci/spec_checks/`

**Done when:** `uv run python -c "import sys; from tests.conventions.helpers import ROOT; from tests.conventions.logs.endpoint_logs.endpoint_log_scanner import EndpointLogScanner as E; from tests.conventions.logs.raise_logs.raise_log_scanner import RaiseLogScanner as R; from tests.conventions.logs.silent_functions.silent_function_scanner import SilentFunctionScanner as S; found = [b for c in (E, R, S) for f in sys.argv[1:] for b in c(ROOT).breaches(f)]; print('\n'.join(found)); sys.exit(1 if found else 0)" .github/scripts/erp_ci/agent_fix/ .github/scripts/erp_ci/bugs/ .github/scripts/erp_ci/revisions/ .github/scripts/erp_ci/spec_checks/` prints nothing and exits 0; `uv run ruff check` passes on those folders; `uv run pytest tests/conventions/harness tests/conventions/docstrings -n 2` passes; the folders of tests/ci/ that test these packages pass unchanged, run one folder at a time.

**Brief:**

Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criteria 2, 4 and 6. Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, "Logs everywhere but in the Pydantic models"), AGENT.md#logging, #exceptions, #messages (use the exception-and-log-messages skill) and AGENT.md#harness-code (TKT-33, docs/harness/rules/tkt-33.md) to the erp_ci folders listed in files. Their models/ packages are data holders and stay silent. Every function or method of more than one statement logs: DEBUG for decisions, INFO for what it did, WARNING for a degraded result it recovers from, and ERROR just before each raise. Classes log through self.logger, the logger last in __init__ (`logger: Optional[Logger] = None`, `self.logger = logger if logger else getLogger(__name__)`, or passed last to super().__init__). Use standard-library logging, lazy %-arguments, never an f-string, and no secret or typed value: never log a GitHub token. **The CI scripts keep their stdout**, which workflows parse (criterion 6). Never print a log, never add a handler, never call basicConfig. Keep WARNING and ERROR for real failures. Only what D576 exempts stays silent: one-line getters and predicates, data holders, and code that runs for every event. Mark that last kind with a Notes: bullet "- Runs for every event: &lt;where its outcome is logged>." Find the work with the scanners of K04: run the done_when log check and fix each line it prints. Keep every docstring complete. Change no behaviour, no printed output and no test; report anything that blocks you as blocked_by. Format only the files you edited. These four folders (added by T1.19 to T1.23) were missing from K19 and K20: verifier round 1 found 24 raises with no ERROR log and 56 silent functions in them, which fail tests/conventions/logs/raise_logs and silent_functions.

### <a id="k28"></a>K28: CI command test: an error of the script logs its ERROR line before its message on stderr

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K20](#k20) | none |

**Files** (only this task may change them in its wave):

- `tests/ci/commands/test_ci_command.py`

**Done when:** `uv run pytest tests/ci/commands -n 2` passes; `uv run ruff check tests/ci/commands` and `uv run ruff format --check tests/ci/commands/test_ci_command.py` pass.

**Brief:**

Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criteria 2 and 6. K20 made .github/scripts/erp_ci/releases/release_writer.py log at ERROR just before it raises (AGENT.md#logging, D576), and erp_ci commands send their logs to stderr at ERP_CI_LOG_LEVEL (WARNING by default), so `release_notes.py write` with no test report now writes the line "ERROR erp_ci.releases.release_writer: No test report in none." to stderr before its message. Update only test_an_error_of_the_script_ends_it_with_its_message_and_exit_code_1 in tests/ci/commands/test_ci_command.py so that it expects that ERROR line, then the message line, in that order, with stdout still empty and exit code 1. Change no source file and no other test: stdout must not change (criterion 6). Verifier round 1 of the run of 2026-12-03 failed on this test, which no task owned. Report anything that blocks you as blocked_by. Format only the file you edited.

### <a id="k29"></a>K29: Harness code develop gained since the plan, and the OpenAPI export refusal: every function logs, one line on stderr

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K03](#k03), [K20](#k20) | none |

**Files** (only this task may change them in its wave):

- `.claude/scripts/erp_harness/docs/graph_verifier.py`
- `.claude/scripts/erp_harness/github/branches/sync/branch_rebaser.py`
- `.claude/scripts/erp_harness/github/branches/workers/worker_usage.py`
- `.claude/scripts/erp_harness/github/staged/staged_tidier.py`
- `.claude/scripts/erp_harness/hooks/commands/session/sync_branches_command.py`
- `.claude/scripts/erp_harness/layout/python_formatter.py`
- `.claude/scripts/erp_harness/reports/lessons/commands/lessons_command.py`
- `.claude/scripts/erp_harness/reports/lessons/lessons_page.py`
- `.github/scripts/erp_ci/api/commands/export_openapi_command.py`
- `.github/scripts/erp_ci/api/openapi_exporter.py`

**Done when:** `uv run pytest tests/conventions/logs/silent_functions tests/ci/export_openapi tests/harness/docs tests/harness/sync_branches tests/harness/tidy_staged tests/harness/layout -n 2` passes; `uv run ruff check .claude/scripts/erp_harness .github/scripts/erp_ci` and `uv run ruff format --check` on the edited files pass.

**Brief:**

Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criteria 2 and 6. Verifier rounds 1 and 2 of the run of 2026-12-03 failed on two things no task owned. (1) tests/conventions/logs/silent_functions/test_silent_functions.py (K03) finds functions that log nothing in harness code develop gained after the plan was written (#1037 and the harness fixes merged before it): GraphVerifier._committed (graph_verifier.py:67), BranchRebaser._conflicts (branch_rebaser.py:76), WorkerUsage._locked (worker_usage.py:60), StagedTidier._dirty_code (staged_tidier.py:97), SyncBranchesCommand._skipped (sync_branches_command.py:64), PythonFormatter.tool (python_formatter.py:85), LessonsCommand._parser (lessons_command.py:69), LessonsCommand._update (lessons_command.py:169), LessonsCommand._write_action (lessons_command.py:189) and LessonsPage._section (lessons_page.py:201). Give each one the log its level calls for through its class's self.logger, lazy arguments and no f-string (AGENT.md#logging): DEBUG for a decision or small step, INFO for what was done. Change no behaviour and no stdout: the harness logs go to stderr at ERP_HARNESS_LOG_LEVEL (WARNING by default), so DEBUG and INFO lines leave every test of these commands unchanged. (2) tests/ci/export_openapi/test_export_openapi.py::test_a_service_that_cannot_be_exported_is_refused_with_one_line expects exactly one line on stderr when a service cannot be exported (no package, two packages, a broken import, a failing factory). OpenapiExporter now logs the message at ERROR just before it raises SEOpenapiPackageCountError or SEOpenapiExportFailedError, and its docstring says that log line is the one line the command leaves on stderr; ExportOpenapiCommand.handle still prints str(error) as well, so stderr has two lines. Make the command stop printing the message of an SEOpenapiError the exporter has already logged (log at DEBUG that it refuses, and return 2), so the ERROR line alone remains; check that _find_packages's WARNING for a folder with no src does not add a second line in any of the four cases, and lower it to DEBUG if it does. Change no test. Report anything that blocks you as blocked_by. Format only the files you edited. Interface: No new module, class or exception: every file already exists on develop and keeps its classes, method signatures and return values. graph_verifier.GraphVerifier._committed, branch_rebaser.BranchRebaser._conflicts, worker_usage.WorkerUsage._locked, staged_tidier.StagedTidier._dirty_code, sync_branches_command.SyncBranchesCommand._skipped, python_formatter.PythonFormatter.tool, lessons_command.LessonsCommand._parser/_update/_write_action and lessons_page.LessonsPage._section each gain one self.logger call. ExportOpenapiCommand.handle(argv: List[str]) -> int keeps its exit codes (0, 1, 2) and its stdout; on SEOpenapiError it returns 2 without printing. OpenapiExporter keeps export, is_current and render and their exceptions SEOpenapiPackageCountError and SEOpenapiExportFailedError.

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Tests of the endpoint-log rule: every endpoint logs at INFO",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/conventions/logs/endpoint_logs/test_endpoint_log_scanner.py",
      "tests/conventions/logs/endpoint_logs/test_endpoint_logs.py",
      "tests/conventions/logs/endpoint_logs/helpers.py"
    ],
    "brief": "Ticket T1.45 (docs/tickets/T1.45/TICKET.md), acceptance criterion 1. Rule from D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, \"Logs everywhere but in the Pydantic models\": every endpoint of api/ logs at INFO what it did) and AGENT.md#logging. The list of rules is docs/technical/architecture/conventions.md. Write the tests first, against the pinned interface (EndpointLogScanner and its LogScanner base); the scanner does not exist yet. Follow the shape of tests/conventions/endpoints/test_endpoint_scanner.py and tests/conventions/endpoints/test_endpoints.py: no __init__.py, no docstrings, one Test<Subject> class per file, test names written as sentences, and fixture-building helpers in helpers.py (imported by their full path, tests.conventions.logs.endpoint_logs.helpers).\n\n1) test_endpoint_log_scanner.py, class TestEndpointLogScanner: build tmp_path trees with backend/<svc>/Dockerfile and backend/<svc>/src/<pkg>/api/v1/<x>.py, and assert breaches(). Cover these cases: a decorated module-level endpoint with no logger.info is reported; one with logger.info passes; one with self.logger.info inside a nested if passes; one that only logs at debug or error is reported; a method registered with router.add_api_route(\"/x\", self.handler, ...) or endpoint=self.handler, with no self.logger.info, is reported, and passes once it has one; a method not registered is ignored; a file outside api/ is ignored; a backend folder without a Dockerfile is ignored; the breach text is exactly \"<rel path>:<line> <qualified name>: the endpoint logs nothing at INFO\"; the output is sorted; breaches(under=...) keeps only the paths under that prefix; a file that does not parse is skipped. Use pytest.mark.parametrize for cases of one behaviour.\n\n2) test_endpoint_logs.py, class TestEndpointLogs: test_every_endpoint_of_the_repository_logs_at_info asserts EndpointLogScanner(ROOT).breaches() == [] (ROOT from tests.conventions.helpers). It fails until wave 3; that is expected.\n\nProve that the files load: `uv run --all-packages pytest --collect-only -q <your files>`. The only expected error is the import of tests.conventions.logs.endpoint_logs.endpoint_log_scanner, which does not exist yet. Report it.\n\nInterface (the tests and the code meet on it): New folder tests/conventions/logs/ (tests folders hold no __init__.py; tests/conventions/loggers/ is at 4 of 5 files, so nothing is added there). Standard library only (ast, abc, pathlib, typing). One class per file. Each scanner reads a repository tree and returns its breaches. Nothing is raised, and a file that cannot be read or parsed is skipped.\n\nModule tests/conventions/logs/log_scanner.py:\n\nclass LogScanner(ABC):\n    LOG_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"debug\", \"info\", \"warning\", \"error\", \"exception\", \"critical\"})\n    ERROR_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"error\", \"exception\", \"critical\"})\n    LOGGER_SUFFIX: ClassVar[str] = \"logger\"\n    SKIPPED_PARTS: ClassVar[FrozenSet[str]] = frozenset({\"models\", \"tests\"})\n    DATA_HOLDER_BASES: ClassVar[FrozenSet[str]] = frozenset({\"NamedTuple\", \"TypedDict\", \"Protocol\", \"Enum\", \"StrEnum\", \"IntEnum\", \"BaseModel\", \"RootModel\", \"Exception\", \"BaseException\"})\n    def __init__(self, root: Path) -> None   # stores self.root\n    @abstractmethod\n    def breaches(self, under: str = \"\") -> List[str]\n\nShared meaning (the private helpers are free):\n- Scanned files (RaiseLogScanner, SilentFunctionScanner): every *.py under tests.conventions.helpers.source_folders(root), plus tests.conventions.harness.harness_files.HarnessFiles(root).converted(). Every file whose path relative to root has a part in SKIPPED_PARTS or in tests.conventions.helpers.SKIPPED_FOLDERS is left out. This leaves out erp_models (backend/models/...), the devops models/ package and the harness models/ packages.\n- A log call is an ast.Call whose func is an ast.Attribute with attr in the requested method set, and whose ast.unparse(func.value) ends with LOGGER_SUFFIX: logger.info(...), self.logger.error(...).\n- A data-holder class is one decorated @dataclass, @dataclass(...) or @dataclasses.dataclass; or one with a base (an ast.Name id or an ast.Attribute attr, a subscript read by its value) that is in DATA_HOLDER_BASES or whose name ends in \"Error\" or \"Exception\"; or one whose own name starts with \"SE\".\n- A decorator's name is an ast.Name id, an ast.Attribute attr, or the func of an ast.Call read the same way.\n- breaches(under): one text \"<posix path relative to root>:<line> <qualified name>: <reason>\" per breach, sorted, only for files whose relative posix path starts with under (\"\" means every file). The qualified name is \"Class.method\" (nested classes joined by dots) or \"function\". <line> is the line of the def, and for the raise rule the line of the raise.\n\nModule tests/conventions/logs/endpoint_logs/endpoint_log_scanner.py:\n\nclass EndpointLogScanner(LogScanner):\n    ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"get\", \"post\", \"put\", \"patch\", \"delete\", \"head\", \"options\", \"api_route\", \"websocket\"})\n    REGISTER_METHOD: ClassVar[str] = \"add_api_route\"\n    def breaches(self, under: str = \"\") -> List[str]\n\n- Files: every *.py under <service>/src/<pkg>/api/ of each service of tests.conventions.helpers.service_folders(root) (a folder backend/<name>/ holding a Dockerfile).\n- An endpoint is either (a) a module-level function decorated @<name>.<one of ROUTE_METHODS>(...), or (b) a method of a class of such a file that is named as self.<method> in the second positional argument, or in the endpoint= keyword, of a call <x>.add_api_route(...) inside that class.\n- Breach: an endpoint whose body holds no log call with the method \"info\" anywhere. Reason: \"the endpoint logs nothing at INFO\".\n\nModule tests/conventions/logs/raise_logs/raise_log_scanner.py:\n\nclass RaiseLogScanner(LogScanner):\n    UNSUPPORTED_HELPER: ClassVar[str] = \"_unsupported\"\n    EXEMPT_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({\"abstractmethod\"})\n    def breaches(self, under: str = \"\") -> List[str]\n\n- Breach: a raise statement (a bare raise included) inside a function or method of a scanned file, when no earlier statement of the statement list that holds the raise is an expression statement whose value is a log call with a method of ERROR_METHODS. That statement list is a function body, an if/else, a for/while/else, a with, a try body, an except handler, an else, a finally or a match case body. Reason: \"the raise has no ERROR log before it\".\n- Left out: raise self._unsupported(...) (the helper logs at ERROR and returns the error, the D578 shape of T1.44); the raises of a function decorated with a name in EXEMPT_DECORATORS; every method of a data-holder class.\n\nModule tests/conventions/logs/silent_functions/silent_function_scanner.py:\n\nclass SilentFunctionScanner(LogScanner):\n    PER_EVENT_MARK: ClassVar[str] = \"Runs for every event\"\n    EXEMPT_NAMES: ClassVar[FrozenSet[str]] = frozenset({\"__init__\"})\n    EXEMPT_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({\"abstractmethod\", \"overload\"})\n    def breaches(self, under: str = \"\") -> List[str]\n\n- Breach: a function or method (def or async def, at module level or in a class at any depth) of a scanned file whose body, its leading docstring left out, holds more than one top-level statement and holds no log call of LOG_METHODS anywhere in it. Reason: \"the function of <n> statements logs nothing\", where <n> is that count.\n- Left out: a function named in EXEMPT_NAMES; a function decorated with a name in EXEMPT_DECORATORS; every method of a data-holder class; a function whose docstring contains PER_EVENT_MARK. That last one is code that runs for every event, with its outcome logged one level up, marked by a Notes: bullet \"- Runs for every event: <where its outcome is logged>.\"\n\nRepository tests: test_endpoint_logs.py, test_raise_logs.py and test_silent_functions.py each assert <Scanner>(ROOT).breaches() == [], with ROOT from tests.conventions.helpers.",
    "done_when": "`uv run ruff check tests/conventions/logs/endpoint_logs` and `uv run ruff format --check` on the files pass; `uv run --all-packages pytest --collect-only -q tests/conventions/logs/endpoint_logs` fails only because tests.conventions.logs.endpoint_logs.endpoint_log_scanner (or tests.conventions.logs.log_scanner) does not exist yet.",
    "interface": "New folder tests/conventions/logs/ (tests folders hold no __init__.py; tests/conventions/loggers/ is at 4 of 5 files, so nothing is added there). Standard library only (ast, abc, pathlib, typing). One class per file. Each scanner reads a repository tree and returns its breaches. Nothing is raised, and a file that cannot be read or parsed is skipped.\n\nModule tests/conventions/logs/log_scanner.py:\n\nclass LogScanner(ABC):\n    LOG_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"debug\", \"info\", \"warning\", \"error\", \"exception\", \"critical\"})\n    ERROR_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"error\", \"exception\", \"critical\"})\n    LOGGER_SUFFIX: ClassVar[str] = \"logger\"\n    SKIPPED_PARTS: ClassVar[FrozenSet[str]] = frozenset({\"models\", \"tests\"})\n    DATA_HOLDER_BASES: ClassVar[FrozenSet[str]] = frozenset({\"NamedTuple\", \"TypedDict\", \"Protocol\", \"Enum\", \"StrEnum\", \"IntEnum\", \"BaseModel\", \"RootModel\", \"Exception\", \"BaseException\"})\n    def __init__(self, root: Path) -> None   # stores self.root\n    @abstractmethod\n    def breaches(self, under: str = \"\") -> List[str]\n\nShared meaning (the private helpers are free):\n- Scanned files (RaiseLogScanner, SilentFunctionScanner): every *.py under tests.conventions.helpers.source_folders(root), plus tests.conventions.harness.harness_files.HarnessFiles(root).converted(). Every file whose path relative to root has a part in SKIPPED_PARTS or in tests.conventions.helpers.SKIPPED_FOLDERS is left out. This leaves out erp_models (backend/models/...), the devops models/ package and the harness models/ packages.\n- A log call is an ast.Call whose func is an ast.Attribute with attr in the requested method set, and whose ast.unparse(func.value) ends with LOGGER_SUFFIX: logger.info(...), self.logger.error(...).\n- A data-holder class is one decorated @dataclass, @dataclass(...) or @dataclasses.dataclass; or one with a base (an ast.Name id or an ast.Attribute attr, a subscript read by its value) that is in DATA_HOLDER_BASES or whose name ends in \"Error\" or \"Exception\"; or one whose own name starts with \"SE\".\n- A decorator's name is an ast.Name id, an ast.Attribute attr, or the func of an ast.Call read the same way.\n- breaches(under): one text \"<posix path relative to root>:<line> <qualified name>: <reason>\" per breach, sorted, only for files whose relative posix path starts with under (\"\" means every file). The qualified name is \"Class.method\" (nested classes joined by dots) or \"function\". <line> is the line of the def, and for the raise rule the line of the raise.\n\nModule tests/conventions/logs/endpoint_logs/endpoint_log_scanner.py:\n\nclass EndpointLogScanner(LogScanner):\n    ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"get\", \"post\", \"put\", \"patch\", \"delete\", \"head\", \"options\", \"api_route\", \"websocket\"})\n    REGISTER_METHOD: ClassVar[str] = \"add_api_route\"\n    def breaches(self, under: str = \"\") -> List[str]\n\n- Files: every *.py under <service>/src/<pkg>/api/ of each service of tests.conventions.helpers.service_folders(root) (a folder backend/<name>/ holding a Dockerfile).\n- An endpoint is either (a) a module-level function decorated @<name>.<one of ROUTE_METHODS>(...), or (b) a method of a class of such a file that is named as self.<method> in the second positional argument, or in the endpoint= keyword, of a call <x>.add_api_route(...) inside that class.\n- Breach: an endpoint whose body holds no log call with the method \"info\" anywhere. Reason: \"the endpoint logs nothing at INFO\".\n\nModule tests/conventions/logs/raise_logs/raise_log_scanner.py:\n\nclass RaiseLogScanner(LogScanner):\n    UNSUPPORTED_HELPER: ClassVar[str] = \"_unsupported\"\n    EXEMPT_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({\"abstractmethod\"})\n    def breaches(self, under: str = \"\") -> List[str]\n\n- Breach: a raise statement (a bare raise included) inside a function or method of a scanned file, when no earlier statement of the statement list that holds the raise is an expression statement whose value is a log call with a method of ERROR_METHODS. That statement list is a function body, an if/else, a for/while/else, a with, a try body, an except handler, an else, a finally or a match case body. Reason: \"the raise has no ERROR log before it\".\n- Left out: raise self._unsupported(...) (the helper logs at ERROR and returns the error, the D578 shape of T1.44); the raises of a function decorated with a name in EXEMPT_DECORATORS; every method of a data-holder class.\n\nModule tests/conventions/logs/silent_functions/silent_function_scanner.py:\n\nclass SilentFunctionScanner(LogScanner):\n    PER_EVENT_MARK: ClassVar[str] = \"Runs for every event\"\n    EXEMPT_NAMES: ClassVar[FrozenSet[str]] = frozenset({\"__init__\"})\n    EXEMPT_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({\"abstractmethod\", \"overload\"})\n    def breaches(self, under: str = \"\") -> List[str]\n\n- Breach: a function or method (def or async def, at module level or in a class at any depth) of a scanned file whose body, its leading docstring left out, holds more than one top-level statement and holds no log call of LOG_METHODS anywhere in it. Reason: \"the function of <n> statements logs nothing\", where <n> is that count.\n- Left out: a function named in EXEMPT_NAMES; a function decorated with a name in EXEMPT_DECORATORS; every method of a data-holder class; a function whose docstring contains PER_EVENT_MARK. That last one is code that runs for every event, with its outcome logged one level up, marked by a Notes: bullet \"- Runs for every event: <where its outcome is logged>.\"\n\nRepository tests: test_endpoint_logs.py, test_raise_logs.py and test_silent_functions.py each assert <Scanner>(ROOT).breaches() == [], with ROOT from tests.conventions.helpers.",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Tests of the raise-log rule: an ERROR log before each raise",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/conventions/logs/raise_logs/test_raise_log_scanner.py",
      "tests/conventions/logs/raise_logs/test_raise_logs.py",
      "tests/conventions/logs/raise_logs/helpers.py"
    ],
    "brief": "Ticket T1.45 (docs/tickets/T1.45/TICKET.md), acceptance criterion 2. Rule from D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md: \"ERROR just before each raise\", \"Tests of tests/conventions/ enforce ... the ERROR before a raise\") and AGENT.md#logging and #exceptions (\"Outside models, log at ERROR just before raising\"). Also docs/technical/architecture/service-and-repository-layers.md, for the _unsupported shape that is left out. Write the tests first, against the pinned interface (RaiseLogScanner and its LogScanner base); the scanner does not exist yet. Follow the shape of tests/conventions/endpoints/test_endpoint_scanner.py: no __init__.py, no docstrings, one Test<Subject> class per file, test names written as sentences, and fixture helpers in helpers.py (tests.conventions.logs.raise_logs.helpers).\n\n1) test_raise_log_scanner.py, class TestRaiseLogScanner: build tmp_path trees with a package backend/shared/<lib>/src/<pkg>/<x>.py, and a harness file .claude/scripts/erp_harness/<sub>/<x>.py with a pyproject.toml whose per-file ignores are empty. Cover these cases: a raise with no log before it is reported; self.logger.error(...) then raise passes; logger.exception(...) and self.logger.critical(...) also pass; a warning or info log before the raise is reported; an error log after the raise, or in another block (outside the if that holds the raise), is reported; a log in an except handler before raise ... from error passes; a bare raise with no log is reported; raise self._unsupported(\"create\") is left out; a raise in an @abstractmethod is left out; a raise in a method of a @dataclass, a NamedTuple, a class whose base ends in Error or Exception, or a class named SE... is left out; files under a models/ part, under backend/models/ or under a tests/ part are left out; the harness file is scanned; the breach text is exactly \"<rel path>:<line of the raise> <qualified name>: the raise has no ERROR log before it\"; the output is sorted; under= filters by prefix; a file that does not parse is skipped. Use parametrize for cases of one behaviour.\n\n2) test_raise_logs.py, class TestRaiseLogs: test_every_raise_of_the_repository_has_an_error_log_before_it asserts RaiseLogScanner(ROOT).breaches() == []. It fails until wave 3; that is expected.\n\nProve that the files load: `uv run --all-packages pytest --collect-only -q <your files>`. The only expected error is the import of the scanner module, which does not exist yet.\n\nInterface (the tests and the code meet on it): New folder tests/conventions/logs/ (tests folders hold no __init__.py; tests/conventions/loggers/ is at 4 of 5 files, so nothing is added there). Standard library only (ast, abc, pathlib, typing). One class per file. Each scanner reads a repository tree and returns its breaches. Nothing is raised, and a file that cannot be read or parsed is skipped.\n\nModule tests/conventions/logs/log_scanner.py:\n\nclass LogScanner(ABC):\n    LOG_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"debug\", \"info\", \"warning\", \"error\", \"exception\", \"critical\"})\n    ERROR_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"error\", \"exception\", \"critical\"})\n    LOGGER_SUFFIX: ClassVar[str] = \"logger\"\n    SKIPPED_PARTS: ClassVar[FrozenSet[str]] = frozenset({\"models\", \"tests\"})\n    DATA_HOLDER_BASES: ClassVar[FrozenSet[str]] = frozenset({\"NamedTuple\", \"TypedDict\", \"Protocol\", \"Enum\", \"StrEnum\", \"IntEnum\", \"BaseModel\", \"RootModel\", \"Exception\", \"BaseException\"})\n    def __init__(self, root: Path) -> None   # stores self.root\n    @abstractmethod\n    def breaches(self, under: str = \"\") -> List[str]\n\nShared meaning (the private helpers are free):\n- Scanned files (RaiseLogScanner, SilentFunctionScanner): every *.py under tests.conventions.helpers.source_folders(root), plus tests.conventions.harness.harness_files.HarnessFiles(root).converted(). Every file whose path relative to root has a part in SKIPPED_PARTS or in tests.conventions.helpers.SKIPPED_FOLDERS is left out. This leaves out erp_models (backend/models/...), the devops models/ package and the harness models/ packages.\n- A log call is an ast.Call whose func is an ast.Attribute with attr in the requested method set, and whose ast.unparse(func.value) ends with LOGGER_SUFFIX: logger.info(...), self.logger.error(...).\n- A data-holder class is one decorated @dataclass, @dataclass(...) or @dataclasses.dataclass; or one with a base (an ast.Name id or an ast.Attribute attr, a subscript read by its value) that is in DATA_HOLDER_BASES or whose name ends in \"Error\" or \"Exception\"; or one whose own name starts with \"SE\".\n- A decorator's name is an ast.Name id, an ast.Attribute attr, or the func of an ast.Call read the same way.\n- breaches(under): one text \"<posix path relative to root>:<line> <qualified name>: <reason>\" per breach, sorted, only for files whose relative posix path starts with under (\"\" means every file). The qualified name is \"Class.method\" (nested classes joined by dots) or \"function\". <line> is the line of the def, and for the raise rule the line of the raise.\n\nModule tests/conventions/logs/endpoint_logs/endpoint_log_scanner.py:\n\nclass EndpointLogScanner(LogScanner):\n    ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"get\", \"post\", \"put\", \"patch\", \"delete\", \"head\", \"options\", \"api_route\", \"websocket\"})\n    REGISTER_METHOD: ClassVar[str] = \"add_api_route\"\n    def breaches(self, under: str = \"\") -> List[str]\n\n- Files: every *.py under <service>/src/<pkg>/api/ of each service of tests.conventions.helpers.service_folders(root) (a folder backend/<name>/ holding a Dockerfile).\n- An endpoint is either (a) a module-level function decorated @<name>.<one of ROUTE_METHODS>(...), or (b) a method of a class of such a file that is named as self.<method> in the second positional argument, or in the endpoint= keyword, of a call <x>.add_api_route(...) inside that class.\n- Breach: an endpoint whose body holds no log call with the method \"info\" anywhere. Reason: \"the endpoint logs nothing at INFO\".\n\nModule tests/conventions/logs/raise_logs/raise_log_scanner.py:\n\nclass RaiseLogScanner(LogScanner):\n    UNSUPPORTED_HELPER: ClassVar[str] = \"_unsupported\"\n    EXEMPT_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({\"abstractmethod\"})\n    def breaches(self, under: str = \"\") -> List[str]\n\n- Breach: a raise statement (a bare raise included) inside a function or method of a scanned file, when no earlier statement of the statement list that holds the raise is an expression statement whose value is a log call with a method of ERROR_METHODS. That statement list is a function body, an if/else, a for/while/else, a with, a try body, an except handler, an else, a finally or a match case body. Reason: \"the raise has no ERROR log before it\".\n- Left out: raise self._unsupported(...) (the helper logs at ERROR and returns the error, the D578 shape of T1.44); the raises of a function decorated with a name in EXEMPT_DECORATORS; every method of a data-holder class.\n\nModule tests/conventions/logs/silent_functions/silent_function_scanner.py:\n\nclass SilentFunctionScanner(LogScanner):\n    PER_EVENT_MARK: ClassVar[str] = \"Runs for every event\"\n    EXEMPT_NAMES: ClassVar[FrozenSet[str]] = frozenset({\"__init__\"})\n    EXEMPT_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({\"abstractmethod\", \"overload\"})\n    def breaches(self, under: str = \"\") -> List[str]\n\n- Breach: a function or method (def or async def, at module level or in a class at any depth) of a scanned file whose body, its leading docstring left out, holds more than one top-level statement and holds no log call of LOG_METHODS anywhere in it. Reason: \"the function of <n> statements logs nothing\", where <n> is that count.\n- Left out: a function named in EXEMPT_NAMES; a function decorated with a name in EXEMPT_DECORATORS; every method of a data-holder class; a function whose docstring contains PER_EVENT_MARK. That last one is code that runs for every event, with its outcome logged one level up, marked by a Notes: bullet \"- Runs for every event: <where its outcome is logged>.\"\n\nRepository tests: test_endpoint_logs.py, test_raise_logs.py and test_silent_functions.py each assert <Scanner>(ROOT).breaches() == [], with ROOT from tests.conventions.helpers.",
    "done_when": "`uv run ruff check tests/conventions/logs/raise_logs` and `uv run ruff format --check` on the files pass; `uv run --all-packages pytest --collect-only -q tests/conventions/logs/raise_logs` fails only because tests.conventions.logs.raise_logs.raise_log_scanner (or tests.conventions.logs.log_scanner) does not exist yet.",
    "interface": "New folder tests/conventions/logs/ (tests folders hold no __init__.py; tests/conventions/loggers/ is at 4 of 5 files, so nothing is added there). Standard library only (ast, abc, pathlib, typing). One class per file. Each scanner reads a repository tree and returns its breaches. Nothing is raised, and a file that cannot be read or parsed is skipped.\n\nModule tests/conventions/logs/log_scanner.py:\n\nclass LogScanner(ABC):\n    LOG_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"debug\", \"info\", \"warning\", \"error\", \"exception\", \"critical\"})\n    ERROR_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"error\", \"exception\", \"critical\"})\n    LOGGER_SUFFIX: ClassVar[str] = \"logger\"\n    SKIPPED_PARTS: ClassVar[FrozenSet[str]] = frozenset({\"models\", \"tests\"})\n    DATA_HOLDER_BASES: ClassVar[FrozenSet[str]] = frozenset({\"NamedTuple\", \"TypedDict\", \"Protocol\", \"Enum\", \"StrEnum\", \"IntEnum\", \"BaseModel\", \"RootModel\", \"Exception\", \"BaseException\"})\n    def __init__(self, root: Path) -> None   # stores self.root\n    @abstractmethod\n    def breaches(self, under: str = \"\") -> List[str]\n\nShared meaning (the private helpers are free):\n- Scanned files (RaiseLogScanner, SilentFunctionScanner): every *.py under tests.conventions.helpers.source_folders(root), plus tests.conventions.harness.harness_files.HarnessFiles(root).converted(). Every file whose path relative to root has a part in SKIPPED_PARTS or in tests.conventions.helpers.SKIPPED_FOLDERS is left out. This leaves out erp_models (backend/models/...), the devops models/ package and the harness models/ packages.\n- A log call is an ast.Call whose func is an ast.Attribute with attr in the requested method set, and whose ast.unparse(func.value) ends with LOGGER_SUFFIX: logger.info(...), self.logger.error(...).\n- A data-holder class is one decorated @dataclass, @dataclass(...) or @dataclasses.dataclass; or one with a base (an ast.Name id or an ast.Attribute attr, a subscript read by its value) that is in DATA_HOLDER_BASES or whose name ends in \"Error\" or \"Exception\"; or one whose own name starts with \"SE\".\n- A decorator's name is an ast.Name id, an ast.Attribute attr, or the func of an ast.Call read the same way.\n- breaches(under): one text \"<posix path relative to root>:<line> <qualified name>: <reason>\" per breach, sorted, only for files whose relative posix path starts with under (\"\" means every file). The qualified name is \"Class.method\" (nested classes joined by dots) or \"function\". <line> is the line of the def, and for the raise rule the line of the raise.\n\nModule tests/conventions/logs/endpoint_logs/endpoint_log_scanner.py:\n\nclass EndpointLogScanner(LogScanner):\n    ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"get\", \"post\", \"put\", \"patch\", \"delete\", \"head\", \"options\", \"api_route\", \"websocket\"})\n    REGISTER_METHOD: ClassVar[str] = \"add_api_route\"\n    def breaches(self, under: str = \"\") -> List[str]\n\n- Files: every *.py under <service>/src/<pkg>/api/ of each service of tests.conventions.helpers.service_folders(root) (a folder backend/<name>/ holding a Dockerfile).\n- An endpoint is either (a) a module-level function decorated @<name>.<one of ROUTE_METHODS>(...), or (b) a method of a class of such a file that is named as self.<method> in the second positional argument, or in the endpoint= keyword, of a call <x>.add_api_route(...) inside that class.\n- Breach: an endpoint whose body holds no log call with the method \"info\" anywhere. Reason: \"the endpoint logs nothing at INFO\".\n\nModule tests/conventions/logs/raise_logs/raise_log_scanner.py:\n\nclass RaiseLogScanner(LogScanner):\n    UNSUPPORTED_HELPER: ClassVar[str] = \"_unsupported\"\n    EXEMPT_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({\"abstractmethod\"})\n    def breaches(self, under: str = \"\") -> List[str]\n\n- Breach: a raise statement (a bare raise included) inside a function or method of a scanned file, when no earlier statement of the statement list that holds the raise is an expression statement whose value is a log call with a method of ERROR_METHODS. That statement list is a function body, an if/else, a for/while/else, a with, a try body, an except handler, an else, a finally or a match case body. Reason: \"the raise has no ERROR log before it\".\n- Left out: raise self._unsupported(...) (the helper logs at ERROR and returns the error, the D578 shape of T1.44); the raises of a function decorated with a name in EXEMPT_DECORATORS; every method of a data-holder class.\n\nModule tests/conventions/logs/silent_functions/silent_function_scanner.py:\n\nclass SilentFunctionScanner(LogScanner):\n    PER_EVENT_MARK: ClassVar[str] = \"Runs for every event\"\n    EXEMPT_NAMES: ClassVar[FrozenSet[str]] = frozenset({\"__init__\"})\n    EXEMPT_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({\"abstractmethod\", \"overload\"})\n    def breaches(self, under: str = \"\") -> List[str]\n\n- Breach: a function or method (def or async def, at module level or in a class at any depth) of a scanned file whose body, its leading docstring left out, holds more than one top-level statement and holds no log call of LOG_METHODS anywhere in it. Reason: \"the function of <n> statements logs nothing\", where <n> is that count.\n- Left out: a function named in EXEMPT_NAMES; a function decorated with a name in EXEMPT_DECORATORS; every method of a data-holder class; a function whose docstring contains PER_EVENT_MARK. That last one is code that runs for every event, with its outcome logged one level up, marked by a Notes: bullet \"- Runs for every event: <where its outcome is logged>.\"\n\nRepository tests: test_endpoint_logs.py, test_raise_logs.py and test_silent_functions.py each assert <Scanner>(ROOT).breaches() == [], with ROOT from tests.conventions.helpers.",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Tests of the silent-function rule: a function of more than one statement logs",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/conventions/logs/silent_functions/test_silent_function_scanner.py",
      "tests/conventions/logs/silent_functions/test_silent_functions.py",
      "tests/conventions/logs/silent_functions/helpers.py"
    ],
    "brief": "Ticket T1.45 (docs/tickets/T1.45/TICKET.md), acceptance criteria 3 and 5. Rule from D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md: \"refuse a function of more than one statement that logs nothing\"; Pydantic models, one-line getters and predicates, data holders and per-event code stay silent) and AGENT.md#logging. Write the tests first, against the pinned interface (SilentFunctionScanner and its LogScanner base); the scanner does not exist yet. Follow the shape of tests/conventions/endpoints/test_endpoint_scanner.py: no __init__.py, no docstrings, one Test<Subject> class per file, test names written as sentences, and fixture helpers in helpers.py (tests.conventions.logs.silent_functions.helpers).\n\n1) test_silent_function_scanner.py, class TestSilentFunctionScanner: build tmp_path trees with a package backend/shared/<lib>/src/<pkg>/<x>.py, a service backend/<svc>/Dockerfile + src/<pkg>/service/<x>.py, and a harness file .claude/scripts/erp_harness/<sub>/<x>.py (with a pyproject.toml whose per-file ignores are empty). Cover these cases: a two-statement method with no log is reported with \"the function of 2 statements logs nothing\"; the same with self.logger.debug(...) anywhere, even in a nested block, passes; a module-level function and an async method are scanned; a docstring plus one statement passes (the docstring does not count); a one-line getter or @property passes; __init__ with several statements passes; @abstractmethod and @overload pass; methods of a @dataclass, a NamedTuple, a TypedDict, a Protocol, a StrEnum, a BaseModel, a class whose base ends in Error or Exception, or a class named SE... pass; a function whose docstring holds \"Runs for every event\" passes; files under backend/models/, under a models/ part or under a tests/ part are left out (Pydantic models never log, criterion 5); the harness file is scanned; the text is exactly \"<rel path>:<line of def> <Class.method>: the function of <n> statements logs nothing\"; the output is sorted; under= filters by prefix; a file that does not parse is skipped. Use parametrize for cases of one behaviour.\n\n2) test_silent_functions.py, class TestSilentFunctions: test_no_function_of_the_repository_is_silent asserts SilentFunctionScanner(ROOT).breaches() == []. It fails until wave 3; that is expected.\n\nProve that the files load: `uv run --all-packages pytest --collect-only -q <your files>`. The only expected error is the import of the scanner module, which does not exist yet.\n\nInterface (the tests and the code meet on it): New folder tests/conventions/logs/ (tests folders hold no __init__.py; tests/conventions/loggers/ is at 4 of 5 files, so nothing is added there). Standard library only (ast, abc, pathlib, typing). One class per file. Each scanner reads a repository tree and returns its breaches. Nothing is raised, and a file that cannot be read or parsed is skipped.\n\nModule tests/conventions/logs/log_scanner.py:\n\nclass LogScanner(ABC):\n    LOG_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"debug\", \"info\", \"warning\", \"error\", \"exception\", \"critical\"})\n    ERROR_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"error\", \"exception\", \"critical\"})\n    LOGGER_SUFFIX: ClassVar[str] = \"logger\"\n    SKIPPED_PARTS: ClassVar[FrozenSet[str]] = frozenset({\"models\", \"tests\"})\n    DATA_HOLDER_BASES: ClassVar[FrozenSet[str]] = frozenset({\"NamedTuple\", \"TypedDict\", \"Protocol\", \"Enum\", \"StrEnum\", \"IntEnum\", \"BaseModel\", \"RootModel\", \"Exception\", \"BaseException\"})\n    def __init__(self, root: Path) -> None   # stores self.root\n    @abstractmethod\n    def breaches(self, under: str = \"\") -> List[str]\n\nShared meaning (the private helpers are free):\n- Scanned files (RaiseLogScanner, SilentFunctionScanner): every *.py under tests.conventions.helpers.source_folders(root), plus tests.conventions.harness.harness_files.HarnessFiles(root).converted(). Every file whose path relative to root has a part in SKIPPED_PARTS or in tests.conventions.helpers.SKIPPED_FOLDERS is left out. This leaves out erp_models (backend/models/...), the devops models/ package and the harness models/ packages.\n- A log call is an ast.Call whose func is an ast.Attribute with attr in the requested method set, and whose ast.unparse(func.value) ends with LOGGER_SUFFIX: logger.info(...), self.logger.error(...).\n- A data-holder class is one decorated @dataclass, @dataclass(...) or @dataclasses.dataclass; or one with a base (an ast.Name id or an ast.Attribute attr, a subscript read by its value) that is in DATA_HOLDER_BASES or whose name ends in \"Error\" or \"Exception\"; or one whose own name starts with \"SE\".\n- A decorator's name is an ast.Name id, an ast.Attribute attr, or the func of an ast.Call read the same way.\n- breaches(under): one text \"<posix path relative to root>:<line> <qualified name>: <reason>\" per breach, sorted, only for files whose relative posix path starts with under (\"\" means every file). The qualified name is \"Class.method\" (nested classes joined by dots) or \"function\". <line> is the line of the def, and for the raise rule the line of the raise.\n\nModule tests/conventions/logs/endpoint_logs/endpoint_log_scanner.py:\n\nclass EndpointLogScanner(LogScanner):\n    ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"get\", \"post\", \"put\", \"patch\", \"delete\", \"head\", \"options\", \"api_route\", \"websocket\"})\n    REGISTER_METHOD: ClassVar[str] = \"add_api_route\"\n    def breaches(self, under: str = \"\") -> List[str]\n\n- Files: every *.py under <service>/src/<pkg>/api/ of each service of tests.conventions.helpers.service_folders(root) (a folder backend/<name>/ holding a Dockerfile).\n- An endpoint is either (a) a module-level function decorated @<name>.<one of ROUTE_METHODS>(...), or (b) a method of a class of such a file that is named as self.<method> in the second positional argument, or in the endpoint= keyword, of a call <x>.add_api_route(...) inside that class.\n- Breach: an endpoint whose body holds no log call with the method \"info\" anywhere. Reason: \"the endpoint logs nothing at INFO\".\n\nModule tests/conventions/logs/raise_logs/raise_log_scanner.py:\n\nclass RaiseLogScanner(LogScanner):\n    UNSUPPORTED_HELPER: ClassVar[str] = \"_unsupported\"\n    EXEMPT_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({\"abstractmethod\"})\n    def breaches(self, under: str = \"\") -> List[str]\n\n- Breach: a raise statement (a bare raise included) inside a function or method of a scanned file, when no earlier statement of the statement list that holds the raise is an expression statement whose value is a log call with a method of ERROR_METHODS. That statement list is a function body, an if/else, a for/while/else, a with, a try body, an except handler, an else, a finally or a match case body. Reason: \"the raise has no ERROR log before it\".\n- Left out: raise self._unsupported(...) (the helper logs at ERROR and returns the error, the D578 shape of T1.44); the raises of a function decorated with a name in EXEMPT_DECORATORS; every method of a data-holder class.\n\nModule tests/conventions/logs/silent_functions/silent_function_scanner.py:\n\nclass SilentFunctionScanner(LogScanner):\n    PER_EVENT_MARK: ClassVar[str] = \"Runs for every event\"\n    EXEMPT_NAMES: ClassVar[FrozenSet[str]] = frozenset({\"__init__\"})\n    EXEMPT_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({\"abstractmethod\", \"overload\"})\n    def breaches(self, under: str = \"\") -> List[str]\n\n- Breach: a function or method (def or async def, at module level or in a class at any depth) of a scanned file whose body, its leading docstring left out, holds more than one top-level statement and holds no log call of LOG_METHODS anywhere in it. Reason: \"the function of <n> statements logs nothing\", where <n> is that count.\n- Left out: a function named in EXEMPT_NAMES; a function decorated with a name in EXEMPT_DECORATORS; every method of a data-holder class; a function whose docstring contains PER_EVENT_MARK. That last one is code that runs for every event, with its outcome logged one level up, marked by a Notes: bullet \"- Runs for every event: <where its outcome is logged>.\"\n\nRepository tests: test_endpoint_logs.py, test_raise_logs.py and test_silent_functions.py each assert <Scanner>(ROOT).breaches() == [], with ROOT from tests.conventions.helpers.",
    "done_when": "`uv run ruff check tests/conventions/logs/silent_functions` and `uv run ruff format --check` on the files pass; `uv run --all-packages pytest --collect-only -q tests/conventions/logs/silent_functions` fails only because tests.conventions.logs.silent_functions.silent_function_scanner (or tests.conventions.logs.log_scanner) does not exist yet.",
    "interface": "New folder tests/conventions/logs/ (tests folders hold no __init__.py; tests/conventions/loggers/ is at 4 of 5 files, so nothing is added there). Standard library only (ast, abc, pathlib, typing). One class per file. Each scanner reads a repository tree and returns its breaches. Nothing is raised, and a file that cannot be read or parsed is skipped.\n\nModule tests/conventions/logs/log_scanner.py:\n\nclass LogScanner(ABC):\n    LOG_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"debug\", \"info\", \"warning\", \"error\", \"exception\", \"critical\"})\n    ERROR_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"error\", \"exception\", \"critical\"})\n    LOGGER_SUFFIX: ClassVar[str] = \"logger\"\n    SKIPPED_PARTS: ClassVar[FrozenSet[str]] = frozenset({\"models\", \"tests\"})\n    DATA_HOLDER_BASES: ClassVar[FrozenSet[str]] = frozenset({\"NamedTuple\", \"TypedDict\", \"Protocol\", \"Enum\", \"StrEnum\", \"IntEnum\", \"BaseModel\", \"RootModel\", \"Exception\", \"BaseException\"})\n    def __init__(self, root: Path) -> None   # stores self.root\n    @abstractmethod\n    def breaches(self, under: str = \"\") -> List[str]\n\nShared meaning (the private helpers are free):\n- Scanned files (RaiseLogScanner, SilentFunctionScanner): every *.py under tests.conventions.helpers.source_folders(root), plus tests.conventions.harness.harness_files.HarnessFiles(root).converted(). Every file whose path relative to root has a part in SKIPPED_PARTS or in tests.conventions.helpers.SKIPPED_FOLDERS is left out. This leaves out erp_models (backend/models/...), the devops models/ package and the harness models/ packages.\n- A log call is an ast.Call whose func is an ast.Attribute with attr in the requested method set, and whose ast.unparse(func.value) ends with LOGGER_SUFFIX: logger.info(...), self.logger.error(...).\n- A data-holder class is one decorated @dataclass, @dataclass(...) or @dataclasses.dataclass; or one with a base (an ast.Name id or an ast.Attribute attr, a subscript read by its value) that is in DATA_HOLDER_BASES or whose name ends in \"Error\" or \"Exception\"; or one whose own name starts with \"SE\".\n- A decorator's name is an ast.Name id, an ast.Attribute attr, or the func of an ast.Call read the same way.\n- breaches(under): one text \"<posix path relative to root>:<line> <qualified name>: <reason>\" per breach, sorted, only for files whose relative posix path starts with under (\"\" means every file). The qualified name is \"Class.method\" (nested classes joined by dots) or \"function\". <line> is the line of the def, and for the raise rule the line of the raise.\n\nModule tests/conventions/logs/endpoint_logs/endpoint_log_scanner.py:\n\nclass EndpointLogScanner(LogScanner):\n    ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"get\", \"post\", \"put\", \"patch\", \"delete\", \"head\", \"options\", \"api_route\", \"websocket\"})\n    REGISTER_METHOD: ClassVar[str] = \"add_api_route\"\n    def breaches(self, under: str = \"\") -> List[str]\n\n- Files: every *.py under <service>/src/<pkg>/api/ of each service of tests.conventions.helpers.service_folders(root) (a folder backend/<name>/ holding a Dockerfile).\n- An endpoint is either (a) a module-level function decorated @<name>.<one of ROUTE_METHODS>(...), or (b) a method of a class of such a file that is named as self.<method> in the second positional argument, or in the endpoint= keyword, of a call <x>.add_api_route(...) inside that class.\n- Breach: an endpoint whose body holds no log call with the method \"info\" anywhere. Reason: \"the endpoint logs nothing at INFO\".\n\nModule tests/conventions/logs/raise_logs/raise_log_scanner.py:\n\nclass RaiseLogScanner(LogScanner):\n    UNSUPPORTED_HELPER: ClassVar[str] = \"_unsupported\"\n    EXEMPT_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({\"abstractmethod\"})\n    def breaches(self, under: str = \"\") -> List[str]\n\n- Breach: a raise statement (a bare raise included) inside a function or method of a scanned file, when no earlier statement of the statement list that holds the raise is an expression statement whose value is a log call with a method of ERROR_METHODS. That statement list is a function body, an if/else, a for/while/else, a with, a try body, an except handler, an else, a finally or a match case body. Reason: \"the raise has no ERROR log before it\".\n- Left out: raise self._unsupported(...) (the helper logs at ERROR and returns the error, the D578 shape of T1.44); the raises of a function decorated with a name in EXEMPT_DECORATORS; every method of a data-holder class.\n\nModule tests/conventions/logs/silent_functions/silent_function_scanner.py:\n\nclass SilentFunctionScanner(LogScanner):\n    PER_EVENT_MARK: ClassVar[str] = \"Runs for every event\"\n    EXEMPT_NAMES: ClassVar[FrozenSet[str]] = frozenset({\"__init__\"})\n    EXEMPT_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({\"abstractmethod\", \"overload\"})\n    def breaches(self, under: str = \"\") -> List[str]\n\n- Breach: a function or method (def or async def, at module level or in a class at any depth) of a scanned file whose body, its leading docstring left out, holds more than one top-level statement and holds no log call of LOG_METHODS anywhere in it. Reason: \"the function of <n> statements logs nothing\", where <n> is that count.\n- Left out: a function named in EXEMPT_NAMES; a function decorated with a name in EXEMPT_DECORATORS; every method of a data-holder class; a function whose docstring contains PER_EVENT_MARK. That last one is code that runs for every event, with its outcome logged one level up, marked by a Notes: bullet \"- Runs for every event: <where its outcome is logged>.\"\n\nRepository tests: test_endpoint_logs.py, test_raise_logs.py and test_silent_functions.py each assert <Scanner>(ROOT).breaches() == [], with ROOT from tests.conventions.helpers.",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "LogScanner base and the endpoint-log, raise-log and silent-function scanners",
    "agent": "implementer",
    "depends_on": [
      "K01",
      "K02",
      "K03"
    ],
    "files": [
      "tests/conventions/logs/log_scanner.py",
      "tests/conventions/logs/endpoint_logs/endpoint_log_scanner.py",
      "tests/conventions/logs/raise_logs/raise_log_scanner.py",
      "tests/conventions/logs/silent_functions/silent_function_scanner.py"
    ],
    "brief": "Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criteria 1 to 3. Rules from D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, \"Logs everywhere but in the Pydantic models\") and AGENT.md#logging; the list of rules is docs/technical/architecture/conventions.md. Implement exactly the pinned interface, with the standard library only (ast), in the shape of the other scanners of tests/conventions/ (tests/conventions/endpoints/endpoint_scanner.py, tests/conventions/loggers/logger_argument_scanner.py). Write a Google docstring on each class and method, list every ClassVar under Attributes:, use the two method banners (private helpers first), and put no code at module level. Reuse tests.conventions.helpers (source_folders, service_folders, SKIPPED_FOLDERS) and tests.conventions.harness.harness_files.HarnessFiles; never import a product package. The three subclasses share their file walking, log-call detection and data-holder detection through LogScanner; each overrides breaches(under). Do not change any product file, and no test written by K01 to K03: the breaches found on the repository are fixed by K05 to K20, so test_endpoint_logs.py, test_raise_logs.py and test_silent_functions.py are expected to fail until then. Report the number of breaches each scanner finds on the repository, by top-level folder (backend/devops/src/erp_devops/<layer>, backend/platform, backend/shared/<lib>, .claude/scripts/erp_harness/<sub>, .github/scripts/erp_ci/<sub>). Also report any breach in a folder that no task of wave 3 owns.\n\nInterface (the tests and the code meet on it): New folder tests/conventions/logs/ (tests folders hold no __init__.py; tests/conventions/loggers/ is at 4 of 5 files, so nothing is added there). Standard library only (ast, abc, pathlib, typing). One class per file. Each scanner reads a repository tree and returns its breaches. Nothing is raised, and a file that cannot be read or parsed is skipped.\n\nModule tests/conventions/logs/log_scanner.py:\n\nclass LogScanner(ABC):\n    LOG_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"debug\", \"info\", \"warning\", \"error\", \"exception\", \"critical\"})\n    ERROR_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"error\", \"exception\", \"critical\"})\n    LOGGER_SUFFIX: ClassVar[str] = \"logger\"\n    SKIPPED_PARTS: ClassVar[FrozenSet[str]] = frozenset({\"models\", \"tests\"})\n    DATA_HOLDER_BASES: ClassVar[FrozenSet[str]] = frozenset({\"NamedTuple\", \"TypedDict\", \"Protocol\", \"Enum\", \"StrEnum\", \"IntEnum\", \"BaseModel\", \"RootModel\", \"Exception\", \"BaseException\"})\n    def __init__(self, root: Path) -> None   # stores self.root\n    @abstractmethod\n    def breaches(self, under: str = \"\") -> List[str]\n\nShared meaning (the private helpers are free):\n- Scanned files (RaiseLogScanner, SilentFunctionScanner): every *.py under tests.conventions.helpers.source_folders(root), plus tests.conventions.harness.harness_files.HarnessFiles(root).converted(). Every file whose path relative to root has a part in SKIPPED_PARTS or in tests.conventions.helpers.SKIPPED_FOLDERS is left out. This leaves out erp_models (backend/models/...), the devops models/ package and the harness models/ packages.\n- A log call is an ast.Call whose func is an ast.Attribute with attr in the requested method set, and whose ast.unparse(func.value) ends with LOGGER_SUFFIX: logger.info(...), self.logger.error(...).\n- A data-holder class is one decorated @dataclass, @dataclass(...) or @dataclasses.dataclass; or one with a base (an ast.Name id or an ast.Attribute attr, a subscript read by its value) that is in DATA_HOLDER_BASES or whose name ends in \"Error\" or \"Exception\"; or one whose own name starts with \"SE\".\n- A decorator's name is an ast.Name id, an ast.Attribute attr, or the func of an ast.Call read the same way.\n- breaches(under): one text \"<posix path relative to root>:<line> <qualified name>: <reason>\" per breach, sorted, only for files whose relative posix path starts with under (\"\" means every file). The qualified name is \"Class.method\" (nested classes joined by dots) or \"function\". <line> is the line of the def, and for the raise rule the line of the raise.\n\nModule tests/conventions/logs/endpoint_logs/endpoint_log_scanner.py:\n\nclass EndpointLogScanner(LogScanner):\n    ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"get\", \"post\", \"put\", \"patch\", \"delete\", \"head\", \"options\", \"api_route\", \"websocket\"})\n    REGISTER_METHOD: ClassVar[str] = \"add_api_route\"\n    def breaches(self, under: str = \"\") -> List[str]\n\n- Files: every *.py under <service>/src/<pkg>/api/ of each service of tests.conventions.helpers.service_folders(root) (a folder backend/<name>/ holding a Dockerfile).\n- An endpoint is either (a) a module-level function decorated @<name>.<one of ROUTE_METHODS>(...), or (b) a method of a class of such a file that is named as self.<method> in the second positional argument, or in the endpoint= keyword, of a call <x>.add_api_route(...) inside that class.\n- Breach: an endpoint whose body holds no log call with the method \"info\" anywhere. Reason: \"the endpoint logs nothing at INFO\".\n\nModule tests/conventions/logs/raise_logs/raise_log_scanner.py:\n\nclass RaiseLogScanner(LogScanner):\n    UNSUPPORTED_HELPER: ClassVar[str] = \"_unsupported\"\n    EXEMPT_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({\"abstractmethod\"})\n    def breaches(self, under: str = \"\") -> List[str]\n\n- Breach: a raise statement (a bare raise included) inside a function or method of a scanned file, when no earlier statement of the statement list that holds the raise is an expression statement whose value is a log call with a method of ERROR_METHODS. That statement list is a function body, an if/else, a for/while/else, a with, a try body, an except handler, an else, a finally or a match case body. Reason: \"the raise has no ERROR log before it\".\n- Left out: raise self._unsupported(...) (the helper logs at ERROR and returns the error, the D578 shape of T1.44); the raises of a function decorated with a name in EXEMPT_DECORATORS; every method of a data-holder class.\n\nModule tests/conventions/logs/silent_functions/silent_function_scanner.py:\n\nclass SilentFunctionScanner(LogScanner):\n    PER_EVENT_MARK: ClassVar[str] = \"Runs for every event\"\n    EXEMPT_NAMES: ClassVar[FrozenSet[str]] = frozenset({\"__init__\"})\n    EXEMPT_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({\"abstractmethod\", \"overload\"})\n    def breaches(self, under: str = \"\") -> List[str]\n\n- Breach: a function or method (def or async def, at module level or in a class at any depth) of a scanned file whose body, its leading docstring left out, holds more than one top-level statement and holds no log call of LOG_METHODS anywhere in it. Reason: \"the function of <n> statements logs nothing\", where <n> is that count.\n- Left out: a function named in EXEMPT_NAMES; a function decorated with a name in EXEMPT_DECORATORS; every method of a data-holder class; a function whose docstring contains PER_EVENT_MARK. That last one is code that runs for every event, with its outcome logged one level up, marked by a Notes: bullet \"- Runs for every event: <where its outcome is logged>.\"\n\nRepository tests: test_endpoint_logs.py, test_raise_logs.py and test_silent_functions.py each assert <Scanner>(ROOT).breaches() == [], with ROOT from tests.conventions.helpers.",
    "done_when": "`uv run pytest tests/conventions/logs/endpoint_logs/test_endpoint_log_scanner.py tests/conventions/logs/raise_logs/test_raise_log_scanner.py tests/conventions/logs/silent_functions/test_silent_function_scanner.py -n 2` passes; `uv run ruff check tests/conventions/logs` passes; `uv run pytest tests/conventions/test_structure.py -n 2` passes (folder limit, one class per file).",
    "interface": "New folder tests/conventions/logs/ (tests folders hold no __init__.py; tests/conventions/loggers/ is at 4 of 5 files, so nothing is added there). Standard library only (ast, abc, pathlib, typing). One class per file. Each scanner reads a repository tree and returns its breaches. Nothing is raised, and a file that cannot be read or parsed is skipped.\n\nModule tests/conventions/logs/log_scanner.py:\n\nclass LogScanner(ABC):\n    LOG_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"debug\", \"info\", \"warning\", \"error\", \"exception\", \"critical\"})\n    ERROR_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"error\", \"exception\", \"critical\"})\n    LOGGER_SUFFIX: ClassVar[str] = \"logger\"\n    SKIPPED_PARTS: ClassVar[FrozenSet[str]] = frozenset({\"models\", \"tests\"})\n    DATA_HOLDER_BASES: ClassVar[FrozenSet[str]] = frozenset({\"NamedTuple\", \"TypedDict\", \"Protocol\", \"Enum\", \"StrEnum\", \"IntEnum\", \"BaseModel\", \"RootModel\", \"Exception\", \"BaseException\"})\n    def __init__(self, root: Path) -> None   # stores self.root\n    @abstractmethod\n    def breaches(self, under: str = \"\") -> List[str]\n\nShared meaning (the private helpers are free):\n- Scanned files (RaiseLogScanner, SilentFunctionScanner): every *.py under tests.conventions.helpers.source_folders(root), plus tests.conventions.harness.harness_files.HarnessFiles(root).converted(). Every file whose path relative to root has a part in SKIPPED_PARTS or in tests.conventions.helpers.SKIPPED_FOLDERS is left out. This leaves out erp_models (backend/models/...), the devops models/ package and the harness models/ packages.\n- A log call is an ast.Call whose func is an ast.Attribute with attr in the requested method set, and whose ast.unparse(func.value) ends with LOGGER_SUFFIX: logger.info(...), self.logger.error(...).\n- A data-holder class is one decorated @dataclass, @dataclass(...) or @dataclasses.dataclass; or one with a base (an ast.Name id or an ast.Attribute attr, a subscript read by its value) that is in DATA_HOLDER_BASES or whose name ends in \"Error\" or \"Exception\"; or one whose own name starts with \"SE\".\n- A decorator's name is an ast.Name id, an ast.Attribute attr, or the func of an ast.Call read the same way.\n- breaches(under): one text \"<posix path relative to root>:<line> <qualified name>: <reason>\" per breach, sorted, only for files whose relative posix path starts with under (\"\" means every file). The qualified name is \"Class.method\" (nested classes joined by dots) or \"function\". <line> is the line of the def, and for the raise rule the line of the raise.\n\nModule tests/conventions/logs/endpoint_logs/endpoint_log_scanner.py:\n\nclass EndpointLogScanner(LogScanner):\n    ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"get\", \"post\", \"put\", \"patch\", \"delete\", \"head\", \"options\", \"api_route\", \"websocket\"})\n    REGISTER_METHOD: ClassVar[str] = \"add_api_route\"\n    def breaches(self, under: str = \"\") -> List[str]\n\n- Files: every *.py under <service>/src/<pkg>/api/ of each service of tests.conventions.helpers.service_folders(root) (a folder backend/<name>/ holding a Dockerfile).\n- An endpoint is either (a) a module-level function decorated @<name>.<one of ROUTE_METHODS>(...), or (b) a method of a class of such a file that is named as self.<method> in the second positional argument, or in the endpoint= keyword, of a call <x>.add_api_route(...) inside that class.\n- Breach: an endpoint whose body holds no log call with the method \"info\" anywhere. Reason: \"the endpoint logs nothing at INFO\".\n\nModule tests/conventions/logs/raise_logs/raise_log_scanner.py:\n\nclass RaiseLogScanner(LogScanner):\n    UNSUPPORTED_HELPER: ClassVar[str] = \"_unsupported\"\n    EXEMPT_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({\"abstractmethod\"})\n    def breaches(self, under: str = \"\") -> List[str]\n\n- Breach: a raise statement (a bare raise included) inside a function or method of a scanned file, when no earlier statement of the statement list that holds the raise is an expression statement whose value is a log call with a method of ERROR_METHODS. That statement list is a function body, an if/else, a for/while/else, a with, a try body, an except handler, an else, a finally or a match case body. Reason: \"the raise has no ERROR log before it\".\n- Left out: raise self._unsupported(...) (the helper logs at ERROR and returns the error, the D578 shape of T1.44); the raises of a function decorated with a name in EXEMPT_DECORATORS; every method of a data-holder class.\n\nModule tests/conventions/logs/silent_functions/silent_function_scanner.py:\n\nclass SilentFunctionScanner(LogScanner):\n    PER_EVENT_MARK: ClassVar[str] = \"Runs for every event\"\n    EXEMPT_NAMES: ClassVar[FrozenSet[str]] = frozenset({\"__init__\"})\n    EXEMPT_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({\"abstractmethod\", \"overload\"})\n    def breaches(self, under: str = \"\") -> List[str]\n\n- Breach: a function or method (def or async def, at module level or in a class at any depth) of a scanned file whose body, its leading docstring left out, holds more than one top-level statement and holds no log call of LOG_METHODS anywhere in it. Reason: \"the function of <n> statements logs nothing\", where <n> is that count.\n- Left out: a function named in EXEMPT_NAMES; a function decorated with a name in EXEMPT_DECORATORS; every method of a data-holder class; a function whose docstring contains PER_EVENT_MARK. That last one is code that runs for every event, with its outcome logged one level up, marked by a Notes: bullet \"- Runs for every event: <where its outcome is logged>.\"\n\nRepository tests: test_endpoint_logs.py, test_raise_logs.py and test_silent_functions.py each assert <Scanner>(ROOT).breaches() == [], with ROOT from tests.conventions.helpers.",
    "wave": 2
  },
  {
    "id": "K05",
    "title": "devops api: every endpoint logs at INFO, every function logs, an ERROR before each raise",
    "agent": "implementer",
    "depends_on": [
      "K04"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/"
    ],
    "brief": "Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criteria 1, 2 and 4. Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, \"Logs everywhere but in the Pydantic models\") and AGENT.md#logging, #exceptions and #messages (use the exception-and-log-messages skill) to the folder you own, backend/devops/src/erp_devops/api/. Every endpoint logs at INFO, at least once, what it did, so that each request can be traced: the module-level endpoints of api/v1/ through their `logger: Annotated[Logger, Depends(get_logger)]` parameter (add it where it is missing; get_logger is in api/dependencies.py), and the methods that the ResourceRouter classes register with add_api_route through self.logger. Every other function or method of more than one statement logs: DEBUG for decisions, INFO for what it did, WARNING for a degraded result it recovers from, and ERROR just before each raise. Classes log through self.logger: a class that logs takes `logger: Optional[Logger] = None` as its last __init__ parameter and sets `self.logger = logger if logger else getLogger(__name__)`, or passes it last to super().__init__. Use lazy %-arguments, never an f-string, and never log a secret or a typed value (log type(error).__name__ when an error may quote one). Only what D576 exempts stays silent: one-line getters and predicates, data holders, and code that runs for every event. Mark that last kind with a Notes: bullet \"- Runs for every event: <where its outcome is logged>.\" and log its outcome one level up. Find the work with the scanners of K04: run the done_when log check and fix each line it prints. Keep docstrings complete (an Args: entry for a new parameter; endpoint docstrings keep their \\f line). Change no behaviour, no response, no test, and no file outside your folder; report anything that blocks you as blocked_by. Format only the files you edited.",
    "done_when": "`uv run python -c \"import sys; from tests.conventions.helpers import ROOT; from tests.conventions.logs.endpoint_logs.endpoint_log_scanner import EndpointLogScanner as E; from tests.conventions.logs.raise_logs.raise_log_scanner import RaiseLogScanner as R; from tests.conventions.logs.silent_functions.silent_function_scanner import SilentFunctionScanner as S; found = [b for c in (E, R, S) for f in sys.argv[1:] for b in c(ROOT).breaches(f)]; print('\\n'.join(found)); sys.exit(1 if found else 0)\" backend/devops/src/erp_devops/api/` prints nothing and exits 0; `uv run ruff check backend/devops/src/erp_devops/api` passes; `uv run mypy backend/devops/src` passes; `uv run --package devops pytest backend/devops/tests/api -n 2` passes.",
    "interface": "",
    "wave": 3
  },
  {
    "id": "K06",
    "title": "devops service, first half: every function logs, an ERROR before each raise",
    "agent": "implementer",
    "depends_on": [
      "K04"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/assemblies/",
      "backend/devops/src/erp_devops/service/audit/",
      "backend/devops/src/erp_devops/service/budget/",
      "backend/devops/src/erp_devops/service/configuration/",
      "backend/devops/src/erp_devops/service/copy/",
      "backend/devops/src/erp_devops/service/copy_read/",
      "backend/devops/src/erp_devops/service/cost/",
      "backend/devops/src/erp_devops/service/devops_agent_rights/",
      "backend/devops/src/erp_devops/service/devops_agent_run/",
      "backend/devops/src/erp_devops/service/devops_config/",
      "backend/devops/src/erp_devops/service/evaluation_set_builder/",
      "backend/devops/src/erp_devops/service/factories/",
      "backend/devops/src/erp_devops/service/health/",
      "backend/devops/src/erp_devops/service/health_data_guard/"
    ],
    "brief": "Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criteria 2 and 4. Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, \"Logs everywhere but in the Pydantic models\"), AGENT.md#logging, #exceptions and #messages (use the exception-and-log-messages skill), and docs/technical/architecture/service-and-repository-layers.md (services take their logger last and log the unsupported operation at ERROR) to the folders you own: the service/ sub-folders listed in files. Every function or method of more than one statement logs: DEBUG for decisions, INFO for what it did, WARNING for a degraded result it recovers from, and ERROR just before each raise. Classes log through self.logger: a class that logs takes `logger: Optional[Logger] = None` as its last __init__ parameter and sets `self.logger = logger if logger else getLogger(__name__)`, or passes it last to super().__init__. Use lazy %-arguments, never an f-string, and never log a secret or a typed value (log type(error).__name__ when an error may quote one). Only what D576 exempts stays silent: one-line getters and predicates, data holders, and code that runs for every event. Mark that last kind with a Notes: bullet \"- Runs for every event: <where its outcome is logged>.\" and log its outcome one level up. Find the work with the scanners of K04: run the done_when log check and fix each line it prints. Keep docstrings complete (an Args: entry for a new logger parameter). Change no behaviour, no return value, no test, and no file outside your folders; report anything that blocks you as blocked_by. Format only the files you edited.",
    "done_when": "`uv run python -c \"import sys; from tests.conventions.helpers import ROOT; from tests.conventions.logs.endpoint_logs.endpoint_log_scanner import EndpointLogScanner as E; from tests.conventions.logs.raise_logs.raise_log_scanner import RaiseLogScanner as R; from tests.conventions.logs.silent_functions.silent_function_scanner import SilentFunctionScanner as S; found = [b for c in (E, R, S) for f in sys.argv[1:] for b in c(ROOT).breaches(f)]; print('\\n'.join(found)); sys.exit(1 if found else 0)\" backend/devops/src/erp_devops/service/assemblies/ backend/devops/src/erp_devops/service/audit/ backend/devops/src/erp_devops/service/budget/ backend/devops/src/erp_devops/service/configuration/ backend/devops/src/erp_devops/service/copy/ backend/devops/src/erp_devops/service/copy_read/ backend/devops/src/erp_devops/service/cost/ backend/devops/src/erp_devops/service/devops_agent_rights/ backend/devops/src/erp_devops/service/devops_agent_run/ backend/devops/src/erp_devops/service/devops_config/ backend/devops/src/erp_devops/service/evaluation_set_builder/ backend/devops/src/erp_devops/service/factories/ backend/devops/src/erp_devops/service/health/ backend/devops/src/erp_devops/service/health_data_guard/` prints nothing and exits 0; `uv run ruff check backend/devops/src/erp_devops/service` passes; `uv run mypy backend/devops/src` passes; `uv run --package devops pytest backend/devops/tests/service -n 2` passes.",
    "interface": "",
    "wave": 3
  },
  {
    "id": "K07",
    "title": "devops service, second half: every function logs, an ERROR before each raise",
    "agent": "implementer",
    "depends_on": [
      "K04"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/intake/",
      "backend/devops/src/erp_devops/service/jobs/",
      "backend/devops/src/erp_devops/service/kpi_calculator/",
      "backend/devops/src/erp_devops/service/log/",
      "backend/devops/src/erp_devops/service/masker/",
      "backend/devops/src/erp_devops/service/quality/",
      "backend/devops/src/erp_devops/service/read/",
      "backend/devops/src/erp_devops/service/request/",
      "backend/devops/src/erp_devops/service/run_admission/",
      "backend/devops/src/erp_devops/service/screenshot/",
      "backend/devops/src/erp_devops/service/ticket_draft/",
      "backend/devops/src/erp_devops/service/triage/",
      "backend/devops/src/erp_devops/service/user_feature/",
      "backend/devops/src/erp_devops/service/user_ticket/"
    ],
    "brief": "Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criteria 2 and 4. Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, \"Logs everywhere but in the Pydantic models\"), AGENT.md#logging, #exceptions and #messages (use the exception-and-log-messages skill), and docs/technical/architecture/service-and-repository-layers.md (services take their logger last and log the unsupported operation at ERROR) to the folders you own: the service/ sub-folders listed in files. Every function or method of more than one statement logs: DEBUG for decisions, INFO for what it did, WARNING for a degraded result it recovers from, and ERROR just before each raise. Classes log through self.logger: a class that logs takes `logger: Optional[Logger] = None` as its last __init__ parameter and sets `self.logger = logger if logger else getLogger(__name__)`, or passes it last to super().__init__. Use lazy %-arguments, never an f-string, and never log a secret or a typed value (log type(error).__name__ when an error may quote one). The masker and the health-data guard handle personal data, so never log the values they mask. Only what D576 exempts stays silent: one-line getters and predicates, data holders, and code that runs for every event. Mark that last kind with a Notes: bullet \"- Runs for every event: <where its outcome is logged>.\" and log its outcome one level up. Find the work with the scanners of K04: run the done_when log check and fix each line it prints. Keep docstrings complete. Change no behaviour, no return value, no test, and no file outside your folders; report anything that blocks you as blocked_by. Format only the files you edited.",
    "done_when": "`uv run python -c \"import sys; from tests.conventions.helpers import ROOT; from tests.conventions.logs.endpoint_logs.endpoint_log_scanner import EndpointLogScanner as E; from tests.conventions.logs.raise_logs.raise_log_scanner import RaiseLogScanner as R; from tests.conventions.logs.silent_functions.silent_function_scanner import SilentFunctionScanner as S; found = [b for c in (E, R, S) for f in sys.argv[1:] for b in c(ROOT).breaches(f)]; print('\\n'.join(found)); sys.exit(1 if found else 0)\" backend/devops/src/erp_devops/service/intake/ backend/devops/src/erp_devops/service/jobs/ backend/devops/src/erp_devops/service/kpi_calculator/ backend/devops/src/erp_devops/service/log/ backend/devops/src/erp_devops/service/masker/ backend/devops/src/erp_devops/service/quality/ backend/devops/src/erp_devops/service/read/ backend/devops/src/erp_devops/service/request/ backend/devops/src/erp_devops/service/run_admission/ backend/devops/src/erp_devops/service/screenshot/ backend/devops/src/erp_devops/service/ticket_draft/ backend/devops/src/erp_devops/service/triage/ backend/devops/src/erp_devops/service/user_feature/ backend/devops/src/erp_devops/service/user_ticket/` prints nothing and exits 0; `uv run ruff check backend/devops/src/erp_devops/service` passes; `uv run mypy backend/devops/src` passes; `uv run --package devops pytest backend/devops/tests/service -n 2` passes.",
    "interface": "",
    "wave": 3
  },
  {
    "id": "K08",
    "title": "devops storage: every function logs, an ERROR before each raise",
    "agent": "implementer",
    "depends_on": [
      "K04"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/"
    ],
    "brief": "Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criteria 2 and 4. Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, \"Logs everywhere but in the Pydantic models\"), AGENT.md#logging, #exceptions and #messages (use the exception-and-log-messages skill), and docs/technical/architecture/service-and-repository-layers.md (repositories take their logger last and log the unsupported operation at ERROR) to backend/devops/src/erp_devops/storage/. Every function or method of more than one statement logs: DEBUG for decisions, INFO for what it did, WARNING for a degraded result it recovers from, and ERROR just before each raise. Classes log through self.logger: a class that logs takes `logger: Optional[Logger] = None` as its last __init__ parameter and sets `self.logger = logger if logger else getLogger(__name__)`, or passes it last to super().__init__. Use lazy %-arguments, never an f-string, and never log a secret or a typed value: the secret store and the GitHub token code must never log a token. Log type(error).__name__ when an error may quote one. Only what D576 exempts stays silent: one-line getters and predicates, data holders, and code that runs for every event (for example a per-line JSON-lines parse). Mark that last kind with a Notes: bullet \"- Runs for every event: <where its outcome is logged>.\" and log its outcome one level up. Find the work with the scanners of K04: run the done_when log check and fix each line it prints. Keep docstrings complete. Change no behaviour, no return value, no test, and no file outside your folder; report anything that blocks you as blocked_by. Format only the files you edited.",
    "done_when": "`uv run python -c \"import sys; from tests.conventions.helpers import ROOT; from tests.conventions.logs.endpoint_logs.endpoint_log_scanner import EndpointLogScanner as E; from tests.conventions.logs.raise_logs.raise_log_scanner import RaiseLogScanner as R; from tests.conventions.logs.silent_functions.silent_function_scanner import SilentFunctionScanner as S; found = [b for c in (E, R, S) for f in sys.argv[1:] for b in c(ROOT).breaches(f)]; print('\\n'.join(found)); sys.exit(1 if found else 0)\" backend/devops/src/erp_devops/storage/` prints nothing and exits 0; `uv run ruff check backend/devops/src/erp_devops/storage` passes; `uv run mypy backend/devops/src` passes; `uv run --package devops pytest backend/devops/tests/storage -n 2` passes.",
    "interface": "",
    "wave": 3
  },
  {
    "id": "K09",
    "title": "devops entities and lifecycle: every function logs, an ERROR before each raise",
    "agent": "implementer",
    "depends_on": [
      "K04"
    ],
    "files": [
      "backend/devops/src/erp_devops/entities/",
      "backend/devops/src/erp_devops/lifecycle/"
    ],
    "brief": "Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criteria 2 and 4. Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, \"Logs everywhere but in the Pydantic models\"), AGENT.md#logging, #exceptions and #messages (use the exception-and-log-messages skill), and docs/technical/architecture/service-and-repository-layers.md (the bases' _unsupported helper logs at ERROR and returns the error) to backend/devops/src/erp_devops/entities/ and backend/devops/src/erp_devops/lifecycle/. The devops copy of the entities and lifecycle bases is deliberate (D578, D388): keep it, and only add the logs. Every function or method of more than one statement logs: DEBUG for decisions, INFO for what it did, WARNING for a degraded result it recovers from, and ERROR just before each raise. Classes log through self.logger, the logger last in __init__ as AGENT.md#logging says. Use lazy %-arguments, never an f-string, and no secret or typed value. Abstract methods stay as they are. Only what D576 exempts stays silent: one-line getters and predicates, data holders, and code that runs for every event. Mark that last kind with a Notes: bullet \"- Runs for every event: <where its outcome is logged>.\" Find the work with the scanners of K04: run the done_when log check and fix each line it prints. Keep docstrings complete. Change no behaviour, no test, and no file outside your folders; report anything that blocks you as blocked_by. Format only the files you edited.",
    "done_when": "`uv run python -c \"import sys; from tests.conventions.helpers import ROOT; from tests.conventions.logs.endpoint_logs.endpoint_log_scanner import EndpointLogScanner as E; from tests.conventions.logs.raise_logs.raise_log_scanner import RaiseLogScanner as R; from tests.conventions.logs.silent_functions.silent_function_scanner import SilentFunctionScanner as S; found = [b for c in (E, R, S) for f in sys.argv[1:] for b in c(ROOT).breaches(f)]; print('\\n'.join(found)); sys.exit(1 if found else 0)\" backend/devops/src/erp_devops/entities/ backend/devops/src/erp_devops/lifecycle/` prints nothing and exits 0; `uv run ruff check backend/devops/src/erp_devops/entities backend/devops/src/erp_devops/lifecycle` passes; `uv run mypy backend/devops/src` passes; `uv run --package devops pytest backend/devops/tests/entities -n 2` and `uv run --package devops pytest backend/devops/tests/lifecycle -n 2` pass (for each folder that exists).",
    "interface": "",
    "wave": 3
  },
  {
    "id": "K10",
    "title": "platform service, config and context libraries: endpoints at INFO, every function logs, an ERROR before each raise",
    "agent": "implementer",
    "depends_on": [
      "K04"
    ],
    "files": [
      "backend/platform/src/erp_platform/",
      "backend/shared/config/src/",
      "backend/shared/context/src/"
    ],
    "brief": "Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criteria 1, 2 and 4. Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, \"Logs everywhere but in the Pydantic models\"), AGENT.md#logging, #exceptions and #messages (use the exception-and-log-messages skill), and docs/technical/architecture/service-and-repository-layers.md to backend/platform/src/erp_platform/, backend/shared/config/src/ and backend/shared/context/src/. Every endpoint of erp_platform/api/v1/ (health among them) logs at INFO what it did: add `logger: Annotated[Logger, Depends(get_logger)]` through api/dependencies.py where there is none. Write a get_logger provider in that file if it lacks one, as the devops service's does. Every other function or method of more than one statement logs: DEBUG for decisions, INFO for what it did, WARNING for a degraded result it recovers from, and ERROR just before each raise. Classes log through self.logger, the logger last in __init__ (`logger: Optional[Logger] = None`, `self.logger = logger if logger else getLogger(__name__)`). Use lazy %-arguments, never an f-string, and never log a secret or a typed value: the configuration loader must never log a secret or a *_key value. Only what D576 exempts stays silent: one-line getters and predicates, data holders, and code that runs for every event. Mark that last kind with a Notes: bullet \"- Runs for every event: <where its outcome is logged>.\" Find the work with the scanners of K04: run the done_when log check and fix each line it prints. Keep docstrings complete; endpoint docstrings keep their \\f line. Change no behaviour, no response, no test, and no file outside your folders; report anything that blocks you as blocked_by. Format only the files you edited.",
    "done_when": "`uv run python -c \"import sys; from tests.conventions.helpers import ROOT; from tests.conventions.logs.endpoint_logs.endpoint_log_scanner import EndpointLogScanner as E; from tests.conventions.logs.raise_logs.raise_log_scanner import RaiseLogScanner as R; from tests.conventions.logs.silent_functions.silent_function_scanner import SilentFunctionScanner as S; found = [b for c in (E, R, S) for f in sys.argv[1:] for b in c(ROOT).breaches(f)]; print('\\n'.join(found)); sys.exit(1 if found else 0)\" backend/platform/src/ backend/shared/config/src/ backend/shared/context/src/` prints nothing and exits 0; `uv run ruff check backend/platform/src backend/shared/config/src backend/shared/context/src` passes; `uv run mypy backend/platform/src backend/shared/config/src backend/shared/context/src` passes; `uv run --all-packages pytest backend/platform/tests -n 2`, `uv run --all-packages pytest backend/shared/config/tests -n 2` and `uv run --all-packages pytest backend/shared/context/tests -n 2` pass.",
    "interface": "",
    "wave": 3
  },
  {
    "id": "K11",
    "title": "entities, lifecycle, logging and metering libraries: every function logs, an ERROR before each raise",
    "agent": "implementer",
    "depends_on": [
      "K04"
    ],
    "files": [
      "backend/shared/entities/src/",
      "backend/shared/lifecycle/src/",
      "backend/shared/logging/src/",
      "backend/shared/metering/src/"
    ],
    "brief": "Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criteria 2 and 4. Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, \"Logs everywhere but in the Pydantic models\"), AGENT.md#logging, #exceptions and #messages (use the exception-and-log-messages skill), and docs/technical/architecture/service-and-repository-layers.md (erp_entities' BaseService and BaseRepository; _unsupported logs at ERROR and returns the error) to backend/shared/entities/src/, backend/shared/lifecycle/src/, backend/shared/logging/src/ and backend/shared/metering/src/. Every function or method of more than one statement logs: DEBUG for decisions, INFO for what it did, WARNING for a degraded result it recovers from, and ERROR just before each raise. Classes log through self.logger, the logger last in __init__ (`logger: Optional[Logger] = None`, `self.logger = logger if logger else getLogger(__name__)`, or passed last to super().__init__). Use lazy %-arguments, never an f-string, and no secret or typed value. In erp_logging, never log from inside a handler or a formatter's per-record code: that would recurse. That code runs for every event, so mark it with a Notes: bullet \"- Runs for every event: <where its outcome is logged>.\" and keep it silent. Log the configuration's outcome once, after it is applied. Abstract methods stay as they are. Only what D576 exempts stays silent: one-line getters and predicates, data holders, and per-event code. Find the work with the scanners of K04: run the done_when log check and fix each line it prints. Keep docstrings complete. Change no behaviour, no test, and no file outside your folders; report anything that blocks you as blocked_by. Format only the files you edited.",
    "done_when": "`uv run python -c \"import sys; from tests.conventions.helpers import ROOT; from tests.conventions.logs.endpoint_logs.endpoint_log_scanner import EndpointLogScanner as E; from tests.conventions.logs.raise_logs.raise_log_scanner import RaiseLogScanner as R; from tests.conventions.logs.silent_functions.silent_function_scanner import SilentFunctionScanner as S; found = [b for c in (E, R, S) for f in sys.argv[1:] for b in c(ROOT).breaches(f)]; print('\\n'.join(found)); sys.exit(1 if found else 0)\" backend/shared/entities/src/ backend/shared/lifecycle/src/ backend/shared/logging/src/ backend/shared/metering/src/` prints nothing and exits 0; `uv run ruff check` and `uv run mypy` pass on those four src folders; `uv run --all-packages pytest backend/shared/<lib>/tests -n 2` passes for entities, lifecycle, logging and metering, one folder at a time.",
    "interface": "",
    "wave": 3
  },
  {
    "id": "K12",
    "title": "outbox, testing and country-rules libraries: every function logs, an ERROR before each raise",
    "agent": "implementer",
    "depends_on": [
      "K04"
    ],
    "files": [
      "backend/shared/outbox/src/",
      "backend/shared/testing/src/",
      "backend/shared/country-rules/src/"
    ],
    "brief": "Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criteria 2 and 4. Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, \"Logs everywhere but in the Pydantic models\"), AGENT.md#logging, #exceptions and #messages (use the exception-and-log-messages skill), and docs/technical/architecture/service-and-repository-layers.md to backend/shared/outbox/src/, backend/shared/testing/src/ and backend/shared/country-rules/src/. Every function or method of more than one statement logs: DEBUG for decisions, INFO for what it did, WARNING for a degraded result it recovers from, and ERROR just before each raise. Classes log through self.logger, the logger last in __init__ (`logger: Optional[Logger] = None`, `self.logger = logger if logger else getLogger(__name__)`, or passed last to super().__init__). Use lazy %-arguments, never an f-string, and no secret or typed value. The outbox relay's per-event code (one event read, encoded or published) runs for every event: mark it with a Notes: bullet \"- Runs for every event: <where its outcome is logged>.\" and log each batch's outcome one level up. Only what D576 exempts stays silent: one-line getters and predicates, data holders, and per-event code. Find the work with the scanners of K04: run the done_when log check and fix each line it prints. Keep docstrings complete. Change no behaviour, no test, and no file outside your folders; report anything that blocks you as blocked_by. Format only the files you edited.",
    "done_when": "`uv run python -c \"import sys; from tests.conventions.helpers import ROOT; from tests.conventions.logs.endpoint_logs.endpoint_log_scanner import EndpointLogScanner as E; from tests.conventions.logs.raise_logs.raise_log_scanner import RaiseLogScanner as R; from tests.conventions.logs.silent_functions.silent_function_scanner import SilentFunctionScanner as S; found = [b for c in (E, R, S) for f in sys.argv[1:] for b in c(ROOT).breaches(f)]; print('\\n'.join(found)); sys.exit(1 if found else 0)\" backend/shared/outbox/src/ backend/shared/testing/src/ backend/shared/country-rules/src/` prints nothing and exits 0; `uv run ruff check` and `uv run mypy` pass on those three src folders; `uv run --all-packages pytest backend/shared/<lib>/tests -n 2` passes for outbox, testing and country-rules, one folder at a time.",
    "interface": "",
    "wave": 3
  },
  {
    "id": "K13",
    "title": "Harness erp_harness/tickets: every function logs, an ERROR before each raise, stdout unchanged",
    "agent": "implementer",
    "depends_on": [
      "K04"
    ],
    "files": [
      ".claude/scripts/erp_harness/tickets/"
    ],
    "brief": "Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criteria 2, 4 and 6. Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, \"Logs everywhere but in the Pydantic models\"), AGENT.md#logging, #exceptions, #messages (use the exception-and-log-messages skill) and AGENT.md#harness-code (TKT-33, docs/harness/rules/tkt-33.md) to .claude/scripts/erp_harness/tickets/. Its models/ packages are data holders and stay silent. Every function or method of more than one statement logs: DEBUG for decisions, INFO for what it did, WARNING for a degraded result it recovers from, and ERROR just before each raise. Classes log through self.logger: a class that logs takes `logger: Optional[Logger] = None` last in __init__ and sets `self.logger = logger if logger else getLogger(__name__)`, or passes it last to super().__init__. Use the standard library's logging only, with lazy %-arguments, never an f-string, and no secret or typed value. **The harness keeps its stdout** (criterion 6): never print a log, never add a handler, never call basicConfig. Commands log through HarnessCommand.main, which sends logs to stderr at ERP_HARNESS_LOG_LEVEL (WARNING by default). A refusal that a command prints itself is logged at INFO. Keep WARNING and ERROR for real degradations and failures, so that the default stderr of a successful run stays as it was. Only what D576 exempts stays silent: one-line getters and predicates, data holders, and code that runs for every event. Mark that last kind with a Notes: bullet \"- Runs for every event: <where its outcome is logged>.\" Find the work with the scanners of K04: run the done_when log check and fix each line it prints. Keep every docstring complete (an Args: entry for a new logger parameter). Change no behaviour, no printed output and no test; the tests of tests/harness/ must pass unchanged. Change no file outside your folder; report anything that blocks you as blocked_by. Format only the files you edited.",
    "done_when": "`uv run python -c \"import sys; from tests.conventions.helpers import ROOT; from tests.conventions.logs.endpoint_logs.endpoint_log_scanner import EndpointLogScanner as E; from tests.conventions.logs.raise_logs.raise_log_scanner import RaiseLogScanner as R; from tests.conventions.logs.silent_functions.silent_function_scanner import SilentFunctionScanner as S; found = [b for c in (E, R, S) for f in sys.argv[1:] for b in c(ROOT).breaches(f)]; print('\\n'.join(found)); sys.exit(1 if found else 0)\" .claude/scripts/erp_harness/tickets/` prints nothing and exits 0; `uv run ruff check .claude/scripts/erp_harness/tickets` passes; `uv run pytest tests/conventions/harness tests/conventions/docstrings -n 2` passes; the folders of tests/harness/ that test erp_harness.tickets pass unchanged, run one folder at a time with `uv run pytest tests/harness/<folder> -n 2`.",
    "interface": "",
    "wave": 3
  },
  {
    "id": "K14",
    "title": "Harness erp_harness/reports: every function logs, an ERROR before each raise, stdout unchanged",
    "agent": "implementer",
    "depends_on": [
      "K04"
    ],
    "files": [
      ".claude/scripts/erp_harness/reports/"
    ],
    "brief": "Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criteria 2, 4 and 6. Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, \"Logs everywhere but in the Pydantic models\"), AGENT.md#logging, #exceptions, #messages (use the exception-and-log-messages skill) and AGENT.md#harness-code (TKT-33, docs/harness/rules/tkt-33.md) to .claude/scripts/erp_harness/reports/. Its models/ packages are data holders and stay silent. Every function or method of more than one statement logs: DEBUG for decisions, INFO for what it did, WARNING for a degraded result it recovers from, and ERROR just before each raise. Classes log through self.logger, the logger last in __init__ (`logger: Optional[Logger] = None`, `self.logger = logger if logger else getLogger(__name__)`, or passed last to super().__init__). Use standard-library logging, lazy %-arguments, never an f-string, and no secret or typed value. **The harness keeps its stdout** (criterion 6). The progress reports, the status line and the gantt pages print what tests and the Monitor tool parse: never print a log, never add a handler, never call basicConfig. Logs reach stderr only through HarnessCommand.main at ERP_HARNESS_LOG_LEVEL (WARNING by default). Keep WARNING and ERROR for real degradations and failures. Per-transcript-line and per-event parsing runs for every event: mark it with a Notes: bullet \"- Runs for every event: <where its outcome is logged>.\" and log the outcome one level up. Only what D576 exempts stays silent: one-line getters and predicates, data holders, and per-event code. Find the work with the scanners of K04: run the done_when log check and fix each line it prints. Keep every docstring complete. Change no behaviour, no printed output and no test; report anything that blocks you as blocked_by. Format only the files you edited.",
    "done_when": "`uv run python -c \"import sys; from tests.conventions.helpers import ROOT; from tests.conventions.logs.endpoint_logs.endpoint_log_scanner import EndpointLogScanner as E; from tests.conventions.logs.raise_logs.raise_log_scanner import RaiseLogScanner as R; from tests.conventions.logs.silent_functions.silent_function_scanner import SilentFunctionScanner as S; found = [b for c in (E, R, S) for f in sys.argv[1:] for b in c(ROOT).breaches(f)]; print('\\n'.join(found)); sys.exit(1 if found else 0)\" .claude/scripts/erp_harness/reports/` prints nothing and exits 0; `uv run ruff check .claude/scripts/erp_harness/reports` passes; `uv run pytest tests/conventions/harness tests/conventions/docstrings -n 2` passes; the folders of tests/harness/ that test erp_harness.reports pass unchanged, run one folder at a time.",
    "interface": "",
    "wave": 3
  },
  {
    "id": "K15",
    "title": "Harness erp_harness/plans, specs and markdown: every function logs, an ERROR before each raise, stdout unchanged",
    "agent": "implementer",
    "depends_on": [
      "K04"
    ],
    "files": [
      ".claude/scripts/erp_harness/plans/",
      ".claude/scripts/erp_harness/specs/",
      ".claude/scripts/erp_harness/markdown/"
    ],
    "brief": "Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criteria 2, 4 and 6. Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, \"Logs everywhere but in the Pydantic models\"), AGENT.md#logging, #exceptions, #messages (use the exception-and-log-messages skill) and AGENT.md#harness-code (TKT-33, docs/harness/rules/tkt-33.md) to .claude/scripts/erp_harness/plans/, specs/ and markdown/. Their models/ packages are data holders and stay silent. Every function or method of more than one statement logs: DEBUG for decisions, INFO for what it did, WARNING for a degraded result it recovers from, and ERROR just before each raise. Classes log through self.logger, the logger last in __init__ (`logger: Optional[Logger] = None`, `self.logger = logger if logger else getLogger(__name__)`, or passed last to super().__init__). Use standard-library logging, lazy %-arguments, never an f-string, and no secret or typed value. **The harness keeps its stdout** (criterion 6). check_plan, plan.py and the spec checks print what workflows parse: never print a log, never add a handler, never call basicConfig. Logs reach stderr only through HarnessCommand.main at ERP_HARNESS_LOG_LEVEL (WARNING by default). Keep WARNING and ERROR for real degradations and failures. Per-line markdown parsing runs for every event: mark it with a Notes: bullet \"- Runs for every event: <where its outcome is logged>.\" and log the outcome one level up. Only what D576 exempts stays silent: one-line getters and predicates, data holders, and per-event code. Find the work with the scanners of K04: run the done_when log check and fix each line it prints. Keep every docstring complete. Change no behaviour, no printed output and no test; report anything that blocks you as blocked_by. Format only the files you edited.",
    "done_when": "`uv run python -c \"import sys; from tests.conventions.helpers import ROOT; from tests.conventions.logs.endpoint_logs.endpoint_log_scanner import EndpointLogScanner as E; from tests.conventions.logs.raise_logs.raise_log_scanner import RaiseLogScanner as R; from tests.conventions.logs.silent_functions.silent_function_scanner import SilentFunctionScanner as S; found = [b for c in (E, R, S) for f in sys.argv[1:] for b in c(ROOT).breaches(f)]; print('\\n'.join(found)); sys.exit(1 if found else 0)\" .claude/scripts/erp_harness/plans/ .claude/scripts/erp_harness/specs/ .claude/scripts/erp_harness/markdown/` prints nothing and exits 0; `uv run ruff check` passes on the three folders; `uv run pytest tests/conventions/harness tests/conventions/docstrings -n 2` passes; the folders of tests/harness/ that test these packages pass unchanged, run one folder at a time.",
    "interface": "",
    "wave": 3
  },
  {
    "id": "K16",
    "title": "Harness erp_harness/team, repair and contracts: every function logs, an ERROR before each raise, stdout unchanged",
    "agent": "implementer",
    "depends_on": [
      "K04"
    ],
    "files": [
      ".claude/scripts/erp_harness/team/",
      ".claude/scripts/erp_harness/repair/",
      ".claude/scripts/erp_harness/contracts/"
    ],
    "brief": "Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criteria 2, 4 and 6. Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, \"Logs everywhere but in the Pydantic models\"), AGENT.md#logging, #exceptions, #messages (use the exception-and-log-messages skill) and AGENT.md#harness-code (TKT-33, docs/harness/rules/tkt-33.md) to .claude/scripts/erp_harness/team/, repair/ and contracts/. Their models/ packages are data holders and stay silent. Every function or method of more than one statement logs: DEBUG for decisions, INFO for what it did, WARNING for a degraded result it recovers from, and ERROR just before each raise. Classes log through self.logger, the logger last in __init__ (`logger: Optional[Logger] = None`, `self.logger = logger if logger else getLogger(__name__)`, or passed last to super().__init__). Use standard-library logging, lazy %-arguments, never an f-string, and no secret or typed value: never log a token or credential that git or gh may handle. **The harness keeps its stdout** (criterion 6): never print a log, never add a handler, never call basicConfig. Logs reach stderr only through HarnessCommand.main at ERP_HARNESS_LOG_LEVEL (WARNING by default). Keep WARNING and ERROR for real degradations and failures. Only what D576 exempts stays silent: one-line getters and predicates, data holders, and code that runs for every event. Mark that last kind with a Notes: bullet \"- Runs for every event: <where its outcome is logged>.\" Find the work with the scanners of K04: run the done_when log check and fix each line it prints. Keep every docstring complete. Change no behaviour, no printed output and no test; report anything that blocks you as blocked_by. Format only the files you edited.",
    "done_when": "`uv run python -c \"import sys; from tests.conventions.helpers import ROOT; from tests.conventions.logs.endpoint_logs.endpoint_log_scanner import EndpointLogScanner as E; from tests.conventions.logs.raise_logs.raise_log_scanner import RaiseLogScanner as R; from tests.conventions.logs.silent_functions.silent_function_scanner import SilentFunctionScanner as S; found = [b for c in (E, R, S) for f in sys.argv[1:] for b in c(ROOT).breaches(f)]; print('\\n'.join(found)); sys.exit(1 if found else 0)\" .claude/scripts/erp_harness/team/ .claude/scripts/erp_harness/repair/ .claude/scripts/erp_harness/contracts/` prints nothing and exits 0; `uv run ruff check` passes on the three folders; `uv run pytest tests/conventions/harness tests/conventions/docstrings -n 2` passes; the folders of tests/harness/ that test these packages pass unchanged, run one folder at a time.",
    "interface": "",
    "wave": 3
  },
  {
    "id": "K17",
    "title": "Harness erp_harness/checks, verification and hooks: every function logs, an ERROR before each raise, stdout unchanged",
    "agent": "implementer",
    "depends_on": [
      "K04"
    ],
    "files": [
      ".claude/scripts/erp_harness/checks/",
      ".claude/scripts/erp_harness/verification/",
      ".claude/scripts/erp_harness/hooks/"
    ],
    "brief": "Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criteria 2, 4 and 6. Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, \"Logs everywhere but in the Pydantic models\"), AGENT.md#logging, #exceptions, #messages (use the exception-and-log-messages skill) and AGENT.md#harness-code (TKT-33, docs/harness/rules/tkt-33.md) to .claude/scripts/erp_harness/checks/, verification/ and hooks/. Their models/ packages are data holders and stay silent. Every function or method of more than one statement logs: DEBUG for decisions, INFO for what it did, WARNING for a degraded result it recovers from, and ERROR just before each raise. Classes log through self.logger, the logger last in __init__ (`logger: Optional[Logger] = None`, `self.logger = logger if logger else getLogger(__name__)`, or passed last to super().__init__). Use standard-library logging, lazy %-arguments, never an f-string, and no secret or typed value. **The harness keeps its stdout, and the hooks keep their messages** (criterion 6). Claude Code reads a hook's stdout and stderr, so never print a log, never add a handler and never call basicConfig. A refusal that a hook or a command prints itself is logged at INFO, so that it does not reach stderr at the default WARNING level of ERP_HARNESS_LOG_LEVEL. Keep WARNING and ERROR for real failures. Only what D576 exempts stays silent: one-line getters and predicates, data holders, and code that runs for every event. Mark that last kind with a Notes: bullet \"- Runs for every event: <where its outcome is logged>.\" Find the work with the scanners of K04: run the done_when log check and fix each line it prints. Keep every docstring complete. Change no behaviour, no printed output and no test; report anything that blocks you as blocked_by. Format only the files you edited.",
    "done_when": "`uv run python -c \"import sys; from tests.conventions.helpers import ROOT; from tests.conventions.logs.endpoint_logs.endpoint_log_scanner import EndpointLogScanner as E; from tests.conventions.logs.raise_logs.raise_log_scanner import RaiseLogScanner as R; from tests.conventions.logs.silent_functions.silent_function_scanner import SilentFunctionScanner as S; found = [b for c in (E, R, S) for f in sys.argv[1:] for b in c(ROOT).breaches(f)]; print('\\n'.join(found)); sys.exit(1 if found else 0)\" .claude/scripts/erp_harness/checks/ .claude/scripts/erp_harness/verification/ .claude/scripts/erp_harness/hooks/` prints nothing and exits 0; `uv run ruff check` passes on the three folders; `uv run pytest tests/conventions/harness tests/conventions/docstrings -n 2` passes; the folders of tests/harness/ that test these packages (check_touched, format_edited, guard_* and checks among them) pass unchanged, run one folder at a time.",
    "interface": "",
    "wave": 3
  },
  {
    "id": "K18",
    "title": "Harness erp_harness/docs, github, layout and commands: every function logs, an ERROR before each raise, stdout unchanged",
    "agent": "implementer",
    "depends_on": [
      "K04"
    ],
    "files": [
      ".claude/scripts/erp_harness/docs/",
      ".claude/scripts/erp_harness/github/",
      ".claude/scripts/erp_harness/layout/",
      ".claude/scripts/erp_harness/commands/"
    ],
    "brief": "Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criteria 2, 4 and 6. Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, \"Logs everywhere but in the Pydantic models\"), AGENT.md#logging, #exceptions, #messages (use the exception-and-log-messages skill) and AGENT.md#harness-code (TKT-33, docs/harness/rules/tkt-33.md) to .claude/scripts/erp_harness/docs/, github/, layout/ and commands/. Their models/ packages are data holders and stay silent. commands/harness_command.py holds HarnessCommand.main, which routes the logs to stderr at ERP_HARNESS_LOG_LEVEL (WARNING by default). Keep that routing exactly, and keep the configuration of logging there and nowhere else. Every function or method of more than one statement logs: DEBUG for decisions, INFO for what it did, WARNING for a degraded result it recovers from, and ERROR just before each raise. Classes log through self.logger, the logger last in __init__ (`logger: Optional[Logger] = None`, `self.logger = logger if logger else getLogger(__name__)`, or passed last to super().__init__). Use standard-library logging, lazy %-arguments, never an f-string, and no secret or typed value: never log a GitHub token. **The harness keeps its stdout** (criterion 6): never print a log, never add another handler. Keep WARNING and ERROR for real failures. Only what D576 exempts stays silent: one-line getters and predicates, data holders, and code that runs for every event. Mark that last kind with a Notes: bullet \"- Runs for every event: <where its outcome is logged>.\" Find the work with the scanners of K04: run the done_when log check and fix each line it prints. Keep every docstring complete. Change no behaviour, no printed output and no test; report anything that blocks you as blocked_by. Format only the files you edited.",
    "done_when": "`uv run python -c \"import sys; from tests.conventions.helpers import ROOT; from tests.conventions.logs.endpoint_logs.endpoint_log_scanner import EndpointLogScanner as E; from tests.conventions.logs.raise_logs.raise_log_scanner import RaiseLogScanner as R; from tests.conventions.logs.silent_functions.silent_function_scanner import SilentFunctionScanner as S; found = [b for c in (E, R, S) for f in sys.argv[1:] for b in c(ROOT).breaches(f)]; print('\\n'.join(found)); sys.exit(1 if found else 0)\" .claude/scripts/erp_harness/docs/ .claude/scripts/erp_harness/github/ .claude/scripts/erp_harness/layout/ .claude/scripts/erp_harness/commands/` prints nothing and exits 0; `uv run ruff check` passes on the four folders; `uv run pytest tests/conventions/harness tests/conventions/docstrings -n 2` passes; the folders of tests/harness/ that test these packages (docs, layout, github among them) pass unchanged, run one folder at a time.",
    "interface": "",
    "wave": 3
  },
  {
    "id": "K19",
    "title": "CI erp_ci agents, api, changes, commands, contracts, feature_study, github: every function logs, an ERROR before each raise",
    "agent": "implementer",
    "depends_on": [
      "K04"
    ],
    "files": [
      ".github/scripts/erp_ci/agents/",
      ".github/scripts/erp_ci/api/",
      ".github/scripts/erp_ci/changes/",
      ".github/scripts/erp_ci/commands/",
      ".github/scripts/erp_ci/contracts/",
      ".github/scripts/erp_ci/feature_study/",
      ".github/scripts/erp_ci/github/"
    ],
    "brief": "Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criteria 2, 4 and 6. Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, \"Logs everywhere but in the Pydantic models\"), AGENT.md#logging, #exceptions, #messages (use the exception-and-log-messages skill) and AGENT.md#harness-code (TKT-33, docs/harness/rules/tkt-33.md) to the erp_ci folders listed in files. Their models/ packages are data holders and stay silent. Every function or method of more than one statement logs: DEBUG for decisions, INFO for what it did, WARNING for a degraded result it recovers from, and ERROR just before each raise. Classes log through self.logger, the logger last in __init__ (`logger: Optional[Logger] = None`, `self.logger = logger if logger else getLogger(__name__)`, or passed last to super().__init__). Use standard-library logging, lazy %-arguments, never an f-string, and no secret or typed value: never log a GitHub token or an API key. **The CI scripts keep their stdout**, which workflows parse (criterion 6). Never print a log, never add a handler, never call basicConfig; logs reach stderr through the erp_ci command base the way HarnessCommand.main does. Keep WARNING and ERROR for real failures. Only what D576 exempts stays silent: one-line getters and predicates, data holders, and code that runs for every event. Mark that last kind with a Notes: bullet \"- Runs for every event: <where its outcome is logged>.\" Find the work with the scanners of K04: run the done_when log check and fix each line it prints. Keep every docstring complete. Change no behaviour, no printed output and no test; report anything that blocks you as blocked_by. Format only the files you edited.",
    "done_when": "`uv run python -c \"import sys; from tests.conventions.helpers import ROOT; from tests.conventions.logs.endpoint_logs.endpoint_log_scanner import EndpointLogScanner as E; from tests.conventions.logs.raise_logs.raise_log_scanner import RaiseLogScanner as R; from tests.conventions.logs.silent_functions.silent_function_scanner import SilentFunctionScanner as S; found = [b for c in (E, R, S) for f in sys.argv[1:] for b in c(ROOT).breaches(f)]; print('\\n'.join(found)); sys.exit(1 if found else 0)\" .github/scripts/erp_ci/agents/ .github/scripts/erp_ci/api/ .github/scripts/erp_ci/changes/ .github/scripts/erp_ci/commands/ .github/scripts/erp_ci/contracts/ .github/scripts/erp_ci/feature_study/ .github/scripts/erp_ci/github/` prints nothing and exits 0; `uv run ruff check` passes on those folders; `uv run pytest tests/conventions/harness tests/conventions/docstrings -n 2` passes; the folders of tests/ci/ that test these packages pass unchanged, run one folder at a time.",
    "interface": "",
    "wave": 3
  },
  {
    "id": "K20",
    "title": "CI erp_ci pulls, releases, repository, runs, specs, triage: every function logs, an ERROR before each raise",
    "agent": "implementer",
    "depends_on": [
      "K04"
    ],
    "files": [
      ".github/scripts/erp_ci/pulls/",
      ".github/scripts/erp_ci/releases/",
      ".github/scripts/erp_ci/repository/",
      ".github/scripts/erp_ci/runs/",
      ".github/scripts/erp_ci/specs/",
      ".github/scripts/erp_ci/triage/"
    ],
    "brief": "Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criteria 2, 4 and 6. Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, \"Logs everywhere but in the Pydantic models\"), AGENT.md#logging, #exceptions, #messages (use the exception-and-log-messages skill) and AGENT.md#harness-code (TKT-33, docs/harness/rules/tkt-33.md) to the erp_ci folders listed in files. Their models/ packages are data holders and stay silent. Every function or method of more than one statement logs: DEBUG for decisions, INFO for what it did, WARNING for a degraded result it recovers from, and ERROR just before each raise. Classes log through self.logger, the logger last in __init__ (`logger: Optional[Logger] = None`, `self.logger = logger if logger else getLogger(__name__)`, or passed last to super().__init__). Use standard-library logging, lazy %-arguments, never an f-string, and no secret or typed value: never log a GitHub token. **The CI scripts keep their stdout**, which workflows parse (criterion 6). Never print a log, never add a handler, never call basicConfig. Keep WARNING and ERROR for real failures. Only what D576 exempts stays silent: one-line getters and predicates, data holders, and code that runs for every event. Mark that last kind with a Notes: bullet \"- Runs for every event: <where its outcome is logged>.\" Find the work with the scanners of K04: run the done_when log check and fix each line it prints. Keep every docstring complete. Change no behaviour, no printed output and no test; report anything that blocks you as blocked_by. Format only the files you edited.",
    "done_when": "`uv run python -c \"import sys; from tests.conventions.helpers import ROOT; from tests.conventions.logs.endpoint_logs.endpoint_log_scanner import EndpointLogScanner as E; from tests.conventions.logs.raise_logs.raise_log_scanner import RaiseLogScanner as R; from tests.conventions.logs.silent_functions.silent_function_scanner import SilentFunctionScanner as S; found = [b for c in (E, R, S) for f in sys.argv[1:] for b in c(ROOT).breaches(f)]; print('\\n'.join(found)); sys.exit(1 if found else 0)\" .github/scripts/erp_ci/pulls/ .github/scripts/erp_ci/releases/ .github/scripts/erp_ci/repository/ .github/scripts/erp_ci/runs/ .github/scripts/erp_ci/specs/ .github/scripts/erp_ci/triage/` prints nothing and exits 0; `uv run ruff check` passes on those folders; `uv run pytest tests/conventions/harness tests/conventions/docstrings -n 2` passes; the folders of tests/ci/ that test these packages pass unchanged, run one folder at a time.",
    "interface": "",
    "wave": 3
  },
  {
    "id": "K21",
    "title": "AGENT.md Logging and Rules a test enforces: the three log rules",
    "agent": "doc-writer",
    "depends_on": [
      "K04"
    ],
    "files": [
      "AGENT.md",
      "docs/technical/architecture/conventions.md"
    ],
    "brief": "Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criterion 7. From D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, \"Logs everywhere but in the Pydantic models\") and the scanners of K04 (tests/conventions/logs/), update two files. (1) AGENT.md, section Logging (AGENT.md#logging): state that every endpoint of an api/ layer logs at INFO, at least once, what it did, so that each request can be traced; keep the level table (DEBUG decisions, INFO what was done, WARNING a degraded result recovered from, ERROR just before each raise); state that every other function or method of backend/, plugins/, sdk/ and the harness logs, through the logger its class takes; and list the exempt kinds. The exempt kinds are: the Pydantic models and every models/ package, tests, one-line getters and predicates (a body of one statement, its docstring left out), constructors (__init__), abstract methods, data holders (dataclasses, NamedTuple, TypedDict, Protocol, enums, exceptions), and code that runs for every event, marked by a Notes: bullet \"- Runs for every event: <where its outcome is logged>.\" with its outcome logged one level up. Mention that raise self._unsupported(...) is covered by the helper's ERROR log, and that the harness logs to stderr at ERP_HARNESS_LOG_LEVEL so that its stdout never changes. Keep the file's style: plain British English, no em dash, nothing invented beyond D576 and the scanners. (2) docs/technical/architecture/conventions.md: add three bullets in the list of what tests/conventions/ fails on, each linking ../../../AGENT.md#logging. They are an endpoint of an api/ layer with no INFO log; a raise with no ERROR log before it in its block; and a function of more than one statement that logs nothing, the exempt kinds left out. Do not edit docs/specs/.",
    "done_when": "AGENT.md#logging states the endpoint rule, the level of each kind of log and the exempt kinds; docs/technical/architecture/conventions.md lists the three new tests with links to AGENT.md#logging; `python3 .claude/scripts/docs/readmes.py check` prints nothing new for these files and no link of the two files is broken.",
    "interface": "",
    "wave": 3
  },
  {
    "id": "K22",
    "title": "Design pages: the logs of the service and repository layers and of Operations",
    "agent": "doc-writer",
    "depends_on": [
      "K04"
    ],
    "files": [
      "docs/technical/architecture/service-and-repository-layers.md",
      "docs/technical/operations/operations.md"
    ],
    "brief": "Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criterion 7 (\"the design pages that describe the logs kept consistent\"). From D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, \"Logs everywhere but in the Pydantic models\") and AGENT.md#logging, update two pages. (1) docs/technical/architecture/service-and-repository-layers.md: say that every service and repository method logs (DEBUG decisions, INFO what it did, WARNING a degraded result, ERROR just before a raise); that _unsupported logs at ERROR and returns the error, so that raise self._unsupported(...) needs no log of its own; and that tests/conventions/logs/ checks it, linking docs/technical/architecture/conventions.md. (2) docs/technical/operations/operations.md, section Logs (#logs): say that each request leaves at least one INFO line from its endpoint, that every failure leaves an ERROR line before it is raised, that Pydantic models never log, and that the harness tools log to stderr at ERP_HARNESS_LOG_LEVEL (WARNING by default), so that their stdout is unchanged. Keep each page's existing structure and anchors. Write plain British English with no em dash, and state nothing that D576, AGENT.md or the scanners do not state. Do not edit docs/specs/.",
    "done_when": "Both pages state the log rule consistently with AGENT.md#logging and link the conventions page; their existing anchors (#logs) are kept, and no link of the two pages is broken.",
    "interface": "",
    "wave": 3
  },
  {
    "id": "K23",
    "title": "README and graph of backend/devops after its logs",
    "agent": "doc-writer",
    "depends_on": [
      "K05",
      "K06",
      "K07",
      "K08",
      "K09"
    ],
    "files": [
      "backend/devops/README.md",
      "backend/devops/.graphify/"
    ],
    "brief": "Ticket T1.45 (docs/tickets/T1.45/TICKET.md), TKT-29 (docs/harness/rules/tkt-29.md) and AGENT.md#readmes. The code of backend/devops changed: every endpoint now logs at INFO, every function logs, and an ERROR comes before each raise (D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md). Update backend/devops/README.md with the readme skill (.claude/skills/readme/). Say in How it works or Configuration how the service logs: what each level holds, that each request leaves one INFO line, the coloured console and logs/ from conf/logger.yaml, and that no secret is logged. Redraw its graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/devops`. Leave the container READMEs (backend/README.md) and their .graphify alone: ticket_tree.py integrate redraws them.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/devops` prints nothing.",
    "interface": "",
    "wave": 4
  },
  {
    "id": "K24",
    "title": "READMEs and graphs of backend/platform, shared/config and shared/context after their logs",
    "agent": "doc-writer",
    "depends_on": [
      "K10"
    ],
    "files": [
      "backend/platform/README.md",
      "backend/platform/.graphify/",
      "backend/shared/config/README.md",
      "backend/shared/config/.graphify/",
      "backend/shared/context/README.md",
      "backend/shared/context/.graphify/"
    ],
    "brief": "Ticket T1.45 (docs/tickets/T1.45/TICKET.md), TKT-29 (docs/harness/rules/tkt-29.md) and AGENT.md#readmes. K10 added logs to backend/platform, backend/shared/config and backend/shared/context (D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md: endpoints at INFO, every function logs, an ERROR before each raise). For each of these folders whose code changed, update its README.md with the readme skill (.claude/skills/readme/): one sentence on how it logs where How it works describes the mechanism, and no secret logged. Then redraw its graph with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>`. Leave the container READMEs (backend/README.md, backend/shared/README.md) and their .graphify alone: ticket_tree.py integrate redraws them.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/platform`, `--folder backend/shared/config` and `--folder backend/shared/context` print nothing.",
    "interface": "",
    "wave": 4
  },
  {
    "id": "K25",
    "title": "READMEs and graphs of shared entities, lifecycle, logging and metering after their logs",
    "agent": "doc-writer",
    "depends_on": [
      "K11"
    ],
    "files": [
      "backend/shared/entities/README.md",
      "backend/shared/entities/.graphify/",
      "backend/shared/lifecycle/README.md",
      "backend/shared/lifecycle/.graphify/",
      "backend/shared/logging/README.md",
      "backend/shared/logging/.graphify/",
      "backend/shared/metering/README.md",
      "backend/shared/metering/.graphify/"
    ],
    "brief": "Ticket T1.45 (docs/tickets/T1.45/TICKET.md), TKT-29 (docs/harness/rules/tkt-29.md) and AGENT.md#readmes. K11 added logs to backend/shared/entities, lifecycle, logging and metering (D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md: every function logs, an ERROR before each raise). For each of these folders whose code changed, update its README.md with the readme skill (.claude/skills/readme/), and redraw its graph with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>`. In backend/shared/logging/README.md, state the level of each kind of log and the exempt kinds as AGENT.md#logging now states them. In backend/shared/entities/README.md, state that _unsupported logs at ERROR and returns the error. Leave the container README backend/shared/README.md and its .graphify alone.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/shared/<lib>` prints nothing for entities, lifecycle, logging and metering.",
    "interface": "",
    "wave": 4
  },
  {
    "id": "K26",
    "title": "READMEs and graphs of shared outbox, testing and country-rules after their logs",
    "agent": "doc-writer",
    "depends_on": [
      "K12"
    ],
    "files": [
      "backend/shared/outbox/README.md",
      "backend/shared/outbox/.graphify/",
      "backend/shared/testing/README.md",
      "backend/shared/testing/.graphify/",
      "backend/shared/country-rules/README.md",
      "backend/shared/country-rules/.graphify/"
    ],
    "brief": "Ticket T1.45 (docs/tickets/T1.45/TICKET.md), TKT-29 (docs/harness/rules/tkt-29.md) and AGENT.md#readmes. K12 added logs to backend/shared/outbox, testing and country-rules (D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md: every function logs, an ERROR before each raise, per-event code silent with its outcome logged one level up). For each of these folders whose code changed, update its README.md with the readme skill (.claude/skills/readme/). For the outbox, say that the relay logs each batch rather than each event. Redraw each graph with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>`. Leave the container README backend/shared/README.md and its .graphify alone.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/shared/<lib>` prints nothing for outbox, testing and country-rules.",
    "interface": "",
    "wave": 4
  },
  {
    "id": "K27",
    "title": "CI erp_ci agent_fix, bugs, revisions, spec_checks: every function logs, an ERROR before each raise",
    "agent": "implementer",
    "depends_on": [
      "K04"
    ],
    "files": [
      ".github/scripts/erp_ci/agent_fix/",
      ".github/scripts/erp_ci/bugs/",
      ".github/scripts/erp_ci/revisions/",
      ".github/scripts/erp_ci/spec_checks/"
    ],
    "brief": "Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criteria 2, 4 and 6. Apply D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, \"Logs everywhere but in the Pydantic models\"), AGENT.md#logging, #exceptions, #messages (use the exception-and-log-messages skill) and AGENT.md#harness-code (TKT-33, docs/harness/rules/tkt-33.md) to the erp_ci folders listed in files. Their models/ packages are data holders and stay silent. Every function or method of more than one statement logs: DEBUG for decisions, INFO for what it did, WARNING for a degraded result it recovers from, and ERROR just before each raise. Classes log through self.logger, the logger last in __init__ (`logger: Optional[Logger] = None`, `self.logger = logger if logger else getLogger(__name__)`, or passed last to super().__init__). Use standard-library logging, lazy %-arguments, never an f-string, and no secret or typed value: never log a GitHub token. **The CI scripts keep their stdout**, which workflows parse (criterion 6). Never print a log, never add a handler, never call basicConfig. Keep WARNING and ERROR for real failures. Only what D576 exempts stays silent: one-line getters and predicates, data holders, and code that runs for every event. Mark that last kind with a Notes: bullet \"- Runs for every event: <where its outcome is logged>.\" Find the work with the scanners of K04: run the done_when log check and fix each line it prints. Keep every docstring complete. Change no behaviour, no printed output and no test; report anything that blocks you as blocked_by. Format only the files you edited. These four folders (added by T1.19 to T1.23) were missing from K19 and K20: verifier round 1 found 24 raises with no ERROR log and 56 silent functions in them, which fail tests/conventions/logs/raise_logs and silent_functions.",
    "done_when": "`uv run python -c \"import sys; from tests.conventions.helpers import ROOT; from tests.conventions.logs.endpoint_logs.endpoint_log_scanner import EndpointLogScanner as E; from tests.conventions.logs.raise_logs.raise_log_scanner import RaiseLogScanner as R; from tests.conventions.logs.silent_functions.silent_function_scanner import SilentFunctionScanner as S; found = [b for c in (E, R, S) for f in sys.argv[1:] for b in c(ROOT).breaches(f)]; print('\\n'.join(found)); sys.exit(1 if found else 0)\" .github/scripts/erp_ci/agent_fix/ .github/scripts/erp_ci/bugs/ .github/scripts/erp_ci/revisions/ .github/scripts/erp_ci/spec_checks/` prints nothing and exits 0; `uv run ruff check` passes on those folders; `uv run pytest tests/conventions/harness tests/conventions/docstrings -n 2` passes; the folders of tests/ci/ that test these packages pass unchanged, run one folder at a time.",
    "interface": "",
    "wave": 3
  },
  {
    "id": "K28",
    "title": "CI command test: an error of the script logs its ERROR line before its message on stderr",
    "agent": "implementer",
    "depends_on": [
      "K20"
    ],
    "files": [
      "tests/ci/commands/test_ci_command.py"
    ],
    "brief": "Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criteria 2 and 6. K20 made .github/scripts/erp_ci/releases/release_writer.py log at ERROR just before it raises (AGENT.md#logging, D576), and erp_ci commands send their logs to stderr at ERP_CI_LOG_LEVEL (WARNING by default), so `release_notes.py write` with no test report now writes the line \"ERROR erp_ci.releases.release_writer: No test report in none.\" to stderr before its message. Update only test_an_error_of_the_script_ends_it_with_its_message_and_exit_code_1 in tests/ci/commands/test_ci_command.py so that it expects that ERROR line, then the message line, in that order, with stdout still empty and exit code 1. Change no source file and no other test: stdout must not change (criterion 6). Verifier round 1 of the run of 2026-12-03 failed on this test, which no task owned. Report anything that blocks you as blocked_by. Format only the file you edited.",
    "done_when": "`uv run pytest tests/ci/commands -n 2` passes; `uv run ruff check tests/ci/commands` and `uv run ruff format --check tests/ci/commands/test_ci_command.py` pass.",
    "interface": "",
    "wave": 4
  },
  {
    "id": "K29",
    "title": "Harness code develop gained since the plan, and the OpenAPI export refusal: every function logs, one line on stderr",
    "agent": "implementer",
    "depends_on": [
      "K03",
      "K20"
    ],
    "files": [
      ".claude/scripts/erp_harness/docs/graph_verifier.py",
      ".claude/scripts/erp_harness/github/branches/sync/branch_rebaser.py",
      ".claude/scripts/erp_harness/github/branches/workers/worker_usage.py",
      ".claude/scripts/erp_harness/github/staged/staged_tidier.py",
      ".claude/scripts/erp_harness/hooks/commands/session/sync_branches_command.py",
      ".claude/scripts/erp_harness/layout/python_formatter.py",
      ".claude/scripts/erp_harness/reports/lessons/commands/lessons_command.py",
      ".claude/scripts/erp_harness/reports/lessons/lessons_page.py",
      ".github/scripts/erp_ci/api/commands/export_openapi_command.py",
      ".github/scripts/erp_ci/api/openapi_exporter.py"
    ],
    "brief": "Ticket T1.45 (docs/tickets/T1.45/TICKET.md), criteria 2 and 6. Verifier rounds 1 and 2 of the run of 2026-12-03 failed on two things no task owned. (1) tests/conventions/logs/silent_functions/test_silent_functions.py (K03) finds functions that log nothing in harness code develop gained after the plan was written (#1037 and the harness fixes merged before it): GraphVerifier._committed (graph_verifier.py:67), BranchRebaser._conflicts (branch_rebaser.py:76), WorkerUsage._locked (worker_usage.py:60), StagedTidier._dirty_code (staged_tidier.py:97), SyncBranchesCommand._skipped (sync_branches_command.py:64), PythonFormatter.tool (python_formatter.py:85), LessonsCommand._parser (lessons_command.py:69), LessonsCommand._update (lessons_command.py:169), LessonsCommand._write_action (lessons_command.py:189) and LessonsPage._section (lessons_page.py:201). Give each one the log its level calls for through its class's self.logger, lazy arguments and no f-string (AGENT.md#logging): DEBUG for a decision or small step, INFO for what was done. Change no behaviour and no stdout: the harness logs go to stderr at ERP_HARNESS_LOG_LEVEL (WARNING by default), so DEBUG and INFO lines leave every test of these commands unchanged. (2) tests/ci/export_openapi/test_export_openapi.py::test_a_service_that_cannot_be_exported_is_refused_with_one_line expects exactly one line on stderr when a service cannot be exported (no package, two packages, a broken import, a failing factory). OpenapiExporter now logs the message at ERROR just before it raises SEOpenapiPackageCountError or SEOpenapiExportFailedError, and its docstring says that log line is the one line the command leaves on stderr; ExportOpenapiCommand.handle still prints str(error) as well, so stderr has two lines. Make the command stop printing the message of an SEOpenapiError the exporter has already logged (log at DEBUG that it refuses, and return 2), so the ERROR line alone remains; check that _find_packages's WARNING for a folder with no src does not add a second line in any of the four cases, and lower it to DEBUG if it does. Change no test. Report anything that blocks you as blocked_by. Format only the files you edited. Interface: No new module, class or exception: every file already exists on develop and keeps its classes, method signatures and return values. graph_verifier.GraphVerifier._committed, branch_rebaser.BranchRebaser._conflicts, worker_usage.WorkerUsage._locked, staged_tidier.StagedTidier._dirty_code, sync_branches_command.SyncBranchesCommand._skipped, python_formatter.PythonFormatter.tool, lessons_command.LessonsCommand._parser/_update/_write_action and lessons_page.LessonsPage._section each gain one self.logger call. ExportOpenapiCommand.handle(argv: List[str]) -> int keeps its exit codes (0, 1, 2) and its stdout; on SEOpenapiError it returns 2 without printing. OpenapiExporter keeps export, is_current and render and their exceptions SEOpenapiPackageCountError and SEOpenapiExportFailedError.",
    "done_when": "`uv run pytest tests/conventions/logs/silent_functions tests/ci/export_openapi tests/harness/docs tests/harness/sync_branches tests/harness/tidy_staged tests/harness/layout -n 2` passes; `uv run ruff check .claude/scripts/erp_harness .github/scripts/erp_ci` and `uv run ruff format --check` on the edited files pass.",
    "interface": "No new module, class or exception: every file already exists on develop and keeps its classes, method signatures and return values. graph_verifier.GraphVerifier._committed, branch_rebaser.BranchRebaser._conflicts, worker_usage.WorkerUsage._locked, staged_tidier.StagedTidier._dirty_code, sync_branches_command.SyncBranchesCommand._skipped, python_formatter.PythonFormatter.tool, lessons_command.LessonsCommand._parser/_update/_write_action and lessons_page.LessonsPage._section each gain one self.logger call. ExportOpenapiCommand.handle(argv: List[str]) -> int keeps its exit codes (0, 1, 2) and its stdout; on SEOpenapiError it returns 2 without printing. OpenapiExporter keeps export, is_current and render and their exceptions SEOpenapiPackageCountError and SEOpenapiExportFailedError.",
    "wave": 4
  }
]
```

</details>
