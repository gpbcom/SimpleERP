# T1.42 Plan: Models into `erp_models` by kind

**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [Repository layout](../../technical/architecture/repository-layout.md)
- [D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)
- [📜 D438 Repository layout](../../specs/06-decisions/technical/d438-repository-layout.md)
- [📜 D388 Hosted edition: closed services around the open core](../../specs/06-decisions/vision/d388-hosted-edition-open-core.md)
- [🏗️ Configuration](../../technical/architecture/configuration.md)
- [🏗️ Data model](../../technical/data/data-model.md)
- [🏗️ Tests and traceability](../../technical/delivery/tests-and-traceability.md)
<!-- /ticket:specs -->

## Summary

T1.42 moves the 31 model classes and 5 enums of the open packages' `models/` layers, with their exceptions, into `erp_models`. Each one goes to a D576 kind: configuration, context, catalogs/refusals, catalogs/countries, schema/requests and schema/responses, outputs/contracts, events/metering, testing/<domain>, and exceptions/errors for the error families. The packages covered are the libraries config, context, country-rules, logging, metering, outbox and testing, plus platform (still at `backend/platform`). The graph has four waves. Wave 1 has three test-writers: the codemod's tests (`tests/harness/layout/moves/`), the new conventions rules (no Pydantic model and no `models/` package outside `backend/models/src` except in the closed service, and an open service holds `api`, `service` and `storage`), and a test that every moved class can be imported from its new module and the old models packages are gone. Wave 2 has two implementers: the harness codemod (`erp_harness/layout/moves/`, `models/`, `commands/`, and the command file `.claude/scripts/layout/move_modules.py`), and the ConventionScanner and helpers. Wave 3 is one implementer that writes the moves plan, runs the codemod once over every package and fixes what it leaves. It also adds `erp-models` to `erp-config` and `erp-logging` and updates `uv.lock`. Wave 4 has six doc-writers: AGENT.md's Models library section, the `docs/technical` pages, and the READMEs and graphs of `backend/models`, every library, platform and `packs/countries`. `backend/models/importers.yaml` and the container READMEs are redrawn by `ticket_tree.py integrate` (TKT-16, TKT-29). The generator and its test already exist.

## Assumptions

- The roadmap row names no use case, business rule, entity, flow or requirement; criteria cite D576 only and restate the row's done-when.
- `backend/platform` is the folder until T1.37 merges; the plan uses whichever exists.
- The count of 31 model classes and 5 enums is the roadmap's; the plan checks it against the code.
- Out-of-scope anchors for T1.41 and T1.44 point to sprint anchors (`#s06`, `#s07`), since those rows have their own anchors only as `t1-41` and similar; `check_ticket.py` was not run (no shell available).
- `tests-evidences/` exists with a `.gitkeep` file so the empty folder exists.
- The prerequisite T1.41, and T1.38 before it, is not committed on `origin/develop` or `feature/tickets` when this plan is made, so its interface is unknown (planner facts). The plan assumes that at run time the open packages have the shapes T1.41 delivers: one `enums.py` per folder, and exceptions grouped as `<model>_exceptions.py` and `<domain>_errors.py`, with class names unchanged. Task t6 writes the moves from the files T1.41 left. If T1.38 already delivered a module-move codemod, this plan still writes its own in `erp_harness/layout/moves/`, and a change to that is a plan change the person approves first (TKT-11).
- `backend/platform` is the folder of the platform service when this plan is made, since T1.37 has not merged. If T1.37 merges before the run, the paths change, and that is a plan change approved first (TKT-11).
- D576 names the kinds but not which kind each existing model takes. The planner's reading, pinned in t3 and t6, is the most conservative fit. `ConfigSection` goes to `configuration/` beside the sections, not to `base/`. `PaidCall` and `Settlement` (what the metering client sends) go to `schema/requests/metering`, and `BudgetCheck` and `Reservation` (the metering server's answers) to `schema/responses/metering`. `ContractChange`, `ContractReport` and `ContractChangeKind` are computed results and go to `outputs/contracts`. `RefusalCatalog`, `RefusalCode`, `CountryPack`, `CountryRule` and `RuleVersion` go to `catalogs/<domain>`. `RequestContext`, `UserContext`, `RecordRef`, `RightsDecision`, `PolicyEffect` and `RefusalReason` go to `context/`. `ProblemDetails` and `Problem` go side by side to `schema/responses/problems`, unmerged, as D576's follow-up says. Every model, enum and error family of `erp_testing` goes to `testing/<domain>`.
- The error families the libraries and platform raise go to `erp_models/exceptions/errors/` (D576: "in errors/ the error families the libraries raise"). The app-config and logging families sit in the sub-folder `exceptions/errors/configuration/`, which keeps the folder within five files. Callers import every family from `erp_models.exceptions.errors`, which re-exports them all.
- `erp_models`' own existing modules stay where they are: `errors/` with `ErrorCatalog` and `ErrorCodeEntry`, and `catalogs/yaml_catalog.py`. Moving them is not part of T1.42's roadmap row, which counts only the open packages' `models/` layers.
- The roadmap's count of 31 model classes and 5 enums matches the code. The models: platform 5, config 1, context 8, country-rules 4, metering 5, testing 8. The enums: `ContractChangeKind`, `HealthState`, `RefusalReason`, `PolicyEffect`, `HttpMethod`.
- The closed service is identified by its distribution name, `devops`, in `CLOSED_SERVICES` of `tests/conventions/helpers.py`. The models rule scans the source folders only, as the existing `models_outside_models` rule does. `LAYOUT_PENDING` is left unchanged, because T1.43 and T1.44 own its remaining entries.
- `backend/models/importers.yaml`, its generator (`.github/scripts/models/importers.py`) and its test (`tests/ci/models/test_model_importers.py`) already exist. The test already passes on the committed map and fails on an import the map does not list. The file belongs to no task: `ticket_tree.py integrate` redraws it, as it redraws the container READMEs (`backend/`, `backend/shared/`, `backend/`, `packs/`) (TKT-16, TKT-29).
- `docs/technical/delivery/ci-cd-and-stages.md` is held by the open ticket T1.19, so its sentence "Once `backend/models/importers.yaml` exists (T1.42...", is not updated here. It is left as a follow-up once T1.19 merges.
- No page of `docs/specs/` names a moved module or path (searched outside `backend/` and `docs/tickets/`), so no specification changes, and `docs/specs/` stays read-only.
- AGENT.md has no agent kind of its own. Its Models library section is given to a doc-writer, the agent for documentation.
- The moves plan read by the codemod is kept as ticket evidence, in `docs/tickets/T1.42/tests-evidences/model-moves.yaml`, so that the harness codemod stays generic and holds no ticket data.
- The codemod rewrites only Python files, under `backend/`, `plugins/`, `sdk/` and `tests/`. The documents and READMEs that name a moved model are updated by the doc tasks, since no file outside `backend/` imports a moved module.

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03) | 3 of 3 |
| 2 | [K04](#k04), [K05](#k05) | 2 of 2 |
| 3 | [K06](#k06) | 1 of 1 |
| 4 | [K07](#k07), [K08](#k08), [K09](#k09), [K10](#k10), [K12](#k12) | 5 of 5 |
| 5 | [K13](#k13) | 1 of 1 |
| 6 | [K11](#k11) | 1 of 1 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Tests of the module-move codemod | 🧪 test-writer | none | [K04](#k04) |
| 1 | [K02](#k02) Tests of the models-library and open-service-layer conventions | 🧪 test-writer | none | [K05](#k05) |
| 1 | [K03](#k03) Test that every moved model, enum and error family sits in erp_models by kind | 🧪 test-writer | none | [K06](#k06) |
| 2 | [K04](#k04) The module-move codemod of the harness | 🐍 implementer | [K01](#k01) | [K06](#k06) |
| 2 | [K05](#k05) Conventions scanner: the models-library rule and the layers of an open service | 🐍 implementer | [K02](#k02) | [K06](#k06), [K10](#k10) |
| 3 | [K06](#k06) Move the open packages' models into erp_models with the codemod | 🐍 implementer | [K03](#k03), [K04](#k04), [K05](#k05) | [K07](#k07), [K08](#k08), [K09](#k09), [K10](#k10), [K11](#k11), [K12](#k12), [K13](#k13) |
| 4 | [K07](#k07) READMEs and graphs of erp-config, erp-logging, erp-lifecycle and erp-outbox | 📝 doc-writer | [K06](#k06) | none |
| 4 | [K08](#k08) READMEs and graphs of erp-context, erp-country-rules, erp-metering, erp-testing and packs/countries | 📝 doc-writer | [K06](#k06) | none |
| 4 | [K09](#k09) README and graph of the platform service | 📝 doc-writer | [K06](#k06) | none |
| 4 | [K10](#k10) AGENT.md: the Models library section and the models rules | 📝 doc-writer | [K05](#k05), [K06](#k06) | [K13](#k13) |
| 6 | [K11](#k11) docs/technical pages that name a moved model | 📝 doc-writer | [K06](#k06), [K13](#k13) | none |
| 4 | [K12](#k12) README and graph of backend/models | 📝 doc-writer | [K06](#k06) | none |
| 5 | [K13](#k13) Fix the dead links and paths left by the model moves (backend/shared/entities/README.md, AGENT.md) | 📝 doc-writer | [K06](#k06), [K10](#k10) | [K11](#k11) |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Tests of the module-move codemod"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Tests of the models-library and open-service-layer conventions"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Test that every moved model, enum and error family sits in erp_models by kind"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K04["K04 · 🐍 implementer<br/>The module-move codemod of the harness"]:::implementer
    K05["K05 · 🐍 implementer<br/>Conventions scanner: the models-library rule and the layers of an open service"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K06["K06 · 🐍 implementer<br/>Move the open packages' models into erp_models with the codemod"]:::implementer
  end
  subgraph W4["Wave 4"]
    direction TB
    K07["K07 · 📝 doc-writer<br/>READMEs and graphs of erp-config, erp-logging, erp-lifecycle and erp-outbox"]:::doc_writer
    K08["K08 · 📝 doc-writer<br/>READMEs and graphs of erp-context, erp-country-rules, erp-metering, erp-testing and packs/countries"]:::doc_writer
    K09["K09 · 📝 doc-writer<br/>README and graph of the platform service"]:::doc_writer
    K10["K10 · 📝 doc-writer<br/>AGENT.md: the Models library section and the models rules"]:::doc_writer
    K12["K12 · 📝 doc-writer<br/>README and graph of backend/models"]:::doc_writer
  end
  subgraph W5["Wave 5"]
    direction TB
    K13["K13 · 📝 doc-writer<br/>Fix the dead links and paths left by the model moves (backend/shared/entities/README.md, AGENT.md)"]:::doc_writer
  end
  subgraph W6["Wave 6"]
    direction TB
    K11["K11 · 📝 doc-writer<br/>docs/technical pages that name a moved model"]:::doc_writer
  end
  K01 --> K04
  K02 --> K05
  K03 --> K06
  K04 --> K06
  K05 --> K06
  K06 --> K07
  K06 --> K08
  K06 --> K09
  K05 --> K10
  K06 --> K10
  K06 --> K11
  K13 --> K11
  K06 --> K12
  K06 --> K13
  K10 --> K13
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Tests of the module-move codemod

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K04](#k04) |

**Files** (only this task may change them in its wave):

- `tests/harness/layout/moves/test_module_move_plan_reader.py`
- `tests/harness/layout/moves/test_dotted_names.py`
- `tests/harness/layout/moves/test_import_rewriter.py`
- `tests/harness/layout/moves/test_module_mover.py`
- `tests/harness/layout/moves/test_move_modules_command.py`
- `tests/harness/layout/moves/modules/test_dotted_names.py`
- `tests/harness/layout/moves/test_module_import_rewriter.py`
- `tests/harness/layout/moves/modules/test_module_import_rewriter.py`
- `tests/harness/layout/moves/modules/test_module_move_plan_reader.py`
- `tests/harness/layout/moves/modules/test_module_mover.py`
- `tests/harness/layout/moves/modules/test_move_modules_command.py`
- `tests/harness/layout/moves/modules/test_import_rewriter.py`

**Done when:** `uv run --all-packages pytest --collect-only -q tests/harness/layout/moves` reports only the import errors of the erp_harness.layout modules the interface names, and nothing else.

**Brief:**

Write the tests of the harness codemod that moves modules and rewrites their imports. T1.42 uses it to move the models of the open packages into erp_models by kind, as D576 decides (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Consequences': 'T1.38 and T1.41 to T1.43 rewrite the module paths of the enums, exceptions and models they move'), within the layout of D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md. Rules: AGENT.md 'Tests' and 'Harness code' (TKT-33). The tests import the classes, since .claude/scripts is on pytest's pythonpath, and run the command file as a child process with sys.executable. They build small trees in tmp_path and use no mocks. Each file has one Test&lt;Subject> class, and tests are named as sentences.

Cover these cases:
- The plan reader: a valid plan keeps its order. Each of these is SEModuleMovePlanUnreadableError: a missing file, a file that is not YAML, a missing `moves` key, an entry without `from` or `to`.
- DottedNames: the src, package-folder, __init__.py, package-tests and root-tests examples of the interface, and None outside src/ and tests/.
- ImportRewriter: `import a.b`, `import a.b as c`, single-line and parenthesised `from a.b import X, Y`, the longest prefix winning on whole dotted parts (`a.bc` is not `a.b`), a from-import split into two statements when its names re-exported by an old package go to two modules, indentation kept, a string literal equal to or starting with an old module rewritten, relative imports and unrelated text untouched, unchanged text when nothing matches.
- ModuleMover: a file move and a folder move with an importer in another package rewritten; an empty `__init__.py` created in new src/ package folders and never under tests/; empty source folders removed; a `tests.` import rewritten only for files of the move's own package root; each conflict case raises SEModuleMoveConflictError; a second apply returns [].
- The command: apply prints the changed paths and exits 0; --check exits 1 with `<from> -> <to>` lines while moves are pending and 0 after; a bad plan exits 1; wrong arguments exit 2.

Prove the files load with `uv run --all-packages pytest --collect-only -q <files>`. The only error expected is the import of the modules not written yet, which the interface below names (TKT-4).

Interface (pinned, LV-P0-03):
Harness code (TKT-33, AGENT.md 'Harness code'): standard library and yaml only, data holders are frozen dataclasses in models/, exceptions in models/exceptions/ one class per file, no module docstring, a Google docstring on every definition, every class under .claude/scripts/erp_harness/layout/.
- erp_harness/layout/models/module_move.py: `@dataclass(frozen=True) class ModuleMove` with the fields `source: str` and `target: str`, repository-relative POSIX paths of a `.py` file or a package folder under a package's `src/<pkg>/` or `tests/` folder; a file moves to a file, a folder to a folder.
- erp_harness/layout/models/exceptions/__init__.py re-exports through a sorted `__all__`: `SEModuleMoveError(Exception)` (se_module_move_error.py, the base); `SEModuleMovePlanUnreadableError(SEModuleMoveError)` (se_module_move_plan_unreadable_error.py: the plan file is missing, is not YAML, or is not `{"moves": [{"from": str, "to": str}, ...]}`); `SEModuleMoveConflictError(SEModuleMoveError)` (se_module_move_conflict_error.py: a source and its target are both missing, or both exist, or two moves share a target).
- erp_harness/layout/moves/module_move_plan_reader.py: `class ModuleMovePlanReader`; `__init__(self, logger: Optional[Logger] = None) -> None`; `read(self, path: Path) -> List[ModuleMove]` returns the moves in file order and raises SEModuleMovePlanUnreadableError.
- erp_harness/layout/moves/dotted_names.py: `class DottedNames`; `__init__(self, logger: Optional[Logger] = None) -> None`; `module_of(self, path: str) -> Optional[str]`: `backend/models/src/erp_models/context/user_contexts/user_context.py` -> `erp_models.context.user_contexts.user_context`, a package folder or its `__init__.py` -> the package's dotted name, `backend/shared/context/tests/models/context/helpers.py` -> `tests.models.context.helpers`, `tests/conventions/helpers.py` -> `tests.conventions.helpers`, None for a path under no `src/` or `tests/`; `package_root_of(self, path: str) -> Optional[str]`: the folder that holds the path's `src/` or `tests/` (`backend/shared/context`), `""` for the repository's own `tests/`, None otherwise.
- erp_harness/layout/moves/import_rewriter.py: `class ImportRewriter`; `__init__(self, modules: Dict[str, str], names: Dict[Tuple[str, str], str], logger: Optional[Logger] = None) -> None`, where `modules` maps an old dotted module or package to its new one (matched on whole dotted parts, the longest first) and `names` maps `(old package, imported name)` to the new module of a name that an old package re-exports from a module that moves elsewhere; `rewrite(self, text: str) -> str` rewrites absolute `import a.b`, `import a.b as c` and `from a.b import X, Y` statements, single-line or parenthesised, splits a from-import whose names go to several modules into one statement per new module in the order the names first appear, keeps the statement's indentation, rewrites a string literal whose whole value is an old dotted module or starts with one followed by `.`, leaves relative imports and every other text as written, and returns a text equal to its input when nothing matched.
- erp_harness/layout/moves/module_mover.py: `class ModuleMover`; `SCANNED: ClassVar[Tuple[str, ...]] = ("backend", "plugins", "sdk", "tests")`, the folders whose `.py` files are rewritten; `SKIPPED: ClassVar[FrozenSet[str]] = frozenset({".git", ".venv", "node_modules", "__pycache__", "worktrees"})`; `__init__(self, root: Path, logger: Optional[Logger] = None) -> None`; `pending(self, moves: List[ModuleMove]) -> List[ModuleMove]` returns the moves whose source exists and whose target does not (a move whose source is gone and whose target exists is done) and raises SEModuleMoveConflictError for any other case; `rewriter(self, moves: List[ModuleMove]) -> ImportRewriter` builds the two mappings from the moves and from the re-exports (`from x import A`, `from .x import A`) of the moved packages' `__init__.py` files, read before the move; `apply(self, moves: List[ModuleMove]) -> List[str]` moves each pending source to its target, creates the parent folders and an empty `__init__.py` in each new package folder under a `src/` (never under `tests/`), removes the source folders left empty, rewrites every `.py` file under SCANNED outside SKIPPED folders (a `tests.` import only in the files that sat, before the move, under the same package root as the move's source), and returns the sorted repository-relative paths of the files moved or changed; a second run of the same moves changes nothing and returns `[]`.
- erp_harness/layout/commands/move_modules_command.py: `class MoveModulesCommand(HarnessCommand)`; `USAGE: ClassVar[str] = "usage: move_modules.py <plan.yaml> [--root <repo root>] [--check]"`; `__init__(self, root: Optional[Path] = None, logger: Optional[Logger] = None) -> None`, the root defaulting to `HarnessCommand.REPOSITORY`; `handle(self, argv: List[str]) -> int` applies the plan, prints each changed path on its own line and exits 0; with `--check` it changes nothing, prints each pending move as `<from> -> <to>` and exits 1 when one is pending, 0 otherwise; it prints the error's message and exits 1 on SEModuleMoveError, and prints USAGE to stderr and exits 2 on wrong arguments; a relative plan path is read from the root.
- .claude/scripts/layout/move_modules.py: the command file, in the shape of `.claude/scripts/docs/readmes.py` (shebang, `sys.path.insert(0, str(Path(__file__).resolve().parents[1]))`, then `sys.exit(MoveModulesCommand().main(sys.argv[1:]))`).

### <a id="k02"></a>K02: Tests of the models-library and open-service-layer conventions

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K05](#k05) |

**Files** (only this task may change them in its wave):

- `tests/conventions/layouts/test_models_library.py`
- `tests/conventions/test_structure.py`
- `tests/conventions/test_layers.py`
- `tests/conventions/scanner/test_convention_scanner.py`
- `tests/conventions/scanner/test_new_packages.py`
- `tests/conventions/layouts/test_new_layout_services.py`

**Done when:** `uv run --all-packages pytest --collect-only -q tests/conventions/layouts tests/conventions/scanner tests/conventions/test_structure.py tests/conventions/test_layers.py` collects with no error.

**Brief:**

Write the tests of the two conventions rules of T1.42 (D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Models library' and 'Consequences'). The first: no Pydantic model outside backend/models/src/, except in the closed devops service (D388, docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md). The second: an open service holds the layers api, service and storage, and no open package has a models/ package. See also D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md. Rules: AGENT.md 'Tests'. The folder tests/conventions/ holds 5 Python files already, so the new test class goes in tests/conventions/layouts/test_models_library.py (class TestModelsLibrary). Build small trees in tmp_path, in the style of tests/conventions/layouts/test_new_layout_services.py, with a pyproject.toml naming each package's distribution: `devops` for the closed service, other names for open ones.

Cases:
- A Pydantic model in a library src, in an open service's api layer, and in an open service's models layer is reported, with the text `<path>:<line> <ClassName>`.
- A subclass of a class that erp_models defines on BaseModel (for example FrozenErpModel, in a tmp backend/models/src/erp_models/base/frozen_erp_model.py), directly or through two levels, is reported in a library.
- A model in backend/models/src and one in the closed service's src are not reported.
- A plain class or a StrEnum is not reported.
- A models/ folder under a library's or an open service's package is reported by models_packages_outside_the_library; one under the closed service is not.
- An open service with api, service and storage and no models passes services_missing_layers. A closed service without models/ is reported as `<package> has no models/`.

Update test_convention_scanner.py: add the two new rules to RULES, drop `models/` from CLEAN_SERVICE, since an open service has no models layer now, and add a caught-violation case for each new rule. Update test_new_packages.py the same way if its list of rules must cover the new ones. Update test_new_layout_services.py so that its service fixtures hold api, service and storage only. Add the repository checks: in tests/conventions/test_structure.py, `test_no_pydantic_model_outside_the_models_library` asserting `not ConventionScanner(ROOT).models_outside_the_library()`; in tests/conventions/test_layers.py, `test_no_open_package_has_a_models_package` asserting `not ConventionScanner(ROOT).models_packages_outside_the_library()`. These two fail until task K06 moves the models, which is expected. Prove the files load with `uv run --all-packages pytest --collect-only -q <files>` (TKT-4).

Interface (pinned, LV-P0-03):
- tests/conventions/helpers.py gains `CLOSED_SERVICES: FrozenSet[str] = frozenset({"devops"})`, the distribution names of the closed services (D388), which keep a models layer; `OPEN_SERVICE_LAYERS: Tuple[str, ...] = ("api", "service", "storage")`; and `def closed_service(package_folder: Path) -> bool`, which tells whether `distribution_name(package_folder)` is in CLOSED_SERVICES. LAYOUT_PENDING is left as it is.
- tests/conventions/convention_scanner.py, class ConventionScanner, two new sync public methods under 'Publicly Exposed Methods':
  - `models_outside_the_library(self) -> List[str]`: one `f"{self.where(path, node)} {node.name}"` text for each class of a source folder of `source_folders(root)`, other than `backend/models/src` and the `src/` of a closed service, whose base is `BaseModel` or `RootModel` (a name, or the attribute `pydantic.BaseModel` / `pydantic.RootModel`), or the name of a class of `backend/models/src/erp_models/` that derives from one of them, directly or through other classes of `erp_models`; in the order the files are read.
  - `models_packages_outside_the_library(self) -> List[str]`: the sorted repository-relative paths (`backend/shared/x/src/erp_x/models`) of each `models/` folder directly under a package of a source folder other than `backend/models/src` and the `src/` of a closed service.
- `services_missing_layers(self) -> List[str]` changes: the package of an open service needs the layers of OPEN_SERVICE_LAYERS, the package of a closed service every layer of ALLOWED_IMPORTS (`models` included); the offender text stays `f"{package path} has no {layer}/"`.
- `models_outside_models(self)` keeps its behaviour.
- Repository checks: `tests/conventions/test_structure.py` asserts `not ConventionScanner(ROOT).models_outside_the_library()`, and `tests/conventions/test_layers.py` asserts `not ConventionScanner(ROOT).models_packages_outside_the_library()`.

### <a id="k03"></a>K03: Test that every moved model, enum and error family sits in erp_models by kind

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K06](#k06) |

**Files** (only this task may change them in its wave):

- `backend/models/tests/layout/test_moved_models.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/models/tests/layout/test_moved_models.py` collects with no error.

**Brief:**

Write backend/models/tests/layout/test_moved_models.py (class TestMovedModels). It checks acceptance criterion 1 of T1.42: every model, enum and exception of the open packages is in erp_models, by the kinds D576 lists (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Models library'; docs/technical/architecture/repository-layout.md; D438, docs/specs/06-decisions/technical/d438-repository-layout.md). Rules: AGENT.md 'Tests'. Use pytest.mark.parametrize over (module, class name) pairs, with importlib and no mocks.

Cases:
- Each of the 31 models is a subclass of pydantic.BaseModel in its module, and each of the 5 enums a subclass of enum.StrEnum.
- Each listed error family name can be imported from erp_models.exceptions.errors and is a subclass of Exception.
- Each old models package is gone: `importlib.util.find_spec(name) is None` for erp_models.events.usage_events, erp_context.models, erp_models.outputs.contracts, erp_models.schema.responses, erp_models.schema.health_status, erp_outbox.models, erp_models.testing.postgres and erp_platform.models (wrap find_spec so that a missing parent package counts as gone).
- Each model's exceptions package (`<package of the model>.exceptions`) can be imported.

The test fails until task K06 moves the code, which is expected. Prove the file loads with `uv run --all-packages pytest --collect-only -q backend/models/tests/layout/test_moved_models.py` (TKT-4).

Interface (pinned, LV-P0-03):
Target modules of erp_models (D576 kinds). Each class is defined in, and imported from, the module named. Each model's exceptions are imported from the `exceptions` package beside it (`<package>.exceptions`, in the grouped files `<model>_exceptions.py` of T1.41). Each folder's enums are in its `enums` module. Class names do not change.
- erp_models.configuration.config_sections.config_section: ConfigSection (was erp_models.events.usage_events)
- erp_models.configuration.platform_configs.platform_config: PlatformConfig (was erp_models.catalogs.countries)
- erp_models.configuration.context_configs.context_config: ContextConfig (was erp_models.outputs)
- erp_models.configuration.country_rules_configs.country_rules_config: CountryRulesConfig (was erp_models.schema)
- erp_models.context.request_contexts.request_context: RequestContext; erp_models.context.user_contexts.user_context: UserContext; erp_models.context.record_refs.record_ref: RecordRef (were erp_models.outputs)
- erp_models.context.rights_decisions.rights_decision: RightsDecision (was erp_context.models.rights)
- erp_models.context.enums: PolicyEffect, RefusalReason
- erp_models.catalogs.refusals.refusal_catalog: RefusalCatalog; erp_models.catalogs.refusals.refusal_code: RefusalCode (were erp_context.models.refusals)
- erp_models.catalogs.countries.country_pack: CountryPack; erp_models.catalogs.countries.country_rule: CountryRule; erp_models.catalogs.rule_versions.rule_version: RuleVersion (were erp_models.schema.requests and .rules)
- erp_models.schema.responses.problems.problem_details: ProblemDetails (was erp_models.context)
- erp_models.schema.responses.problems.problem: Problem (was erp_context.models.refusals)
- erp_models.schema.responses.health.health_status: HealthStatus; erp_models.schema.responses.health.enums: HealthState (were erp_models.configuration)
- erp_models.schema.budget_checks.budget_check: BudgetCheck; erp_models.schema.reservations.reservation: Reservation (were erp_models.schema.responses.metering)
- erp_models.schema.paid_calls.paid_call: PaidCall; erp_models.schema.settlements.settlement: Settlement (were erp_models.schema.responses.metering)
- erp_models.outputs.contracts.contract_change: ContractChange; erp_models.outputs.contracts.contract_report: ContractReport; erp_models.outputs.contracts.enums: ContractChangeKind (were erp_models.catalogs.refusals)
- erp_models.events.metering.usage_event: UsageEvent (was erp_models.schema.problems)
- erp_models.testing.postgres.postgres_connection: PostgresConnection; erp_models.testing.postgres.postgres_server_config: PostgresServerConfig
- erp_models.testing.stand_in.stand_in_answer: StandInAnswer; erp_models.testing.stand_in.stand_in_request: StandInRequest; erp_models.testing.stand_in.stand_in_route: StandInRoute; erp_models.testing.stand_in.enums: HttpMethod
- erp_models.testing.synthetic.synthetic_catalog: SyntheticCatalog; erp_models.testing.synthetic.synthetic_company: SyntheticCompany; erp_models.testing.synthetic.synthetic_user: SyntheticUser (were erp_models.testing.postgres.*)
Error families, each in its `<domain>_errors.py` and all re-exported by `erp_models.exceptions.errors`: exceptions/errors/access_errors.py (SEAccessDeniedError, SEAccessNoCompanyError, SEAccessNoUserError and their base, from erp_context); exceptions/errors/country_rules_errors.py (SECountryRulesError, SECountryRuleNotFoundError, SECountryRuleNotInForceError, SECountryPackNotFoundError); exceptions/errors/metering_errors.py (SEMeteringError, SEMeteringBudgetExhaustedError, SEMeteringReservationRefusedError, SEMeteringServerUnavailableError, SEMeteringUsageEventNotWrittenError); exceptions/errors/outbox_errors.py (SEOutboxError, SEOutboxPublishError, SEOutboxStoreError); exceptions/errors/open_api_document_errors.py (SEOpenApiDocumentError, SEOpenApiDocumentUnreadableError, from platform); and, in the sub-folder that keeps exceptions/errors/ within five files, exceptions/errors/configuration/app_config_errors.py (SEAppConfigError, SEAppConfigInvalidError, SEAppConfigUnreadableError, SEAppConfigMissingDefaultError, SEAppConfigUnknownOverrideError) and exceptions/errors/configuration/logging_errors.py (SELoggingSetupError, SELoggingConfigInvalidError, SELoggingConfigUnreadableError). The error families of erp_testing (SEPostgresTestServerError, SEStandInServerError, SESyntheticDataError and their subclasses) go to erp_models.testing.postgres.exceptions, erp_models.testing.stand_in.exceptions and erp_models.testing.synthetic.exceptions.
Removed packages: erp_models.events.usage_events, erp_context.models, erp_models.outputs.contracts, erp_models.schema.responses, erp_models.schema.health_status, erp_outbox.models, erp_models.testing.postgres, erp_platform.models.
The moves are written in docs/tickets/T1.42/tests-evidences/model-moves.yaml and run with `python3 .claude/scripts/layout/move_modules.py docs/tickets/T1.42/tests-evidences/model-moves.yaml`. The tests of the moved models move with them, to backend/models/tests/ mirroring the new modules.

### <a id="k04"></a>K04: The module-move codemod of the harness

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K01](#k01) | [K06](#k06) |

**Files** (only this task may change them in its wave):

- `.claude/scripts/erp_harness/layout/models/__init__.py`
- `.claude/scripts/erp_harness/layout/models/module_move.py`
- `.claude/scripts/erp_harness/layout/models/exceptions/__init__.py`
- `.claude/scripts/erp_harness/layout/models/exceptions/se_module_move_error.py`
- `.claude/scripts/erp_harness/layout/models/exceptions/se_module_move_plan_unreadable_error.py`
- `.claude/scripts/erp_harness/layout/models/exceptions/se_module_move_conflict_error.py`
- `.claude/scripts/erp_harness/layout/moves/__init__.py`
- `.claude/scripts/erp_harness/layout/moves/module_move_plan_reader.py`
- `.claude/scripts/erp_harness/layout/moves/dotted_names.py`
- `.claude/scripts/erp_harness/layout/moves/import_rewriter.py`
- `.claude/scripts/erp_harness/layout/moves/module_mover.py`
- `.claude/scripts/erp_harness/layout/commands/__init__.py`
- `.claude/scripts/erp_harness/layout/commands/move_modules_command.py`
- `.claude/scripts/layout/move_modules.py`

**Done when:** `uv run pytest tests/harness/layout -n 2` passes, `uv run pytest tests/conventions/harness -n 2` passes, and `uv run ruff check .claude/scripts/erp_harness/layout .claude/scripts/layout` prints nothing.

**Brief:**

Write the harness codemod that moves Python modules and packages and rewrites every import of them. T1.42 uses it to move the models of the open packages into erp_models by kind: 'with every import rewritten, by a codemod of the harness' (D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Consequences'; D438, docs/specs/06-decisions/technical/d438-repository-layout.md; docs/technical/architecture/repository-layout.md). Follow AGENT.md 'Harness code' (TKT-33) and every rule of AGENT.md: classes in erp_harness, a thin command file, a Google docstring on every definition and no module docstring, standard library and yaml only, logs through the logger and never print outside the command. Write it to the standard and never list it in pyproject.toml's per-file ignores. The command subclasses HarnessCommand (.claude/scripts/erp_harness/commands/harness_command.py) and writes its work in handle(argv). Use the `ast` module to find the import statements and string literals and their line spans, then rewrite the source text in place by line spans, so that formatting and comments outside the rewritten statements stay as written. The codemod must run again on the same input and do nothing twice (TKT-23). Make the tests of task K01 pass (tests/harness/layout/moves/) and change no test; a test that is wrong goes back to its owner in blocked_by (TKT-19).

Interface (pinned, LV-P0-03):
Harness code (TKT-33, AGENT.md 'Harness code'): standard library and yaml only, data holders are frozen dataclasses in models/, exceptions in models/exceptions/ one class per file, no module docstring, a Google docstring on every definition, every class under .claude/scripts/erp_harness/layout/.
- erp_harness/layout/models/module_move.py: `@dataclass(frozen=True) class ModuleMove` with the fields `source: str` and `target: str`, repository-relative POSIX paths of a `.py` file or a package folder under a package's `src/<pkg>/` or `tests/` folder; a file moves to a file, a folder to a folder.
- erp_harness/layout/models/exceptions/__init__.py re-exports through a sorted `__all__`: `SEModuleMoveError(Exception)` (se_module_move_error.py, the base); `SEModuleMovePlanUnreadableError(SEModuleMoveError)` (se_module_move_plan_unreadable_error.py: the plan file is missing, is not YAML, or is not `{"moves": [{"from": str, "to": str}, ...]}`); `SEModuleMoveConflictError(SEModuleMoveError)` (se_module_move_conflict_error.py: a source and its target are both missing, or both exist, or two moves share a target).
- erp_harness/layout/moves/module_move_plan_reader.py: `class ModuleMovePlanReader`; `__init__(self, logger: Optional[Logger] = None) -> None`; `read(self, path: Path) -> List[ModuleMove]` returns the moves in file order and raises SEModuleMovePlanUnreadableError.
- erp_harness/layout/moves/dotted_names.py: `class DottedNames`; `__init__(self, logger: Optional[Logger] = None) -> None`; `module_of(self, path: str) -> Optional[str]`: `backend/models/src/erp_models/context/user_contexts/user_context.py` -> `erp_models.context.user_contexts.user_context`, a package folder or its `__init__.py` -> the package's dotted name, `backend/shared/context/tests/models/context/helpers.py` -> `tests.models.context.helpers`, `tests/conventions/helpers.py` -> `tests.conventions.helpers`, None for a path under no `src/` or `tests/`; `package_root_of(self, path: str) -> Optional[str]`: the folder that holds the path's `src/` or `tests/` (`backend/shared/context`), `""` for the repository's own `tests/`, None otherwise.
- erp_harness/layout/moves/import_rewriter.py: `class ImportRewriter`; `__init__(self, modules: Dict[str, str], names: Dict[Tuple[str, str], str], logger: Optional[Logger] = None) -> None`, where `modules` maps an old dotted module or package to its new one (matched on whole dotted parts, the longest first) and `names` maps `(old package, imported name)` to the new module of a name that an old package re-exports from a module that moves elsewhere; `rewrite(self, text: str) -> str` rewrites absolute `import a.b`, `import a.b as c` and `from a.b import X, Y` statements, single-line or parenthesised, splits a from-import whose names go to several modules into one statement per new module in the order the names first appear, keeps the statement's indentation, rewrites a string literal whose whole value is an old dotted module or starts with one followed by `.`, leaves relative imports and every other text as written, and returns a text equal to its input when nothing matched.
- erp_harness/layout/moves/module_mover.py: `class ModuleMover`; `SCANNED: ClassVar[Tuple[str, ...]] = ("backend", "plugins", "sdk", "tests")`, the folders whose `.py` files are rewritten; `SKIPPED: ClassVar[FrozenSet[str]] = frozenset({".git", ".venv", "node_modules", "__pycache__", "worktrees"})`; `__init__(self, root: Path, logger: Optional[Logger] = None) -> None`; `pending(self, moves: List[ModuleMove]) -> List[ModuleMove]` returns the moves whose source exists and whose target does not (a move whose source is gone and whose target exists is done) and raises SEModuleMoveConflictError for any other case; `rewriter(self, moves: List[ModuleMove]) -> ImportRewriter` builds the two mappings from the moves and from the re-exports (`from x import A`, `from .x import A`) of the moved packages' `__init__.py` files, read before the move; `apply(self, moves: List[ModuleMove]) -> List[str]` moves each pending source to its target, creates the parent folders and an empty `__init__.py` in each new package folder under a `src/` (never under `tests/`), removes the source folders left empty, rewrites every `.py` file under SCANNED outside SKIPPED folders (a `tests.` import only in the files that sat, before the move, under the same package root as the move's source), and returns the sorted repository-relative paths of the files moved or changed; a second run of the same moves changes nothing and returns `[]`.
- erp_harness/layout/commands/move_modules_command.py: `class MoveModulesCommand(HarnessCommand)`; `USAGE: ClassVar[str] = "usage: move_modules.py <plan.yaml> [--root <repo root>] [--check]"`; `__init__(self, root: Optional[Path] = None, logger: Optional[Logger] = None) -> None`, the root defaulting to `HarnessCommand.REPOSITORY`; `handle(self, argv: List[str]) -> int` applies the plan, prints each changed path on its own line and exits 0; with `--check` it changes nothing, prints each pending move as `<from> -> <to>` and exits 1 when one is pending, 0 otherwise; it prints the error's message and exits 1 on SEModuleMoveError, and prints USAGE to stderr and exits 2 on wrong arguments; a relative plan path is read from the root.
- .claude/scripts/layout/move_modules.py: the command file, in the shape of `.claude/scripts/docs/readmes.py` (shebang, `sys.path.insert(0, str(Path(__file__).resolve().parents[1]))`, then `sys.exit(MoveModulesCommand().main(sys.argv[1:]))`).

### <a id="k05"></a>K05: Conventions scanner: the models-library rule and the layers of an open service

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K02](#k02) | [K06](#k06), [K10](#k10) |

**Files** (only this task may change them in its wave):

- `tests/conventions/helpers.py`
- `tests/conventions/convention_scanner.py`

**Done when:** `uv run pytest tests/conventions/layouts tests/conventions/scanner -n 2` passes, and `uv run ruff check tests/conventions` prints nothing.

**Brief:**

Add the two conventions rules of T1.42 to ConventionScanner and its helpers. The first: no Pydantic model outside backend/models/src/, except in the closed service. The second: an open service holds the layers api, service and storage, and no open package has a models/ package. Both come from D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Models library' and 'Consequences') and D388 (docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md: the closed devops service keeps its own models/ package). See also D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md. Keep the files' current shape: helpers.py holds module constants and functions, as today; ConventionScanner keeps its banners, with the new sync public methods under 'Publicly Exposed Methods'. Find the Pydantic classes of erp_models by reading backend/models/src/erp_models/ with `ast`: a class whose base is BaseModel or RootModel, or another such class of erp_models, followed transitively, with no import. tests/conventions/ is at 5 Python files, so add no file there. Make the scanner tests of task K02 pass (tests/conventions/layouts/test_models_library.py, tests/conventions/scanner/, tests/conventions/layouts/test_new_layout_services.py) and change no test; a test that is wrong goes back to its owner in blocked_by (TKT-19). The two repository checks of test_structure.py and test_layers.py pass only once task K06 has moved the models, which is expected.

Interface (pinned, LV-P0-03):
- tests/conventions/helpers.py gains `CLOSED_SERVICES: FrozenSet[str] = frozenset({"devops"})`, the distribution names of the closed services (D388), which keep a models layer; `OPEN_SERVICE_LAYERS: Tuple[str, ...] = ("api", "service", "storage")`; and `def closed_service(package_folder: Path) -> bool`, which tells whether `distribution_name(package_folder)` is in CLOSED_SERVICES. LAYOUT_PENDING is left as it is.
- tests/conventions/convention_scanner.py, class ConventionScanner, two new sync public methods under 'Publicly Exposed Methods':
  - `models_outside_the_library(self) -> List[str]`: one `f"{self.where(path, node)} {node.name}"` text for each class of a source folder of `source_folders(root)`, other than `backend/models/src` and the `src/` of a closed service, whose base is `BaseModel` or `RootModel` (a name, or the attribute `pydantic.BaseModel` / `pydantic.RootModel`), or the name of a class of `backend/models/src/erp_models/` that derives from one of them, directly or through other classes of `erp_models`; in the order the files are read.
  - `models_packages_outside_the_library(self) -> List[str]`: the sorted repository-relative paths (`backend/shared/x/src/erp_x/models`) of each `models/` folder directly under a package of a source folder other than `backend/models/src` and the `src/` of a closed service.
- `services_missing_layers(self) -> List[str]` changes: the package of an open service needs the layers of OPEN_SERVICE_LAYERS, the package of a closed service every layer of ALLOWED_IMPORTS (`models` included); the offender text stays `f"{package path} has no {layer}/"`.
- `models_outside_models(self)` keeps its behaviour.
- Repository checks: `tests/conventions/test_structure.py` asserts `not ConventionScanner(ROOT).models_outside_the_library()`, and `tests/conventions/test_layers.py` asserts `not ConventionScanner(ROOT).models_packages_outside_the_library()`.

### <a id="k06"></a>K06: Move the open packages' models into erp_models with the codemod

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K03](#k03), [K04](#k04), [K05](#k05) | [K07](#k07), [K08](#k08), [K09](#k09), [K10](#k10), [K11](#k11), [K12](#k12), [K13](#k13) |

**Files** (only this task may change them in its wave):

- `docs/tickets/T1.42/tests-evidences/model-moves.yaml`
- `backend/models/src/erp_models/`
- `backend/models/tests/`
- `backend/models/pyproject.toml`
- `backend/shared/config/src/`
- `backend/shared/config/tests/`
- `backend/shared/config/pyproject.toml`
- `backend/shared/context/src/`
- `backend/shared/context/tests/`
- `backend/shared/country-rules/src/`
- `backend/shared/country-rules/tests/`
- `backend/shared/logging/src/`
- `backend/shared/logging/tests/`
- `backend/shared/logging/pyproject.toml`
- `backend/shared/metering/src/`
- `backend/shared/metering/tests/`
- `backend/shared/outbox/src/`
- `backend/shared/outbox/tests/`
- `backend/shared/testing/src/`
- `backend/shared/testing/tests/`
- `backend/platform/src/`
- `backend/platform/tests/`
- `uv.lock`

**Done when:** These all pass:
- `python3 .claude/scripts/layout/move_modules.py docs/tickets/T1.42/tests-evidences/model-moves.yaml --check` exits 0.
- `uv run pytest tests/conventions -n 2`.
- `uv run --package erp-models pytest backend/models/tests -n 2`, and `uv run --package <pkg> pytest <folder>/tests -n 2` for erp-config, erp-context, erp-country-rules, erp-logging, erp-metering, erp-outbox, erp-testing and platform.
- `uv run mypy backend/models/src backend/shared/*/src backend/*/src plugins/*/src sdk/src`.
- `uv run ruff check backend plugins sdk tests`.
- `uv lock --check`.
- `docker build -f backend/platform/Dockerfile .`, where Docker is available.

**Brief:**

Move the models of the open packages' models/ layers into erp_models, by kind, and rewrite every import with the codemod of task K04. The models are the 31 model classes and 5 enums, with their exceptions and those of erp_testing. The packages are erp_config, erp_context, erp_country_rules, erp_logging, erp_metering, erp_outbox, erp_testing and erp_platform (backend/platform until T1.37 moves it). Sources: D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Models library', 'Exceptions', 'Enums'), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md. The closed devops service (backend/devops) keeps its own models and is not touched (D388, docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md).

Steps:
1. Write docs/tickets/T1.42/tests-evidences/model-moves.yaml: one `{from, to}` move per model module, enums module, exceptions file and error-family file, and per test file or folder that mirrors them (to backend/models/tests/&lt;kind>/...), from the files T1.41 left (`enums.py`, grouped `<model>_exceptions.py` and `<domain>_errors.py`) to the target modules of the interface below. Files whose names group several models are split by hand where one file holds models going to two kinds.
2. Run `python3 .claude/scripts/layout/move_modules.py docs/tickets/T1.42/tests-evidences/model-moves.yaml` once.
3. Fix what the codemod cannot do:
   - the `exceptions/__init__.py` and `enums` re-exports of each new package, with sorted `__all__`;
   - `erp_models.exceptions.errors` re-exporting every family;
   - no models/ package left in an open package;
   - every folder within five Python files (AGENT.md 'File shape', sub-folders by entity type);
   - erp_models importing no other package of the repository (shared_models_imports);
   - the import group comments (AGENT.md 'Imports').
4. Add `erp-models` to the dependencies and `[tool.uv.sources]` of backend/shared/config/pyproject.toml and backend/shared/logging/pyproject.toml, add to backend/models/pyproject.toml any runtime dependency the moved models need, then run `uv lock`.

Count the classes against the roadmap's 31 models and 5 enums and report any difference. Do not edit backend/models/importers.yaml: `ticket_tree.py integrate` redraws it with `python3 .github/scripts/models/importers.py write`. Do not edit READMEs or .graphify/ folders, which are the doc tasks'. Make the tests of task K03 (backend/models/tests/layout/test_moved_models.py) and the repository checks of task K02 pass, and change none of them; a wrong test goes back to its owner in blocked_by (TKT-19). If a file you need belongs to another task or ticket, report it in blocked_by.

Interface (pinned, LV-P0-03):
Target modules of erp_models (D576 kinds). Each class is defined in, and imported from, the module named. Each model's exceptions are imported from the `exceptions` package beside it (`<package>.exceptions`, in the grouped files `<model>_exceptions.py` of T1.41). Each folder's enums are in its `enums` module. Class names do not change.
- erp_models.configuration.config_sections.config_section: ConfigSection (was erp_models.events.usage_events)
- erp_models.configuration.platform_configs.platform_config: PlatformConfig (was erp_models.catalogs.countries)
- erp_models.configuration.context_configs.context_config: ContextConfig (was erp_models.outputs)
- erp_models.configuration.country_rules_configs.country_rules_config: CountryRulesConfig (was erp_models.schema)
- erp_models.context.request_contexts.request_context: RequestContext; erp_models.context.user_contexts.user_context: UserContext; erp_models.context.record_refs.record_ref: RecordRef (were erp_models.outputs)
- erp_models.context.rights_decisions.rights_decision: RightsDecision (was erp_context.models.rights)
- erp_models.context.enums: PolicyEffect, RefusalReason
- erp_models.catalogs.refusals.refusal_catalog: RefusalCatalog; erp_models.catalogs.refusals.refusal_code: RefusalCode (were erp_context.models.refusals)
- erp_models.catalogs.countries.country_pack: CountryPack; erp_models.catalogs.countries.country_rule: CountryRule; erp_models.catalogs.rule_versions.rule_version: RuleVersion (were erp_models.schema.requests and .rules)
- erp_models.schema.responses.problems.problem_details: ProblemDetails (was erp_models.context)
- erp_models.schema.responses.problems.problem: Problem (was erp_context.models.refusals)
- erp_models.schema.responses.health.health_status: HealthStatus; erp_models.schema.responses.health.enums: HealthState (were erp_models.configuration)
- erp_models.schema.budget_checks.budget_check: BudgetCheck; erp_models.schema.reservations.reservation: Reservation (were erp_models.schema.responses.metering)
- erp_models.schema.paid_calls.paid_call: PaidCall; erp_models.schema.settlements.settlement: Settlement (were erp_models.schema.responses.metering)
- erp_models.outputs.contracts.contract_change: ContractChange; erp_models.outputs.contracts.contract_report: ContractReport; erp_models.outputs.contracts.enums: ContractChangeKind (were erp_models.catalogs.refusals)
- erp_models.events.metering.usage_event: UsageEvent (was erp_models.schema.problems)
- erp_models.testing.postgres.postgres_connection: PostgresConnection; erp_models.testing.postgres.postgres_server_config: PostgresServerConfig
- erp_models.testing.stand_in.stand_in_answer: StandInAnswer; erp_models.testing.stand_in.stand_in_request: StandInRequest; erp_models.testing.stand_in.stand_in_route: StandInRoute; erp_models.testing.stand_in.enums: HttpMethod
- erp_models.testing.synthetic.synthetic_catalog: SyntheticCatalog; erp_models.testing.synthetic.synthetic_company: SyntheticCompany; erp_models.testing.synthetic.synthetic_user: SyntheticUser (were erp_models.testing.postgres.*)
Error families, each in its `<domain>_errors.py` and all re-exported by `erp_models.exceptions.errors`: exceptions/errors/access_errors.py (SEAccessDeniedError, SEAccessNoCompanyError, SEAccessNoUserError and their base, from erp_context); exceptions/errors/country_rules_errors.py (SECountryRulesError, SECountryRuleNotFoundError, SECountryRuleNotInForceError, SECountryPackNotFoundError); exceptions/errors/metering_errors.py (SEMeteringError, SEMeteringBudgetExhaustedError, SEMeteringReservationRefusedError, SEMeteringServerUnavailableError, SEMeteringUsageEventNotWrittenError); exceptions/errors/outbox_errors.py (SEOutboxError, SEOutboxPublishError, SEOutboxStoreError); exceptions/errors/open_api_document_errors.py (SEOpenApiDocumentError, SEOpenApiDocumentUnreadableError, from platform); and, in the sub-folder that keeps exceptions/errors/ within five files, exceptions/errors/configuration/app_config_errors.py (SEAppConfigError, SEAppConfigInvalidError, SEAppConfigUnreadableError, SEAppConfigMissingDefaultError, SEAppConfigUnknownOverrideError) and exceptions/errors/configuration/logging_errors.py (SELoggingSetupError, SELoggingConfigInvalidError, SELoggingConfigUnreadableError). The error families of erp_testing (SEPostgresTestServerError, SEStandInServerError, SESyntheticDataError and their subclasses) go to erp_models.testing.postgres.exceptions, erp_models.testing.stand_in.exceptions and erp_models.testing.synthetic.exceptions.
Removed packages: erp_models.events.usage_events, erp_context.models, erp_models.outputs.contracts, erp_models.schema.responses, erp_models.schema.health_status, erp_outbox.models, erp_models.testing.postgres, erp_platform.models.
The moves are written in docs/tickets/T1.42/tests-evidences/model-moves.yaml and run with `python3 .claude/scripts/layout/move_modules.py docs/tickets/T1.42/tests-evidences/model-moves.yaml`. The tests of the moved models move with them, to backend/models/tests/ mirroring the new modules.

### <a id="k07"></a>K07: READMEs and graphs of erp-config, erp-logging, erp-lifecycle and erp-outbox

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 4 | [K06](#k06) | none |

**Files** (only this task may change them in its wave):

- `backend/shared/config/README.md`
- `backend/shared/config/.graphify/`
- `backend/shared/logging/README.md`
- `backend/shared/logging/.graphify/`
- `backend/shared/lifecycle/README.md`
- `backend/shared/lifecycle/.graphify/`
- `backend/shared/outbox/README.md`
- `backend/shared/outbox/.graphify/`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/shared/config`, `--folder backend/shared/logging`, `--folder backend/shared/lifecycle` and `--folder backend/shared/outbox` each print nothing.

**Brief:**

Update the READMEs of the libraries config, logging, lifecycle and outbox after T1.42, and redraw their graphs (TKT-29, the `readme` skill in .claude/skills/readme/, with the root README.md as model). Sources: D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Models library') and D438 (docs/specs/06-decisions/technical/d438-repository-layout.md), with docs/technical/architecture/repository-layout.md as the design page.

What changed for each:
- erp_config: its ConfigSection and its exceptions moved to erp_models.configuration, its loading errors to erp_models.exceptions.errors.configuration, and erp-config now depends on erp-models.
- erp_logging: its errors moved to erp_models.exceptions.errors.configuration, and it now depends on erp-models.
- erp_outbox: its error family moved to erp_models.exceptions.errors.
- erp_lifecycle: no code change. Check its README and graph are still fresh.

In each README, rewrite the Structure tree (no models/ folder left), the How it works steps and their links, and the Mermaid diagram where it names a models package. Then run `python3 .claude/scripts/docs/readmes.py graph --folder <folder>`. The moves are in docs/tickets/T1.42/tests-evidences/model-moves.yaml. Do not edit the container READMEs backend/README.md or backend/shared/README.md, which `ticket_tree.py integrate` redraws.

### <a id="k08"></a>K08: READMEs and graphs of erp-context, erp-country-rules, erp-metering, erp-testing and packs/countries

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 4 | [K06](#k06) | none |

**Files** (only this task may change them in its wave):

- `backend/shared/context/README.md`
- `backend/shared/context/.graphify/`
- `backend/shared/country-rules/README.md`
- `backend/shared/country-rules/.graphify/`
- `backend/shared/metering/README.md`
- `backend/shared/metering/.graphify/`
- `backend/shared/testing/README.md`
- `backend/shared/testing/.graphify/`
- `packs/countries/README.md`
- `packs/countries/.graphify/`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder <folder>` prints nothing for each of backend/shared/context, backend/shared/country-rules, backend/shared/metering, backend/shared/testing and packs/countries.

**Brief:**

Update the READMEs of the libraries context, country-rules, metering and testing, and of packs/countries, after T1.42, and redraw their graphs (TKT-29, the `readme` skill in .claude/skills/readme/, with the root README.md as model). Sources: D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Models library') and D438 (docs/specs/06-decisions/technical/d438-repository-layout.md), with docs/technical/architecture/repository-layout.md as the design page.

What changed for each:
- erp_context: RequestContext, UserContext, RecordRef, RightsDecision and the enums PolicyEffect and RefusalReason moved to erp_models.context, ContextConfig to erp_models.configuration, RefusalCatalog and RefusalCode to erp_models.catalogs.refusals, Problem to erp_models.schema.problems, and the access errors to erp_models.exceptions.errors.
- erp_country_rules: CountryPack, CountryRule and RuleVersion moved to erp_models.catalogs.countries, CountryRulesConfig to erp_models.configuration, and its error family to erp_models.exceptions.errors.
- erp_metering: PaidCall and Settlement moved to erp_models.schema.requests.metering, BudgetCheck and Reservation to erp_models.schema.responses.metering, UsageEvent to erp_models.events.usage_events, and its errors to erp_models.exceptions.errors.
- erp_testing: its models, enum and error families moved to erp_models.testing.postgres, stand_in and synthetic.
- packs/countries/README.md: it names the country-pack models' old path.

In each README, rewrite the Structure tree, the How it works steps and links, and the Mermaid diagram. Then run `python3 .claude/scripts/docs/readmes.py graph --folder <folder>` (a folder with no code keeps its line `> No code graph: <why>`). The moves are in docs/tickets/T1.42/tests-evidences/model-moves.yaml. Do not edit the container READMEs backend/README.md, backend/shared/README.md or packs/README.md, which `ticket_tree.py integrate` redraws.

### <a id="k09"></a>K09: README and graph of the platform service

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 4 | [K06](#k06) | none |

**Files** (only this task may change them in its wave):

- `backend/platform/README.md`
- `backend/platform/.graphify/`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/platform` prints nothing.

**Brief:**

Update backend/platform/README.md after T1.42, and redraw its graph (TKT-29, the `readme` skill in .claude/skills/readme/, with the root README.md as model). The service has no models layer any more, and holds the layers api, service and storage (D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Services' and 'Models library'; D438, docs/specs/06-decisions/technical/d438-repository-layout.md; docs/technical/architecture/repository-layout.md).

Where its models went:
- PlatformConfig to erp_models.configuration;
- ContractChange, ContractReport and ContractChangeKind to erp_models.outputs.contracts;
- HealthStatus and HealthState to erp_models.schema.health_status;
- ProblemDetails to erp_models.schema.problems;
- the OpenAPI document errors to erp_models.exceptions.errors.

Rewrite the Structure tree, the layer description, the How it works steps and links, and the Mermaid diagram. Then run `python3 .claude/scripts/docs/readmes.py graph --folder backend/services/platform`. The moves are in docs/tickets/T1.42/tests-evidences/model-moves.yaml. Do not edit backend/services/README.md or backend/README.md, which `ticket_tree.py integrate` redraws.

### <a id="k10"></a>K10: AGENT.md: the Models library section and the models rules

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 4 | [K05](#k05), [K06](#k06) | [K13](#k13) |

**Files** (only this task may change them in its wave):

- `AGENT.md`

**Done when:** `grep -c '^## Models library' AGENT.md` prints 1, and `uv run pytest tests/layout -n 2` passes.

**Brief:**

Write AGENT.md's new '## Models library' section and bring its other mentions of a service's models layer into line with T1.42. D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Consequences': 'a new Models library section, and no Pydantic model outside backend/models/src/ except in backend/devops/ (T1.42)'), D388 (docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) and D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) apply, with docs/technical/architecture/repository-layout.md as the design page.

The section says:
- backend/models/src/erp_models/ is the one models library of the open product. Every Pydantic model, enum and model exception is defined there once, by kind, never by the package that uses it. The kinds are base, exceptions (with errors/ for the error families), ids, money, times, idempotency, paging, events, catalogs/&lt;domain>, configuration, context, schema/requests/&lt;domain>, schema/responses/&lt;domain>, outputs/&lt;domain>, records/&lt;domain> and testing/&lt;domain>. A new kind comes with a decision.
- Each folder's enums are in one enums.py, and a model's exceptions in exceptions/&lt;model>_exceptions.py.
- backend/models/importers.yaml maps each module to the packages that import it. It is generated by `python3 .github/scripts/models/importers.py write`, never edited by hand, and checked by tests/ci/models/test_model_importers.py.
- An open service holds the layers api, service and storage. Only the closed devops service keeps its own models/ package (backend/devops until T1.37 moves it).

Update these places to match: the Layout table row of src/&lt;service_pkg>/models/, the sentence on shared models, 'src/models/ means...', the 'Rules a test enforces' bullet 'A Pydantic model outside src/models/' (now: outside backend/models/src/, except in the closed service, and a models/ package in an open package), and the 'Pydantic models' section. Write plain British English with no em dashes (AGENT.md 'Formatting and prose'). Change only what T1.42 makes true: the rules of T1.37 to T1.41 already in AGENT.md stay as they are.

### <a id="k11"></a>K11: docs/technical pages that name a moved model

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 6 | [K06](#k06), [K13](#k13) | none |

**Files** (only this task may change them in its wave):

- `docs/technical/architecture/configuration.md`
- `docs/technical/data/data-model.md`
- `docs/technical/delivery/tests-and-traceability.md`
- `docs/technical/architecture/backend.md`
- `docs/technical/architecture/repository-layout.md`

**Done when:** `uv run pytest tests/layout -n 2` passes, and `grep -rn 'erp_\(config\|context\|country_rules\|logging\|metering\|outbox\|testing\|platform\)\.models' docs/technical` prints nothing.

**Brief:**

Update the pages of docs/technical/ that name a model that T1.42 moves, so that no page contradicts the code. D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Consistent at each step'), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and D388 (docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) apply. The new module of each model is in docs/tickets/T1.42/tests-evidences/model-moves.yaml and in the interface of task K06 of docs/tickets/T1.42/PLAN.md.

The pages:
- docs/technical/architecture/configuration.md: the configuration models (ConfigSection, PlatformConfig, ContextConfig, CountryRulesConfig) are now in erp_models.configuration.
- docs/technical/data/data-model.md: models are Pydantic classes of erp_models by kind. Name the kinds that now hold models.
- docs/technical/delivery/tests-and-traceability.md: the erp_testing models (PostgresServerConfig, PostgresConnection, StandInRoute, StandInRequest, StandInAnswer, HttpMethod, SyntheticCatalog, SyntheticCompany, SyntheticUser) are now in erp_models.testing.&lt;domain>, while StandInServer, SyntheticCompanyContext and the fixtures stay in erp_testing. Also the new conventions rules: models_outside_the_library and models_packages_outside_the_library.
- docs/technical/architecture/backend.md: CountryPack, CountryRule, RuleVersion and CountryRulesConfig now in erp_models.
- docs/technical/architecture/repository-layout.md: the 'Today' section, where every model of the open product is now in erp_models, importers.yaml is generated, and the conventions rules hold.

Keep each page's shape and its 'Last reviewed' line, dated 2026-11-29 (T1.42). Write plain British English with no em dashes. Do not touch docs/technical/delivery/ci-cd-and-stages.md, which ticket T1.19 holds, nor docs/specs/, which is read-only.

### <a id="k12"></a>K12: README and graph of backend/models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 4 | [K06](#k06) | none |

**Files** (only this task may change them in its wave):

- `backend/models/README.md`
- `backend/models/.graphify/`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/models` prints nothing.

**Brief:**

Update backend/models/README.md for the models library after T1.42, and redraw its graph (TKT-29, the `readme` skill in .claude/skills/readme/, with the root README.md as model). Sources: D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Models library', 'importers.yaml'), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md), D388 (docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) and docs/technical/architecture/repository-layout.md.

The README explains:
- the kinds and what each now holds (configuration, context, catalogs/refusals and catalogs/countries, schema/requests and schema/responses, outputs/contracts, events/metering, testing/postgres, stand_in and synthetic, exceptions/errors);
- the rule 'defined once, by kind, never by the package that uses it' and why a company needs it;
- importers.yaml, its generator and its test;
- the Mermaid diagram in How it works;
- the Structure tree, one comment per entry.

The moves are listed in docs/tickets/T1.42/tests-evidences/model-moves.yaml. Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/models`. Do not edit backend/models/importers.yaml, nor the container READMEs (backend/, backend/shared/, backend/): `ticket_tree.py integrate` redraws them (TKT-16, TKT-29).

### <a id="k13"></a>K13: Fix the dead links and paths left by the model moves (backend/shared/entities/README.md, AGENT.md)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 5 | [K06](#k06), [K10](#k10) | [K11](#k11) |

**Files** (only this task may change them in its wave):

- `AGENT.md`
- `backend/shared/entities/README.md`

**Done when:** python3 .claude/scripts/docs/readmes.py check prints nothing for backend/shared/entities, and every relative link of the README resolves to a file on disk. AGENT.md names no `backend` path.

**Brief:**

Fix the links that T1.42's moves left dead in backend/shared/entities/README.md. Line 99 links operation_not_supported_errors.py at backend/models/src/erp_models/exceptions/errors/operations/operation_not_supported_errors.py; the file now lives at backend/models/src/erp_models/exceptions/errors/operations/operation_not_supported_errors.py. Check every other relative link of the README the same way, against the files on disk and docs/tickets/T1.42/tests-evidences/model-moves.yaml, and fix the dead ones. Change no prose beyond the links. Standing OK of the owner (2026-12-01): any other README of backend/models or backend/shared whose links T1.42's moves left dead is added to this task's files. Also correct AGENT.md lines 39 and 110, which K10 wrote from a brief planned before T1.37: they say the closed devops service is at `backend/services/devops`, 'until T1.37 moves it'. T1.37 is done and devops lives at `backend/devops` (D576): write `backend/devops` and drop the 'until T1.37' clauses. Change nothing else in AGENT.md.

Interface: backend/shared/entities/README.md links every moved model, enum and exception at its new path under backend/models/src/erp_models/, and AGENT.md names the devops service at backend/devops.

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Tests of the module-move codemod",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/harness/layout/moves/test_module_move_plan_reader.py",
      "tests/harness/layout/moves/test_dotted_names.py",
      "tests/harness/layout/moves/test_import_rewriter.py",
      "tests/harness/layout/moves/test_module_mover.py",
      "tests/harness/layout/moves/test_move_modules_command.py",
      "tests/harness/layout/moves/modules/test_dotted_names.py",
      "tests/harness/layout/moves/test_module_import_rewriter.py",
      "tests/harness/layout/moves/modules/test_module_import_rewriter.py",
      "tests/harness/layout/moves/modules/test_module_move_plan_reader.py",
      "tests/harness/layout/moves/modules/test_module_mover.py",
      "tests/harness/layout/moves/modules/test_move_modules_command.py",
      "tests/harness/layout/moves/modules/test_import_rewriter.py"
    ],
    "brief": "Write the tests of the harness codemod that moves modules and rewrites their imports. T1.42 uses it to move the models of the open packages into erp_models by kind, as D576 decides (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Consequences': 'T1.38 and T1.41 to T1.43 rewrite the module paths of the enums, exceptions and models they move'), within the layout of D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md. Rules: AGENT.md 'Tests' and 'Harness code' (TKT-33). The tests import the classes, since .claude/scripts is on pytest's pythonpath, and run the command file as a child process with sys.executable. They build small trees in tmp_path and use no mocks. Each file has one Test<Subject> class, and tests are named as sentences.\n\nCover these cases:\n- The plan reader: a valid plan keeps its order. Each of these is SEModuleMovePlanUnreadableError: a missing file, a file that is not YAML, a missing `moves` key, an entry without `from` or `to`.\n- DottedNames: the src, package-folder, __init__.py, package-tests and root-tests examples of the interface, and None outside src/ and tests/.\n- ImportRewriter: `import a.b`, `import a.b as c`, single-line and parenthesised `from a.b import X, Y`, the longest prefix winning on whole dotted parts (`a.bc` is not `a.b`), a from-import split into two statements when its names re-exported by an old package go to two modules, indentation kept, a string literal equal to or starting with an old module rewritten, relative imports and unrelated text untouched, unchanged text when nothing matches.\n- ModuleMover: a file move and a folder move with an importer in another package rewritten; an empty `__init__.py` created in new src/ package folders and never under tests/; empty source folders removed; a `tests.` import rewritten only for files of the move's own package root; each conflict case raises SEModuleMoveConflictError; a second apply returns [].\n- The command: apply prints the changed paths and exits 0; --check exits 1 with `<from> -> <to>` lines while moves are pending and 0 after; a bad plan exits 1; wrong arguments exit 2.\n\nProve the files load with `uv run --all-packages pytest --collect-only -q <files>`. The only error expected is the import of the modules not written yet, which the interface below names (TKT-4).\n\nInterface (pinned, LV-P0-03):\nHarness code (TKT-33, AGENT.md 'Harness code'): standard library and yaml only, data holders are frozen dataclasses in models/, exceptions in models/exceptions/ one class per file, no module docstring, a Google docstring on every definition, every class under .claude/scripts/erp_harness/layout/.\n- erp_harness/layout/models/module_move.py: `@dataclass(frozen=True) class ModuleMove` with the fields `source: str` and `target: str`, repository-relative POSIX paths of a `.py` file or a package folder under a package's `src/<pkg>/` or `tests/` folder; a file moves to a file, a folder to a folder.\n- erp_harness/layout/models/exceptions/__init__.py re-exports through a sorted `__all__`: `SEModuleMoveError(Exception)` (se_module_move_error.py, the base); `SEModuleMovePlanUnreadableError(SEModuleMoveError)` (se_module_move_plan_unreadable_error.py: the plan file is missing, is not YAML, or is not `{\"moves\": [{\"from\": str, \"to\": str}, ...]}`); `SEModuleMoveConflictError(SEModuleMoveError)` (se_module_move_conflict_error.py: a source and its target are both missing, or both exist, or two moves share a target).\n- erp_harness/layout/moves/module_move_plan_reader.py: `class ModuleMovePlanReader`; `__init__(self, logger: Optional[Logger] = None) -> None`; `read(self, path: Path) -> List[ModuleMove]` returns the moves in file order and raises SEModuleMovePlanUnreadableError.\n- erp_harness/layout/moves/dotted_names.py: `class DottedNames`; `__init__(self, logger: Optional[Logger] = None) -> None`; `module_of(self, path: str) -> Optional[str]`: `backend/models/src/erp_models/context/user_contexts/user_context.py` -> `erp_models.context.user_contexts.user_context`, a package folder or its `__init__.py` -> the package's dotted name, `backend/shared/context/tests/models/context/helpers.py` -> `tests.models.context.helpers`, `tests/conventions/helpers.py` -> `tests.conventions.helpers`, None for a path under no `src/` or `tests/`; `package_root_of(self, path: str) -> Optional[str]`: the folder that holds the path's `src/` or `tests/` (`backend/shared/context`), `\"\"` for the repository's own `tests/`, None otherwise.\n- erp_harness/layout/moves/import_rewriter.py: `class ImportRewriter`; `__init__(self, modules: Dict[str, str], names: Dict[Tuple[str, str], str], logger: Optional[Logger] = None) -> None`, where `modules` maps an old dotted module or package to its new one (matched on whole dotted parts, the longest first) and `names` maps `(old package, imported name)` to the new module of a name that an old package re-exports from a module that moves elsewhere; `rewrite(self, text: str) -> str` rewrites absolute `import a.b`, `import a.b as c` and `from a.b import X, Y` statements, single-line or parenthesised, splits a from-import whose names go to several modules into one statement per new module in the order the names first appear, keeps the statement's indentation, rewrites a string literal whose whole value is an old dotted module or starts with one followed by `.`, leaves relative imports and every other text as written, and returns a text equal to its input when nothing matched.\n- erp_harness/layout/moves/module_mover.py: `class ModuleMover`; `SCANNED: ClassVar[Tuple[str, ...]] = (\"backend\", \"plugins\", \"sdk\", \"tests\")`, the folders whose `.py` files are rewritten; `SKIPPED: ClassVar[FrozenSet[str]] = frozenset({\".git\", \".venv\", \"node_modules\", \"__pycache__\", \"worktrees\"})`; `__init__(self, root: Path, logger: Optional[Logger] = None) -> None`; `pending(self, moves: List[ModuleMove]) -> List[ModuleMove]` returns the moves whose source exists and whose target does not (a move whose source is gone and whose target exists is done) and raises SEModuleMoveConflictError for any other case; `rewriter(self, moves: List[ModuleMove]) -> ImportRewriter` builds the two mappings from the moves and from the re-exports (`from x import A`, `from .x import A`) of the moved packages' `__init__.py` files, read before the move; `apply(self, moves: List[ModuleMove]) -> List[str]` moves each pending source to its target, creates the parent folders and an empty `__init__.py` in each new package folder under a `src/` (never under `tests/`), removes the source folders left empty, rewrites every `.py` file under SCANNED outside SKIPPED folders (a `tests.` import only in the files that sat, before the move, under the same package root as the move's source), and returns the sorted repository-relative paths of the files moved or changed; a second run of the same moves changes nothing and returns `[]`.\n- erp_harness/layout/commands/move_modules_command.py: `class MoveModulesCommand(HarnessCommand)`; `USAGE: ClassVar[str] = \"usage: move_modules.py <plan.yaml> [--root <repo root>] [--check]\"`; `__init__(self, root: Optional[Path] = None, logger: Optional[Logger] = None) -> None`, the root defaulting to `HarnessCommand.REPOSITORY`; `handle(self, argv: List[str]) -> int` applies the plan, prints each changed path on its own line and exits 0; with `--check` it changes nothing, prints each pending move as `<from> -> <to>` and exits 1 when one is pending, 0 otherwise; it prints the error's message and exits 1 on SEModuleMoveError, and prints USAGE to stderr and exits 2 on wrong arguments; a relative plan path is read from the root.\n- .claude/scripts/layout/move_modules.py: the command file, in the shape of `.claude/scripts/docs/readmes.py` (shebang, `sys.path.insert(0, str(Path(__file__).resolve().parents[1]))`, then `sys.exit(MoveModulesCommand().main(sys.argv[1:]))`).",
    "done_when": "`uv run --all-packages pytest --collect-only -q tests/harness/layout/moves` reports only the import errors of the erp_harness.layout modules the interface names, and nothing else.",
    "interface": "Harness code (TKT-33, AGENT.md 'Harness code'): standard library and yaml only, data holders are frozen dataclasses in models/, exceptions in models/exceptions/ one class per file, no module docstring, a Google docstring on every definition, every class under .claude/scripts/erp_harness/layout/.\n- erp_harness/layout/models/module_move.py: `@dataclass(frozen=True) class ModuleMove` with the fields `source: str` and `target: str`, repository-relative POSIX paths of a `.py` file or a package folder under a package's `src/<pkg>/` or `tests/` folder; a file moves to a file, a folder to a folder.\n- erp_harness/layout/models/exceptions/__init__.py re-exports through a sorted `__all__`: `SEModuleMoveError(Exception)` (se_module_move_error.py, the base); `SEModuleMovePlanUnreadableError(SEModuleMoveError)` (se_module_move_plan_unreadable_error.py: the plan file is missing, is not YAML, or is not `{\"moves\": [{\"from\": str, \"to\": str}, ...]}`); `SEModuleMoveConflictError(SEModuleMoveError)` (se_module_move_conflict_error.py: a source and its target are both missing, or both exist, or two moves share a target).\n- erp_harness/layout/moves/module_move_plan_reader.py: `class ModuleMovePlanReader`; `__init__(self, logger: Optional[Logger] = None) -> None`; `read(self, path: Path) -> List[ModuleMove]` returns the moves in file order and raises SEModuleMovePlanUnreadableError.\n- erp_harness/layout/moves/dotted_names.py: `class DottedNames`; `__init__(self, logger: Optional[Logger] = None) -> None`; `module_of(self, path: str) -> Optional[str]`: `backend/models/src/erp_models/context/user_contexts/user_context.py` -> `erp_models.context.user_contexts.user_context`, a package folder or its `__init__.py` -> the package's dotted name, `backend/shared/context/tests/models/context/helpers.py` -> `tests.models.context.helpers`, `tests/conventions/helpers.py` -> `tests.conventions.helpers`, None for a path under no `src/` or `tests/`; `package_root_of(self, path: str) -> Optional[str]`: the folder that holds the path's `src/` or `tests/` (`backend/shared/context`), `\"\"` for the repository's own `tests/`, None otherwise.\n- erp_harness/layout/moves/import_rewriter.py: `class ImportRewriter`; `__init__(self, modules: Dict[str, str], names: Dict[Tuple[str, str], str], logger: Optional[Logger] = None) -> None`, where `modules` maps an old dotted module or package to its new one (matched on whole dotted parts, the longest first) and `names` maps `(old package, imported name)` to the new module of a name that an old package re-exports from a module that moves elsewhere; `rewrite(self, text: str) -> str` rewrites absolute `import a.b`, `import a.b as c` and `from a.b import X, Y` statements, single-line or parenthesised, splits a from-import whose names go to several modules into one statement per new module in the order the names first appear, keeps the statement's indentation, rewrites a string literal whose whole value is an old dotted module or starts with one followed by `.`, leaves relative imports and every other text as written, and returns a text equal to its input when nothing matched.\n- erp_harness/layout/moves/module_mover.py: `class ModuleMover`; `SCANNED: ClassVar[Tuple[str, ...]] = (\"backend\", \"plugins\", \"sdk\", \"tests\")`, the folders whose `.py` files are rewritten; `SKIPPED: ClassVar[FrozenSet[str]] = frozenset({\".git\", \".venv\", \"node_modules\", \"__pycache__\", \"worktrees\"})`; `__init__(self, root: Path, logger: Optional[Logger] = None) -> None`; `pending(self, moves: List[ModuleMove]) -> List[ModuleMove]` returns the moves whose source exists and whose target does not (a move whose source is gone and whose target exists is done) and raises SEModuleMoveConflictError for any other case; `rewriter(self, moves: List[ModuleMove]) -> ImportRewriter` builds the two mappings from the moves and from the re-exports (`from x import A`, `from .x import A`) of the moved packages' `__init__.py` files, read before the move; `apply(self, moves: List[ModuleMove]) -> List[str]` moves each pending source to its target, creates the parent folders and an empty `__init__.py` in each new package folder under a `src/` (never under `tests/`), removes the source folders left empty, rewrites every `.py` file under SCANNED outside SKIPPED folders (a `tests.` import only in the files that sat, before the move, under the same package root as the move's source), and returns the sorted repository-relative paths of the files moved or changed; a second run of the same moves changes nothing and returns `[]`.\n- erp_harness/layout/commands/move_modules_command.py: `class MoveModulesCommand(HarnessCommand)`; `USAGE: ClassVar[str] = \"usage: move_modules.py <plan.yaml> [--root <repo root>] [--check]\"`; `__init__(self, root: Optional[Path] = None, logger: Optional[Logger] = None) -> None`, the root defaulting to `HarnessCommand.REPOSITORY`; `handle(self, argv: List[str]) -> int` applies the plan, prints each changed path on its own line and exits 0; with `--check` it changes nothing, prints each pending move as `<from> -> <to>` and exits 1 when one is pending, 0 otherwise; it prints the error's message and exits 1 on SEModuleMoveError, and prints USAGE to stderr and exits 2 on wrong arguments; a relative plan path is read from the root.\n- .claude/scripts/layout/move_modules.py: the command file, in the shape of `.claude/scripts/docs/readmes.py` (shebang, `sys.path.insert(0, str(Path(__file__).resolve().parents[1]))`, then `sys.exit(MoveModulesCommand().main(sys.argv[1:]))`).",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Tests of the models-library and open-service-layer conventions",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/conventions/layouts/test_models_library.py",
      "tests/conventions/test_structure.py",
      "tests/conventions/test_layers.py",
      "tests/conventions/scanner/test_convention_scanner.py",
      "tests/conventions/scanner/test_new_packages.py",
      "tests/conventions/layouts/test_new_layout_services.py"
    ],
    "brief": "Write the tests of the two conventions rules of T1.42 (D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Models library' and 'Consequences'). The first: no Pydantic model outside backend/models/src/, except in the closed devops service (D388, docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md). The second: an open service holds the layers api, service and storage, and no open package has a models/ package. See also D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md. Rules: AGENT.md 'Tests'. The folder tests/conventions/ holds 5 Python files already, so the new test class goes in tests/conventions/layouts/test_models_library.py (class TestModelsLibrary). Build small trees in tmp_path, in the style of tests/conventions/layouts/test_new_layout_services.py, with a pyproject.toml naming each package's distribution: `devops` for the closed service, other names for open ones.\n\nCases:\n- A Pydantic model in a library src, in an open service's api layer, and in an open service's models layer is reported, with the text `<path>:<line> <ClassName>`.\n- A subclass of a class that erp_models defines on BaseModel (for example FrozenErpModel, in a tmp backend/models/src/erp_models/base/frozen_erp_model.py), directly or through two levels, is reported in a library.\n- A model in backend/models/src and one in the closed service's src are not reported.\n- A plain class or a StrEnum is not reported.\n- A models/ folder under a library's or an open service's package is reported by models_packages_outside_the_library; one under the closed service is not.\n- An open service with api, service and storage and no models passes services_missing_layers. A closed service without models/ is reported as `<package> has no models/`.\n\nUpdate test_convention_scanner.py: add the two new rules to RULES, drop `models/` from CLEAN_SERVICE, since an open service has no models layer now, and add a caught-violation case for each new rule. Update test_new_packages.py the same way if its list of rules must cover the new ones. Update test_new_layout_services.py so that its service fixtures hold api, service and storage only. Add the repository checks: in tests/conventions/test_structure.py, `test_no_pydantic_model_outside_the_models_library` asserting `not ConventionScanner(ROOT).models_outside_the_library()`; in tests/conventions/test_layers.py, `test_no_open_package_has_a_models_package` asserting `not ConventionScanner(ROOT).models_packages_outside_the_library()`. These two fail until task K06 moves the models, which is expected. Prove the files load with `uv run --all-packages pytest --collect-only -q <files>` (TKT-4).\n\nInterface (pinned, LV-P0-03):\n- tests/conventions/helpers.py gains `CLOSED_SERVICES: FrozenSet[str] = frozenset({\"devops\"})`, the distribution names of the closed services (D388), which keep a models layer; `OPEN_SERVICE_LAYERS: Tuple[str, ...] = (\"api\", \"service\", \"storage\")`; and `def closed_service(package_folder: Path) -> bool`, which tells whether `distribution_name(package_folder)` is in CLOSED_SERVICES. LAYOUT_PENDING is left as it is.\n- tests/conventions/convention_scanner.py, class ConventionScanner, two new sync public methods under 'Publicly Exposed Methods':\n  - `models_outside_the_library(self) -> List[str]`: one `f\"{self.where(path, node)} {node.name}\"` text for each class of a source folder of `source_folders(root)`, other than `backend/models/src` and the `src/` of a closed service, whose base is `BaseModel` or `RootModel` (a name, or the attribute `pydantic.BaseModel` / `pydantic.RootModel`), or the name of a class of `backend/models/src/erp_models/` that derives from one of them, directly or through other classes of `erp_models`; in the order the files are read.\n  - `models_packages_outside_the_library(self) -> List[str]`: the sorted repository-relative paths (`backend/shared/x/src/erp_x/models`) of each `models/` folder directly under a package of a source folder other than `backend/models/src` and the `src/` of a closed service.\n- `services_missing_layers(self) -> List[str]` changes: the package of an open service needs the layers of OPEN_SERVICE_LAYERS, the package of a closed service every layer of ALLOWED_IMPORTS (`models` included); the offender text stays `f\"{package path} has no {layer}/\"`.\n- `models_outside_models(self)` keeps its behaviour.\n- Repository checks: `tests/conventions/test_structure.py` asserts `not ConventionScanner(ROOT).models_outside_the_library()`, and `tests/conventions/test_layers.py` asserts `not ConventionScanner(ROOT).models_packages_outside_the_library()`.",
    "done_when": "`uv run --all-packages pytest --collect-only -q tests/conventions/layouts tests/conventions/scanner tests/conventions/test_structure.py tests/conventions/test_layers.py` collects with no error.",
    "interface": "- tests/conventions/helpers.py gains `CLOSED_SERVICES: FrozenSet[str] = frozenset({\"devops\"})`, the distribution names of the closed services (D388), which keep a models layer; `OPEN_SERVICE_LAYERS: Tuple[str, ...] = (\"api\", \"service\", \"storage\")`; and `def closed_service(package_folder: Path) -> bool`, which tells whether `distribution_name(package_folder)` is in CLOSED_SERVICES. LAYOUT_PENDING is left as it is.\n- tests/conventions/convention_scanner.py, class ConventionScanner, two new sync public methods under 'Publicly Exposed Methods':\n  - `models_outside_the_library(self) -> List[str]`: one `f\"{self.where(path, node)} {node.name}\"` text for each class of a source folder of `source_folders(root)`, other than `backend/models/src` and the `src/` of a closed service, whose base is `BaseModel` or `RootModel` (a name, or the attribute `pydantic.BaseModel` / `pydantic.RootModel`), or the name of a class of `backend/models/src/erp_models/` that derives from one of them, directly or through other classes of `erp_models`; in the order the files are read.\n  - `models_packages_outside_the_library(self) -> List[str]`: the sorted repository-relative paths (`backend/shared/x/src/erp_x/models`) of each `models/` folder directly under a package of a source folder other than `backend/models/src` and the `src/` of a closed service.\n- `services_missing_layers(self) -> List[str]` changes: the package of an open service needs the layers of OPEN_SERVICE_LAYERS, the package of a closed service every layer of ALLOWED_IMPORTS (`models` included); the offender text stays `f\"{package path} has no {layer}/\"`.\n- `models_outside_models(self)` keeps its behaviour.\n- Repository checks: `tests/conventions/test_structure.py` asserts `not ConventionScanner(ROOT).models_outside_the_library()`, and `tests/conventions/test_layers.py` asserts `not ConventionScanner(ROOT).models_packages_outside_the_library()`.",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Test that every moved model, enum and error family sits in erp_models by kind",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/models/tests/layout/test_moved_models.py"
    ],
    "brief": "Write backend/models/tests/layout/test_moved_models.py (class TestMovedModels). It checks acceptance criterion 1 of T1.42: every model, enum and exception of the open packages is in erp_models, by the kinds D576 lists (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Models library'; docs/technical/architecture/repository-layout.md; D438, docs/specs/06-decisions/technical/d438-repository-layout.md). Rules: AGENT.md 'Tests'. Use pytest.mark.parametrize over (module, class name) pairs, with importlib and no mocks.\n\nCases:\n- Each of the 31 models is a subclass of pydantic.BaseModel in its module, and each of the 5 enums a subclass of enum.StrEnum.\n- Each listed error family name can be imported from erp_models.exceptions.errors and is a subclass of Exception.\n- Each old models package is gone: `importlib.util.find_spec(name) is None` for erp_models.events.usage_events, erp_context.models, erp_models.outputs.contracts, erp_models.schema.responses, erp_models.schema.health_status, erp_outbox.models, erp_models.testing.postgres and erp_platform.models (wrap find_spec so that a missing parent package counts as gone).\n- Each model's exceptions package (`<package of the model>.exceptions`) can be imported.\n\nThe test fails until task K06 moves the code, which is expected. Prove the file loads with `uv run --all-packages pytest --collect-only -q backend/models/tests/layout/test_moved_models.py` (TKT-4).\n\nInterface (pinned, LV-P0-03):\nTarget modules of erp_models (D576 kinds). Each class is defined in, and imported from, the module named. Each model's exceptions are imported from the `exceptions` package beside it (`<package>.exceptions`, in the grouped files `<model>_exceptions.py` of T1.41). Each folder's enums are in its `enums` module. Class names do not change.\n- erp_models.configuration.config_sections.config_section: ConfigSection (was erp_models.events.usage_events)\n- erp_models.configuration.platform_configs.platform_config: PlatformConfig (was erp_models.catalogs.countries)\n- erp_models.configuration.context_configs.context_config: ContextConfig (was erp_models.outputs)\n- erp_models.configuration.country_rules_configs.country_rules_config: CountryRulesConfig (was erp_models.schema)\n- erp_models.context.request_contexts.request_context: RequestContext; erp_models.context.user_contexts.user_context: UserContext; erp_models.context.record_refs.record_ref: RecordRef (were erp_models.outputs)\n- erp_models.context.rights_decisions.rights_decision: RightsDecision (was erp_context.models.rights)\n- erp_models.context.enums: PolicyEffect, RefusalReason\n- erp_models.catalogs.refusals.refusal_catalog: RefusalCatalog; erp_models.catalogs.refusals.refusal_code: RefusalCode (were erp_context.models.refusals)\n- erp_models.catalogs.countries.country_pack: CountryPack; erp_models.catalogs.countries.country_rule: CountryRule; erp_models.catalogs.rule_versions.rule_version: RuleVersion (were erp_models.schema.requests and .rules)\n- erp_models.schema.responses.problems.problem_details: ProblemDetails (was erp_models.context)\n- erp_models.schema.responses.problems.problem: Problem (was erp_context.models.refusals)\n- erp_models.schema.responses.health.health_status: HealthStatus; erp_models.schema.responses.health.enums: HealthState (were erp_models.configuration)\n- erp_models.schema.budget_checks.budget_check: BudgetCheck; erp_models.schema.reservations.reservation: Reservation (were erp_models.schema.responses.metering)\n- erp_models.schema.paid_calls.paid_call: PaidCall; erp_models.schema.settlements.settlement: Settlement (were erp_models.schema.responses.metering)\n- erp_models.outputs.contracts.contract_change: ContractChange; erp_models.outputs.contracts.contract_report: ContractReport; erp_models.outputs.contracts.enums: ContractChangeKind (were erp_models.catalogs.refusals)\n- erp_models.events.metering.usage_event: UsageEvent (was erp_models.schema.problems)\n- erp_models.testing.postgres.postgres_connection: PostgresConnection; erp_models.testing.postgres.postgres_server_config: PostgresServerConfig\n- erp_models.testing.stand_in.stand_in_answer: StandInAnswer; erp_models.testing.stand_in.stand_in_request: StandInRequest; erp_models.testing.stand_in.stand_in_route: StandInRoute; erp_models.testing.stand_in.enums: HttpMethod\n- erp_models.testing.synthetic.synthetic_catalog: SyntheticCatalog; erp_models.testing.synthetic.synthetic_company: SyntheticCompany; erp_models.testing.synthetic.synthetic_user: SyntheticUser (were erp_models.testing.postgres.*)\nError families, each in its `<domain>_errors.py` and all re-exported by `erp_models.exceptions.errors`: exceptions/errors/access_errors.py (SEAccessDeniedError, SEAccessNoCompanyError, SEAccessNoUserError and their base, from erp_context); exceptions/errors/country_rules_errors.py (SECountryRulesError, SECountryRuleNotFoundError, SECountryRuleNotInForceError, SECountryPackNotFoundError); exceptions/errors/metering_errors.py (SEMeteringError, SEMeteringBudgetExhaustedError, SEMeteringReservationRefusedError, SEMeteringServerUnavailableError, SEMeteringUsageEventNotWrittenError); exceptions/errors/outbox_errors.py (SEOutboxError, SEOutboxPublishError, SEOutboxStoreError); exceptions/errors/open_api_document_errors.py (SEOpenApiDocumentError, SEOpenApiDocumentUnreadableError, from platform); and, in the sub-folder that keeps exceptions/errors/ within five files, exceptions/errors/configuration/app_config_errors.py (SEAppConfigError, SEAppConfigInvalidError, SEAppConfigUnreadableError, SEAppConfigMissingDefaultError, SEAppConfigUnknownOverrideError) and exceptions/errors/configuration/logging_errors.py (SELoggingSetupError, SELoggingConfigInvalidError, SELoggingConfigUnreadableError). The error families of erp_testing (SEPostgresTestServerError, SEStandInServerError, SESyntheticDataError and their subclasses) go to erp_models.testing.postgres.exceptions, erp_models.testing.stand_in.exceptions and erp_models.testing.synthetic.exceptions.\nRemoved packages: erp_models.events.usage_events, erp_context.models, erp_models.outputs.contracts, erp_models.schema.responses, erp_models.schema.health_status, erp_outbox.models, erp_models.testing.postgres, erp_platform.models.\nThe moves are written in docs/tickets/T1.42/tests-evidences/model-moves.yaml and run with `python3 .claude/scripts/layout/move_modules.py docs/tickets/T1.42/tests-evidences/model-moves.yaml`. The tests of the moved models move with them, to backend/models/tests/ mirroring the new modules.",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/models/tests/layout/test_moved_models.py` collects with no error.",
    "interface": "Target modules of erp_models (D576 kinds). Each class is defined in, and imported from, the module named. Each model's exceptions are imported from the `exceptions` package beside it (`<package>.exceptions`, in the grouped files `<model>_exceptions.py` of T1.41). Each folder's enums are in its `enums` module. Class names do not change.\n- erp_models.configuration.config_sections.config_section: ConfigSection (was erp_models.events.usage_events)\n- erp_models.configuration.platform_configs.platform_config: PlatformConfig (was erp_models.catalogs.countries)\n- erp_models.configuration.context_configs.context_config: ContextConfig (was erp_models.outputs)\n- erp_models.configuration.country_rules_configs.country_rules_config: CountryRulesConfig (was erp_models.schema)\n- erp_models.context.request_contexts.request_context: RequestContext; erp_models.context.user_contexts.user_context: UserContext; erp_models.context.record_refs.record_ref: RecordRef (were erp_models.outputs)\n- erp_models.context.rights_decisions.rights_decision: RightsDecision (was erp_context.models.rights)\n- erp_models.context.enums: PolicyEffect, RefusalReason\n- erp_models.catalogs.refusals.refusal_catalog: RefusalCatalog; erp_models.catalogs.refusals.refusal_code: RefusalCode (were erp_context.models.refusals)\n- erp_models.catalogs.countries.country_pack: CountryPack; erp_models.catalogs.countries.country_rule: CountryRule; erp_models.catalogs.rule_versions.rule_version: RuleVersion (were erp_models.schema.requests and .rules)\n- erp_models.schema.responses.problems.problem_details: ProblemDetails (was erp_models.context)\n- erp_models.schema.responses.problems.problem: Problem (was erp_context.models.refusals)\n- erp_models.schema.responses.health.health_status: HealthStatus; erp_models.schema.responses.health.enums: HealthState (were erp_models.configuration)\n- erp_models.schema.budget_checks.budget_check: BudgetCheck; erp_models.schema.reservations.reservation: Reservation (were erp_models.schema.responses.metering)\n- erp_models.schema.paid_calls.paid_call: PaidCall; erp_models.schema.settlements.settlement: Settlement (were erp_models.schema.responses.metering)\n- erp_models.outputs.contracts.contract_change: ContractChange; erp_models.outputs.contracts.contract_report: ContractReport; erp_models.outputs.contracts.enums: ContractChangeKind (were erp_models.catalogs.refusals)\n- erp_models.events.metering.usage_event: UsageEvent (was erp_models.schema.problems)\n- erp_models.testing.postgres.postgres_connection: PostgresConnection; erp_models.testing.postgres.postgres_server_config: PostgresServerConfig\n- erp_models.testing.stand_in.stand_in_answer: StandInAnswer; erp_models.testing.stand_in.stand_in_request: StandInRequest; erp_models.testing.stand_in.stand_in_route: StandInRoute; erp_models.testing.stand_in.enums: HttpMethod\n- erp_models.testing.synthetic.synthetic_catalog: SyntheticCatalog; erp_models.testing.synthetic.synthetic_company: SyntheticCompany; erp_models.testing.synthetic.synthetic_user: SyntheticUser (were erp_models.testing.postgres.*)\nError families, each in its `<domain>_errors.py` and all re-exported by `erp_models.exceptions.errors`: exceptions/errors/access_errors.py (SEAccessDeniedError, SEAccessNoCompanyError, SEAccessNoUserError and their base, from erp_context); exceptions/errors/country_rules_errors.py (SECountryRulesError, SECountryRuleNotFoundError, SECountryRuleNotInForceError, SECountryPackNotFoundError); exceptions/errors/metering_errors.py (SEMeteringError, SEMeteringBudgetExhaustedError, SEMeteringReservationRefusedError, SEMeteringServerUnavailableError, SEMeteringUsageEventNotWrittenError); exceptions/errors/outbox_errors.py (SEOutboxError, SEOutboxPublishError, SEOutboxStoreError); exceptions/errors/open_api_document_errors.py (SEOpenApiDocumentError, SEOpenApiDocumentUnreadableError, from platform); and, in the sub-folder that keeps exceptions/errors/ within five files, exceptions/errors/configuration/app_config_errors.py (SEAppConfigError, SEAppConfigInvalidError, SEAppConfigUnreadableError, SEAppConfigMissingDefaultError, SEAppConfigUnknownOverrideError) and exceptions/errors/configuration/logging_errors.py (SELoggingSetupError, SELoggingConfigInvalidError, SELoggingConfigUnreadableError). The error families of erp_testing (SEPostgresTestServerError, SEStandInServerError, SESyntheticDataError and their subclasses) go to erp_models.testing.postgres.exceptions, erp_models.testing.stand_in.exceptions and erp_models.testing.synthetic.exceptions.\nRemoved packages: erp_models.events.usage_events, erp_context.models, erp_models.outputs.contracts, erp_models.schema.responses, erp_models.schema.health_status, erp_outbox.models, erp_models.testing.postgres, erp_platform.models.\nThe moves are written in docs/tickets/T1.42/tests-evidences/model-moves.yaml and run with `python3 .claude/scripts/layout/move_modules.py docs/tickets/T1.42/tests-evidences/model-moves.yaml`. The tests of the moved models move with them, to backend/models/tests/ mirroring the new modules.",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "The module-move codemod of the harness",
    "agent": "implementer",
    "depends_on": [
      "K01"
    ],
    "files": [
      ".claude/scripts/erp_harness/layout/models/__init__.py",
      ".claude/scripts/erp_harness/layout/models/module_move.py",
      ".claude/scripts/erp_harness/layout/models/exceptions/__init__.py",
      ".claude/scripts/erp_harness/layout/models/exceptions/se_module_move_error.py",
      ".claude/scripts/erp_harness/layout/models/exceptions/se_module_move_plan_unreadable_error.py",
      ".claude/scripts/erp_harness/layout/models/exceptions/se_module_move_conflict_error.py",
      ".claude/scripts/erp_harness/layout/moves/__init__.py",
      ".claude/scripts/erp_harness/layout/moves/module_move_plan_reader.py",
      ".claude/scripts/erp_harness/layout/moves/dotted_names.py",
      ".claude/scripts/erp_harness/layout/moves/import_rewriter.py",
      ".claude/scripts/erp_harness/layout/moves/module_mover.py",
      ".claude/scripts/erp_harness/layout/commands/__init__.py",
      ".claude/scripts/erp_harness/layout/commands/move_modules_command.py",
      ".claude/scripts/layout/move_modules.py"
    ],
    "brief": "Write the harness codemod that moves Python modules and packages and rewrites every import of them. T1.42 uses it to move the models of the open packages into erp_models by kind: 'with every import rewritten, by a codemod of the harness' (D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Consequences'; D438, docs/specs/06-decisions/technical/d438-repository-layout.md; docs/technical/architecture/repository-layout.md). Follow AGENT.md 'Harness code' (TKT-33) and every rule of AGENT.md: classes in erp_harness, a thin command file, a Google docstring on every definition and no module docstring, standard library and yaml only, logs through the logger and never print outside the command. Write it to the standard and never list it in pyproject.toml's per-file ignores. The command subclasses HarnessCommand (.claude/scripts/erp_harness/commands/harness_command.py) and writes its work in handle(argv). Use the `ast` module to find the import statements and string literals and their line spans, then rewrite the source text in place by line spans, so that formatting and comments outside the rewritten statements stay as written. The codemod must run again on the same input and do nothing twice (TKT-23). Make the tests of task K01 pass (tests/harness/layout/moves/) and change no test; a test that is wrong goes back to its owner in blocked_by (TKT-19).\n\nInterface (pinned, LV-P0-03):\nHarness code (TKT-33, AGENT.md 'Harness code'): standard library and yaml only, data holders are frozen dataclasses in models/, exceptions in models/exceptions/ one class per file, no module docstring, a Google docstring on every definition, every class under .claude/scripts/erp_harness/layout/.\n- erp_harness/layout/models/module_move.py: `@dataclass(frozen=True) class ModuleMove` with the fields `source: str` and `target: str`, repository-relative POSIX paths of a `.py` file or a package folder under a package's `src/<pkg>/` or `tests/` folder; a file moves to a file, a folder to a folder.\n- erp_harness/layout/models/exceptions/__init__.py re-exports through a sorted `__all__`: `SEModuleMoveError(Exception)` (se_module_move_error.py, the base); `SEModuleMovePlanUnreadableError(SEModuleMoveError)` (se_module_move_plan_unreadable_error.py: the plan file is missing, is not YAML, or is not `{\"moves\": [{\"from\": str, \"to\": str}, ...]}`); `SEModuleMoveConflictError(SEModuleMoveError)` (se_module_move_conflict_error.py: a source and its target are both missing, or both exist, or two moves share a target).\n- erp_harness/layout/moves/module_move_plan_reader.py: `class ModuleMovePlanReader`; `__init__(self, logger: Optional[Logger] = None) -> None`; `read(self, path: Path) -> List[ModuleMove]` returns the moves in file order and raises SEModuleMovePlanUnreadableError.\n- erp_harness/layout/moves/dotted_names.py: `class DottedNames`; `__init__(self, logger: Optional[Logger] = None) -> None`; `module_of(self, path: str) -> Optional[str]`: `backend/models/src/erp_models/context/user_contexts/user_context.py` -> `erp_models.context.user_contexts.user_context`, a package folder or its `__init__.py` -> the package's dotted name, `backend/shared/context/tests/models/context/helpers.py` -> `tests.models.context.helpers`, `tests/conventions/helpers.py` -> `tests.conventions.helpers`, None for a path under no `src/` or `tests/`; `package_root_of(self, path: str) -> Optional[str]`: the folder that holds the path's `src/` or `tests/` (`backend/shared/context`), `\"\"` for the repository's own `tests/`, None otherwise.\n- erp_harness/layout/moves/import_rewriter.py: `class ImportRewriter`; `__init__(self, modules: Dict[str, str], names: Dict[Tuple[str, str], str], logger: Optional[Logger] = None) -> None`, where `modules` maps an old dotted module or package to its new one (matched on whole dotted parts, the longest first) and `names` maps `(old package, imported name)` to the new module of a name that an old package re-exports from a module that moves elsewhere; `rewrite(self, text: str) -> str` rewrites absolute `import a.b`, `import a.b as c` and `from a.b import X, Y` statements, single-line or parenthesised, splits a from-import whose names go to several modules into one statement per new module in the order the names first appear, keeps the statement's indentation, rewrites a string literal whose whole value is an old dotted module or starts with one followed by `.`, leaves relative imports and every other text as written, and returns a text equal to its input when nothing matched.\n- erp_harness/layout/moves/module_mover.py: `class ModuleMover`; `SCANNED: ClassVar[Tuple[str, ...]] = (\"backend\", \"plugins\", \"sdk\", \"tests\")`, the folders whose `.py` files are rewritten; `SKIPPED: ClassVar[FrozenSet[str]] = frozenset({\".git\", \".venv\", \"node_modules\", \"__pycache__\", \"worktrees\"})`; `__init__(self, root: Path, logger: Optional[Logger] = None) -> None`; `pending(self, moves: List[ModuleMove]) -> List[ModuleMove]` returns the moves whose source exists and whose target does not (a move whose source is gone and whose target exists is done) and raises SEModuleMoveConflictError for any other case; `rewriter(self, moves: List[ModuleMove]) -> ImportRewriter` builds the two mappings from the moves and from the re-exports (`from x import A`, `from .x import A`) of the moved packages' `__init__.py` files, read before the move; `apply(self, moves: List[ModuleMove]) -> List[str]` moves each pending source to its target, creates the parent folders and an empty `__init__.py` in each new package folder under a `src/` (never under `tests/`), removes the source folders left empty, rewrites every `.py` file under SCANNED outside SKIPPED folders (a `tests.` import only in the files that sat, before the move, under the same package root as the move's source), and returns the sorted repository-relative paths of the files moved or changed; a second run of the same moves changes nothing and returns `[]`.\n- erp_harness/layout/commands/move_modules_command.py: `class MoveModulesCommand(HarnessCommand)`; `USAGE: ClassVar[str] = \"usage: move_modules.py <plan.yaml> [--root <repo root>] [--check]\"`; `__init__(self, root: Optional[Path] = None, logger: Optional[Logger] = None) -> None`, the root defaulting to `HarnessCommand.REPOSITORY`; `handle(self, argv: List[str]) -> int` applies the plan, prints each changed path on its own line and exits 0; with `--check` it changes nothing, prints each pending move as `<from> -> <to>` and exits 1 when one is pending, 0 otherwise; it prints the error's message and exits 1 on SEModuleMoveError, and prints USAGE to stderr and exits 2 on wrong arguments; a relative plan path is read from the root.\n- .claude/scripts/layout/move_modules.py: the command file, in the shape of `.claude/scripts/docs/readmes.py` (shebang, `sys.path.insert(0, str(Path(__file__).resolve().parents[1]))`, then `sys.exit(MoveModulesCommand().main(sys.argv[1:]))`).",
    "done_when": "`uv run pytest tests/harness/layout -n 2` passes, `uv run pytest tests/conventions/harness -n 2` passes, and `uv run ruff check .claude/scripts/erp_harness/layout .claude/scripts/layout` prints nothing.",
    "interface": "Harness code (TKT-33, AGENT.md 'Harness code'): standard library and yaml only, data holders are frozen dataclasses in models/, exceptions in models/exceptions/ one class per file, no module docstring, a Google docstring on every definition, every class under .claude/scripts/erp_harness/layout/.\n- erp_harness/layout/models/module_move.py: `@dataclass(frozen=True) class ModuleMove` with the fields `source: str` and `target: str`, repository-relative POSIX paths of a `.py` file or a package folder under a package's `src/<pkg>/` or `tests/` folder; a file moves to a file, a folder to a folder.\n- erp_harness/layout/models/exceptions/__init__.py re-exports through a sorted `__all__`: `SEModuleMoveError(Exception)` (se_module_move_error.py, the base); `SEModuleMovePlanUnreadableError(SEModuleMoveError)` (se_module_move_plan_unreadable_error.py: the plan file is missing, is not YAML, or is not `{\"moves\": [{\"from\": str, \"to\": str}, ...]}`); `SEModuleMoveConflictError(SEModuleMoveError)` (se_module_move_conflict_error.py: a source and its target are both missing, or both exist, or two moves share a target).\n- erp_harness/layout/moves/module_move_plan_reader.py: `class ModuleMovePlanReader`; `__init__(self, logger: Optional[Logger] = None) -> None`; `read(self, path: Path) -> List[ModuleMove]` returns the moves in file order and raises SEModuleMovePlanUnreadableError.\n- erp_harness/layout/moves/dotted_names.py: `class DottedNames`; `__init__(self, logger: Optional[Logger] = None) -> None`; `module_of(self, path: str) -> Optional[str]`: `backend/models/src/erp_models/context/user_contexts/user_context.py` -> `erp_models.context.user_contexts.user_context`, a package folder or its `__init__.py` -> the package's dotted name, `backend/shared/context/tests/models/context/helpers.py` -> `tests.models.context.helpers`, `tests/conventions/helpers.py` -> `tests.conventions.helpers`, None for a path under no `src/` or `tests/`; `package_root_of(self, path: str) -> Optional[str]`: the folder that holds the path's `src/` or `tests/` (`backend/shared/context`), `\"\"` for the repository's own `tests/`, None otherwise.\n- erp_harness/layout/moves/import_rewriter.py: `class ImportRewriter`; `__init__(self, modules: Dict[str, str], names: Dict[Tuple[str, str], str], logger: Optional[Logger] = None) -> None`, where `modules` maps an old dotted module or package to its new one (matched on whole dotted parts, the longest first) and `names` maps `(old package, imported name)` to the new module of a name that an old package re-exports from a module that moves elsewhere; `rewrite(self, text: str) -> str` rewrites absolute `import a.b`, `import a.b as c` and `from a.b import X, Y` statements, single-line or parenthesised, splits a from-import whose names go to several modules into one statement per new module in the order the names first appear, keeps the statement's indentation, rewrites a string literal whose whole value is an old dotted module or starts with one followed by `.`, leaves relative imports and every other text as written, and returns a text equal to its input when nothing matched.\n- erp_harness/layout/moves/module_mover.py: `class ModuleMover`; `SCANNED: ClassVar[Tuple[str, ...]] = (\"backend\", \"plugins\", \"sdk\", \"tests\")`, the folders whose `.py` files are rewritten; `SKIPPED: ClassVar[FrozenSet[str]] = frozenset({\".git\", \".venv\", \"node_modules\", \"__pycache__\", \"worktrees\"})`; `__init__(self, root: Path, logger: Optional[Logger] = None) -> None`; `pending(self, moves: List[ModuleMove]) -> List[ModuleMove]` returns the moves whose source exists and whose target does not (a move whose source is gone and whose target exists is done) and raises SEModuleMoveConflictError for any other case; `rewriter(self, moves: List[ModuleMove]) -> ImportRewriter` builds the two mappings from the moves and from the re-exports (`from x import A`, `from .x import A`) of the moved packages' `__init__.py` files, read before the move; `apply(self, moves: List[ModuleMove]) -> List[str]` moves each pending source to its target, creates the parent folders and an empty `__init__.py` in each new package folder under a `src/` (never under `tests/`), removes the source folders left empty, rewrites every `.py` file under SCANNED outside SKIPPED folders (a `tests.` import only in the files that sat, before the move, under the same package root as the move's source), and returns the sorted repository-relative paths of the files moved or changed; a second run of the same moves changes nothing and returns `[]`.\n- erp_harness/layout/commands/move_modules_command.py: `class MoveModulesCommand(HarnessCommand)`; `USAGE: ClassVar[str] = \"usage: move_modules.py <plan.yaml> [--root <repo root>] [--check]\"`; `__init__(self, root: Optional[Path] = None, logger: Optional[Logger] = None) -> None`, the root defaulting to `HarnessCommand.REPOSITORY`; `handle(self, argv: List[str]) -> int` applies the plan, prints each changed path on its own line and exits 0; with `--check` it changes nothing, prints each pending move as `<from> -> <to>` and exits 1 when one is pending, 0 otherwise; it prints the error's message and exits 1 on SEModuleMoveError, and prints USAGE to stderr and exits 2 on wrong arguments; a relative plan path is read from the root.\n- .claude/scripts/layout/move_modules.py: the command file, in the shape of `.claude/scripts/docs/readmes.py` (shebang, `sys.path.insert(0, str(Path(__file__).resolve().parents[1]))`, then `sys.exit(MoveModulesCommand().main(sys.argv[1:]))`).",
    "wave": 2
  },
  {
    "id": "K05",
    "title": "Conventions scanner: the models-library rule and the layers of an open service",
    "agent": "implementer",
    "depends_on": [
      "K02"
    ],
    "files": [
      "tests/conventions/helpers.py",
      "tests/conventions/convention_scanner.py"
    ],
    "brief": "Add the two conventions rules of T1.42 to ConventionScanner and its helpers. The first: no Pydantic model outside backend/models/src/, except in the closed service. The second: an open service holds the layers api, service and storage, and no open package has a models/ package. Both come from D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Models library' and 'Consequences') and D388 (docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md: the closed devops service keeps its own models/ package). See also D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md. Keep the files' current shape: helpers.py holds module constants and functions, as today; ConventionScanner keeps its banners, with the new sync public methods under 'Publicly Exposed Methods'. Find the Pydantic classes of erp_models by reading backend/models/src/erp_models/ with `ast`: a class whose base is BaseModel or RootModel, or another such class of erp_models, followed transitively, with no import. tests/conventions/ is at 5 Python files, so add no file there. Make the scanner tests of task K02 pass (tests/conventions/layouts/test_models_library.py, tests/conventions/scanner/, tests/conventions/layouts/test_new_layout_services.py) and change no test; a test that is wrong goes back to its owner in blocked_by (TKT-19). The two repository checks of test_structure.py and test_layers.py pass only once task K06 has moved the models, which is expected.\n\nInterface (pinned, LV-P0-03):\n- tests/conventions/helpers.py gains `CLOSED_SERVICES: FrozenSet[str] = frozenset({\"devops\"})`, the distribution names of the closed services (D388), which keep a models layer; `OPEN_SERVICE_LAYERS: Tuple[str, ...] = (\"api\", \"service\", \"storage\")`; and `def closed_service(package_folder: Path) -> bool`, which tells whether `distribution_name(package_folder)` is in CLOSED_SERVICES. LAYOUT_PENDING is left as it is.\n- tests/conventions/convention_scanner.py, class ConventionScanner, two new sync public methods under 'Publicly Exposed Methods':\n  - `models_outside_the_library(self) -> List[str]`: one `f\"{self.where(path, node)} {node.name}\"` text for each class of a source folder of `source_folders(root)`, other than `backend/models/src` and the `src/` of a closed service, whose base is `BaseModel` or `RootModel` (a name, or the attribute `pydantic.BaseModel` / `pydantic.RootModel`), or the name of a class of `backend/models/src/erp_models/` that derives from one of them, directly or through other classes of `erp_models`; in the order the files are read.\n  - `models_packages_outside_the_library(self) -> List[str]`: the sorted repository-relative paths (`backend/shared/x/src/erp_x/models`) of each `models/` folder directly under a package of a source folder other than `backend/models/src` and the `src/` of a closed service.\n- `services_missing_layers(self) -> List[str]` changes: the package of an open service needs the layers of OPEN_SERVICE_LAYERS, the package of a closed service every layer of ALLOWED_IMPORTS (`models` included); the offender text stays `f\"{package path} has no {layer}/\"`.\n- `models_outside_models(self)` keeps its behaviour.\n- Repository checks: `tests/conventions/test_structure.py` asserts `not ConventionScanner(ROOT).models_outside_the_library()`, and `tests/conventions/test_layers.py` asserts `not ConventionScanner(ROOT).models_packages_outside_the_library()`.",
    "done_when": "`uv run pytest tests/conventions/layouts tests/conventions/scanner -n 2` passes, and `uv run ruff check tests/conventions` prints nothing.",
    "interface": "- tests/conventions/helpers.py gains `CLOSED_SERVICES: FrozenSet[str] = frozenset({\"devops\"})`, the distribution names of the closed services (D388), which keep a models layer; `OPEN_SERVICE_LAYERS: Tuple[str, ...] = (\"api\", \"service\", \"storage\")`; and `def closed_service(package_folder: Path) -> bool`, which tells whether `distribution_name(package_folder)` is in CLOSED_SERVICES. LAYOUT_PENDING is left as it is.\n- tests/conventions/convention_scanner.py, class ConventionScanner, two new sync public methods under 'Publicly Exposed Methods':\n  - `models_outside_the_library(self) -> List[str]`: one `f\"{self.where(path, node)} {node.name}\"` text for each class of a source folder of `source_folders(root)`, other than `backend/models/src` and the `src/` of a closed service, whose base is `BaseModel` or `RootModel` (a name, or the attribute `pydantic.BaseModel` / `pydantic.RootModel`), or the name of a class of `backend/models/src/erp_models/` that derives from one of them, directly or through other classes of `erp_models`; in the order the files are read.\n  - `models_packages_outside_the_library(self) -> List[str]`: the sorted repository-relative paths (`backend/shared/x/src/erp_x/models`) of each `models/` folder directly under a package of a source folder other than `backend/models/src` and the `src/` of a closed service.\n- `services_missing_layers(self) -> List[str]` changes: the package of an open service needs the layers of OPEN_SERVICE_LAYERS, the package of a closed service every layer of ALLOWED_IMPORTS (`models` included); the offender text stays `f\"{package path} has no {layer}/\"`.\n- `models_outside_models(self)` keeps its behaviour.\n- Repository checks: `tests/conventions/test_structure.py` asserts `not ConventionScanner(ROOT).models_outside_the_library()`, and `tests/conventions/test_layers.py` asserts `not ConventionScanner(ROOT).models_packages_outside_the_library()`.",
    "wave": 2
  },
  {
    "id": "K06",
    "title": "Move the open packages' models into erp_models with the codemod",
    "agent": "implementer",
    "depends_on": [
      "K03",
      "K04",
      "K05"
    ],
    "files": [
      "docs/tickets/T1.42/tests-evidences/model-moves.yaml",
      "backend/models/src/erp_models/",
      "backend/models/tests/",
      "backend/models/pyproject.toml",
      "backend/shared/config/src/",
      "backend/shared/config/tests/",
      "backend/shared/config/pyproject.toml",
      "backend/shared/context/src/",
      "backend/shared/context/tests/",
      "backend/shared/country-rules/src/",
      "backend/shared/country-rules/tests/",
      "backend/shared/logging/src/",
      "backend/shared/logging/tests/",
      "backend/shared/logging/pyproject.toml",
      "backend/shared/metering/src/",
      "backend/shared/metering/tests/",
      "backend/shared/outbox/src/",
      "backend/shared/outbox/tests/",
      "backend/shared/testing/src/",
      "backend/shared/testing/tests/",
      "backend/platform/src/",
      "backend/platform/tests/",
      "uv.lock"
    ],
    "brief": "Move the models of the open packages' models/ layers into erp_models, by kind, and rewrite every import with the codemod of task K04. The models are the 31 model classes and 5 enums, with their exceptions and those of erp_testing. The packages are erp_config, erp_context, erp_country_rules, erp_logging, erp_metering, erp_outbox, erp_testing and erp_platform (backend/platform until T1.37 moves it). Sources: D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Models library', 'Exceptions', 'Enums'), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md. The closed devops service (backend/devops) keeps its own models and is not touched (D388, docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md).\n\nSteps:\n1. Write docs/tickets/T1.42/tests-evidences/model-moves.yaml: one `{from, to}` move per model module, enums module, exceptions file and error-family file, and per test file or folder that mirrors them (to backend/models/tests/<kind>/...), from the files T1.41 left (`enums.py`, grouped `<model>_exceptions.py` and `<domain>_errors.py`) to the target modules of the interface below. Files whose names group several models are split by hand where one file holds models going to two kinds.\n2. Run `python3 .claude/scripts/layout/move_modules.py docs/tickets/T1.42/tests-evidences/model-moves.yaml` once.\n3. Fix what the codemod cannot do:\n   - the `exceptions/__init__.py` and `enums` re-exports of each new package, with sorted `__all__`;\n   - `erp_models.exceptions.errors` re-exporting every family;\n   - no models/ package left in an open package;\n   - every folder within five Python files (AGENT.md 'File shape', sub-folders by entity type);\n   - erp_models importing no other package of the repository (shared_models_imports);\n   - the import group comments (AGENT.md 'Imports').\n4. Add `erp-models` to the dependencies and `[tool.uv.sources]` of backend/shared/config/pyproject.toml and backend/shared/logging/pyproject.toml, add to backend/models/pyproject.toml any runtime dependency the moved models need, then run `uv lock`.\n\nCount the classes against the roadmap's 31 models and 5 enums and report any difference. Do not edit backend/models/importers.yaml: `ticket_tree.py integrate` redraws it with `python3 .github/scripts/models/importers.py write`. Do not edit READMEs or .graphify/ folders, which are the doc tasks'. Make the tests of task K03 (backend/models/tests/layout/test_moved_models.py) and the repository checks of task K02 pass, and change none of them; a wrong test goes back to its owner in blocked_by (TKT-19). If a file you need belongs to another task or ticket, report it in blocked_by.\n\nInterface (pinned, LV-P0-03):\nTarget modules of erp_models (D576 kinds). Each class is defined in, and imported from, the module named. Each model's exceptions are imported from the `exceptions` package beside it (`<package>.exceptions`, in the grouped files `<model>_exceptions.py` of T1.41). Each folder's enums are in its `enums` module. Class names do not change.\n- erp_models.configuration.config_sections.config_section: ConfigSection (was erp_models.events.usage_events)\n- erp_models.configuration.platform_configs.platform_config: PlatformConfig (was erp_models.catalogs.countries)\n- erp_models.configuration.context_configs.context_config: ContextConfig (was erp_models.outputs)\n- erp_models.configuration.country_rules_configs.country_rules_config: CountryRulesConfig (was erp_models.schema)\n- erp_models.context.request_contexts.request_context: RequestContext; erp_models.context.user_contexts.user_context: UserContext; erp_models.context.record_refs.record_ref: RecordRef (were erp_models.outputs)\n- erp_models.context.rights_decisions.rights_decision: RightsDecision (was erp_context.models.rights)\n- erp_models.context.enums: PolicyEffect, RefusalReason\n- erp_models.catalogs.refusals.refusal_catalog: RefusalCatalog; erp_models.catalogs.refusals.refusal_code: RefusalCode (were erp_context.models.refusals)\n- erp_models.catalogs.countries.country_pack: CountryPack; erp_models.catalogs.countries.country_rule: CountryRule; erp_models.catalogs.rule_versions.rule_version: RuleVersion (were erp_models.schema.requests and .rules)\n- erp_models.schema.responses.problems.problem_details: ProblemDetails (was erp_models.context)\n- erp_models.schema.responses.problems.problem: Problem (was erp_context.models.refusals)\n- erp_models.schema.responses.health.health_status: HealthStatus; erp_models.schema.responses.health.enums: HealthState (were erp_models.configuration)\n- erp_models.schema.budget_checks.budget_check: BudgetCheck; erp_models.schema.reservations.reservation: Reservation (were erp_models.schema.responses.metering)\n- erp_models.schema.paid_calls.paid_call: PaidCall; erp_models.schema.settlements.settlement: Settlement (were erp_models.schema.responses.metering)\n- erp_models.outputs.contracts.contract_change: ContractChange; erp_models.outputs.contracts.contract_report: ContractReport; erp_models.outputs.contracts.enums: ContractChangeKind (were erp_models.catalogs.refusals)\n- erp_models.events.metering.usage_event: UsageEvent (was erp_models.schema.problems)\n- erp_models.testing.postgres.postgres_connection: PostgresConnection; erp_models.testing.postgres.postgres_server_config: PostgresServerConfig\n- erp_models.testing.stand_in.stand_in_answer: StandInAnswer; erp_models.testing.stand_in.stand_in_request: StandInRequest; erp_models.testing.stand_in.stand_in_route: StandInRoute; erp_models.testing.stand_in.enums: HttpMethod\n- erp_models.testing.synthetic.synthetic_catalog: SyntheticCatalog; erp_models.testing.synthetic.synthetic_company: SyntheticCompany; erp_models.testing.synthetic.synthetic_user: SyntheticUser (were erp_models.testing.postgres.*)\nError families, each in its `<domain>_errors.py` and all re-exported by `erp_models.exceptions.errors`: exceptions/errors/access_errors.py (SEAccessDeniedError, SEAccessNoCompanyError, SEAccessNoUserError and their base, from erp_context); exceptions/errors/country_rules_errors.py (SECountryRulesError, SECountryRuleNotFoundError, SECountryRuleNotInForceError, SECountryPackNotFoundError); exceptions/errors/metering_errors.py (SEMeteringError, SEMeteringBudgetExhaustedError, SEMeteringReservationRefusedError, SEMeteringServerUnavailableError, SEMeteringUsageEventNotWrittenError); exceptions/errors/outbox_errors.py (SEOutboxError, SEOutboxPublishError, SEOutboxStoreError); exceptions/errors/open_api_document_errors.py (SEOpenApiDocumentError, SEOpenApiDocumentUnreadableError, from platform); and, in the sub-folder that keeps exceptions/errors/ within five files, exceptions/errors/configuration/app_config_errors.py (SEAppConfigError, SEAppConfigInvalidError, SEAppConfigUnreadableError, SEAppConfigMissingDefaultError, SEAppConfigUnknownOverrideError) and exceptions/errors/configuration/logging_errors.py (SELoggingSetupError, SELoggingConfigInvalidError, SELoggingConfigUnreadableError). The error families of erp_testing (SEPostgresTestServerError, SEStandInServerError, SESyntheticDataError and their subclasses) go to erp_models.testing.postgres.exceptions, erp_models.testing.stand_in.exceptions and erp_models.testing.synthetic.exceptions.\nRemoved packages: erp_models.events.usage_events, erp_context.models, erp_models.outputs.contracts, erp_models.schema.responses, erp_models.schema.health_status, erp_outbox.models, erp_models.testing.postgres, erp_platform.models.\nThe moves are written in docs/tickets/T1.42/tests-evidences/model-moves.yaml and run with `python3 .claude/scripts/layout/move_modules.py docs/tickets/T1.42/tests-evidences/model-moves.yaml`. The tests of the moved models move with them, to backend/models/tests/ mirroring the new modules.",
    "done_when": "These all pass:\n- `python3 .claude/scripts/layout/move_modules.py docs/tickets/T1.42/tests-evidences/model-moves.yaml --check` exits 0.\n- `uv run pytest tests/conventions -n 2`.\n- `uv run --package erp-models pytest backend/models/tests -n 2`, and `uv run --package <pkg> pytest <folder>/tests -n 2` for erp-config, erp-context, erp-country-rules, erp-logging, erp-metering, erp-outbox, erp-testing and platform.\n- `uv run mypy backend/models/src backend/shared/*/src backend/*/src plugins/*/src sdk/src`.\n- `uv run ruff check backend plugins sdk tests`.\n- `uv lock --check`.\n- `docker build -f backend/platform/Dockerfile .`, where Docker is available.",
    "interface": "Target modules of erp_models (D576 kinds). Each class is defined in, and imported from, the module named. Each model's exceptions are imported from the `exceptions` package beside it (`<package>.exceptions`, in the grouped files `<model>_exceptions.py` of T1.41). Each folder's enums are in its `enums` module. Class names do not change.\n- erp_models.configuration.config_sections.config_section: ConfigSection (was erp_models.events.usage_events)\n- erp_models.configuration.platform_configs.platform_config: PlatformConfig (was erp_models.catalogs.countries)\n- erp_models.configuration.context_configs.context_config: ContextConfig (was erp_models.outputs)\n- erp_models.configuration.country_rules_configs.country_rules_config: CountryRulesConfig (was erp_models.schema)\n- erp_models.context.request_contexts.request_context: RequestContext; erp_models.context.user_contexts.user_context: UserContext; erp_models.context.record_refs.record_ref: RecordRef (were erp_models.outputs)\n- erp_models.context.rights_decisions.rights_decision: RightsDecision (was erp_context.models.rights)\n- erp_models.context.enums: PolicyEffect, RefusalReason\n- erp_models.catalogs.refusals.refusal_catalog: RefusalCatalog; erp_models.catalogs.refusals.refusal_code: RefusalCode (were erp_context.models.refusals)\n- erp_models.catalogs.countries.country_pack: CountryPack; erp_models.catalogs.countries.country_rule: CountryRule; erp_models.catalogs.rule_versions.rule_version: RuleVersion (were erp_models.schema.requests and .rules)\n- erp_models.schema.responses.problems.problem_details: ProblemDetails (was erp_models.context)\n- erp_models.schema.responses.problems.problem: Problem (was erp_context.models.refusals)\n- erp_models.schema.responses.health.health_status: HealthStatus; erp_models.schema.responses.health.enums: HealthState (were erp_models.configuration)\n- erp_models.schema.budget_checks.budget_check: BudgetCheck; erp_models.schema.reservations.reservation: Reservation (were erp_models.schema.responses.metering)\n- erp_models.schema.paid_calls.paid_call: PaidCall; erp_models.schema.settlements.settlement: Settlement (were erp_models.schema.responses.metering)\n- erp_models.outputs.contracts.contract_change: ContractChange; erp_models.outputs.contracts.contract_report: ContractReport; erp_models.outputs.contracts.enums: ContractChangeKind (were erp_models.catalogs.refusals)\n- erp_models.events.metering.usage_event: UsageEvent (was erp_models.schema.problems)\n- erp_models.testing.postgres.postgres_connection: PostgresConnection; erp_models.testing.postgres.postgres_server_config: PostgresServerConfig\n- erp_models.testing.stand_in.stand_in_answer: StandInAnswer; erp_models.testing.stand_in.stand_in_request: StandInRequest; erp_models.testing.stand_in.stand_in_route: StandInRoute; erp_models.testing.stand_in.enums: HttpMethod\n- erp_models.testing.synthetic.synthetic_catalog: SyntheticCatalog; erp_models.testing.synthetic.synthetic_company: SyntheticCompany; erp_models.testing.synthetic.synthetic_user: SyntheticUser (were erp_models.testing.postgres.*)\nError families, each in its `<domain>_errors.py` and all re-exported by `erp_models.exceptions.errors`: exceptions/errors/access_errors.py (SEAccessDeniedError, SEAccessNoCompanyError, SEAccessNoUserError and their base, from erp_context); exceptions/errors/country_rules_errors.py (SECountryRulesError, SECountryRuleNotFoundError, SECountryRuleNotInForceError, SECountryPackNotFoundError); exceptions/errors/metering_errors.py (SEMeteringError, SEMeteringBudgetExhaustedError, SEMeteringReservationRefusedError, SEMeteringServerUnavailableError, SEMeteringUsageEventNotWrittenError); exceptions/errors/outbox_errors.py (SEOutboxError, SEOutboxPublishError, SEOutboxStoreError); exceptions/errors/open_api_document_errors.py (SEOpenApiDocumentError, SEOpenApiDocumentUnreadableError, from platform); and, in the sub-folder that keeps exceptions/errors/ within five files, exceptions/errors/configuration/app_config_errors.py (SEAppConfigError, SEAppConfigInvalidError, SEAppConfigUnreadableError, SEAppConfigMissingDefaultError, SEAppConfigUnknownOverrideError) and exceptions/errors/configuration/logging_errors.py (SELoggingSetupError, SELoggingConfigInvalidError, SELoggingConfigUnreadableError). The error families of erp_testing (SEPostgresTestServerError, SEStandInServerError, SESyntheticDataError and their subclasses) go to erp_models.testing.postgres.exceptions, erp_models.testing.stand_in.exceptions and erp_models.testing.synthetic.exceptions.\nRemoved packages: erp_models.events.usage_events, erp_context.models, erp_models.outputs.contracts, erp_models.schema.responses, erp_models.schema.health_status, erp_outbox.models, erp_models.testing.postgres, erp_platform.models.\nThe moves are written in docs/tickets/T1.42/tests-evidences/model-moves.yaml and run with `python3 .claude/scripts/layout/move_modules.py docs/tickets/T1.42/tests-evidences/model-moves.yaml`. The tests of the moved models move with them, to backend/models/tests/ mirroring the new modules.",
    "wave": 3
  },
  {
    "id": "K07",
    "title": "READMEs and graphs of erp-config, erp-logging, erp-lifecycle and erp-outbox",
    "agent": "doc-writer",
    "depends_on": [
      "K06"
    ],
    "files": [
      "backend/shared/config/README.md",
      "backend/shared/config/.graphify/",
      "backend/shared/logging/README.md",
      "backend/shared/logging/.graphify/",
      "backend/shared/lifecycle/README.md",
      "backend/shared/lifecycle/.graphify/",
      "backend/shared/outbox/README.md",
      "backend/shared/outbox/.graphify/"
    ],
    "brief": "Update the READMEs of the libraries config, logging, lifecycle and outbox after T1.42, and redraw their graphs (TKT-29, the `readme` skill in .claude/skills/readme/, with the root README.md as model). Sources: D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Models library') and D438 (docs/specs/06-decisions/technical/d438-repository-layout.md), with docs/technical/architecture/repository-layout.md as the design page.\n\nWhat changed for each:\n- erp_config: its ConfigSection and its exceptions moved to erp_models.configuration, its loading errors to erp_models.exceptions.errors.configuration, and erp-config now depends on erp-models.\n- erp_logging: its errors moved to erp_models.exceptions.errors.configuration, and it now depends on erp-models.\n- erp_outbox: its error family moved to erp_models.exceptions.errors.\n- erp_lifecycle: no code change. Check its README and graph are still fresh.\n\nIn each README, rewrite the Structure tree (no models/ folder left), the How it works steps and their links, and the Mermaid diagram where it names a models package. Then run `python3 .claude/scripts/docs/readmes.py graph --folder <folder>`. The moves are in docs/tickets/T1.42/tests-evidences/model-moves.yaml. Do not edit the container READMEs backend/README.md or backend/shared/README.md, which `ticket_tree.py integrate` redraws.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/shared/config`, `--folder backend/shared/logging`, `--folder backend/shared/lifecycle` and `--folder backend/shared/outbox` each print nothing.",
    "interface": "",
    "wave": 4
  },
  {
    "id": "K08",
    "title": "READMEs and graphs of erp-context, erp-country-rules, erp-metering, erp-testing and packs/countries",
    "agent": "doc-writer",
    "depends_on": [
      "K06"
    ],
    "files": [
      "backend/shared/context/README.md",
      "backend/shared/context/.graphify/",
      "backend/shared/country-rules/README.md",
      "backend/shared/country-rules/.graphify/",
      "backend/shared/metering/README.md",
      "backend/shared/metering/.graphify/",
      "backend/shared/testing/README.md",
      "backend/shared/testing/.graphify/",
      "packs/countries/README.md",
      "packs/countries/.graphify/"
    ],
    "brief": "Update the READMEs of the libraries context, country-rules, metering and testing, and of packs/countries, after T1.42, and redraw their graphs (TKT-29, the `readme` skill in .claude/skills/readme/, with the root README.md as model). Sources: D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Models library') and D438 (docs/specs/06-decisions/technical/d438-repository-layout.md), with docs/technical/architecture/repository-layout.md as the design page.\n\nWhat changed for each:\n- erp_context: RequestContext, UserContext, RecordRef, RightsDecision and the enums PolicyEffect and RefusalReason moved to erp_models.context, ContextConfig to erp_models.configuration, RefusalCatalog and RefusalCode to erp_models.catalogs.refusals, Problem to erp_models.schema.problems, and the access errors to erp_models.exceptions.errors.\n- erp_country_rules: CountryPack, CountryRule and RuleVersion moved to erp_models.catalogs.countries, CountryRulesConfig to erp_models.configuration, and its error family to erp_models.exceptions.errors.\n- erp_metering: PaidCall and Settlement moved to erp_models.schema.requests.metering, BudgetCheck and Reservation to erp_models.schema.responses.metering, UsageEvent to erp_models.events.usage_events, and its errors to erp_models.exceptions.errors.\n- erp_testing: its models, enum and error families moved to erp_models.testing.postgres, stand_in and synthetic.\n- packs/countries/README.md: it names the country-pack models' old path.\n\nIn each README, rewrite the Structure tree, the How it works steps and links, and the Mermaid diagram. Then run `python3 .claude/scripts/docs/readmes.py graph --folder <folder>` (a folder with no code keeps its line `> No code graph: <why>`). The moves are in docs/tickets/T1.42/tests-evidences/model-moves.yaml. Do not edit the container READMEs backend/README.md, backend/shared/README.md or packs/README.md, which `ticket_tree.py integrate` redraws.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder <folder>` prints nothing for each of backend/shared/context, backend/shared/country-rules, backend/shared/metering, backend/shared/testing and packs/countries.",
    "interface": "",
    "wave": 4
  },
  {
    "id": "K09",
    "title": "README and graph of the platform service",
    "agent": "doc-writer",
    "depends_on": [
      "K06"
    ],
    "files": [
      "backend/platform/README.md",
      "backend/platform/.graphify/"
    ],
    "brief": "Update backend/services/platform/README.md after T1.42, and redraw its graph (TKT-29, the `readme` skill in .claude/skills/readme/, with the root README.md as model). The service has no models layer any more, and holds the layers api, service and storage (D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Services' and 'Models library'; D438, docs/specs/06-decisions/technical/d438-repository-layout.md; docs/technical/architecture/repository-layout.md).\n\nWhere its models went:\n- PlatformConfig to erp_models.configuration;\n- ContractChange, ContractReport and ContractChangeKind to erp_models.outputs.contracts;\n- HealthStatus and HealthState to erp_models.schema.health_status;\n- ProblemDetails to erp_models.schema.problems;\n- the OpenAPI document errors to erp_models.exceptions.errors.\n\nRewrite the Structure tree, the layer description, the How it works steps and links, and the Mermaid diagram. Then run `python3 .claude/scripts/docs/readmes.py graph --folder backend/services/platform`. The moves are in docs/tickets/T1.42/tests-evidences/model-moves.yaml. Do not edit backend/services/README.md or backend/README.md, which `ticket_tree.py integrate` redraws.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/platform` prints nothing.",
    "interface": "",
    "wave": 4
  },
  {
    "id": "K10",
    "title": "AGENT.md: the Models library section and the models rules",
    "agent": "doc-writer",
    "depends_on": [
      "K05",
      "K06"
    ],
    "files": [
      "AGENT.md"
    ],
    "brief": "Write AGENT.md's new '## Models library' section and bring its other mentions of a service's models layer into line with T1.42. D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Consequences': 'a new Models library section, and no Pydantic model outside backend/models/src/ except in backend/devops/ (T1.42)'), D388 (docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) and D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) apply, with docs/technical/architecture/repository-layout.md as the design page.\n\nThe section says:\n- backend/models/src/erp_models/ is the one models library of the open product. Every Pydantic model, enum and model exception is defined there once, by kind, never by the package that uses it. The kinds are base, exceptions (with errors/ for the error families), ids, money, times, idempotency, paging, events, catalogs/<domain>, configuration, context, schema/requests/<domain>, schema/responses/<domain>, outputs/<domain>, records/<domain> and testing/<domain>. A new kind comes with a decision.\n- Each folder's enums are in one enums.py, and a model's exceptions in exceptions/<model>_exceptions.py.\n- backend/models/importers.yaml maps each module to the packages that import it. It is generated by `python3 .github/scripts/models/importers.py write`, never edited by hand, and checked by tests/ci/models/test_model_importers.py.\n- An open service holds the layers api, service and storage. Only the closed devops service keeps its own models/ package (backend/services/devops until T1.37 moves it).\n\nUpdate these places to match: the Layout table row of src/<service_pkg>/models/, the sentence on shared models, 'src/models/ means...', the 'Rules a test enforces' bullet 'A Pydantic model outside src/models/' (now: outside backend/models/src/, except in the closed service, and a models/ package in an open package), and the 'Pydantic models' section. Write plain British English with no em dashes (AGENT.md 'Formatting and prose'). Change only what T1.42 makes true: the rules of T1.37 to T1.41 already in AGENT.md stay as they are.",
    "done_when": "`grep -c '^## Models library' AGENT.md` prints 1, and `uv run pytest tests/layout -n 2` passes.",
    "interface": "",
    "wave": 4
  },
  {
    "id": "K11",
    "title": "docs/technical pages that name a moved model",
    "agent": "doc-writer",
    "depends_on": [
      "K06",
      "K13"
    ],
    "files": [
      "docs/technical/architecture/configuration.md",
      "docs/technical/data/data-model.md",
      "docs/technical/delivery/tests-and-traceability.md",
      "docs/technical/architecture/backend.md",
      "docs/technical/architecture/repository-layout.md"
    ],
    "brief": "Update the pages of docs/technical/ that name a model that T1.42 moves, so that no page contradicts the code. D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Consistent at each step'), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and D388 (docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) apply. The new module of each model is in docs/tickets/T1.42/tests-evidences/model-moves.yaml and in the interface of task K06 of docs/tickets/T1.42/PLAN.md.\n\nThe pages:\n- docs/technical/architecture/configuration.md: the configuration models (ConfigSection, PlatformConfig, ContextConfig, CountryRulesConfig) are now in erp_models.configuration.\n- docs/technical/data/data-model.md: models are Pydantic classes of erp_models by kind. Name the kinds that now hold models.\n- docs/technical/delivery/tests-and-traceability.md: the erp_testing models (PostgresServerConfig, PostgresConnection, StandInRoute, StandInRequest, StandInAnswer, HttpMethod, SyntheticCatalog, SyntheticCompany, SyntheticUser) are now in erp_models.testing.<domain>, while StandInServer, SyntheticCompanyContext and the fixtures stay in erp_testing. Also the new conventions rules: models_outside_the_library and models_packages_outside_the_library.\n- docs/technical/architecture/backend.md: CountryPack, CountryRule, RuleVersion and CountryRulesConfig now in erp_models.\n- docs/technical/architecture/repository-layout.md: the 'Today' section, where every model of the open product is now in erp_models, importers.yaml is generated, and the conventions rules hold.\n\nKeep each page's shape and its 'Last reviewed' line, dated 2026-11-29 (T1.42). Write plain British English with no em dashes. Do not touch docs/technical/delivery/ci-cd-and-stages.md, which ticket T1.19 holds, nor docs/specs/, which is read-only.",
    "done_when": "`uv run pytest tests/layout -n 2` passes, and `grep -rn 'erp_\\(config\\|context\\|country_rules\\|logging\\|metering\\|outbox\\|testing\\|platform\\)\\.models' docs/technical` prints nothing.",
    "interface": "",
    "wave": 6
  },
  {
    "id": "K12",
    "title": "README and graph of backend/models",
    "agent": "doc-writer",
    "depends_on": [
      "K06"
    ],
    "files": [
      "backend/models/README.md",
      "backend/models/.graphify/"
    ],
    "brief": "Update backend/models/README.md for the models library after T1.42, and redraw its graph (TKT-29, the `readme` skill in .claude/skills/readme/, with the root README.md as model). Sources: D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Models library', 'importers.yaml'), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md), D388 (docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) and docs/technical/architecture/repository-layout.md.\n\nThe README explains:\n- the kinds and what each now holds (configuration, context, catalogs/refusals and catalogs/countries, schema/requests and schema/responses, outputs/contracts, events/metering, testing/postgres, stand_in and synthetic, exceptions/errors);\n- the rule 'defined once, by kind, never by the package that uses it' and why a company needs it;\n- importers.yaml, its generator and its test;\n- the Mermaid diagram in How it works;\n- the Structure tree, one comment per entry.\n\nThe moves are listed in docs/tickets/T1.42/tests-evidences/model-moves.yaml. Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/models`. Do not edit backend/models/importers.yaml, nor the container READMEs (backend/, backend/shared/, backend/): `ticket_tree.py integrate` redraws them (TKT-16, TKT-29).",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/models` prints nothing.",
    "interface": "",
    "wave": 4
  },
  {
    "id": "K13",
    "title": "Fix the dead links and paths left by the model moves (backend/shared/entities/README.md, AGENT.md)",
    "agent": "doc-writer",
    "depends_on": [
      "K06",
      "K10"
    ],
    "files": [
      "AGENT.md",
      "backend/shared/entities/README.md"
    ],
    "brief": "Fix the links that T1.42's moves left dead in backend/shared/entities/README.md. Line 99 links operation_not_supported_errors.py at backend/models/src/erp_models/exceptions/errors/operations/operation_not_supported_errors.py; the file now lives at backend/models/src/erp_models/exceptions/errors/operations/operation_not_supported_errors.py. Check every other relative link of the README the same way, against the files on disk and docs/tickets/T1.42/tests-evidences/model-moves.yaml, and fix the dead ones. Change no prose beyond the links. Standing OK of the owner (2026-12-01): any other README of backend/models or backend/shared whose links T1.42's moves left dead is added to this task's files. Also correct AGENT.md lines 39 and 110, which K10 wrote from a brief planned before T1.37: they say the closed devops service is at `backend/services/devops`, 'until T1.37 moves it'. T1.37 is done and devops lives at `backend/devops` (D576): write `backend/devops` and drop the 'until T1.37' clauses. Change nothing else in AGENT.md.\n\nInterface: backend/shared/entities/README.md links every moved model, enum and exception at its new path under backend/models/src/erp_models/, and AGENT.md names the devops service at backend/devops.",
    "done_when": "python3 .claude/scripts/docs/readmes.py check prints nothing for backend/shared/entities, and every relative link of the README resolves to a file on disk. AGENT.md names no `backend` path.",
    "interface": "backend/shared/entities/README.md links every moved model, enum and exception at its new path under backend/models/src/erp_models/, and AGENT.md names the devops service at backend/devops.",
    "wave": 5
  }
]
```

</details>
