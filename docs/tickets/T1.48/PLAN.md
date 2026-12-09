# T1.48: Endpoints in the FastAPI standard, plan

**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [D585](../../specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md)
- [the conventions page](../../technical/architecture/conventions.md)
- [D586](../../specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md)
- [📜 D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)
- [📜 D584](../../specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md)
- [📜 D582](../../specs/06-decisions/technical/d582-folders-grouped-by-domain.md)
- [🏗️ The service and repository layers](../../technical/architecture/service-and-repository-layers.md)
- [🏗️ Repository layout](../../technical/architecture/repository-layout.md)
<!-- /ticket:specs -->

## Summary

T1.48 is planned as 22 tasks in 5 waves.

- **Wave 1 (9 test-writers):**
  - Three tasks write the convention rules. The first covers ResourceRouter classes and the api/v1-mirrors-service rule (D585, D586 rule 3). The second covers the tags (D586 rule 1). The third follows the moves: DOMAIN_AREAS, the guard's layout test, and router naming deeper than two levels.
  - Five tasks move and adapt the devops tests into the mirrored tree: spend and agent, github, platform and copy, the top-level api tests, and the HealthDataGuard tests.
  - One task updates the platform tag tests.
- **Wave 2 (4 implementers):**
  - HealthDataGuard moves to service/platform/utils/.
  - Four new Depends providers go into api/dependencies.py.
  - The three request routers get kebab-case tags.
  - Platform gets its 'health' tag, and its openapi.json and Bruno collection are regenerated.
- **Wave 3 (5 implementers and the platform README):** five tasks convert and move the routers: spend (budget, cost), agent (devops_agent, quality), github (vulnerability_case, user feature, user ticket), platform (audit, health) and copy. Each is a module-level APIRouter with Depends providers. Function names stay the same, so operationIds do not change. The platform README task also runs in this wave.
- **Wave 4 (one implementer):** AppFactory is rewired: the services go on app.state, the 14 kebab-case TAGS are set, the old router packages and resource.py are deleted, and openapi-before.json is regenerated. Only tags and the descriptions of the converted endpoints may change.
- **Wave 5:** the devops README and its graph, then AGENT.md and the three architecture pages.

No task touches the two pages T1.36 holds. Every interface is written in full in each task that pins it.

## Assumptions

- The ticket starts after T1.35 is merged, as the roadmap row states.
- The roadmap row names no use case, business rule, entity, flow or budget, so none is linked; the criteria cite the decisions.
- Which router, if any, truly cannot be converted is settled by the plan; the conservative option is to convert all five and keep api/v1/routers/ empty.
- The exact mapping of the current api/v1/ folders (devops_agent/, vulnerability_case/) to the paths the roadmap lists is fixed by the plan, which follows the roadmap's list.
- check_ticket.py was not run by me; the workflow runs it next.
- All five class routers (budget, copy, cost, quality, vulnerability_case) can be converted. This is the conservative option of TICKET.md: api/v1/resource.py is removed and api/v1/routers/ is never created.
- The private helpers of the class routers (_status_of, _notice_of, _amount_of, _costs_of, _summary_of, _aware, _role, _signed, _read, _deadline) are written inside the endpoints that use them, as T1.35's api/v1/request/vote.py and api/v1/devops_agent/devops_agent.py do. AGENT.md forbids module-level helpers and D585 forbids classes in router modules, and no decision sets up a helper class elsewhere. Class constants become literals in the decorators, or references to existing ClassVars (RoleGuard roles, RequestBudget.REQUEST_MIN, RequestCostsPage bounds).
- Each endpoint function keeps the name of the method it replaces, so that FastAPI's generated operationId (name + path + method) stays unchanged, as D585 requires. The copy router's endpoint stays named `status`, so its module does not import fastapi.status.
- The tests are renamed into the mirrored tree to avoid repeating a folder prefix (D582, checked by the entity-folder rule). The new paths are: tests/api/v1/spend/budget/, spend/cost/, agent/quality/, agent/devops_agent/, platform/audit/, platform/test_health.py, github/vulnerability_case/, github/user/test_feature.py and github/user/ticket/ticket/test_{lists,reads}.py. test_budgets_run_admission.py becomes test_run_admission.py.
- The NO_ENTITY_FOLDERS entry of service/health_data_guard is removed and nothing is added. service/platform/utils/ sits under a domain area, which the entity-folder rule skips, and utils is one of the shared folders of the service-entity rule.
- The tag rules read the tags statically with ast: the tags= keyword of APIRouter(...) calls and route decorators under <pkg>/api/, and the names of AppFactory.TAGS in api/app.py. A route added through add_api_route inside a class (only possible in api/v1/routers/, which stays empty) is not read.
- The api/v1 mirror rule compares every .py file below api/v1/ (except __init__.py, resource.py and routers/) with a file at the same relative path below service/. platform's api/v1/health/health.py already passes.
- Until AppFactory is rewired, the new router modules exist beside the old ones. The application task (K19), not the router tasks, deletes the old packages, so the application keeps building in every worker's worktree. The router tasks' behaviour tests that go through AppFactory pass fully only after K19.
- backend/devops/tests/api/openapi-before.json is regenerated by the application task. It changes only in its tags and in the descriptions of the converted endpoints, whose docstrings now end at the form feed (D585, Consequences).
- The Bruno collection of platform is regenerated only if `bruno_collection.py check` reports it stale. D586 states that it keeps its requests/health/ folder.
- AGENT.md is updated by a doc-writer task, being documentation like docs/technical/. The two pages held by T1.36 (ci-cd-and-stages.md, devops.md) name no moved file and are not touched.
- The platform README and its graph are updated because the platform's code changes (its tag), as TKT-29 requires. backend/README.md is a container whose graph the integration redraws.

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K06](#k06), [K07](#k07), [K08](#k08), [K09](#k09) | 8 of 9 |
| 2 | [K10](#k10), [K11](#k11), [K12](#k12), [K13](#k13), [K17](#k17) | 5 of 5 |
| 3 | [K14](#k14), [K15](#k15), [K16](#k16), [K18](#k18), [K21](#k21) | 5 of 5 |
| 4 | [K19](#k19) | 1 of 1 |
| 5 | [K20](#k20), [K22](#k22) | 2 of 2 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Convention tests: ResourceRouter classes and api/v1 mirroring service/ | 🧪 test-writer | none | [K17](#k17), [K14](#k14), [K15](#k15), [K16](#k16), [K18](#k18), [K19](#k19), [K22](#k22) |
| 1 | [K02](#k02) Convention tests: one kebab-case tag per endpoint, named in AppFactory.TAGS | 🧪 test-writer | none | [K12](#k12), [K13](#k13), [K17](#k17), [K14](#k14), [K15](#k15), [K16](#k16), [K18](#k18), [K19](#k19), [K22](#k22) |
| 1 | [K03](#k03) Convention helpers, router naming and guard layout follow the D586 moves | 🧪 test-writer | none | [K10](#k10), [K19](#k19), [K22](#k22) |
| 1 | [K04](#k04) devops api tests: spend (budget, cost) and agent (devops_agent, quality) in the mirrored tree | 🧪 test-writer | none | [K14](#k14), [K15](#k15) |
| 1 | [K05](#k05) devops api tests: github (vulnerability cases, user features, user tickets) in the mirrored tree | 🧪 test-writer | none | [K16](#k16) |
| 1 | [K06](#k06) devops api tests: platform (audit, health) in the mirrored tree, and copy on the module router | 🧪 test-writer | none | [K17](#k17), [K18](#k18) |
| 1 | [K07](#k07) devops api tests: AppFactory state, kebab-case TAGS and the new Depends providers | 🧪 test-writer | none | [K11](#k11), [K19](#k19) |
| 1 | [K08](#k08) devops service tests: HealthDataGuard under service/platform/utils/ | 🧪 test-writer | none | [K10](#k10) |
| 1 | [K09](#k09) platform tests: the health endpoint tagged 'health' in kebab case | 🧪 test-writer | none | [K13](#k13) |
| 2 | [K10](#k10) Move HealthDataGuard to service/platform/utils/guard.py | 🐍 implementer | [K08](#k08), [K03](#k03) | [K19](#k19), [K20](#k20), [K22](#k22) |
| 2 | [K11](#k11) Four Depends providers in api/dependencies.py for the copy, cost, quality and vulnerability-case services | 🐍 implementer | [K07](#k07) | [K14](#k14), [K15](#k15), [K16](#k16), [K18](#k18), [K19](#k19) |
| 2 | [K12](#k12) Kebab-case tags on the three request routers | 🐍 implementer | [K02](#k02) | [K19](#k19) |
| 2 | [K13](#k13) platform: the 'health' tag, its OpenAPI document and its Bruno collection | 🐍 implementer | [K09](#k09), [K02](#k02) | [K21](#k21) |
| 2 | [K17](#k17) Move the audit and health routers into api/v1/platform/ | 🐍 implementer | [K06](#k06), [K01](#k01), [K02](#k02) | [K19](#k19) |
| 3 | [K14](#k14) Convert the budget and cost routers into api/v1/spend/ | 🐍 implementer | [K04](#k04), [K11](#k11), [K01](#k01), [K02](#k02) | [K19](#k19) |
| 3 | [K15](#k15) Move devops_agent and convert quality into api/v1/agent/ | 🐍 implementer | [K04](#k04), [K11](#k11), [K01](#k01), [K02](#k02) | [K19](#k19) |
| 3 | [K16](#k16) Convert the vulnerability-case router and move the user feature and ticket routers into api/v1/github/ | 🐍 implementer | [K05](#k05), [K11](#k11), [K01](#k01), [K02](#k02) | [K19](#k19) |
| 3 | [K18](#k18) Convert the copy router to the FastAPI standard | 🐍 implementer | [K06](#k06), [K11](#k11), [K01](#k01), [K02](#k02) | [K19](#k19) |
| 3 | [K21](#k21) platform README and code graph after the kebab-case tag | 📝 doc-writer | [K13](#k13) | none |
| 4 | [K19](#k19) Rewire AppFactory on the module routers, kebab-case TAGS, remove ResourceRouter and the old router packages, regenerate the OpenAPI snapshot | 🐍 implementer | [K01](#k01), [K02](#k02), [K03](#k03), [K07](#k07), [K10](#k10), [K11](#k11), [K12](#k12), [K14](#k14), [K15](#k15), [K16](#k16), [K17](#k17), [K18](#k18) | [K20](#k20), [K22](#k22) |
| 5 | [K20](#k20) devops README and code graph after the router conversion and the D586 moves | 📝 doc-writer | [K19](#k19), [K10](#k10) | none |
| 5 | [K22](#k22) AGENT.md and the architecture pages: standard endpoints, kebab-case tags, api/v1 mirroring service/ | 📝 doc-writer | [K19](#k19), [K10](#k10), [K01](#k01), [K02](#k02), [K03](#k03) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Convention tests: ResourceRouter classes and api/v1 mirroring service/"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Convention tests: one kebab-case tag per endpoint, named in AppFactory.TAGS"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Convention helpers, router naming and guard layout follow the D586 moves"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>devops api tests: spend (budget, cost) and agent (devops_agent, quality) in the mirrored tree"]:::test_writer
    K05["K05 · 🧪 test-writer<br/>devops api tests: github (vulnerability cases, user features, user tickets) in the mirrored tree"]:::test_writer
    K06["K06 · 🧪 test-writer<br/>devops api tests: platform (audit, health) in the mirrored tree, and copy on the module router"]:::test_writer
    K07["K07 · 🧪 test-writer<br/>devops api tests: AppFactory state, kebab-case TAGS and the new Depends providers"]:::test_writer
    K08["K08 · 🧪 test-writer<br/>devops service tests: HealthDataGuard under service/platform/utils/"]:::test_writer
    K09["K09 · 🧪 test-writer<br/>platform tests: the health endpoint tagged 'health' in kebab case"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K10["K10 · 🐍 implementer<br/>Move HealthDataGuard to service/platform/utils/guard.py"]:::implementer
    K11["K11 · 🐍 implementer<br/>Four Depends providers in api/dependencies.py for the copy, cost, quality and vulnerability-case services"]:::implementer
    K12["K12 · 🐍 implementer<br/>Kebab-case tags on the three request routers"]:::implementer
    K13["K13 · 🐍 implementer<br/>platform: the 'health' tag, its OpenAPI document and its Bruno collection"]:::implementer
    K17["K17 · 🐍 implementer<br/>Move the audit and health routers into api/v1/platform/"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K14["K14 · 🐍 implementer<br/>Convert the budget and cost routers into api/v1/spend/"]:::implementer
    K15["K15 · 🐍 implementer<br/>Move devops_agent and convert quality into api/v1/agent/"]:::implementer
    K16["K16 · 🐍 implementer<br/>Convert the vulnerability-case router and move the user feature and ticket routers into api/v1/github/"]:::implementer
    K18["K18 · 🐍 implementer<br/>Convert the copy router to the FastAPI standard"]:::implementer
    K21["K21 · 📝 doc-writer<br/>platform README and code graph after the kebab-case tag"]:::doc_writer
  end
  subgraph W4["Wave 4"]
    direction TB
    K19["K19 · 🐍 implementer<br/>Rewire AppFactory on the module routers, kebab-case TAGS, remove ResourceRouter and the old router packages, regenerate the OpenAPI snapshot"]:::implementer
  end
  subgraph W5["Wave 5"]
    direction TB
    K20["K20 · 📝 doc-writer<br/>devops README and code graph after the router conversion and the D586 moves"]:::doc_writer
    K22["K22 · 📝 doc-writer<br/>AGENT.md and the architecture pages: standard endpoints, kebab-case tags, api/v1 mirroring service/"]:::doc_writer
  end
  K08 --> K10
  K03 --> K10
  K07 --> K11
  K02 --> K12
  K09 --> K13
  K02 --> K13
  K06 --> K17
  K01 --> K17
  K02 --> K17
  K04 --> K14
  K11 --> K14
  K01 --> K14
  K02 --> K14
  K04 --> K15
  K11 --> K15
  K01 --> K15
  K02 --> K15
  K05 --> K16
  K11 --> K16
  K01 --> K16
  K02 --> K16
  K06 --> K18
  K11 --> K18
  K01 --> K18
  K02 --> K18
  K13 --> K21
  K01 --> K19
  K02 --> K19
  K03 --> K19
  K07 --> K19
  K10 --> K19
  K11 --> K19
  K12 --> K19
  K14 --> K19
  K15 --> K19
  K16 --> K19
  K17 --> K19
  K18 --> K19
  K19 --> K20
  K10 --> K20
  K19 --> K22
  K10 --> K22
  K01 --> K22
  K02 --> K22
  K03 --> K22
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Convention tests: ResourceRouter classes and api/v1 mirroring service/

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K17](#k17), [K14](#k14), [K15](#k15), [K16](#k16), [K18](#k18), [K19](#k19), [K22](#k22) |

**Files** (only this task may change them in its wave):

- `tests/conventions/routers/router_class_scanner.py`
- `tests/conventions/routers/test_router_class_scanner.py`
- `tests/conventions/routers/test_router_classes.py`
- `tests/conventions/api_mirror/api_mirror_scanner.py`
- `tests/conventions/api_mirror/test_api_mirror_scanner.py`
- `tests/conventions/api_mirror/test_api_mirror.py`

**Done when:** `uv run pytest tests/conventions/routers/test_router_class_scanner.py tests/conventions/api_mirror/test_api_mirror_scanner.py -n 2` passes. `uv run --all-packages pytest --collect-only -q tests/conventions/routers tests/conventions/api_mirror` collects every test. test_router_classes.py and test_api_mirror.py fail only on today's class routers and unmirrored modules of backend/devops.

**Brief:**

Write two new rules of tests/conventions/, each as a scanner class plus a test on fixture trees (tmp_path) plus a test on the repository. Apply [D585](docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md): a ResourceRouter subclass may only be in api/v1/routers/, and a router module holds no class. Apply rule 3 of [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md): every router module of api/v1/ sits at the path of a module of service/, except api/v1/resource.py and api/v1/routers/. The pages are listed in [the conventions page](docs/technical/architecture/conventions.md).

What to write:
- tests/conventions/routers/router_class_scanner.py (class RouterClassScanner) and tests/conventions/api_mirror/api_mirror_scanner.py (class ApiMirrorScanner), as pinned below. Model them on tests/conventions/endpoints/endpoint_scanner.py: read the files with ast and never import them, find the services with tests.conventions.helpers.service_folders, and return sorted offender texts.
- test_router_class_scanner.py, one TestRouterClassScanner class. Each rule fails on a fixture of its breach and passes on a clean one:
  - a class `class BudgetsRouter(ResourceRouter)` in backend/demo/src/erp_demo/api/v1/spend/budget.py;
  - a router module api/v1/items/items.py that holds `router = APIRouter()` and a class;
  - api/v1/resource.py with no subclass in api/v1/routers/;
  - a clean tree where the subclass is in api/v1/routers/budget.py.
  Every fixture tree needs backend/demo/Dockerfile so that service_folders finds the service.
- test_api_mirror_scanner.py, one TestApiMirrorScanner class:
  - a fixture api/v1/spend/budget.py with no service/spend/budget.py fails;
  - a fixture with the matching service file passes;
  - api/v1/resource.py, api/v1/routers/x.py and __init__.py are never reported.
- test_router_classes.py (TestRouterClasses) and test_api_mirror.py (TestApiMirror) assert on tests.conventions.helpers.ROOT that each rule returns [].

Tests style (AGENT.md, Tests): one class per file, no docstrings or import comments, tests named as sentences, no __init__.py. The scanner classes follow the style of the existing scanners (a docstring on the class and on each method).

The two repository tests fail today on BudgetsRouter, CopiesRouter, CostsRouter, QualityRouter and VulnerabilityCaseRouter, and on the unmirrored modules. That is expected: the implementers make them pass.

Interface (the tests and the code meet on it): Test modules of the repository's tests/ (no __init__.py; each scanner reads a tree with ast and never imports it; offenders are returned sorted):
- tests/conventions/routers/router_class_scanner.py: class RouterClassScanner
  - ROUTER_BASE: ClassVar[str] = "ResourceRouter"
  - ROUTERS_FOLDER: ClassVar[Tuple[str, str, str]] = ("api", "v1", "routers")
  - RESOURCE_FILE: ClassVar[str] = "resource.py"
  - def __init__(self, root: Path) -> None
  - def misplaced_router_classes(self) -> List[str]: covers every class in the src/ of a service (tests.conventions.helpers.service_folders) that has a base named ResourceRouter (an ast.Name id or an ast.Attribute attr) and whose file is not under &lt;pkg>/api/v1/routers/. Each offender reads "&lt;path relative to root>:&lt;line> &lt;ClassName>".
  - def router_modules_with_classes(self) -> List[str]: covers every module-level class of a file under &lt;pkg>/api/v1/ (api/v1/routers/ left out) that also holds a module-level `router` assignment. Each offender reads "&lt;path>:&lt;line> &lt;ClassName>".
  - def unused_resource_bases(self) -> List[str]: covers every &lt;pkg>/api/v1/resource.py of a service whose &lt;pkg>/api/v1/routers/ holds no ResourceRouter subclass. Each offender reads "&lt;path>".
- tests/conventions/api_mirror/api_mirror_scanner.py: class ApiMirrorScanner
  - EXCEPTIONS: ClassVar[FrozenSet[str]] = frozenset({"resource.py", "routers"})
  - def __init__(self, root: Path) -> None
  - def unmirrored_routers(self) -> List[str]: covers every .py file below &lt;pkg>/api/v1/ of every service, except __init__.py, api/v1/resource.py and everything below api/v1/routers/, whose path relative to api/v1/ names no file at the same relative path below &lt;pkg>/service/. Each offender reads "&lt;path>: no service/&lt;relative path>".
The repository state these tests expect, which the implementers write:
- no class of backend/ inherits from ResourceRouter;
- backend/devops/src/erp_devops/api/v1/resource.py is removed, and api/v1/routers/ does not exist;
- the router modules of devops are api/v1/platform/audit.py, platform/health.py, spend/budget.py, spend/cost.py, agent/devops_agent.py, agent/quality.py, github/user/feature.py, github/user/ticket/ticket.py, github/vulnerability_case.py, copy/copy.py, request/request.py, request/status.py and request/vote.py. Each holds one module-level `router = APIRouter(...)` and no class, and each matches the service module at the same path;
- platform keeps api/v1/health/health.py, which matches service/health/health.py.

### <a id="k02"></a>K02: Convention tests: one kebab-case tag per endpoint, named in AppFactory.TAGS

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K12](#k12), [K13](#k13), [K17](#k17), [K14](#k14), [K15](#k15), [K16](#k16), [K18](#k18), [K19](#k19), [K22](#k22) |

**Files** (only this task may change them in its wave):

- `tests/conventions/tags/tag_scanner.py`
- `tests/conventions/tags/test_tag_scanner.py`
- `tests/conventions/tags/test_tags.py`

**Done when:** `uv run pytest tests/conventions/tags/test_tag_scanner.py -n 2` passes. `uv run --all-packages pytest --collect-only -q tests/conventions/tags` collects every test. tests/conventions/tags/test_tags.py fails only on today's capitalised tags of backend/devops and backend/platform.

**Brief:**

Write the tag rules of [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md) (rule 1) in tests/conventions/tags/, as listed by [the conventions page](docs/technical/architecture/conventions.md). The kebab-case format is that of [D583](docs/specs/06-decisions/technical/d583-hyphens-not-underscores-in-values-and-file-names.md).

What to write:
- tag_scanner.py: class TagScanner, as pinned below. Model it on tests/conventions/endpoints/endpoint_scanner.py: read the api/ files of every service with ast, find the services with tests.conventions.helpers.service_folders, and return sorted offender texts.
- test_tag_scanner.py, one TestTagScanner class with fixture trees in tmp_path. Each tree has backend/demo/Dockerfile, backend/demo/src/erp_demo/api/app.py (with an `AppFactory` class holding a `TAGS` ClassVar list of {"name", "description"} dicts) and router modules. Each rule fails on a fixture of its breach and passes on a clean tree:
  - a tag 'Agent runs' or 'agent_runs' on an APIRouter, on a decorator and in TAGS;
  - an endpoint with no tag, and one with two tags (router tag plus decorator tag);
  - an endpoint tag missing from TAGS.
  Also cover a router whose decorators each carry one tag and whose APIRouter has none, as api/v1/agent/devops_agent.py does.
- test_tags.py, one TestTags class: on tests.conventions.helpers.ROOT, the three rules return [].

Tests style: AGENT.md, Tests. test_tags.py fails today on the capitalised tags of devops and platform; the implementers make it pass.

Interface (the tests and the code meet on it): Test module of the repository's tests/ (no __init__.py; it reads a tree with ast and never imports it; offenders are returned sorted):
- tests/conventions/tags/tag_scanner.py: class TagScanner
  - KEBAB_CASE: ClassVar[re.Pattern[str]] = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
  - ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset({"get", "post", "put", "patch", "delete", "head", "options", "api_route"})
  - APP_FILE: ClassVar[str] = "app.py"
  - APP_CLASS: ClassVar[str] = "AppFactory"
  - TAGS_NAME: ClassVar[str] = "TAGS"
  - def __init__(self, root: Path) -> None
  - def tags_not_in_kebab_case(self) -> List[str]: covers every string of a `tags=[...]` keyword of an APIRouter(...) call or a route decorator in a file under &lt;pkg>/api/ of a service, and every "name" of AppFactory.TAGS in &lt;pkg>/api/app.py, that does not match KEBAB_CASE. Each offender reads "&lt;path>:&lt;line> '&lt;tag>'".
  - def endpoints_without_one_tag(self) -> List[str]: covers every module-level function under &lt;pkg>/api/ decorated with @&lt;router>.&lt;method>(...) whose tags are not exactly one. Its tags are those of its module's `router = APIRouter(tags=[...])` plus those of its decorator. Each offender reads "&lt;path>:&lt;line> &lt;function> has &lt;n> tags".
  - def tags_missing_from_app_tags(self) -> List[str]: covers every tag of an endpoint of a service that is not a "name" in that service's AppFactory.TAGS. Each offender reads "&lt;path>:&lt;line> '&lt;tag>'".
The tags the repository must carry (D586):
- devops tags: health, audit, costs, budgets, copies, quality, agent-runs, agent-rights, intake-requests, user-features, user-tickets, request-statuses, request-votes and vulnerability-cases. Each is set once on its module's APIRouter(tags=[...]), except agent-runs and agent-rights, which sit on the decorators of api/v1/agent/devops_agent.py.
- devops AppFactory.TAGS names the same 14 tags in this order, each with its description unchanged: health, intake-requests, user-features, user-tickets, agent-runs, agent-rights, audit, copies, costs, budgets, quality, request-statuses, request-votes, vulnerability-cases.
- platform: the tag health, set on the APIRouter of api/v1/health/health.py, and AppFactory.TAGS = [{"name": "health", "description": "Whether the service is alive."}].

### <a id="k03"></a>K03: Convention helpers, router naming and guard layout follow the D586 moves

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K10](#k10), [K19](#k19), [K22](#k22) |

**Files** (only this task may change them in its wave):

- `tests/conventions/helpers.py`
- `tests/conventions/layouts/test_domain_layout.py`
- `tests/conventions/file_names/layer_name_scanner.py`
- `tests/conventions/file_names/test_layer_name_scanner.py`

**Done when:** `uv run pytest tests/conventions/file_names/test_layer_name_scanner.py -n 2` passes. `uv run --all-packages pytest --collect-only -q tests/conventions/layouts/test_domain_layout.py tests/conventions/file_names` collects every test. The repository-level tests that read DOMAIN_AREAS fail only on the folders still to be moved: backend/devops api/v1, tests/api/v1 and service/health_data_guard.

**Brief:**

Make the existing convention rules follow the moves of [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md): api/v1/ is grouped by the domains of service/ (rule 3), and HealthDataGuard moves to service/platform/utils/guard.py (rule 2). This refines [D582](docs/specs/06-decisions/technical/d582-folders-grouped-by-domain.md) and the router naming of [D584](docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md).

What to change:
- tests/conventions/helpers.py:
  - set the DOMAIN_AREAS of backend/devops/src/erp_devops/api/v1 and backend/devops/tests/api/v1 to the six domains below;
  - drop health_data_guard from the DOMAIN_AREAS of service/ and tests/service;
  - remove the NO_ENTITY_FOLDERS key backend/devops/src/erp_devops/service/health_data_guard and add nothing. utils/ under the platform domain is already skipped by the entity-folder rule (it is under a domain area) and is one of the SHARED_FOLDERS of the service-entity rule.
- file_names/layer_name_scanner.py: let misnamed_routers accept the deeper router paths of a domain area, as pinned below. Keep its signature and its message, and update the class docstring.
- file_names/test_layer_name_scanner.py: add parametrized cases. These must pass: api/v1/github/user/ticket/ticket.py, api/v1/github/user/feature.py, api/v1/agent/devops_agent.py and api/v1/github/vulnerability_case.py in a grouped area. These must fail: a plural folder (api/v1/githubs/user/feature.py), and a file repeating its folder prefix (api/v1/github/user/user_feature.py). Keep the existing cases passing.
- layouts/test_domain_layout.py: the guard tests now assert that service/platform/utils/guard.py holds HealthDataGuard and that service/health_data_guard/ is gone (the old-file test is kept).

Rule pages: [the conventions page](docs/technical/architecture/conventions.md), AGENT.md 'File shape'. Tests style: AGENT.md, Tests.

Until the implementers move the files, the repository-level convention tests (entity_folders, service_entities, file_names, layouts) fail on today's tree. That is expected.

Interface (the tests and the code meet on it): tests/conventions/helpers.py:
- DOMAIN_AREAS["backend/devops/src/erp_devops/service"] and DOMAIN_AREAS["backend/devops/tests/service"] = frozenset({"github", "request", "agent", "spend", "copy", "platform", "bases", "factories", "jobs", "runnables", "exceptions"}) (health_data_guard removed).
- DOMAIN_AREAS["backend/devops/src/erp_devops/api/v1"] and DOMAIN_AREAS["backend/devops/tests/api/v1"] = frozenset({"github", "request", "agent", "spend", "copy", "platform"}).
- NO_ENTITY_FOLDERS no longer holds "backend/devops/src/erp_devops/service/health_data_guard", and nothing is added.
tests/conventions/file_names/layer_name_scanner.py, class LayerNameScanner:
- def misnamed_routers(self) -> List[str] keeps its signature and its message "&lt;path>: not api/v1/&lt;entity>/&lt;entity>.py".
- Outside a domain area the rule is unchanged: &lt;entity>/&lt;entity>.py.
- Below an api/v1 folder that is a domain area, a router may sit at &lt;domain>/[&lt;sub-domain>/...]&lt;entity>.py, as api/v1/github/user/ticket/ticket.py, api/v1/github/user/feature.py and api/v1/agent/devops_agent.py. Every folder must be in the singular. The file's stem must be in the singular and must not start with its folder's name followed by "_" (a stem equal to the folder is allowed).
tests/conventions/layouts/test_domain_layout.py, class TestDomainLayout: backend/devops/src/erp_devops/service/platform/utils/guard.py holds the class HealthDataGuard, and backend/devops/src/erp_devops/service/health_data_guard/ does not exist.
Source module the tests expect: erp_devops.service.platform.utils.guard, class HealthDataGuard, unchanged:
- def __init__(self, health_sectors: List[str], hds_certified_path: bool, logger: Optional[Logger] = None) -> None
- def allows(self, profile: CompanyProfile) -> bool
The package erp_devops.service.health_data_guard is removed.

### <a id="k04"></a>K04: devops api tests: spend (budget, cost) and agent (devops_agent, quality) in the mirrored tree

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K14](#k14), [K15](#k15) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/api/v1/budget/conftest.py`
- `backend/devops/tests/api/v1/budget/test_budget.py`
- `backend/devops/tests/api/v1/budget/test_budgets_run_admission.py`
- `backend/devops/tests/api/v1/budget/test_notices.py`
- `backend/devops/tests/api/v1/cost/conftest.py`
- `backend/devops/tests/api/v1/cost/helpers.py`
- `backend/devops/tests/api/v1/cost/test_cost.py`
- `backend/devops/tests/api/v1/quality/conftest.py`
- `backend/devops/tests/api/v1/quality/test_quality.py`
- `backend/devops/tests/api/v1/devops_agent/helpers.py`
- `backend/devops/tests/api/v1/devops_agent/devops_agent/conftest.py`
- `backend/devops/tests/api/v1/devops_agent/devops_agent/test_rights.py`
- `backend/devops/tests/api/v1/devops_agent/devops_agent/test_run.py`
- `backend/devops/tests/api/v1/spend/budget/conftest.py`
- `backend/devops/tests/api/v1/spend/budget/test_budget.py`
- `backend/devops/tests/api/v1/spend/budget/test_run_admission.py`
- `backend/devops/tests/api/v1/spend/budget/test_notices.py`
- `backend/devops/tests/api/v1/spend/cost/conftest.py`
- `backend/devops/tests/api/v1/spend/cost/helpers.py`
- `backend/devops/tests/api/v1/spend/cost/test_cost.py`
- `backend/devops/tests/api/v1/agent/quality/conftest.py`
- `backend/devops/tests/api/v1/agent/quality/test_quality.py`
- `backend/devops/tests/api/v1/agent/devops_agent/helpers.py`
- `backend/devops/tests/api/v1/agent/devops_agent/conftest.py`
- `backend/devops/tests/api/v1/agent/devops_agent/test_rights.py`
- `backend/devops/tests/api/v1/agent/devops_agent/test_run.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/devops/tests/api/v1/spend backend/devops/tests/api/v1/agent` collects every file, the only errors being imports of erp_devops.api.v1.spend.budget, spend.cost, agent.quality and agent.devops_agent, not written yet. None of the old files listed is left.

**Brief:**

Move the api tests of the budgets, costs, quality and agent routers of backend/devops into the tree that mirrors service/, and adapt them to the standard FastAPI routers. This applies [D585](docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md) and rules 1 and 3 of [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md).

Moves (create the new file, delete the old one):
- tests/api/v1/budget/ becomes tests/api/v1/spend/budget/: conftest.py, test_budget.py, test_notices.py, and test_budgets_run_admission.py renamed test_run_admission.py.
- tests/api/v1/cost/ becomes tests/api/v1/spend/cost/ (conftest.py, helpers.py, test_cost.py).
- tests/api/v1/quality/ becomes tests/api/v1/agent/quality/.
- tests/api/v1/devops_agent/helpers.py and tests/api/v1/devops_agent/devops_agent/{conftest,test_rights,test_run}.py become tests/api/v1/agent/devops_agent/{helpers,conftest,test_rights,test_run}.py.

After the moves:
- Update every import to the new helper paths pinned below. Fix any path computed from __file__, since the folders are one level deeper.
- Keep every existing test.
- Rename test classes that name a removed class (TestBudgetsRouter becomes TestBudget, TestCostsRouter becomes TestCost, TestQualityRouter becomes TestQuality).
- In each of test_budget.py, test_cost.py, test_quality.py and test_run.py, add tests showing that the module erp_devops.api.v1.&lt;domain>.&lt;entity> exposes a module-level `router` (an APIRouter) with the prefix and the one tag pinned below. For devops_agent, the runs routes carry agent-runs and the rights routes carry agent-rights.
- The behaviour tests keep going through tests.api.v1.spend.cost.helpers.build_client (AppFactory), so their paths, roles, status codes and bodies stay those of today: the HTTP contract does not change.

The file names avoid repeating a folder prefix (D582). Other tasks import these helpers at the pinned paths: tests/api/test_app.py, tests/api/v1/platform/audit/. Style: AGENT.md, Tests (no __init__.py, one class per file, sentence names). Report, do not work around, imports of erp_devops.api.v1.spend.* and erp_devops.api.v1.agent.*, which do not exist yet.

Interface (the tests and the code meet on it): Shape of every router module (D585):
- It holds only `router = APIRouter(...)` and the `async def` endpoints it decorates: no class, no helper function, no module constant and no module-level logger.
- Each endpoint gets its services through `Annotated[<Service>, Depends(get_<x>_service)]` and its logger through `logger: Annotated[Logger, Depends(get_logger)]`, both from erp_devops.api.dependencies. These come after the parameters that have no default and before those that have one.
- Each endpoint logs at INFO what it did. Its docstring holds a description, a line holding only `\f`, then Google sections.
- Each endpoint function keeps the name of the method it replaces, so that its operationId stays.
- Each path, method, role (RoleGuard dependencies), status code, summary, parameter (name, order, Path/Query/Body constraints and description) and return annotation stays as in the class it replaces. The former private helpers are written inside the endpoints.
erp_devops.api.dependencies (existing providers kept): def get_logger(request: Request) -> Logger; def get_budget_service(request: Request) -> BudgetService; def get_devops_agent_service(request: Request) -> DevOpsAgentService. New providers: def get_cost_service(request: Request) -> CostService, which returns request.app.state.cost_service; def get_quality_service(request: Request) -> QualityService, which returns request.app.state.quality_service.
erp_devops.api.v1.spend.budget (replaces BudgetsRouter of api/v1/budget/budget.py):
- router = APIRouter(prefix="/v1", tags=["budgets"])
- @router.put("/requests/{request_id}/budget", dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER)))], summary="Set the budget of a request.") async def set_budget(request: Request, request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description="The request number.")], payload: Annotated[Dict[str, JsonValue], Body(description="The budget: its amount in euros.")], budgets: Annotated[BudgetService, Depends(get_budget_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Dict[str, JsonValue]
  - Raises SERequestBudgetInvalidAmountEur (answered 422) when the body is not exactly {"amount_eur": &lt;str or int, not bool>} or the amount is no number.
  - The role is ActorRole(request.headers[RoleGuard.HEADER]).
  - Answers the saved budget with "request" renamed "request_id".
- @router.get("/requests/{request_id}/budget", dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER, RoleGuard.OWNER)))], summary="Give where a request stands against its budget.") async def budget(request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description="The request number.")], budgets: Annotated[BudgetService, Depends(get_budget_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Dict[str, JsonValue]
- @router.get("/requests/{request_id}/run-admission", same readers, summary="Decide whether the next run of a request may start.") async def run_admission(request_id: &lt;as above>, kind: Annotated[str, Query(pattern=r"^[A-Za-z0-9][A-Za-z0-9._-]*$", description="The kind of work the run would do.")], budgets: &lt;as above>, logger: &lt;as above>) -> Dict[str, JsonValue]
  - Answers {"request_id", "kind", "decision", "turn_limit", "status"}.
- @router.get("/budget-notices", same readers, summary="Page the notices to the maintainers, newest first.") async def notices(budgets: &lt;as above>, logger: &lt;as above>, page: Annotated[int, Query(ge=1, description="The page, from the first.")] = 1, size: Annotated[int, Query(ge=1, le=200, description="How many notices a page holds.")] = 50) -> Dict[str, JsonValue]
  - Answers {"items", "page", "size", "total"}.
erp_devops.api.v1.spend.cost (replaces CostsRouter):
- router = APIRouter(prefix="/v1/costs", tags=["costs"], dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER, RoleGuard.OWNER)))])
- @router.get("/requests", summary="Page the costs of the requests.") async def page(costs: Annotated[CostService, Depends(get_cost_service)], logger: Annotated[Logger, Depends(get_logger)], page: Annotated[int, Query(ge=RequestCostsPage.PAGE_MIN, description="The page, from the first.")] = 1, size: Annotated[int, Query(ge=RequestCostsPage.SIZE_MIN, le=RequestCostsPage.SIZE_MAX, description="How many requests a page holds.")] = 50) -> Dict[str, JsonValue]
- @router.get("/requests/{request_id}", summary="Give the costs of one request.") async def request_costs(request_id: Annotated[int, Path(ge=RequestCosts.REQUEST_MIN, description="The request number.")], costs: &lt;as above>, logger: &lt;as above>) -> Dict[str, JsonValue]
erp_devops.api.v1.agent.devops_agent (moved from api/v1/devops_agent/devops_agent.py and unchanged but for its tags):
- router = APIRouter(prefix="/v1")
- record_run, list_runs, authorise_read and get_run are decorated with tags=["agent-runs"]; change_right and list_rights with tags=["agent-rights"]. Signatures are unchanged.
erp_devops.api.v1.agent.quality (replaces QualityRouter):
- router = APIRouter(prefix="/v1/quality", tags=["quality"], dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER,)))])
- @router.get("", summary="Give the quality of the agents' work.") async def report(period_from: Annotated[datetime, Query(alias="from", description="The start of the period, included.")], period_to: Annotated[datetime, Query(alias="to", description="The end of the period, excluded.")], quality: Annotated[QualityService, Depends(get_quality_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Dict[str, JsonValue]
  - A date without a time zone is read as UTC.
  - Answers {"from", "to", "figures", "kinds", "enough", "message"}.
After AppFactory is rewired, the old modules erp_devops.api.v1.budget.budget, cost.cost, quality.quality and devops_agent.devops_agent are deleted. AppFactory stores budget_service, cost_service, quality_service and devops_agent_service on app.state.
Test helper modules after the move (names unchanged):
- tests.api.v1.spend.cost.helpers: ROLE_HEADER, FEATURE_WORKFLOW, BUG_WORKFLOW, TURN_LIMIT, PROBLEM_KEYS, as_role, build_client(folder: str, budgets: Optional[BudgetsConfig] = None, quality: Optional[QualityConfig] = None) -> TestClient (through AppFactory(DevOpsConfig(...)).build()), a_cost_run, money, is_problem.
- tests.api.v1.agent.devops_agent.helpers: REPOSITORY, OTHER_CUSTOMER, OWN_CUSTOMER, build_client(folder: str) -> TestClient, a_run, a_right_change, a_read_request.

### <a id="k05"></a>K05: devops api tests: github (vulnerability cases, user features, user tickets) in the mirrored tree

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K16](#k16) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/api/v1/vulnerability_case/vulnerability_case/conftest.py`
- `backend/devops/tests/api/v1/vulnerability_case/vulnerability_case/helpers.py`
- `backend/devops/tests/api/v1/vulnerability_case/vulnerability_case/test_actions.py`
- `backend/devops/tests/api/v1/vulnerability_case/vulnerability_case/test_create.py`
- `backend/devops/tests/api/v1/vulnerability_case/vulnerability_case/test_rights.py`
- `backend/devops/tests/api/v1/vulnerability_case/vulnerability_case/test_reads.py`
- `backend/devops/tests/api/v1/user_feature/test_user_features.py`
- `backend/devops/tests/api/v1/user_ticket/test_user_tickets_lists.py`
- `backend/devops/tests/api/v1/user_ticket/test_user_tickets_reads.py`
- `backend/devops/tests/api/v1/github/vulnerability_case/conftest.py`
- `backend/devops/tests/api/v1/github/vulnerability_case/helpers.py`
- `backend/devops/tests/api/v1/github/vulnerability_case/test_actions.py`
- `backend/devops/tests/api/v1/github/vulnerability_case/test_create.py`
- `backend/devops/tests/api/v1/github/vulnerability_case/test_rights.py`
- `backend/devops/tests/api/v1/github/vulnerability_case/test_reads.py`
- `backend/devops/tests/api/v1/github/user/test_feature.py`
- `backend/devops/tests/api/v1/github/user/ticket/ticket/test_lists.py`
- `backend/devops/tests/api/v1/github/user/ticket/ticket/test_reads.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/devops/tests/api/v1/github` collects every file, the only errors being imports of erp_devops.api.v1.github.vulnerability_case, github.user.feature and github.user.ticket.ticket, not written yet. None of the old files listed is left.

**Brief:**

Move the api tests of the github domain of backend/devops into the tree that mirrors service/github/, and adapt them to the standard FastAPI routers. This applies [D585](docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md) and rules 1 and 3 of [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md).

Moves (create the new file, delete the old one):
- tests/api/v1/vulnerability_case/vulnerability_case/*.py become tests/api/v1/github/vulnerability_case/*.py, with the same names.
- tests/api/v1/user_feature/test_user_features.py becomes tests/api/v1/github/user/test_feature.py.
- tests/api/v1/user_ticket/test_user_tickets_lists.py and test_user_tickets_reads.py become tests/api/v1/github/user/ticket/ticket/test_lists.py and test_reads.py.

The new names avoid repeating a folder prefix (D582). After the moves:
- Update imports to the helper path pinned below. Fix __file__-relative paths, such as ERROR_CODES in conftest.py.
- conftest.py builds `app = FastAPI()`, registers RunProblemHandler(ERROR_CODES), sets app.state.vulnerability_case_service = build_service(tmp_path, advisories, moment), and includes the module-level `router` of erp_devops.api.v1.github.vulnerability_case.
- test_reads.py and test_rights.py no longer read VulnerabilityCaseRouter.PREFIX, HANDLERS or READERS:
  - assert router.prefix == "/v1/vulnerability-cases" and router.tags == ["vulnerability-cases"];
  - the OpenAPI tags of every route become {"vulnerability-cases"};
  - the roles are proven by behaviour: the maintainer changes, the hosting engineer only reads, and OUTSIDERS get 403 on CHANGES and READS.
- The user feature and ticket tests import their routers from erp_devops.api.v1.github.user.feature and erp_devops.api.v1.github.user.ticket.ticket, if they import them at all. Assert their routers' tags user-features and user-tickets.
- Keep every other test. Paths, status codes and bodies are unchanged.

tests/api/test_lifespan_run.py imports these helpers at the pinned path. Style: AGENT.md, Tests. Report, do not work around, the imports of the new modules not written yet.

Interface (the tests and the code meet on it): Shape of every router module (D585):
- It holds only `router = APIRouter(...)` and the `async def` endpoints it decorates: no class, no helper function, no module constant and no module-level logger.
- Each endpoint gets its services through `Annotated[<Service>, Depends(get_<x>_service)]` and its logger through `logger: Annotated[Logger, Depends(get_logger)]`, both from erp_devops.api.dependencies. These come after the parameters that have no default and before those that have one.
- Each endpoint logs at INFO what it did. Its docstring holds a description, a line holding only `\f`, then Google sections.
- Each endpoint function keeps the name of the method it replaces, so that its operationId stays.
- Each path, method, role (RoleGuard dependencies), status code, summary, parameter (name, order, Path/Query/Body constraints and description) and return annotation stays as in the class it replaces. The former private helpers are written inside the endpoints.
erp_devops.api.dependencies, new provider: def get_vulnerability_case_service(request: Request) -> VulnerabilityCaseService, which returns request.app.state.vulnerability_case_service. Existing providers kept: get_logger, get_user_feature_service and get_user_ticket_service.
erp_devops.api.v1.github.vulnerability_case (replaces VulnerabilityCaseRouter):
- router = APIRouter(prefix="/v1/vulnerability-cases", tags=["vulnerability-cases"])
- HANDLE means dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER,)))]; READ means dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER)))].
- S stands for service: Annotated[VulnerabilityCaseService, Depends(get_vulnerability_case_service)]; L stands for logger: Annotated[Logger, Depends(get_logger)].
- @router.post("", status_code=201, HANDLE, summary="Report one vulnerability case.") async def create_case(request: Request, payload: Annotated[Dict[str, JsonValue], Body(description="The case to report.")], S, L) -> Dict[str, JsonValue]
- @router.get("", READ, summary="Page the vulnerability cases.") async def list_cases(S, L, view: Optional[str] = None, state: Optional[str] = None, severity: Optional[str] = None, exploited: Optional[str] = None, advisory: Optional[str] = None, cursor: Optional[str] = None, limit: int = 50) -> Dict[str, JsonValue]
- @router.get("/{advisory}", READ, summary="Give one vulnerability case.") async def case(advisory: str, S, L) -> Dict[str, JsonValue]
- @router.get("/{advisory}/history", READ, summary="Give every version of one vulnerability case.") async def history(advisory: str, S, L) -> List[Dict[str, JsonValue]]
- @router.patch("/{advisory}", HANDLE, summary="Change the severity or the exploitation of one case.") async def change(request: Request, advisory: str, payload: Annotated[Dict[str, JsonValue], Body(description="The severity and the exploitation.")], S, L) -> Dict[str, JsonValue]
- @router.post("/{advisory}/confirmation", HANDLE, summary="Confirm one reported case.") async def confirm(request: Request, advisory: str, payload: Annotated[Dict[str, JsonValue], Body(description="The severity and the exploitation.")], S, L) -> Dict[str, JsonValue]
- @router.post("/{advisory}/closure", HANDLE, summary="Close one reported case.") async def close(request: Request, advisory: str, S, L) -> Dict[str, JsonValue]
- @router.post("/{advisory}/reports/{deadline}", HANDLE, summary="Record one report of the CRA as sent.") async def send_report(request: Request, advisory: str, deadline: str, S, L) -> Dict[str, JsonValue]
- @router.post("/{advisory}/fix", HANDLE, summary="Record the fix of one confirmed case.") async def record_fix(request: Request, advisory: str, payload: Annotated[Dict[str, JsonValue], Body(description="The release, its time and the failing test.")], S, L) -> Dict[str, JsonValue]
- @router.post("/{advisory}/disclosure", HANDLE, summary="Disclose one fixed case and publish its advisory.") async def disclose(request: Request, advisory: str, S, L) -> Dict[str, JsonValue]
- Behaviour kept:
  - the author is request.headers.get(RoleGuard.HEADER, "");
  - a body holding "changed_by" raises SEVulnerabilityCaseCreationInvalidChangedBy, SEVulnerabilityCaseChangeInvalidChangedBy or SEVulnerabilityCaseFixInvalidChangedBy (422);
  - a Pydantic ValidationError is re-raised as RequestValidationError(error.errors(include_input=False, include_context=False));
  - an unknown deadline raises RequestValidationError on loc ("path", "deadline");
  - an advisory with no case raises SEVulnerabilityCaseNotFoundError (404).
erp_devops.api.v1.github.user.feature (moved from api/v1/user_feature/user_feature.py): router = APIRouter(prefix="/v1/intake/user-features", tags=["user-features"]); list_user_features is unchanged.
erp_devops.api.v1.github.user.ticket.ticket (moved from api/v1/user_ticket/user_ticket.py): router = APIRouter(prefix="/v1/intake/user-tickets", tags=["user-tickets"]); list_user_tickets, get_draft and get_user_ticket are unchanged.
After AppFactory is rewired, the old modules api/v1/vulnerability_case/, user_feature/ and user_ticket/ are deleted. AppFactory stores vulnerability_case_service on app.state.
Test helper module after the move (names unchanged): tests.api.v1.github.vulnerability_case.helpers: NOW, ROLE_HEADER, MAINTAINER, ADVISORY, OTHER_ADVISORY, UNKNOWN_ADVISORY, BASE, FAILING_TEST, PROBLEM_KEYS, RecordingAdvisories, as_role, when, build_service, is_problem, create_case, confirm_case, fix_body, fix_case, CHANGES, READS, OUTSIDERS.

### <a id="k06"></a>K06: devops api tests: platform (audit, health) in the mirrored tree, and copy on the module router

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K17](#k17), [K18](#k18) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/api/v1/audit/conftest.py`
- `backend/devops/tests/api/v1/audit/test_audit.py`
- `backend/devops/tests/api/v1/health/test_health.py`
- `backend/devops/tests/api/v1/platform/audit/conftest.py`
- `backend/devops/tests/api/v1/platform/audit/test_audit.py`
- `backend/devops/tests/api/v1/platform/test_health.py`
- `backend/devops/tests/api/v1/copy/conftest.py`
- `backend/devops/tests/api/v1/copy/test_copy.py`
- `backend/devops/tests/api/v1/copy/test_wiring.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/devops/tests/api/v1/platform backend/devops/tests/api/v1/copy` collects every file, the only errors being imports of erp_devops.api.v1.platform.audit, erp_devops.api.v1.platform.health, the module-level router of erp_devops.api.v1.copy.copy, and tests.api.v1.agent.devops_agent.helpers, not written yet. The old audit and health test files are gone.

**Brief:**

Move the api tests of the audit and health routers of backend/devops into the tree that mirrors service/platform/, and adapt the copy tests to the standard FastAPI router. This applies [D585](docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md) and rules 1 and 3 of [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md).

Audit and health:
- Move tests/api/v1/audit/{conftest,test_audit}.py to tests/api/v1/platform/audit/, and tests/api/v1/health/test_health.py to tests/api/v1/platform/test_health.py. Delete the old files.
- Update the imports to tests.api.v1.agent.devops_agent.helpers and to erp_devops.api.v1.platform.health and erp_devops.api.v1.platform.audit.
- The health router's tags become ["health"]. Add an assertion that the audit router's tags are ["audit"].

Copy (files in place):
- conftest.py's client builds `app = FastAPI()`, registers RunProblemHandler(ERROR_CODES), sets app.state.copy_service = copy_service, and includes the module-level `router` of erp_devops.api.v1.copy.copy.
- test_copy.py no longer builds CopiesRouter: it asserts router.prefix == "/v1/copies" and router.tags == ["copies"].
- test_wiring.py keeps building through AppFactory. Add that the OpenAPI operations of /v1/copies carry the one tag copies.
- Keep every other test: paths, status codes and bodies are unchanged.

Style: AGENT.md, Tests. Report, do not work around, imports of modules not written yet.

Interface (the tests and the code meet on it): Shape of every router module (D585):
- It holds only `router = APIRouter(...)` and the `async def` endpoints it decorates: no class, no helper function, no module constant and no module-level logger.
- Each endpoint gets its services through `Annotated[<Service>, Depends(get_<x>_service)]` and its logger through `logger: Annotated[Logger, Depends(get_logger)]`, both from erp_devops.api.dependencies. These come after the parameters that have no default and before those that have one.
- Each endpoint logs at INFO what it did. Its docstring holds a description, a line holding only `\f`, then Google sections.
- Each endpoint function keeps the name of the method it replaces, so that its operationId stays.
- Each path, method, role (RoleGuard dependencies), status code, summary, parameter (name, order, Path/Query/Body constraints and description) and return annotation stays as in the class it replaces. The former private helpers are written inside the endpoints.
erp_devops.api.dependencies, new provider: def get_copy_service(request: Request) -> CopyService, which returns request.app.state.copy_service. Existing providers kept: get_logger, get_audit_service and get_health_service.
erp_devops.api.v1.platform.audit (moved from api/v1/audit/audit.py): router = APIRouter(prefix="/v1/audit", tags=["audit"]); async def list_audit(...) is unchanged.
erp_devops.api.v1.platform.health (moved from api/v1/health/health.py): router = APIRouter(prefix="/v1/health", tags=["health"]); async def health(...) is unchanged.
erp_devops.api.v1.copy.copy (replaces CopiesRouter, same file):
- router = APIRouter(prefix="/v1/copies", tags=["copies"])
- @router.post("", summary="Refresh the masked copy of a run.") async def refresh(payload: Annotated[Dict[str, JsonValue], Body(description="The company and run to copy.")], copies: Annotated[CopyService, Depends(get_copy_service)], logger: Annotated[Logger, Depends(get_logger)]) -> JSONResponse
  - The body is validated with RefreshRequest.
  - Raises SECopyNotFoundError (404) when the cause of SECopyRefreshFailedError is named SECompanySourceNotFoundError.
  - Re-raises SECopyRefreshFailedError (502) otherwise, and also raises it when the job saved no copy.
  - Answers the CopySummary with 200.
- @router.get("/{run_id}", summary="Give the state of a copy.") async def status(run_id: str, copies: &lt;as above>, logger: &lt;as above>) -> JSONResponse
- @router.get("/{run_id}/mcp-config", summary="Give the MCP configuration of a copy.") async def mcp_config(run_id: str, request: Request, copies: &lt;as above>, logger: &lt;as above>) -> JSONResponse
  - Raises SECopyReadRefusedError (409) when the copy is not ready.
  - Answers McpConfig(mcpServers={"simpleerp-copy": McpServerEntry(type=McpServerEntry.TYPE_HTTP, url=f"{request.base_url}mcp/", headers={"X-SimpleERP-Run": run_id})}) dumped by alias.
- The module does not import the name `status` from fastapi, since the endpoint holds that name. JSONResponse answers 200 by default.
After AppFactory is rewired, the old modules api/v1/audit/ and api/v1/health/ are deleted. AppFactory stores copy_service on app.state.
Test helper module used: tests.api.v1.agent.devops_agent.helpers (REPOSITORY, OTHER_CUSTOMER, OWN_CUSTOMER, build_client(folder: str) -> TestClient, a_run, a_right_change, a_read_request).

### <a id="k07"></a>K07: devops api tests: AppFactory state, kebab-case TAGS and the new Depends providers

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K11](#k11), [K19](#k19) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/api/test_app.py`
- `backend/devops/tests/api/test_dependencies.py`
- `backend/devops/tests/api/test_lifespan_run.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/devops/tests/api/test_app.py backend/devops/tests/api/test_dependencies.py backend/devops/tests/api/test_lifespan_run.py` collects every test, the only errors being imports of the four new providers and the moved test helpers, which are not written yet.

**Brief:**

Adapt the top-level api tests of backend/devops to [D585](docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md) (the services come through Depends providers reading app.state, and AppFactory builds no router class) and to [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md) (kebab-case tags, routers at the path of their service). The providers follow [the service and repository layers](docs/technical/architecture/service-and-repository-layers.md).

test_dependencies.py:
- Add get_copy_service, get_cost_service, get_quality_service and get_vulnerability_case_service, each proven on a bare `FastAPI()` whose state holds a sentinel service object under the pinned name, so these tests pass as soon as the providers exist.
- Add one parametrized test that AppFactory(DevOpsConfig()).build() stores those four names.

test_app.py:
- Import a_run from tests.api.v1.agent.devops_agent.helpers.
- test_the_services_are_built_once_and_stored_on_the_state also lists copy_service, cost_service, quality_service and vulnerability_case_service.
- The tag test reads 'vulnerability-cases'. Add a test that the names of the OpenAPI tags are exactly the 14 pinned, in order, with their descriptions unchanged, and that every operation carries one tag among them.
- Keep the count of 49 endpoint routes.

test_lifespan_run.py: import RecordingAdvisories and build_service from tests.api.v1.github.vulnerability_case.helpers.

Keep every other test. Style: AGENT.md, Tests.

Interface (the tests and the code meet on it): erp_devops.api.dependencies keeps get_logger, get_company, get_health_service, get_request_service, get_user_ticket_service, get_user_feature_service, get_devops_agent_service, get_audit_service, get_budget_service, get_request_status_service and get_request_vote_service. It gains four module-level providers. Each logs at DEBUG "Resolved the %s of the application." with its state name and returns that attribute of request.app.state:
- def get_copy_service(request: Request) -> CopyService (app.state.copy_service; CopyService of erp_devops.service.copy.copy)
- def get_cost_service(request: Request) -> CostService (app.state.cost_service; erp_devops.service.spend.cost)
- def get_quality_service(request: Request) -> QualityService (app.state.quality_service; erp_devops.service.agent.quality)
- def get_vulnerability_case_service(request: Request) -> VulnerabilityCaseService (app.state.vulnerability_case_service; erp_devops.service.github.vulnerability_case)
erp_devops.api.app.AppFactory keeps its signatures: def __init__(self, config: DevOpsConfig, logger: Optional[Logger] = None) -> None; def build(self) -> FastAPI; @classmethod def create(cls) -> FastAPI.
- build() also stores copy_service, cost_service, quality_service and vulnerability_case_service on app.state, beside logger, health_service, request_service, user_ticket_service, user_feature_service, devops_agent_service, audit_service, budget_service, request_status_service and request_vote_service.
- It builds no router class. It includes the module-level `router` of api/v1/platform/health.py, request/request.py, github/user/feature.py, github/user/ticket/ticket.py, agent/devops_agent.py, platform/audit.py, copy/copy.py, spend/cost.py, spend/budget.py, agent/quality.py, request/status.py, request/vote.py and github/vulnerability_case.py, in this order.
- It serves 49 endpoint routes, as today.
- TAGS: ClassVar[List[Dict[str, str]]] names, in this order, health, intake-requests, user-features, user-tickets, agent-runs, agent-rights, audit, copies, costs, budgets, quality, request-statuses, request-votes and vulnerability-cases. Each keeps its description of today; for example vulnerability-cases is "The vulnerability cases handled under the CRA (UC-F25-22)."
- Every operation of the OpenAPI document carries exactly one of these tags.
Once AppFactory is rewired, erp_devops.api.v1.resource and the old packages api/v1/budget, cost, quality, devops_agent, vulnerability_case, user_feature, user_ticket, audit and health are removed.
Test helper modules used: tests.api.v1.agent.devops_agent.helpers (a_run and the rest, names unchanged); tests.api.v1.github.vulnerability_case.helpers (RecordingAdvisories, build_service, NOW and the rest, names unchanged).

### <a id="k08"></a>K08: devops service tests: HealthDataGuard under service/platform/utils/

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K10](#k10) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/service/health_data_guard/utils/test_guard.py`
- `backend/devops/tests/service/platform/utils/test_guard.py`
- `backend/devops/tests/conftest.py`
- `backend/devops/tests/service/copy/copy/test_reads.py`
- `backend/devops/tests/service/factories/test_copy_refresh_job.py`
- `backend/devops/tests/service/jobs/test_copy_refresh_job.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/devops/tests/service/platform/utils backend/devops/tests/service/copy backend/devops/tests/service/factories backend/devops/tests/service/jobs` collects every file, the only error being the import of erp_devops.service.platform.utils.guard, which is not written yet. `grep -rn health_data_guard backend/devops/tests` finds nothing.

**Brief:**

Move the tests of HealthDataGuard with its module, as rule 2 of [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md) states. The module moves from service/health_data_guard/utils/guard.py to service/platform/utils/guard.py, which supersedes the example of [D582](docs/specs/06-decisions/technical/d582-folders-grouped-by-domain.md).

What to do:
- Move backend/devops/tests/service/health_data_guard/utils/test_guard.py to backend/devops/tests/service/platform/utils/test_guard.py and delete the old file. The tests are unchanged but for the import.
- Change the import of HealthDataGuard to erp_devops.service.platform.utils.guard in tests/conftest.py, tests/service/copy/copy/test_reads.py, tests/service/factories/test_copy_refresh_job.py and tests/service/jobs/test_copy_refresh_job.py.
- Change nothing else.

Style: AGENT.md, Tests.

Interface (the tests and the code meet on it): erp_devops.service.platform.utils.guard: class HealthDataGuard, moved unchanged from erp_devops.service.health_data_guard.utils.guard:
- def __init__(self, health_sectors: List[str], hds_certified_path: bool, logger: Optional[Logger] = None) -> None
- def allows(self, profile: CompanyProfile) -> bool
erp_devops.service.platform.utils is a package (__init__.py). The package erp_devops.service.health_data_guard is removed with its utils/ sub-package. Every importer of the guard (service/copy/copy.py, service/factories/copy_refresh_job.py, service/jobs/copy_refresh_job.py) imports it from erp_devops.service.platform.utils.guard.

### <a id="k09"></a>K09: platform tests: the health endpoint tagged 'health' in kebab case

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K13](#k13) |

**Files** (only this task may change them in its wave):

- `backend/platform/tests/api/v1/health/test_health.py`
- `backend/platform/tests/api/test_app.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/platform/tests/api` collects every test. The changed assertions fail only on today's 'Health' tag.

**Brief:**

Rule 1 of [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md) covers every service: the platform's one tag becomes `health`. The OpenAPI document changes only in its tags.

What to change:
- backend/platform/tests/api/v1/health/test_health.py: the router's tags are ["health"].
- backend/platform/tests/api/test_app.py: add that AppFactory.TAGS is [{"name": "health", "description": "Whether the service is alive."}], and that every operation of the built application's OpenAPI document carries exactly the tag health.
- Keep every other test.

Style: AGENT.md, Tests.

Interface (the tests and the code meet on it): erp_platform.api.v1.health.health: router = APIRouter(prefix="/v1/health", tags=["health"]); its endpoint is unchanged in path, method, summary, operationId and response.
erp_platform.api.app.AppFactory.TAGS: ClassVar[List[Dict[str, str]]] = [{"name": "health", "description": "Whether the service is alive."}].
backend/platform/openapi.json is regenerated with `uv run --package platform python .github/scripts/api/export_openapi.py backend/platform`, and only its tags change. The Bruno collection bruno/platform/ keeps its requests/health/ folder.

### <a id="k10"></a>K10: Move HealthDataGuard to service/platform/utils/guard.py

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K08](#k08), [K03](#k03) | [K19](#k19), [K20](#k20), [K22](#k22) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/platform/utils/__init__.py`
- `backend/devops/src/erp_devops/service/platform/utils/guard.py`
- `backend/devops/src/erp_devops/service/health_data_guard/__init__.py`
- `backend/devops/src/erp_devops/service/health_data_guard/utils/__init__.py`
- `backend/devops/src/erp_devops/service/health_data_guard/utils/guard.py`
- `backend/devops/src/erp_devops/service/copy/copy.py`
- `backend/devops/src/erp_devops/service/factories/copy_refresh_job.py`
- `backend/devops/src/erp_devops/service/jobs/copy_refresh_job.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/service -n 2` passes. `uv run pytest tests/conventions/layouts/test_domain_layout.py -n 2` passes. `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` pass. `grep -rn health_data_guard backend/devops/src` finds nothing.

**Brief:**

Apply rule 2 of [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md). Move backend/devops/src/erp_devops/service/health_data_guard/utils/guard.py, unchanged, to backend/devops/src/erp_devops/service/platform/utils/guard.py, with an __init__.py like the one of the old utils/ package. Then delete the old guard.py, utils/__init__.py and health_data_guard/__init__.py, so that service/health_data_guard/ is gone.

Change the import in service/copy/copy.py, service/factories/copy_refresh_job.py and service/jobs/copy_refresh_job.py. jobs/copy_refresh_job.py has an `# isort : skip` comment: keep the import under the First-party comment, as AGENT.md 'Imports' requires.

service/platform/ holds 4 Python files; utils/ is a sub-folder, so the folder limit holds. Follow AGENT.md and [D582](docs/specs/06-decisions/technical/d582-folders-grouped-by-domain.md) as refined by D586.

The tests are written first in backend/devops/tests/service/platform/utils/test_guard.py and tests/conventions/layouts/test_domain_layout.py. Do not edit them. If one blocks you, report it in blocked_by (TKT-19).

Interface (the tests and the code meet on it): erp_devops.service.platform.utils.guard: class HealthDataGuard, moved unchanged from erp_devops.service.health_data_guard.utils.guard:
- def __init__(self, health_sectors: List[str], hds_certified_path: bool, logger: Optional[Logger] = None) -> None
- def allows(self, profile: CompanyProfile) -> bool
erp_devops.service.platform.utils is a package (__init__.py). The package erp_devops.service.health_data_guard is removed with its utils/ sub-package. Every importer of the guard (service/copy/copy.py, service/factories/copy_refresh_job.py, service/jobs/copy_refresh_job.py) imports it from erp_devops.service.platform.utils.guard.

### <a id="k11"></a>K11: Four Depends providers in api/dependencies.py for the copy, cost, quality and vulnerability-case services

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K07](#k07) | [K14](#k14), [K15](#k15), [K16](#k16), [K18](#k18), [K19](#k19) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/dependencies.py`

**Done when:** The new provider tests of `uv run --package devops pytest backend/devops/tests/api/test_dependencies.py -n 2` pass on a bare FastAPI state; only the factory-state test may fail until AppFactory is rewired. `uv run ruff check backend/devops/src/erp_devops/api/dependencies.py` and `uv run mypy backend/devops/src` pass.

**Brief:**

Add four module-level providers to backend/devops/src/erp_devops/api/dependencies.py, so that the routers converted by [D585](docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md) reach their services through Depends. Write each exactly like get_budget_service: a Google docstring with Args and Returns, a DEBUG log through get_logger(request), and a read of request.app.state. Import the services under the First-party comment, sorted. See [the service and repository layers](docs/technical/architecture/service-and-repository-layers.md).

Change nothing else. app.py stores these services, in a later task.

The tests written first are backend/devops/tests/api/test_dependencies.py. Its test of the factory's state passes only once AppFactory is rewired; that one failure is expected. Do not edit the tests.

Interface (the tests and the code meet on it): erp_devops.api.dependencies keeps get_logger, get_company, get_health_service, get_request_service, get_user_ticket_service, get_user_feature_service, get_devops_agent_service, get_audit_service, get_budget_service, get_request_status_service and get_request_vote_service. It gains four module-level providers. Each logs at DEBUG "Resolved the %s of the application." with its state name and returns that attribute of request.app.state:
- def get_copy_service(request: Request) -> CopyService (app.state.copy_service; CopyService of erp_devops.service.copy.copy)
- def get_cost_service(request: Request) -> CostService (app.state.cost_service; erp_devops.service.spend.cost)
- def get_quality_service(request: Request) -> QualityService (app.state.quality_service; erp_devops.service.agent.quality)
- def get_vulnerability_case_service(request: Request) -> VulnerabilityCaseService (app.state.vulnerability_case_service; erp_devops.service.github.vulnerability_case)
erp_devops.api.app.AppFactory keeps its signatures: def __init__(self, config: DevOpsConfig, logger: Optional[Logger] = None) -> None; def build(self) -> FastAPI; @classmethod def create(cls) -> FastAPI.
- build() also stores copy_service, cost_service, quality_service and vulnerability_case_service on app.state, beside logger, health_service, request_service, user_ticket_service, user_feature_service, devops_agent_service, audit_service, budget_service, request_status_service and request_vote_service.
- It builds no router class. It includes the module-level `router` of api/v1/platform/health.py, request/request.py, github/user/feature.py, github/user/ticket/ticket.py, agent/devops_agent.py, platform/audit.py, copy/copy.py, spend/cost.py, spend/budget.py, agent/quality.py, request/status.py, request/vote.py and github/vulnerability_case.py, in this order.
- It serves 49 endpoint routes, as today.
- TAGS: ClassVar[List[Dict[str, str]]] names, in this order, health, intake-requests, user-features, user-tickets, agent-runs, agent-rights, audit, copies, costs, budgets, quality, request-statuses, request-votes and vulnerability-cases. Each keeps its description of today; for example vulnerability-cases is "The vulnerability cases handled under the CRA (UC-F25-22)."
- Every operation of the OpenAPI document carries exactly one of these tags.
Once AppFactory is rewired, erp_devops.api.v1.resource and the old packages api/v1/budget, cost, quality, devops_agent, vulnerability_case, user_feature, user_ticket, audit and health are removed.
Test helper modules used: tests.api.v1.agent.devops_agent.helpers (a_run and the rest, names unchanged); tests.api.v1.github.vulnerability_case.helpers (RecordingAdvisories, build_service, NOW and the rest, names unchanged).

### <a id="k12"></a>K12: Kebab-case tags on the three request routers

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K02](#k02) | [K19](#k19) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/v1/request/request.py`
- `backend/devops/src/erp_devops/api/v1/request/status.py`
- `backend/devops/src/erp_devops/api/v1/request/vote.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/api/v1/request -n 2` passes. `uv run ruff check backend/devops/src/erp_devops/api/v1/request` passes. `uv run python -c "from pathlib import Path; from tests.conventions.tags.tag_scanner import TagScanner; print([o for o in TagScanner(Path('.')).tags_not_in_kebab_case() if '/api/v1/request/' in o])"` prints [].

**Brief:**

Apply rule 1 of [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md) to the three request routers of backend/devops, which already follow [D585](docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md) and stay at their paths:
- request.py: tags=["Intake requests"] becomes tags=["intake-requests"];
- status.py: tags=["Request statuses"] becomes ["request-statuses"];
- vote.py: tags=["Request votes"] becomes ["request-votes"].

Change only the APIRouter(...) tags; nothing else. AppFactory.TAGS is changed by the application task.

The test written first is tests/conventions/tags/test_tags.py. It passes on the whole repository only once every router and both AppFactory.TAGS are converted, so check your three modules with the scanner itself.

Interface (the tests and the code meet on it): Test module of the repository's tests/ (no __init__.py; it reads a tree with ast and never imports it; offenders are returned sorted):
- tests/conventions/tags/tag_scanner.py: class TagScanner
  - KEBAB_CASE: ClassVar[re.Pattern[str]] = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
  - ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset({"get", "post", "put", "patch", "delete", "head", "options", "api_route"})
  - APP_FILE: ClassVar[str] = "app.py"
  - APP_CLASS: ClassVar[str] = "AppFactory"
  - TAGS_NAME: ClassVar[str] = "TAGS"
  - def __init__(self, root: Path) -> None
  - def tags_not_in_kebab_case(self) -> List[str]: covers every string of a `tags=[...]` keyword of an APIRouter(...) call or a route decorator in a file under &lt;pkg>/api/ of a service, and every "name" of AppFactory.TAGS in &lt;pkg>/api/app.py, that does not match KEBAB_CASE. Each offender reads "&lt;path>:&lt;line> '&lt;tag>'".
  - def endpoints_without_one_tag(self) -> List[str]: covers every module-level function under &lt;pkg>/api/ decorated with @&lt;router>.&lt;method>(...) whose tags are not exactly one. Its tags are those of its module's `router = APIRouter(tags=[...])` plus those of its decorator. Each offender reads "&lt;path>:&lt;line> &lt;function> has &lt;n> tags".
  - def tags_missing_from_app_tags(self) -> List[str]: covers every tag of an endpoint of a service that is not a "name" in that service's AppFactory.TAGS. Each offender reads "&lt;path>:&lt;line> '&lt;tag>'".
The tags the repository must carry (D586):
- devops tags: health, audit, costs, budgets, copies, quality, agent-runs, agent-rights, intake-requests, user-features, user-tickets, request-statuses, request-votes and vulnerability-cases. Each is set once on its module's APIRouter(tags=[...]), except agent-runs and agent-rights, which sit on the decorators of api/v1/agent/devops_agent.py.
- devops AppFactory.TAGS names the same 14 tags in this order, each with its description unchanged: health, intake-requests, user-features, user-tickets, agent-runs, agent-rights, audit, copies, costs, budgets, quality, request-statuses, request-votes, vulnerability-cases.
- platform: the tag health, set on the APIRouter of api/v1/health/health.py, and AppFactory.TAGS = [{"name": "health", "description": "Whether the service is alive."}].

### <a id="k13"></a>K13: platform: the 'health' tag, its OpenAPI document and its Bruno collection

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K09](#k09), [K02](#k02) | [K21](#k21) |

**Files** (only this task may change them in its wave):

- `backend/platform/src/erp_platform/api/v1/health/health.py`
- `backend/platform/src/erp_platform/api/app.py`
- `backend/platform/openapi.json`
- `bruno/platform/collection.bru`
- `bruno/platform/requests/health/get_health_v1_health_get.bru`

**Done when:** `uv run --package platform pytest backend/platform/tests -n 2` passes. `uv run --package platform python .github/scripts/api/export_openapi.py --check backend/platform` exits 0. `python3 .github/scripts/api/bruno_collection.py check --service backend/platform` exits 0. `uv run ruff check backend/platform` and `uv run mypy backend/platform/src` pass.

**Brief:**

Apply rule 1 of [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md) to backend/platform.

What to do:
- In api/v1/health/health.py, APIRouter(prefix="/v1/health", tags=["Health"]) becomes tags=["health"].
- In api/app.py, AppFactory.TAGS names "health", with the same description.
- Regenerate backend/platform/openapi.json with `uv run --package platform python .github/scripts/api/export_openapi.py backend/platform`. Check with `git diff backend/platform/openapi.json` that only the tag strings changed.
- Run `python3 .github/scripts/api/bruno_collection.py check --service backend/platform`. Only if it reports the collection stale, run `generate`. The collection keeps its requests/health/ folder, as D586 states.

Paths, operationId, summary and schemas do not change. api/v1/health/health.py already mirrors service/health/health.py.

The tests written first are backend/platform/tests/api/v1/health/test_health.py and tests/api/test_app.py. Do not edit them.

Interface (the tests and the code meet on it): erp_platform.api.v1.health.health: router = APIRouter(prefix="/v1/health", tags=["health"]); its endpoint is unchanged in path, method, summary, operationId and response.
erp_platform.api.app.AppFactory.TAGS: ClassVar[List[Dict[str, str]]] = [{"name": "health", "description": "Whether the service is alive."}].
backend/platform/openapi.json is regenerated with `uv run --package platform python .github/scripts/api/export_openapi.py backend/platform`, and only its tags change. The Bruno collection bruno/platform/ keeps its requests/health/ folder.

### <a id="k17"></a>K17: Move the audit and health routers into api/v1/platform/

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K06](#k06), [K01](#k01), [K02](#k02) | [K19](#k19) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/v1/platform/__init__.py`
- `backend/devops/src/erp_devops/api/v1/platform/audit.py`
- `backend/devops/src/erp_devops/api/v1/platform/health.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/api/v1/platform/test_health.py -n 2` passes. `uv run ruff check backend/devops/src/erp_devops/api/v1/platform` and `uv run mypy backend/devops/src` pass.

**Brief:**

Move the audit and health routers of backend/devops to the paths of their services, as rule 3 of [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md) requires:
- api/v1/audit/audit.py becomes api/v1/platform/audit.py (service/platform/audit.py);
- api/v1/health/health.py becomes api/v1/platform/health.py (service/platform/health.py).

Both already follow [D585](docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md). Copy them unchanged, but for their tags: "Audit" becomes "audit" and "Health" becomes "health". Add the package __init__.py.

Do not delete the old packages and do not edit api/app.py: the application task rewires AppFactory and deletes them.

The tests written first are backend/devops/tests/api/v1/platform/. Do not edit them.

Interface (the tests and the code meet on it): Shape of every router module (D585):
- It holds only `router = APIRouter(...)` and the `async def` endpoints it decorates: no class, no helper function, no module constant and no module-level logger.
- Each endpoint gets its services through `Annotated[<Service>, Depends(get_<x>_service)]` and its logger through `logger: Annotated[Logger, Depends(get_logger)]`, both from erp_devops.api.dependencies. These come after the parameters that have no default and before those that have one.
- Each endpoint logs at INFO what it did. Its docstring holds a description, a line holding only `\f`, then Google sections.
- Each endpoint function keeps the name of the method it replaces, so that its operationId stays.
- Each path, method, role (RoleGuard dependencies), status code, summary, parameter (name, order, Path/Query/Body constraints and description) and return annotation stays as in the class it replaces. The former private helpers are written inside the endpoints.
erp_devops.api.dependencies, new provider: def get_copy_service(request: Request) -> CopyService, which returns request.app.state.copy_service. Existing providers kept: get_logger, get_audit_service and get_health_service.
erp_devops.api.v1.platform.audit (moved from api/v1/audit/audit.py): router = APIRouter(prefix="/v1/audit", tags=["audit"]); async def list_audit(...) is unchanged.
erp_devops.api.v1.platform.health (moved from api/v1/health/health.py): router = APIRouter(prefix="/v1/health", tags=["health"]); async def health(...) is unchanged.
erp_devops.api.v1.copy.copy (replaces CopiesRouter, same file):
- router = APIRouter(prefix="/v1/copies", tags=["copies"])
- @router.post("", summary="Refresh the masked copy of a run.") async def refresh(payload: Annotated[Dict[str, JsonValue], Body(description="The company and run to copy.")], copies: Annotated[CopyService, Depends(get_copy_service)], logger: Annotated[Logger, Depends(get_logger)]) -> JSONResponse
  - The body is validated with RefreshRequest.
  - Raises SECopyNotFoundError (404) when the cause of SECopyRefreshFailedError is named SECompanySourceNotFoundError.
  - Re-raises SECopyRefreshFailedError (502) otherwise, and also raises it when the job saved no copy.
  - Answers the CopySummary with 200.
- @router.get("/{run_id}", summary="Give the state of a copy.") async def status(run_id: str, copies: &lt;as above>, logger: &lt;as above>) -> JSONResponse
- @router.get("/{run_id}/mcp-config", summary="Give the MCP configuration of a copy.") async def mcp_config(run_id: str, request: Request, copies: &lt;as above>, logger: &lt;as above>) -> JSONResponse
  - Raises SECopyReadRefusedError (409) when the copy is not ready.
  - Answers McpConfig(mcpServers={"simpleerp-copy": McpServerEntry(type=McpServerEntry.TYPE_HTTP, url=f"{request.base_url}mcp/", headers={"X-SimpleERP-Run": run_id})}) dumped by alias.
- The module does not import the name `status` from fastapi, since the endpoint holds that name. JSONResponse answers 200 by default.
After AppFactory is rewired, the old modules api/v1/audit/ and api/v1/health/ are deleted. AppFactory stores copy_service on app.state.
Test helper module used: tests.api.v1.agent.devops_agent.helpers (REPOSITORY, OTHER_CUSTOMER, OWN_CUSTOMER, build_client(folder: str) -> TestClient, a_run, a_right_change, a_read_request).

### <a id="k14"></a>K14: Convert the budget and cost routers into api/v1/spend/

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K04](#k04), [K11](#k11), [K01](#k01), [K02](#k02) | [K19](#k19) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/v1/spend/__init__.py`
- `backend/devops/src/erp_devops/api/v1/spend/budget.py`
- `backend/devops/src/erp_devops/api/v1/spend/cost.py`

**Done when:** `uv run ruff check backend/devops/src/erp_devops/api/v1/spend` and `uv run mypy backend/devops/src` pass. The router-shape tests of `uv run --package devops pytest backend/devops/tests/api/v1/spend -n 2 -k router` pass (module-level router, prefix and tag). `uv run python -c "from erp_devops.api.v1.spend.budget import router as b; from erp_devops.api.v1.spend.cost import router as c; print(len(b.routes), len(c.routes))"` prints `4 2`.

**Brief:**

Write the budget and cost routers of backend/devops to the FastAPI standard of [D585](docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md), at the paths of their services, as rule 3 of [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md) requires: api/v1/spend/budget.py for service/spend/budget.py, and api/v1/spend/cost.py for service/spend/cost.py.

How to write them:
- Model them on api/v1/request/vote.py and api/v1/devops_agent/devops_agent.py.
- Port the endpoints of BudgetsRouter (api/v1/budget/budget.py) and CostsRouter (api/v1/cost/cost.py) one by one, with their names, paths, roles, summaries, parameters and bodies exactly as pinned.
- Write the private helpers (_status_of, _notice_of, _amount_of, _costs_of) inside the endpoints that use them. Write the class constants as literals or as the existing ClassVars of RoleGuard, RequestBudget and RequestCostsPage. No module-level helper, constant or class (AGENT.md 'File shape').
- Docstrings: a description, a `\f` line, then Args, Returns and Raises. Log at INFO in every endpoint, and at ERROR before each raise (AGENT.md 'Logging' and 'Messages').
- Add an empty-docstring-free __init__.py like the other api/v1 packages.

Do not delete the old api/v1/budget/ and api/v1/cost/ packages and do not edit api/app.py: the application task rewires AppFactory and deletes them, so the application keeps building meanwhile.

The tests written first are backend/devops/tests/api/v1/spend/. Their behaviour tests go through AppFactory and fully pass only once the application is rewired. Do not edit them; report a blocking test in blocked_by (TKT-19).

Interface (the tests and the code meet on it): Shape of every router module (D585):
- It holds only `router = APIRouter(...)` and the `async def` endpoints it decorates: no class, no helper function, no module constant and no module-level logger.
- Each endpoint gets its services through `Annotated[<Service>, Depends(get_<x>_service)]` and its logger through `logger: Annotated[Logger, Depends(get_logger)]`, both from erp_devops.api.dependencies. These come after the parameters that have no default and before those that have one.
- Each endpoint logs at INFO what it did. Its docstring holds a description, a line holding only `\f`, then Google sections.
- Each endpoint function keeps the name of the method it replaces, so that its operationId stays.
- Each path, method, role (RoleGuard dependencies), status code, summary, parameter (name, order, Path/Query/Body constraints and description) and return annotation stays as in the class it replaces. The former private helpers are written inside the endpoints.
erp_devops.api.dependencies (existing providers kept): def get_logger(request: Request) -> Logger; def get_budget_service(request: Request) -> BudgetService; def get_devops_agent_service(request: Request) -> DevOpsAgentService. New providers: def get_cost_service(request: Request) -> CostService, which returns request.app.state.cost_service; def get_quality_service(request: Request) -> QualityService, which returns request.app.state.quality_service.
erp_devops.api.v1.spend.budget (replaces BudgetsRouter of api/v1/budget/budget.py):
- router = APIRouter(prefix="/v1", tags=["budgets"])
- @router.put("/requests/{request_id}/budget", dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER)))], summary="Set the budget of a request.") async def set_budget(request: Request, request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description="The request number.")], payload: Annotated[Dict[str, JsonValue], Body(description="The budget: its amount in euros.")], budgets: Annotated[BudgetService, Depends(get_budget_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Dict[str, JsonValue]
  - Raises SERequestBudgetInvalidAmountEur (answered 422) when the body is not exactly {"amount_eur": &lt;str or int, not bool>} or the amount is no number.
  - The role is ActorRole(request.headers[RoleGuard.HEADER]).
  - Answers the saved budget with "request" renamed "request_id".
- @router.get("/requests/{request_id}/budget", dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER, RoleGuard.OWNER)))], summary="Give where a request stands against its budget.") async def budget(request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description="The request number.")], budgets: Annotated[BudgetService, Depends(get_budget_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Dict[str, JsonValue]
- @router.get("/requests/{request_id}/run-admission", same readers, summary="Decide whether the next run of a request may start.") async def run_admission(request_id: &lt;as above>, kind: Annotated[str, Query(pattern=r"^[A-Za-z0-9][A-Za-z0-9._-]*$", description="The kind of work the run would do.")], budgets: &lt;as above>, logger: &lt;as above>) -> Dict[str, JsonValue]
  - Answers {"request_id", "kind", "decision", "turn_limit", "status"}.
- @router.get("/budget-notices", same readers, summary="Page the notices to the maintainers, newest first.") async def notices(budgets: &lt;as above>, logger: &lt;as above>, page: Annotated[int, Query(ge=1, description="The page, from the first.")] = 1, size: Annotated[int, Query(ge=1, le=200, description="How many notices a page holds.")] = 50) -> Dict[str, JsonValue]
  - Answers {"items", "page", "size", "total"}.
erp_devops.api.v1.spend.cost (replaces CostsRouter):
- router = APIRouter(prefix="/v1/costs", tags=["costs"], dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER, RoleGuard.OWNER)))])
- @router.get("/requests", summary="Page the costs of the requests.") async def page(costs: Annotated[CostService, Depends(get_cost_service)], logger: Annotated[Logger, Depends(get_logger)], page: Annotated[int, Query(ge=RequestCostsPage.PAGE_MIN, description="The page, from the first.")] = 1, size: Annotated[int, Query(ge=RequestCostsPage.SIZE_MIN, le=RequestCostsPage.SIZE_MAX, description="How many requests a page holds.")] = 50) -> Dict[str, JsonValue]
- @router.get("/requests/{request_id}", summary="Give the costs of one request.") async def request_costs(request_id: Annotated[int, Path(ge=RequestCosts.REQUEST_MIN, description="The request number.")], costs: &lt;as above>, logger: &lt;as above>) -> Dict[str, JsonValue]
erp_devops.api.v1.agent.devops_agent (moved from api/v1/devops_agent/devops_agent.py and unchanged but for its tags):
- router = APIRouter(prefix="/v1")
- record_run, list_runs, authorise_read and get_run are decorated with tags=["agent-runs"]; change_right and list_rights with tags=["agent-rights"]. Signatures are unchanged.
erp_devops.api.v1.agent.quality (replaces QualityRouter):
- router = APIRouter(prefix="/v1/quality", tags=["quality"], dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER,)))])
- @router.get("", summary="Give the quality of the agents' work.") async def report(period_from: Annotated[datetime, Query(alias="from", description="The start of the period, included.")], period_to: Annotated[datetime, Query(alias="to", description="The end of the period, excluded.")], quality: Annotated[QualityService, Depends(get_quality_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Dict[str, JsonValue]
  - A date without a time zone is read as UTC.
  - Answers {"from", "to", "figures", "kinds", "enough", "message"}.
After AppFactory is rewired, the old modules erp_devops.api.v1.budget.budget, cost.cost, quality.quality and devops_agent.devops_agent are deleted. AppFactory stores budget_service, cost_service, quality_service and devops_agent_service on app.state.
Test helper modules after the move (names unchanged):
- tests.api.v1.spend.cost.helpers: ROLE_HEADER, FEATURE_WORKFLOW, BUG_WORKFLOW, TURN_LIMIT, PROBLEM_KEYS, as_role, build_client(folder: str, budgets: Optional[BudgetsConfig] = None, quality: Optional[QualityConfig] = None) -> TestClient (through AppFactory(DevOpsConfig(...)).build()), a_cost_run, money, is_problem.
- tests.api.v1.agent.devops_agent.helpers: REPOSITORY, OTHER_CUSTOMER, OWN_CUSTOMER, build_client(folder: str) -> TestClient, a_run, a_right_change, a_read_request.

### <a id="k15"></a>K15: Move devops_agent and convert quality into api/v1/agent/

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K04](#k04), [K11](#k11), [K01](#k01), [K02](#k02) | [K19](#k19) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/v1/agent/__init__.py`
- `backend/devops/src/erp_devops/api/v1/agent/devops_agent.py`
- `backend/devops/src/erp_devops/api/v1/agent/quality.py`

**Done when:** `uv run ruff check backend/devops/src/erp_devops/api/v1/agent` and `uv run mypy backend/devops/src` pass. The router-shape tests of `uv run --package devops pytest backend/devops/tests/api/v1/agent -n 2 -k router` pass. `uv run python -c "from erp_devops.api.v1.agent.devops_agent import router as a; from erp_devops.api.v1.agent.quality import router as q; print(len(a.routes), len(q.routes))"` prints `6 1`.

**Brief:**

Write the agent routers of backend/devops at the paths of their services, as rule 3 of [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md) requires. Both follow the FastAPI standard of [D585](docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md).

api/v1/agent/devops_agent.py:
- Copy api/v1/devops_agent/devops_agent.py unchanged, but for its tags: "Agent runs" becomes "agent-runs" on the four runs decorators, and the two rights decorators keep "agent-rights". Rule 1 of D586 keeps its tags on the decorators.

api/v1/agent/quality.py:
- Convert QualityRouter (api/v1/quality/quality.py) into a module-level router with one endpoint `report`, as pinned.
- Write _aware inside the endpoint, and the constants as RoleGuard literals: no module-level helper, constant or class (AGENT.md 'File shape').
- Docstring: a description, a `\f` line, then Args and Returns. Log at INFO.

Also add the package __init__.py. Do not delete the old api/v1/devops_agent/ and api/v1/quality/ packages and do not edit api/app.py: the application task rewires AppFactory and deletes them.

The tests written first are backend/devops/tests/api/v1/agent/. Their behaviour tests go through AppFactory and fully pass once the application is rewired. Do not edit them.

Interface (the tests and the code meet on it): Shape of every router module (D585):
- It holds only `router = APIRouter(...)` and the `async def` endpoints it decorates: no class, no helper function, no module constant and no module-level logger.
- Each endpoint gets its services through `Annotated[<Service>, Depends(get_<x>_service)]` and its logger through `logger: Annotated[Logger, Depends(get_logger)]`, both from erp_devops.api.dependencies. These come after the parameters that have no default and before those that have one.
- Each endpoint logs at INFO what it did. Its docstring holds a description, a line holding only `\f`, then Google sections.
- Each endpoint function keeps the name of the method it replaces, so that its operationId stays.
- Each path, method, role (RoleGuard dependencies), status code, summary, parameter (name, order, Path/Query/Body constraints and description) and return annotation stays as in the class it replaces. The former private helpers are written inside the endpoints.
erp_devops.api.dependencies (existing providers kept): def get_logger(request: Request) -> Logger; def get_budget_service(request: Request) -> BudgetService; def get_devops_agent_service(request: Request) -> DevOpsAgentService. New providers: def get_cost_service(request: Request) -> CostService, which returns request.app.state.cost_service; def get_quality_service(request: Request) -> QualityService, which returns request.app.state.quality_service.
erp_devops.api.v1.spend.budget (replaces BudgetsRouter of api/v1/budget/budget.py):
- router = APIRouter(prefix="/v1", tags=["budgets"])
- @router.put("/requests/{request_id}/budget", dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER)))], summary="Set the budget of a request.") async def set_budget(request: Request, request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description="The request number.")], payload: Annotated[Dict[str, JsonValue], Body(description="The budget: its amount in euros.")], budgets: Annotated[BudgetService, Depends(get_budget_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Dict[str, JsonValue]
  - Raises SERequestBudgetInvalidAmountEur (answered 422) when the body is not exactly {"amount_eur": &lt;str or int, not bool>} or the amount is no number.
  - The role is ActorRole(request.headers[RoleGuard.HEADER]).
  - Answers the saved budget with "request" renamed "request_id".
- @router.get("/requests/{request_id}/budget", dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER, RoleGuard.OWNER)))], summary="Give where a request stands against its budget.") async def budget(request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description="The request number.")], budgets: Annotated[BudgetService, Depends(get_budget_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Dict[str, JsonValue]
- @router.get("/requests/{request_id}/run-admission", same readers, summary="Decide whether the next run of a request may start.") async def run_admission(request_id: &lt;as above>, kind: Annotated[str, Query(pattern=r"^[A-Za-z0-9][A-Za-z0-9._-]*$", description="The kind of work the run would do.")], budgets: &lt;as above>, logger: &lt;as above>) -> Dict[str, JsonValue]
  - Answers {"request_id", "kind", "decision", "turn_limit", "status"}.
- @router.get("/budget-notices", same readers, summary="Page the notices to the maintainers, newest first.") async def notices(budgets: &lt;as above>, logger: &lt;as above>, page: Annotated[int, Query(ge=1, description="The page, from the first.")] = 1, size: Annotated[int, Query(ge=1, le=200, description="How many notices a page holds.")] = 50) -> Dict[str, JsonValue]
  - Answers {"items", "page", "size", "total"}.
erp_devops.api.v1.spend.cost (replaces CostsRouter):
- router = APIRouter(prefix="/v1/costs", tags=["costs"], dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER, RoleGuard.OWNER)))])
- @router.get("/requests", summary="Page the costs of the requests.") async def page(costs: Annotated[CostService, Depends(get_cost_service)], logger: Annotated[Logger, Depends(get_logger)], page: Annotated[int, Query(ge=RequestCostsPage.PAGE_MIN, description="The page, from the first.")] = 1, size: Annotated[int, Query(ge=RequestCostsPage.SIZE_MIN, le=RequestCostsPage.SIZE_MAX, description="How many requests a page holds.")] = 50) -> Dict[str, JsonValue]
- @router.get("/requests/{request_id}", summary="Give the costs of one request.") async def request_costs(request_id: Annotated[int, Path(ge=RequestCosts.REQUEST_MIN, description="The request number.")], costs: &lt;as above>, logger: &lt;as above>) -> Dict[str, JsonValue]
erp_devops.api.v1.agent.devops_agent (moved from api/v1/devops_agent/devops_agent.py and unchanged but for its tags):
- router = APIRouter(prefix="/v1")
- record_run, list_runs, authorise_read and get_run are decorated with tags=["agent-runs"]; change_right and list_rights with tags=["agent-rights"]. Signatures are unchanged.
erp_devops.api.v1.agent.quality (replaces QualityRouter):
- router = APIRouter(prefix="/v1/quality", tags=["quality"], dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER,)))])
- @router.get("", summary="Give the quality of the agents' work.") async def report(period_from: Annotated[datetime, Query(alias="from", description="The start of the period, included.")], period_to: Annotated[datetime, Query(alias="to", description="The end of the period, excluded.")], quality: Annotated[QualityService, Depends(get_quality_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Dict[str, JsonValue]
  - A date without a time zone is read as UTC.
  - Answers {"from", "to", "figures", "kinds", "enough", "message"}.
After AppFactory is rewired, the old modules erp_devops.api.v1.budget.budget, cost.cost, quality.quality and devops_agent.devops_agent are deleted. AppFactory stores budget_service, cost_service, quality_service and devops_agent_service on app.state.
Test helper modules after the move (names unchanged):
- tests.api.v1.spend.cost.helpers: ROLE_HEADER, FEATURE_WORKFLOW, BUG_WORKFLOW, TURN_LIMIT, PROBLEM_KEYS, as_role, build_client(folder: str, budgets: Optional[BudgetsConfig] = None, quality: Optional[QualityConfig] = None) -> TestClient (through AppFactory(DevOpsConfig(...)).build()), a_cost_run, money, is_problem.
- tests.api.v1.agent.devops_agent.helpers: REPOSITORY, OTHER_CUSTOMER, OWN_CUSTOMER, build_client(folder: str) -> TestClient, a_run, a_right_change, a_read_request.

### <a id="k16"></a>K16: Convert the vulnerability-case router and move the user feature and ticket routers into api/v1/github/

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K05](#k05), [K11](#k11), [K01](#k01), [K02](#k02) | [K19](#k19) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/v1/github/__init__.py`
- `backend/devops/src/erp_devops/api/v1/github/vulnerability_case.py`
- `backend/devops/src/erp_devops/api/v1/github/user/__init__.py`
- `backend/devops/src/erp_devops/api/v1/github/user/feature.py`
- `backend/devops/src/erp_devops/api/v1/github/user/ticket/__init__.py`
- `backend/devops/src/erp_devops/api/v1/github/user/ticket/ticket.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/api/v1/github/vulnerability_case -n 2` passes. `uv run ruff check backend/devops/src/erp_devops/api/v1/github` and `uv run mypy backend/devops/src` pass. `uv run python -c "from erp_devops.api.v1.github.vulnerability_case import router; print(len(router.routes))"` prints 10.

**Brief:**

Write the github routers of backend/devops at the paths of their services, as rule 3 of [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md) requires, in the FastAPI standard of [D585](docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md).

api/v1/github/vulnerability_case.py (for service/github/vulnerability_case.py):
- Convert VulnerabilityCaseRouter (api/v1/vulnerability_case/vulnerability_case.py) endpoint by endpoint into the module-level router pinned below.
- Paths: the old routes used the full path with no prefix. Now the prefix carries /v1/vulnerability-cases and the decorators carry "" and "/{advisory}...", so the full paths are unchanged.
- Write _role, _signed, _read and _deadline inside the endpoints that use them, keeping their exact behaviour and their ERROR logs before each raise. No module-level helper, constant or class (AGENT.md 'File shape').

api/v1/github/user/feature.py and api/v1/github/user/ticket/ticket.py:
- Copy api/v1/user_feature/user_feature.py and api/v1/user_ticket/user_ticket.py unchanged, but for their tags: user-features and user-tickets.

Also add the __init__.py of each new package. Docstrings: a description, a `\f` line, then Google sections, the Raises of each endpoint kept.

Do not delete the old packages and do not edit api/app.py: the application task rewires AppFactory and deletes them.

The tests written first are backend/devops/tests/api/v1/github/. The vulnerability-case tests build their own app on app.state and should pass once get_vulnerability_case_service exists. Do not edit them.

Interface (the tests and the code meet on it): Shape of every router module (D585):
- It holds only `router = APIRouter(...)` and the `async def` endpoints it decorates: no class, no helper function, no module constant and no module-level logger.
- Each endpoint gets its services through `Annotated[<Service>, Depends(get_<x>_service)]` and its logger through `logger: Annotated[Logger, Depends(get_logger)]`, both from erp_devops.api.dependencies. These come after the parameters that have no default and before those that have one.
- Each endpoint logs at INFO what it did. Its docstring holds a description, a line holding only `\f`, then Google sections.
- Each endpoint function keeps the name of the method it replaces, so that its operationId stays.
- Each path, method, role (RoleGuard dependencies), status code, summary, parameter (name, order, Path/Query/Body constraints and description) and return annotation stays as in the class it replaces. The former private helpers are written inside the endpoints.
erp_devops.api.dependencies, new provider: def get_vulnerability_case_service(request: Request) -> VulnerabilityCaseService, which returns request.app.state.vulnerability_case_service. Existing providers kept: get_logger, get_user_feature_service and get_user_ticket_service.
erp_devops.api.v1.github.vulnerability_case (replaces VulnerabilityCaseRouter):
- router = APIRouter(prefix="/v1/vulnerability-cases", tags=["vulnerability-cases"])
- HANDLE means dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER,)))]; READ means dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER)))].
- S stands for service: Annotated[VulnerabilityCaseService, Depends(get_vulnerability_case_service)]; L stands for logger: Annotated[Logger, Depends(get_logger)].
- @router.post("", status_code=201, HANDLE, summary="Report one vulnerability case.") async def create_case(request: Request, payload: Annotated[Dict[str, JsonValue], Body(description="The case to report.")], S, L) -> Dict[str, JsonValue]
- @router.get("", READ, summary="Page the vulnerability cases.") async def list_cases(S, L, view: Optional[str] = None, state: Optional[str] = None, severity: Optional[str] = None, exploited: Optional[str] = None, advisory: Optional[str] = None, cursor: Optional[str] = None, limit: int = 50) -> Dict[str, JsonValue]
- @router.get("/{advisory}", READ, summary="Give one vulnerability case.") async def case(advisory: str, S, L) -> Dict[str, JsonValue]
- @router.get("/{advisory}/history", READ, summary="Give every version of one vulnerability case.") async def history(advisory: str, S, L) -> List[Dict[str, JsonValue]]
- @router.patch("/{advisory}", HANDLE, summary="Change the severity or the exploitation of one case.") async def change(request: Request, advisory: str, payload: Annotated[Dict[str, JsonValue], Body(description="The severity and the exploitation.")], S, L) -> Dict[str, JsonValue]
- @router.post("/{advisory}/confirmation", HANDLE, summary="Confirm one reported case.") async def confirm(request: Request, advisory: str, payload: Annotated[Dict[str, JsonValue], Body(description="The severity and the exploitation.")], S, L) -> Dict[str, JsonValue]
- @router.post("/{advisory}/closure", HANDLE, summary="Close one reported case.") async def close(request: Request, advisory: str, S, L) -> Dict[str, JsonValue]
- @router.post("/{advisory}/reports/{deadline}", HANDLE, summary="Record one report of the CRA as sent.") async def send_report(request: Request, advisory: str, deadline: str, S, L) -> Dict[str, JsonValue]
- @router.post("/{advisory}/fix", HANDLE, summary="Record the fix of one confirmed case.") async def record_fix(request: Request, advisory: str, payload: Annotated[Dict[str, JsonValue], Body(description="The release, its time and the failing test.")], S, L) -> Dict[str, JsonValue]
- @router.post("/{advisory}/disclosure", HANDLE, summary="Disclose one fixed case and publish its advisory.") async def disclose(request: Request, advisory: str, S, L) -> Dict[str, JsonValue]
- Behaviour kept:
  - the author is request.headers.get(RoleGuard.HEADER, "");
  - a body holding "changed_by" raises SEVulnerabilityCaseCreationInvalidChangedBy, SEVulnerabilityCaseChangeInvalidChangedBy or SEVulnerabilityCaseFixInvalidChangedBy (422);
  - a Pydantic ValidationError is re-raised as RequestValidationError(error.errors(include_input=False, include_context=False));
  - an unknown deadline raises RequestValidationError on loc ("path", "deadline");
  - an advisory with no case raises SEVulnerabilityCaseNotFoundError (404).
erp_devops.api.v1.github.user.feature (moved from api/v1/user_feature/user_feature.py): router = APIRouter(prefix="/v1/intake/user-features", tags=["user-features"]); list_user_features is unchanged.
erp_devops.api.v1.github.user.ticket.ticket (moved from api/v1/user_ticket/user_ticket.py): router = APIRouter(prefix="/v1/intake/user-tickets", tags=["user-tickets"]); list_user_tickets, get_draft and get_user_ticket are unchanged.
After AppFactory is rewired, the old modules api/v1/vulnerability_case/, user_feature/ and user_ticket/ are deleted. AppFactory stores vulnerability_case_service on app.state.
Test helper module after the move (names unchanged): tests.api.v1.github.vulnerability_case.helpers: NOW, ROLE_HEADER, MAINTAINER, ADVISORY, OTHER_ADVISORY, UNKNOWN_ADVISORY, BASE, FAILING_TEST, PROBLEM_KEYS, RecordingAdvisories, as_role, when, build_service, is_problem, create_case, confirm_case, fix_body, fix_case, CHANGES, READS, OUTSIDERS.

### <a id="k18"></a>K18: Convert the copy router to the FastAPI standard

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K06](#k06), [K11](#k11), [K01](#k01), [K02](#k02) | [K19](#k19) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/v1/copy/copy.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/api/v1/copy/test_copy.py -n 2` passes (bare app with app.state.copy_service). `uv run ruff check backend/devops/src/erp_devops/api/v1/copy` and `uv run mypy backend/devops/src` pass. `grep -n 'class ' backend/devops/src/erp_devops/api/v1/copy/copy.py` finds nothing.

**Brief:**

Rewrite backend/devops/src/erp_devops/api/v1/copy/copy.py in the FastAPI standard of [D585](docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md). It already sits at the path of service/copy/copy.py, so rule 3 of [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md) is met; its tag becomes copies.

How to write it:
- Replace the class CopiesRouter by the module-level router and the three endpoints pinned below (refresh, status, mcp_config), which keep their names, paths, summaries and behaviour.
- Write _summary_of inside the two endpoints that use it. Write the constants as literals ("simpleerp-copy", "X-SimpleERP-Run", "mcp/", "SECompanySourceNotFoundError").
- The function `status` keeps its name so that its operationId stays, so do not import `status` from fastapi.
- Docstrings: a description, a `\f` line, then Args, Returns and Raises. Log at INFO, and at ERROR before each raise.

As the class is removed, the application keeps building only once api/app.py includes `router`. AppFactory is the application task's file, so tests/api/v1/copy/test_wiring.py passes only after it. The tests written first are backend/devops/tests/api/v1/copy/. Do not edit them.

Interface (the tests and the code meet on it): Shape of every router module (D585):
- It holds only `router = APIRouter(...)` and the `async def` endpoints it decorates: no class, no helper function, no module constant and no module-level logger.
- Each endpoint gets its services through `Annotated[<Service>, Depends(get_<x>_service)]` and its logger through `logger: Annotated[Logger, Depends(get_logger)]`, both from erp_devops.api.dependencies. These come after the parameters that have no default and before those that have one.
- Each endpoint logs at INFO what it did. Its docstring holds a description, a line holding only `\f`, then Google sections.
- Each endpoint function keeps the name of the method it replaces, so that its operationId stays.
- Each path, method, role (RoleGuard dependencies), status code, summary, parameter (name, order, Path/Query/Body constraints and description) and return annotation stays as in the class it replaces. The former private helpers are written inside the endpoints.
erp_devops.api.dependencies, new provider: def get_copy_service(request: Request) -> CopyService, which returns request.app.state.copy_service. Existing providers kept: get_logger, get_audit_service and get_health_service.
erp_devops.api.v1.platform.audit (moved from api/v1/audit/audit.py): router = APIRouter(prefix="/v1/audit", tags=["audit"]); async def list_audit(...) is unchanged.
erp_devops.api.v1.platform.health (moved from api/v1/health/health.py): router = APIRouter(prefix="/v1/health", tags=["health"]); async def health(...) is unchanged.
erp_devops.api.v1.copy.copy (replaces CopiesRouter, same file):
- router = APIRouter(prefix="/v1/copies", tags=["copies"])
- @router.post("", summary="Refresh the masked copy of a run.") async def refresh(payload: Annotated[Dict[str, JsonValue], Body(description="The company and run to copy.")], copies: Annotated[CopyService, Depends(get_copy_service)], logger: Annotated[Logger, Depends(get_logger)]) -> JSONResponse
  - The body is validated with RefreshRequest.
  - Raises SECopyNotFoundError (404) when the cause of SECopyRefreshFailedError is named SECompanySourceNotFoundError.
  - Re-raises SECopyRefreshFailedError (502) otherwise, and also raises it when the job saved no copy.
  - Answers the CopySummary with 200.
- @router.get("/{run_id}", summary="Give the state of a copy.") async def status(run_id: str, copies: &lt;as above>, logger: &lt;as above>) -> JSONResponse
- @router.get("/{run_id}/mcp-config", summary="Give the MCP configuration of a copy.") async def mcp_config(run_id: str, request: Request, copies: &lt;as above>, logger: &lt;as above>) -> JSONResponse
  - Raises SECopyReadRefusedError (409) when the copy is not ready.
  - Answers McpConfig(mcpServers={"simpleerp-copy": McpServerEntry(type=McpServerEntry.TYPE_HTTP, url=f"{request.base_url}mcp/", headers={"X-SimpleERP-Run": run_id})}) dumped by alias.
- The module does not import the name `status` from fastapi, since the endpoint holds that name. JSONResponse answers 200 by default.
After AppFactory is rewired, the old modules api/v1/audit/ and api/v1/health/ are deleted. AppFactory stores copy_service on app.state.
Test helper module used: tests.api.v1.agent.devops_agent.helpers (REPOSITORY, OTHER_CUSTOMER, OWN_CUSTOMER, build_client(folder: str) -> TestClient, a_run, a_right_change, a_read_request).

### <a id="k21"></a>K21: platform README and code graph after the kebab-case tag

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 3 | [K13](#k13) | none |

**Files** (only this task may change them in its wave):

- `backend/platform/README.md`
- `backend/platform/.graphify/graph.svg`
- `backend/platform/.graphify/GRAPH_REPORT.md`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/platform` prints nothing. `grep -n '"Health"' backend/platform/README.md` finds nothing.

**Brief:**

Update backend/platform/README.md for rule 1 of [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md): the health endpoint and AppFactory.TAGS carry the kebab-case tag `health`, the OpenAPI document changed only in its tags, and the Bruno collection keeps its requests/health/ folder. Follow the `readme` skill (TKT-29).

Where the README describes the router of api/v1/health/health.py, say that it mirrors service/health/health.py (D586 rule 3). Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/platform`.

State nothing the code does not do (TKT-8).

### <a id="k19"></a>K19: Rewire AppFactory on the module routers, kebab-case TAGS, remove ResourceRouter and the old router packages, regenerate the OpenAPI snapshot

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K01](#k01), [K02](#k02), [K03](#k03), [K07](#k07), [K10](#k10), [K11](#k11), [K12](#k12), [K14](#k14), [K15](#k15), [K16](#k16), [K17](#k17), [K18](#k18) | [K20](#k20), [K22](#k22) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/app.py`
- `backend/devops/src/erp_devops/api/v1/resource.py`
- `backend/devops/src/erp_devops/api/v1/budget/__init__.py`
- `backend/devops/src/erp_devops/api/v1/budget/budget.py`
- `backend/devops/src/erp_devops/api/v1/cost/__init__.py`
- `backend/devops/src/erp_devops/api/v1/cost/cost.py`
- `backend/devops/src/erp_devops/api/v1/quality/__init__.py`
- `backend/devops/src/erp_devops/api/v1/quality/quality.py`
- `backend/devops/src/erp_devops/api/v1/devops_agent/__init__.py`
- `backend/devops/src/erp_devops/api/v1/devops_agent/devops_agent.py`
- `backend/devops/src/erp_devops/api/v1/vulnerability_case/__init__.py`
- `backend/devops/src/erp_devops/api/v1/vulnerability_case/vulnerability_case.py`
- `backend/devops/src/erp_devops/api/v1/user_feature/__init__.py`
- `backend/devops/src/erp_devops/api/v1/user_feature/user_feature.py`
- `backend/devops/src/erp_devops/api/v1/user_ticket/__init__.py`
- `backend/devops/src/erp_devops/api/v1/user_ticket/user_ticket.py`
- `backend/devops/src/erp_devops/api/v1/audit/__init__.py`
- `backend/devops/src/erp_devops/api/v1/audit/audit.py`
- `backend/devops/src/erp_devops/api/v1/health/__init__.py`
- `backend/devops/src/erp_devops/api/v1/health/health.py`
- `backend/devops/tests/api/openapi-before.json`

**Done when:** `uv run --package devops pytest backend/devops/tests -n 2` passes, test_openapi.py included. `uv run pytest tests/conventions -n 2` passes. `uv run ruff check backend plugins sdk tests` and `uv run mypy backend/*/src backend/shared/*/src plugins/*/src sdk/src` pass. `grep -rn ResourceRouter backend` finds nothing. The comparison script shows the snapshot changed only in tags and descriptions.

**Brief:**

Finish [D585](docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md) and [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md) in backend/devops/src/erp_devops/api/app.py.

app.py:
- Import the module-level `router` of each new module.
- Build CopyService, CostService(store), QualityService(self.config.quality, store) and VulnerabilityCaseService once, as today, and store them on app.state as copy_service, cost_service, quality_service and vulnerability_case_service. The copy service is shared with CopyMcpServer; the vulnerability-case service is shared with the deadline alert job.
- Include the 13 routers in the pinned order, and build no router class.
- Rename TAGS to kebab case, with order and descriptions unchanged.
- Keep the lifespan set after the last include_router, and the mounts.
- Update the class docstring Notes, and the INFO log's router count (13, then the mounts).

Deletions:
- api/v1/resource.py, since no ResourceRouter subclass is left: all five routers were converted, so api/v1/routers/ is not created.
- The old packages api/v1/budget/, cost/, quality/, devops_agent/, vulnerability_case/, user_feature/, user_ticket/, audit/ and health/, with their __init__.py.

OpenAPI snapshot:
- Regenerate backend/devops/tests/api/openapi-before.json with `uv run --package devops python -c "import json; from erp_devops.api.app import AppFactory; from erp_models.configuration.platform.devops_config.devops_config import DevOpsConfig; print(json.dumps(AppFactory(DevOpsConfig()).build().openapi(), indent=2, sort_keys=True))" > backend/devops/tests/api/openapi-before.json`.
- Check it against `git show HEAD:backend/devops/tests/api/openapi-before.json` with a short script that removes every `tags`, `description` and top-level `tags` key from both and finds them equal. Only the tags change, plus the descriptions of the converted endpoints, which now end at `\f`: every path, method, status code, body, problem, summary and operationId is unchanged (D585 Consequences).

The tests written first:
- backend/devops/tests/api/ (test_app.py, test_dependencies.py, test_lifespan_run.py and the moved api/v1/ folders);
- tests/conventions/routers/, tags/ and api_mirror/;
- the updated tests/conventions/helpers.py, file_names/ and layouts/.
Do not edit them. Report a blocking test in blocked_by (TKT-19).

Interface (the tests and the code meet on it): erp_devops.api.dependencies keeps get_logger, get_company, get_health_service, get_request_service, get_user_ticket_service, get_user_feature_service, get_devops_agent_service, get_audit_service, get_budget_service, get_request_status_service and get_request_vote_service. It gains four module-level providers. Each logs at DEBUG "Resolved the %s of the application." with its state name and returns that attribute of request.app.state:
- def get_copy_service(request: Request) -> CopyService (app.state.copy_service; CopyService of erp_devops.service.copy.copy)
- def get_cost_service(request: Request) -> CostService (app.state.cost_service; erp_devops.service.spend.cost)
- def get_quality_service(request: Request) -> QualityService (app.state.quality_service; erp_devops.service.agent.quality)
- def get_vulnerability_case_service(request: Request) -> VulnerabilityCaseService (app.state.vulnerability_case_service; erp_devops.service.github.vulnerability_case)
erp_devops.api.app.AppFactory keeps its signatures: def __init__(self, config: DevOpsConfig, logger: Optional[Logger] = None) -> None; def build(self) -> FastAPI; @classmethod def create(cls) -> FastAPI.
- build() also stores copy_service, cost_service, quality_service and vulnerability_case_service on app.state, beside logger, health_service, request_service, user_ticket_service, user_feature_service, devops_agent_service, audit_service, budget_service, request_status_service and request_vote_service.
- It builds no router class. It includes the module-level `router` of api/v1/platform/health.py, request/request.py, github/user/feature.py, github/user/ticket/ticket.py, agent/devops_agent.py, platform/audit.py, copy/copy.py, spend/cost.py, spend/budget.py, agent/quality.py, request/status.py, request/vote.py and github/vulnerability_case.py, in this order.
- It serves 49 endpoint routes, as today.
- TAGS: ClassVar[List[Dict[str, str]]] names, in this order, health, intake-requests, user-features, user-tickets, agent-runs, agent-rights, audit, copies, costs, budgets, quality, request-statuses, request-votes and vulnerability-cases. Each keeps its description of today; for example vulnerability-cases is "The vulnerability cases handled under the CRA (UC-F25-22)."
- Every operation of the OpenAPI document carries exactly one of these tags.
Once AppFactory is rewired, erp_devops.api.v1.resource and the old packages api/v1/budget, cost, quality, devops_agent, vulnerability_case, user_feature, user_ticket, audit and health are removed.
Test helper modules used: tests.api.v1.agent.devops_agent.helpers (a_run and the rest, names unchanged); tests.api.v1.github.vulnerability_case.helpers (RecordingAdvisories, build_service, NOW and the rest, names unchanged).
Repository state the convention tests then find:
- no class of backend/ inherits from ResourceRouter, api/v1/resource.py is gone and api/v1/routers/ does not exist;
- every file below api/v1/ but __init__.py has a service module at the same path;
- every endpoint of devops and platform has exactly one kebab-case tag named in its service's AppFactory.TAGS.

### <a id="k20"></a>K20: devops README and code graph after the router conversion and the D586 moves

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 5 | [K19](#k19), [K10](#k10) | none |

**Files** (only this task may change them in its wave):

- `backend/devops/README.md`
- `backend/devops/.graphify/graph.svg`
- `backend/devops/.graphify/GRAPH_REPORT.md`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/devops` prints nothing. `grep -nE 'health_data_guard|ResourceRouter|api/v1/(budget|cost|quality|devops_agent|vulnerability_case|user_feature|user_ticket|audit|health)/' backend/devops/README.md` finds nothing.

**Brief:**

Update backend/devops/README.md to the code after [D585](docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md) and [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md), in the shape of the `readme` skill (.claude/skills/readme/), as TKT-29 requires.

What to update:
- Every router is a module-level APIRouter with Depends providers of api/dependencies.py, and the routers sit at the paths of their services: api/v1/platform/{audit,health}.py, spend/{budget,cost}.py, agent/{devops_agent,quality}.py, github/vulnerability_case.py, github/user/feature.py, github/user/ticket/ticket.py, copy/copy.py and request/. There is no ResourceRouter.
- The 14 kebab-case tags.
- HealthDataGuard is in service/platform/utils/guard.py.
- Fix every link that names a moved or removed file (the ones today near lines 340-344, 456, 483, 556, 614 and the tree near line 893), the Mermaid diagram and the Structure tree.
- Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/devops`.

Write nothing the code does not do (TKT-8). backend/README.md is a container: the integration redraws it.

### <a id="k22"></a>K22: AGENT.md and the architecture pages: standard endpoints, kebab-case tags, api/v1 mirroring service/

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 5 | [K19](#k19), [K10](#k10), [K01](#k01), [K02](#k02), [K03](#k03) | none |

**Files** (only this task may change them in its wave):

- `AGENT.md`
- `docs/technical/architecture/conventions.md`
- `docs/technical/architecture/repository-layout.md`
- `docs/technical/architecture/service-and-repository-layers.md`

**Done when:** `grep -nE 'health_data_guard|api/v1/devops_agent/|api/v1/budget/budget' AGENT.md docs/technical/architecture/*.md` finds nothing. `grep -nE 'tests/conventions/(routers|tags|api_mirror)/' AGENT.md docs/technical/architecture/conventions.md` finds each of the three in both files.

**Brief:**

Write the rules of [D585](docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md) and [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md) into the documents, and fix every mention of a moved file. These refine [D584](docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md) and [D582](docs/specs/06-decisions/technical/d582-folders-grouped-by-domain.md).

AGENT.md:
- Layout: the standard-endpoint bullet names api/v1/agent/devops_agent.py as its example, and states that api/v1/ mirrors service/ (api/v1/&lt;domain>/&lt;entity>.py for service/&lt;domain>/&lt;entity>.py; resource.py and routers/ are the only exceptions) and that each endpoint has one kebab-case tag, set once on APIRouter(tags=[...]).
- File shape: the router path rule is reworded to the mirror of D586, and a router module holds no class.
- Rules a test enforces: name tests/conventions/routers/, tags/ and api_mirror/ beside the existing ones.

docs/technical/architecture/conventions.md:
- Add the three new tests (routers/, tags/, api_mirror/), each with what it fails on and its decision link.
- Update the file_names/ entry for the deeper domain paths.

docs/technical/architecture/repository-layout.md: HealthDataGuard is in service/platform/utils/guard.py, health_data_guard/ leaves the devops target groups, and api/v1/ follows the domains of service/.

docs/technical/architecture/service-and-repository-layers.md: the example api/v1/budget/budget.py becomes api/v1/spend/budget.py.

Plain British English, no em dashes. Do not touch docs/technical/delivery/ci-cd-and-stages.md or docs/technical/operations/devops.md, which T1.36 holds. The specifications in docs/specs/ are read-only.

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Convention tests: ResourceRouter classes and api/v1 mirroring service/",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/conventions/routers/router_class_scanner.py",
      "tests/conventions/routers/test_router_class_scanner.py",
      "tests/conventions/routers/test_router_classes.py",
      "tests/conventions/api_mirror/api_mirror_scanner.py",
      "tests/conventions/api_mirror/test_api_mirror_scanner.py",
      "tests/conventions/api_mirror/test_api_mirror.py"
    ],
    "brief": "Write two new rules of tests/conventions/, each as a scanner class plus a test on fixture trees (tmp_path) plus a test on the repository. Apply [D585](docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md): a ResourceRouter subclass may only be in api/v1/routers/, and a router module holds no class. Apply rule 3 of [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md): every router module of api/v1/ sits at the path of a module of service/, except api/v1/resource.py and api/v1/routers/. The pages are listed in [the conventions page](docs/technical/architecture/conventions.md).\n\nWhat to write:\n- tests/conventions/routers/router_class_scanner.py (class RouterClassScanner) and tests/conventions/api_mirror/api_mirror_scanner.py (class ApiMirrorScanner), as pinned below. Model them on tests/conventions/endpoints/endpoint_scanner.py: read the files with ast and never import them, find the services with tests.conventions.helpers.service_folders, and return sorted offender texts.\n- test_router_class_scanner.py, one TestRouterClassScanner class. Each rule fails on a fixture of its breach and passes on a clean one:\n  - a class `class BudgetsRouter(ResourceRouter)` in backend/demo/src/erp_demo/api/v1/spend/budget.py;\n  - a router module api/v1/items/items.py that holds `router = APIRouter()` and a class;\n  - api/v1/resource.py with no subclass in api/v1/routers/;\n  - a clean tree where the subclass is in api/v1/routers/budget.py.\n  Every fixture tree needs backend/demo/Dockerfile so that service_folders finds the service.\n- test_api_mirror_scanner.py, one TestApiMirrorScanner class:\n  - a fixture api/v1/spend/budget.py with no service/spend/budget.py fails;\n  - a fixture with the matching service file passes;\n  - api/v1/resource.py, api/v1/routers/x.py and __init__.py are never reported.\n- test_router_classes.py (TestRouterClasses) and test_api_mirror.py (TestApiMirror) assert on tests.conventions.helpers.ROOT that each rule returns [].\n\nTests style (AGENT.md, Tests): one class per file, no docstrings or import comments, tests named as sentences, no __init__.py. The scanner classes follow the style of the existing scanners (a docstring on the class and on each method).\n\nThe two repository tests fail today on BudgetsRouter, CopiesRouter, CostsRouter, QualityRouter and VulnerabilityCaseRouter, and on the unmirrored modules. That is expected: the implementers make them pass.\n\nInterface (the tests and the code meet on it): Test modules of the repository's tests/ (no __init__.py; each scanner reads a tree with ast and never imports it; offenders are returned sorted):\n- tests/conventions/routers/router_class_scanner.py: class RouterClassScanner\n  - ROUTER_BASE: ClassVar[str] = \"ResourceRouter\"\n  - ROUTERS_FOLDER: ClassVar[Tuple[str, str, str]] = (\"api\", \"v1\", \"routers\")\n  - RESOURCE_FILE: ClassVar[str] = \"resource.py\"\n  - def __init__(self, root: Path) -> None\n  - def misplaced_router_classes(self) -> List[str]: covers every class in the src/ of a service (tests.conventions.helpers.service_folders) that has a base named ResourceRouter (an ast.Name id or an ast.Attribute attr) and whose file is not under <pkg>/api/v1/routers/. Each offender reads \"<path relative to root>:<line> <ClassName>\".\n  - def router_modules_with_classes(self) -> List[str]: covers every module-level class of a file under <pkg>/api/v1/ (api/v1/routers/ left out) that also holds a module-level `router` assignment. Each offender reads \"<path>:<line> <ClassName>\".\n  - def unused_resource_bases(self) -> List[str]: covers every <pkg>/api/v1/resource.py of a service whose <pkg>/api/v1/routers/ holds no ResourceRouter subclass. Each offender reads \"<path>\".\n- tests/conventions/api_mirror/api_mirror_scanner.py: class ApiMirrorScanner\n  - EXCEPTIONS: ClassVar[FrozenSet[str]] = frozenset({\"resource.py\", \"routers\"})\n  - def __init__(self, root: Path) -> None\n  - def unmirrored_routers(self) -> List[str]: covers every .py file below <pkg>/api/v1/ of every service, except __init__.py, api/v1/resource.py and everything below api/v1/routers/, whose path relative to api/v1/ names no file at the same relative path below <pkg>/service/. Each offender reads \"<path>: no service/<relative path>\".\nThe repository state these tests expect, which the implementers write:\n- no class of backend/ inherits from ResourceRouter;\n- backend/devops/src/erp_devops/api/v1/resource.py is removed, and api/v1/routers/ does not exist;\n- the router modules of devops are api/v1/platform/audit.py, platform/health.py, spend/budget.py, spend/cost.py, agent/devops_agent.py, agent/quality.py, github/user/feature.py, github/user/ticket/ticket.py, github/vulnerability_case.py, copy/copy.py, request/request.py, request/status.py and request/vote.py. Each holds one module-level `router = APIRouter(...)` and no class, and each matches the service module at the same path;\n- platform keeps api/v1/health/health.py, which matches service/health/health.py.",
    "done_when": "`uv run pytest tests/conventions/routers/test_router_class_scanner.py tests/conventions/api_mirror/test_api_mirror_scanner.py -n 2` passes. `uv run --all-packages pytest --collect-only -q tests/conventions/routers tests/conventions/api_mirror` collects every test. test_router_classes.py and test_api_mirror.py fail only on today's class routers and unmirrored modules of backend/devops.",
    "interface": "Test modules of the repository's tests/ (no __init__.py; each scanner reads a tree with ast and never imports it; offenders are returned sorted):\n- tests/conventions/routers/router_class_scanner.py: class RouterClassScanner\n  - ROUTER_BASE: ClassVar[str] = \"ResourceRouter\"\n  - ROUTERS_FOLDER: ClassVar[Tuple[str, str, str]] = (\"api\", \"v1\", \"routers\")\n  - RESOURCE_FILE: ClassVar[str] = \"resource.py\"\n  - def __init__(self, root: Path) -> None\n  - def misplaced_router_classes(self) -> List[str]: covers every class in the src/ of a service (tests.conventions.helpers.service_folders) that has a base named ResourceRouter (an ast.Name id or an ast.Attribute attr) and whose file is not under <pkg>/api/v1/routers/. Each offender reads \"<path relative to root>:<line> <ClassName>\".\n  - def router_modules_with_classes(self) -> List[str]: covers every module-level class of a file under <pkg>/api/v1/ (api/v1/routers/ left out) that also holds a module-level `router` assignment. Each offender reads \"<path>:<line> <ClassName>\".\n  - def unused_resource_bases(self) -> List[str]: covers every <pkg>/api/v1/resource.py of a service whose <pkg>/api/v1/routers/ holds no ResourceRouter subclass. Each offender reads \"<path>\".\n- tests/conventions/api_mirror/api_mirror_scanner.py: class ApiMirrorScanner\n  - EXCEPTIONS: ClassVar[FrozenSet[str]] = frozenset({\"resource.py\", \"routers\"})\n  - def __init__(self, root: Path) -> None\n  - def unmirrored_routers(self) -> List[str]: covers every .py file below <pkg>/api/v1/ of every service, except __init__.py, api/v1/resource.py and everything below api/v1/routers/, whose path relative to api/v1/ names no file at the same relative path below <pkg>/service/. Each offender reads \"<path>: no service/<relative path>\".\nThe repository state these tests expect, which the implementers write:\n- no class of backend/ inherits from ResourceRouter;\n- backend/devops/src/erp_devops/api/v1/resource.py is removed, and api/v1/routers/ does not exist;\n- the router modules of devops are api/v1/platform/audit.py, platform/health.py, spend/budget.py, spend/cost.py, agent/devops_agent.py, agent/quality.py, github/user/feature.py, github/user/ticket/ticket.py, github/vulnerability_case.py, copy/copy.py, request/request.py, request/status.py and request/vote.py. Each holds one module-level `router = APIRouter(...)` and no class, and each matches the service module at the same path;\n- platform keeps api/v1/health/health.py, which matches service/health/health.py.",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Convention tests: one kebab-case tag per endpoint, named in AppFactory.TAGS",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/conventions/tags/tag_scanner.py",
      "tests/conventions/tags/test_tag_scanner.py",
      "tests/conventions/tags/test_tags.py"
    ],
    "brief": "Write the tag rules of [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md) (rule 1) in tests/conventions/tags/, as listed by [the conventions page](docs/technical/architecture/conventions.md). The kebab-case format is that of [D583](docs/specs/06-decisions/technical/d583-hyphens-not-underscores-in-values-and-file-names.md).\n\nWhat to write:\n- tag_scanner.py: class TagScanner, as pinned below. Model it on tests/conventions/endpoints/endpoint_scanner.py: read the api/ files of every service with ast, find the services with tests.conventions.helpers.service_folders, and return sorted offender texts.\n- test_tag_scanner.py, one TestTagScanner class with fixture trees in tmp_path. Each tree has backend/demo/Dockerfile, backend/demo/src/erp_demo/api/app.py (with an `AppFactory` class holding a `TAGS` ClassVar list of {\"name\", \"description\"} dicts) and router modules. Each rule fails on a fixture of its breach and passes on a clean tree:\n  - a tag 'Agent runs' or 'agent_runs' on an APIRouter, on a decorator and in TAGS;\n  - an endpoint with no tag, and one with two tags (router tag plus decorator tag);\n  - an endpoint tag missing from TAGS.\n  Also cover a router whose decorators each carry one tag and whose APIRouter has none, as api/v1/agent/devops_agent.py does.\n- test_tags.py, one TestTags class: on tests.conventions.helpers.ROOT, the three rules return [].\n\nTests style: AGENT.md, Tests. test_tags.py fails today on the capitalised tags of devops and platform; the implementers make it pass.\n\nInterface (the tests and the code meet on it): Test module of the repository's tests/ (no __init__.py; it reads a tree with ast and never imports it; offenders are returned sorted):\n- tests/conventions/tags/tag_scanner.py: class TagScanner\n  - KEBAB_CASE: ClassVar[re.Pattern[str]] = re.compile(r\"^[a-z0-9]+(?:-[a-z0-9]+)*$\")\n  - ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"get\", \"post\", \"put\", \"patch\", \"delete\", \"head\", \"options\", \"api_route\"})\n  - APP_FILE: ClassVar[str] = \"app.py\"\n  - APP_CLASS: ClassVar[str] = \"AppFactory\"\n  - TAGS_NAME: ClassVar[str] = \"TAGS\"\n  - def __init__(self, root: Path) -> None\n  - def tags_not_in_kebab_case(self) -> List[str]: covers every string of a `tags=[...]` keyword of an APIRouter(...) call or a route decorator in a file under <pkg>/api/ of a service, and every \"name\" of AppFactory.TAGS in <pkg>/api/app.py, that does not match KEBAB_CASE. Each offender reads \"<path>:<line> '<tag>'\".\n  - def endpoints_without_one_tag(self) -> List[str]: covers every module-level function under <pkg>/api/ decorated with @<router>.<method>(...) whose tags are not exactly one. Its tags are those of its module's `router = APIRouter(tags=[...])` plus those of its decorator. Each offender reads \"<path>:<line> <function> has <n> tags\".\n  - def tags_missing_from_app_tags(self) -> List[str]: covers every tag of an endpoint of a service that is not a \"name\" in that service's AppFactory.TAGS. Each offender reads \"<path>:<line> '<tag>'\".\nThe tags the repository must carry (D586):\n- devops tags: health, audit, costs, budgets, copies, quality, agent-runs, agent-rights, intake-requests, user-features, user-tickets, request-statuses, request-votes and vulnerability-cases. Each is set once on its module's APIRouter(tags=[...]), except agent-runs and agent-rights, which sit on the decorators of api/v1/agent/devops_agent.py.\n- devops AppFactory.TAGS names the same 14 tags in this order, each with its description unchanged: health, intake-requests, user-features, user-tickets, agent-runs, agent-rights, audit, copies, costs, budgets, quality, request-statuses, request-votes, vulnerability-cases.\n- platform: the tag health, set on the APIRouter of api/v1/health/health.py, and AppFactory.TAGS = [{\"name\": \"health\", \"description\": \"Whether the service is alive.\"}].",
    "done_when": "`uv run pytest tests/conventions/tags/test_tag_scanner.py -n 2` passes. `uv run --all-packages pytest --collect-only -q tests/conventions/tags` collects every test. tests/conventions/tags/test_tags.py fails only on today's capitalised tags of backend/devops and backend/platform.",
    "interface": "Test module of the repository's tests/ (no __init__.py; it reads a tree with ast and never imports it; offenders are returned sorted):\n- tests/conventions/tags/tag_scanner.py: class TagScanner\n  - KEBAB_CASE: ClassVar[re.Pattern[str]] = re.compile(r\"^[a-z0-9]+(?:-[a-z0-9]+)*$\")\n  - ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"get\", \"post\", \"put\", \"patch\", \"delete\", \"head\", \"options\", \"api_route\"})\n  - APP_FILE: ClassVar[str] = \"app.py\"\n  - APP_CLASS: ClassVar[str] = \"AppFactory\"\n  - TAGS_NAME: ClassVar[str] = \"TAGS\"\n  - def __init__(self, root: Path) -> None\n  - def tags_not_in_kebab_case(self) -> List[str]: covers every string of a `tags=[...]` keyword of an APIRouter(...) call or a route decorator in a file under <pkg>/api/ of a service, and every \"name\" of AppFactory.TAGS in <pkg>/api/app.py, that does not match KEBAB_CASE. Each offender reads \"<path>:<line> '<tag>'\".\n  - def endpoints_without_one_tag(self) -> List[str]: covers every module-level function under <pkg>/api/ decorated with @<router>.<method>(...) whose tags are not exactly one. Its tags are those of its module's `router = APIRouter(tags=[...])` plus those of its decorator. Each offender reads \"<path>:<line> <function> has <n> tags\".\n  - def tags_missing_from_app_tags(self) -> List[str]: covers every tag of an endpoint of a service that is not a \"name\" in that service's AppFactory.TAGS. Each offender reads \"<path>:<line> '<tag>'\".\nThe tags the repository must carry (D586):\n- devops tags: health, audit, costs, budgets, copies, quality, agent-runs, agent-rights, intake-requests, user-features, user-tickets, request-statuses, request-votes and vulnerability-cases. Each is set once on its module's APIRouter(tags=[...]), except agent-runs and agent-rights, which sit on the decorators of api/v1/agent/devops_agent.py.\n- devops AppFactory.TAGS names the same 14 tags in this order, each with its description unchanged: health, intake-requests, user-features, user-tickets, agent-runs, agent-rights, audit, copies, costs, budgets, quality, request-statuses, request-votes, vulnerability-cases.\n- platform: the tag health, set on the APIRouter of api/v1/health/health.py, and AppFactory.TAGS = [{\"name\": \"health\", \"description\": \"Whether the service is alive.\"}].",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Convention helpers, router naming and guard layout follow the D586 moves",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/conventions/helpers.py",
      "tests/conventions/layouts/test_domain_layout.py",
      "tests/conventions/file_names/layer_name_scanner.py",
      "tests/conventions/file_names/test_layer_name_scanner.py"
    ],
    "brief": "Make the existing convention rules follow the moves of [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md): api/v1/ is grouped by the domains of service/ (rule 3), and HealthDataGuard moves to service/platform/utils/guard.py (rule 2). This refines [D582](docs/specs/06-decisions/technical/d582-folders-grouped-by-domain.md) and the router naming of [D584](docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md).\n\nWhat to change:\n- tests/conventions/helpers.py:\n  - set the DOMAIN_AREAS of backend/devops/src/erp_devops/api/v1 and backend/devops/tests/api/v1 to the six domains below;\n  - drop health_data_guard from the DOMAIN_AREAS of service/ and tests/service;\n  - remove the NO_ENTITY_FOLDERS key backend/devops/src/erp_devops/service/health_data_guard and add nothing. utils/ under the platform domain is already skipped by the entity-folder rule (it is under a domain area) and is one of the SHARED_FOLDERS of the service-entity rule.\n- file_names/layer_name_scanner.py: let misnamed_routers accept the deeper router paths of a domain area, as pinned below. Keep its signature and its message, and update the class docstring.\n- file_names/test_layer_name_scanner.py: add parametrized cases. These must pass: api/v1/github/user/ticket/ticket.py, api/v1/github/user/feature.py, api/v1/agent/devops_agent.py and api/v1/github/vulnerability_case.py in a grouped area. These must fail: a plural folder (api/v1/githubs/user/feature.py), and a file repeating its folder prefix (api/v1/github/user/user_feature.py). Keep the existing cases passing.\n- layouts/test_domain_layout.py: the guard tests now assert that service/platform/utils/guard.py holds HealthDataGuard and that service/health_data_guard/ is gone (the old-file test is kept).\n\nRule pages: [the conventions page](docs/technical/architecture/conventions.md), AGENT.md 'File shape'. Tests style: AGENT.md, Tests.\n\nUntil the implementers move the files, the repository-level convention tests (entity_folders, service_entities, file_names, layouts) fail on today's tree. That is expected.\n\nInterface (the tests and the code meet on it): tests/conventions/helpers.py:\n- DOMAIN_AREAS[\"backend/devops/src/erp_devops/service\"] and DOMAIN_AREAS[\"backend/devops/tests/service\"] = frozenset({\"github\", \"request\", \"agent\", \"spend\", \"copy\", \"platform\", \"bases\", \"factories\", \"jobs\", \"runnables\", \"exceptions\"}) (health_data_guard removed).\n- DOMAIN_AREAS[\"backend/devops/src/erp_devops/api/v1\"] and DOMAIN_AREAS[\"backend/devops/tests/api/v1\"] = frozenset({\"github\", \"request\", \"agent\", \"spend\", \"copy\", \"platform\"}).\n- NO_ENTITY_FOLDERS no longer holds \"backend/devops/src/erp_devops/service/health_data_guard\", and nothing is added.\ntests/conventions/file_names/layer_name_scanner.py, class LayerNameScanner:\n- def misnamed_routers(self) -> List[str] keeps its signature and its message \"<path>: not api/v1/<entity>/<entity>.py\".\n- Outside a domain area the rule is unchanged: <entity>/<entity>.py.\n- Below an api/v1 folder that is a domain area, a router may sit at <domain>/[<sub-domain>/...]<entity>.py, as api/v1/github/user/ticket/ticket.py, api/v1/github/user/feature.py and api/v1/agent/devops_agent.py. Every folder must be in the singular. The file's stem must be in the singular and must not start with its folder's name followed by \"_\" (a stem equal to the folder is allowed).\ntests/conventions/layouts/test_domain_layout.py, class TestDomainLayout: backend/devops/src/erp_devops/service/platform/utils/guard.py holds the class HealthDataGuard, and backend/devops/src/erp_devops/service/health_data_guard/ does not exist.\nSource module the tests expect: erp_devops.service.platform.utils.guard, class HealthDataGuard, unchanged:\n- def __init__(self, health_sectors: List[str], hds_certified_path: bool, logger: Optional[Logger] = None) -> None\n- def allows(self, profile: CompanyProfile) -> bool\nThe package erp_devops.service.health_data_guard is removed.",
    "done_when": "`uv run pytest tests/conventions/file_names/test_layer_name_scanner.py -n 2` passes. `uv run --all-packages pytest --collect-only -q tests/conventions/layouts/test_domain_layout.py tests/conventions/file_names` collects every test. The repository-level tests that read DOMAIN_AREAS fail only on the folders still to be moved: backend/devops api/v1, tests/api/v1 and service/health_data_guard.",
    "interface": "tests/conventions/helpers.py:\n- DOMAIN_AREAS[\"backend/devops/src/erp_devops/service\"] and DOMAIN_AREAS[\"backend/devops/tests/service\"] = frozenset({\"github\", \"request\", \"agent\", \"spend\", \"copy\", \"platform\", \"bases\", \"factories\", \"jobs\", \"runnables\", \"exceptions\"}) (health_data_guard removed).\n- DOMAIN_AREAS[\"backend/devops/src/erp_devops/api/v1\"] and DOMAIN_AREAS[\"backend/devops/tests/api/v1\"] = frozenset({\"github\", \"request\", \"agent\", \"spend\", \"copy\", \"platform\"}).\n- NO_ENTITY_FOLDERS no longer holds \"backend/devops/src/erp_devops/service/health_data_guard\", and nothing is added.\ntests/conventions/file_names/layer_name_scanner.py, class LayerNameScanner:\n- def misnamed_routers(self) -> List[str] keeps its signature and its message \"<path>: not api/v1/<entity>/<entity>.py\".\n- Outside a domain area the rule is unchanged: <entity>/<entity>.py.\n- Below an api/v1 folder that is a domain area, a router may sit at <domain>/[<sub-domain>/...]<entity>.py, as api/v1/github/user/ticket/ticket.py, api/v1/github/user/feature.py and api/v1/agent/devops_agent.py. Every folder must be in the singular. The file's stem must be in the singular and must not start with its folder's name followed by \"_\" (a stem equal to the folder is allowed).\ntests/conventions/layouts/test_domain_layout.py, class TestDomainLayout: backend/devops/src/erp_devops/service/platform/utils/guard.py holds the class HealthDataGuard, and backend/devops/src/erp_devops/service/health_data_guard/ does not exist.\nSource module the tests expect: erp_devops.service.platform.utils.guard, class HealthDataGuard, unchanged:\n- def __init__(self, health_sectors: List[str], hds_certified_path: bool, logger: Optional[Logger] = None) -> None\n- def allows(self, profile: CompanyProfile) -> bool\nThe package erp_devops.service.health_data_guard is removed.",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "devops api tests: spend (budget, cost) and agent (devops_agent, quality) in the mirrored tree",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/api/v1/budget/conftest.py",
      "backend/devops/tests/api/v1/budget/test_budget.py",
      "backend/devops/tests/api/v1/budget/test_budgets_run_admission.py",
      "backend/devops/tests/api/v1/budget/test_notices.py",
      "backend/devops/tests/api/v1/cost/conftest.py",
      "backend/devops/tests/api/v1/cost/helpers.py",
      "backend/devops/tests/api/v1/cost/test_cost.py",
      "backend/devops/tests/api/v1/quality/conftest.py",
      "backend/devops/tests/api/v1/quality/test_quality.py",
      "backend/devops/tests/api/v1/devops_agent/helpers.py",
      "backend/devops/tests/api/v1/devops_agent/devops_agent/conftest.py",
      "backend/devops/tests/api/v1/devops_agent/devops_agent/test_rights.py",
      "backend/devops/tests/api/v1/devops_agent/devops_agent/test_run.py",
      "backend/devops/tests/api/v1/spend/budget/conftest.py",
      "backend/devops/tests/api/v1/spend/budget/test_budget.py",
      "backend/devops/tests/api/v1/spend/budget/test_run_admission.py",
      "backend/devops/tests/api/v1/spend/budget/test_notices.py",
      "backend/devops/tests/api/v1/spend/cost/conftest.py",
      "backend/devops/tests/api/v1/spend/cost/helpers.py",
      "backend/devops/tests/api/v1/spend/cost/test_cost.py",
      "backend/devops/tests/api/v1/agent/quality/conftest.py",
      "backend/devops/tests/api/v1/agent/quality/test_quality.py",
      "backend/devops/tests/api/v1/agent/devops_agent/helpers.py",
      "backend/devops/tests/api/v1/agent/devops_agent/conftest.py",
      "backend/devops/tests/api/v1/agent/devops_agent/test_rights.py",
      "backend/devops/tests/api/v1/agent/devops_agent/test_run.py"
    ],
    "brief": "Move the api tests of the budgets, costs, quality and agent routers of backend/devops into the tree that mirrors service/, and adapt them to the standard FastAPI routers. This applies [D585](docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md) and rules 1 and 3 of [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md).\n\nMoves (create the new file, delete the old one):\n- tests/api/v1/budget/ becomes tests/api/v1/spend/budget/: conftest.py, test_budget.py, test_notices.py, and test_budgets_run_admission.py renamed test_run_admission.py.\n- tests/api/v1/cost/ becomes tests/api/v1/spend/cost/ (conftest.py, helpers.py, test_cost.py).\n- tests/api/v1/quality/ becomes tests/api/v1/agent/quality/.\n- tests/api/v1/devops_agent/helpers.py and tests/api/v1/devops_agent/devops_agent/{conftest,test_rights,test_run}.py become tests/api/v1/agent/devops_agent/{helpers,conftest,test_rights,test_run}.py.\n\nAfter the moves:\n- Update every import to the new helper paths pinned below. Fix any path computed from __file__, since the folders are one level deeper.\n- Keep every existing test.\n- Rename test classes that name a removed class (TestBudgetsRouter becomes TestBudget, TestCostsRouter becomes TestCost, TestQualityRouter becomes TestQuality).\n- In each of test_budget.py, test_cost.py, test_quality.py and test_run.py, add tests showing that the module erp_devops.api.v1.<domain>.<entity> exposes a module-level `router` (an APIRouter) with the prefix and the one tag pinned below. For devops_agent, the runs routes carry agent-runs and the rights routes carry agent-rights.\n- The behaviour tests keep going through tests.api.v1.spend.cost.helpers.build_client (AppFactory), so their paths, roles, status codes and bodies stay those of today: the HTTP contract does not change.\n\nThe file names avoid repeating a folder prefix (D582). Other tasks import these helpers at the pinned paths: tests/api/test_app.py, tests/api/v1/platform/audit/. Style: AGENT.md, Tests (no __init__.py, one class per file, sentence names). Report, do not work around, imports of erp_devops.api.v1.spend.* and erp_devops.api.v1.agent.*, which do not exist yet.\n\nInterface (the tests and the code meet on it): Shape of every router module (D585):\n- It holds only `router = APIRouter(...)` and the `async def` endpoints it decorates: no class, no helper function, no module constant and no module-level logger.\n- Each endpoint gets its services through `Annotated[<Service>, Depends(get_<x>_service)]` and its logger through `logger: Annotated[Logger, Depends(get_logger)]`, both from erp_devops.api.dependencies. These come after the parameters that have no default and before those that have one.\n- Each endpoint logs at INFO what it did. Its docstring holds a description, a line holding only `\\f`, then Google sections.\n- Each endpoint function keeps the name of the method it replaces, so that its operationId stays.\n- Each path, method, role (RoleGuard dependencies), status code, summary, parameter (name, order, Path/Query/Body constraints and description) and return annotation stays as in the class it replaces. The former private helpers are written inside the endpoints.\nerp_devops.api.dependencies (existing providers kept): def get_logger(request: Request) -> Logger; def get_budget_service(request: Request) -> BudgetService; def get_devops_agent_service(request: Request) -> DevOpsAgentService. New providers: def get_cost_service(request: Request) -> CostService, which returns request.app.state.cost_service; def get_quality_service(request: Request) -> QualityService, which returns request.app.state.quality_service.\nerp_devops.api.v1.spend.budget (replaces BudgetsRouter of api/v1/budget/budget.py):\n- router = APIRouter(prefix=\"/v1\", tags=[\"budgets\"])\n- @router.put(\"/requests/{request_id}/budget\", dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER)))], summary=\"Set the budget of a request.\") async def set_budget(request: Request, request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description=\"The request number.\")], payload: Annotated[Dict[str, JsonValue], Body(description=\"The budget: its amount in euros.\")], budgets: Annotated[BudgetService, Depends(get_budget_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Dict[str, JsonValue]\n  - Raises SERequestBudgetInvalidAmountEur (answered 422) when the body is not exactly {\"amount_eur\": <str or int, not bool>} or the amount is no number.\n  - The role is ActorRole(request.headers[RoleGuard.HEADER]).\n  - Answers the saved budget with \"request\" renamed \"request_id\".\n- @router.get(\"/requests/{request_id}/budget\", dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER, RoleGuard.OWNER)))], summary=\"Give where a request stands against its budget.\") async def budget(request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description=\"The request number.\")], budgets: Annotated[BudgetService, Depends(get_budget_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Dict[str, JsonValue]\n- @router.get(\"/requests/{request_id}/run-admission\", same readers, summary=\"Decide whether the next run of a request may start.\") async def run_admission(request_id: <as above>, kind: Annotated[str, Query(pattern=r\"^[A-Za-z0-9][A-Za-z0-9._-]*$\", description=\"The kind of work the run would do.\")], budgets: <as above>, logger: <as above>) -> Dict[str, JsonValue]\n  - Answers {\"request_id\", \"kind\", \"decision\", \"turn_limit\", \"status\"}.\n- @router.get(\"/budget-notices\", same readers, summary=\"Page the notices to the maintainers, newest first.\") async def notices(budgets: <as above>, logger: <as above>, page: Annotated[int, Query(ge=1, description=\"The page, from the first.\")] = 1, size: Annotated[int, Query(ge=1, le=200, description=\"How many notices a page holds.\")] = 50) -> Dict[str, JsonValue]\n  - Answers {\"items\", \"page\", \"size\", \"total\"}.\nerp_devops.api.v1.spend.cost (replaces CostsRouter):\n- router = APIRouter(prefix=\"/v1/costs\", tags=[\"costs\"], dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER, RoleGuard.OWNER)))])\n- @router.get(\"/requests\", summary=\"Page the costs of the requests.\") async def page(costs: Annotated[CostService, Depends(get_cost_service)], logger: Annotated[Logger, Depends(get_logger)], page: Annotated[int, Query(ge=RequestCostsPage.PAGE_MIN, description=\"The page, from the first.\")] = 1, size: Annotated[int, Query(ge=RequestCostsPage.SIZE_MIN, le=RequestCostsPage.SIZE_MAX, description=\"How many requests a page holds.\")] = 50) -> Dict[str, JsonValue]\n- @router.get(\"/requests/{request_id}\", summary=\"Give the costs of one request.\") async def request_costs(request_id: Annotated[int, Path(ge=RequestCosts.REQUEST_MIN, description=\"The request number.\")], costs: <as above>, logger: <as above>) -> Dict[str, JsonValue]\nerp_devops.api.v1.agent.devops_agent (moved from api/v1/devops_agent/devops_agent.py and unchanged but for its tags):\n- router = APIRouter(prefix=\"/v1\")\n- record_run, list_runs, authorise_read and get_run are decorated with tags=[\"agent-runs\"]; change_right and list_rights with tags=[\"agent-rights\"]. Signatures are unchanged.\nerp_devops.api.v1.agent.quality (replaces QualityRouter):\n- router = APIRouter(prefix=\"/v1/quality\", tags=[\"quality\"], dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER,)))])\n- @router.get(\"\", summary=\"Give the quality of the agents' work.\") async def report(period_from: Annotated[datetime, Query(alias=\"from\", description=\"The start of the period, included.\")], period_to: Annotated[datetime, Query(alias=\"to\", description=\"The end of the period, excluded.\")], quality: Annotated[QualityService, Depends(get_quality_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Dict[str, JsonValue]\n  - A date without a time zone is read as UTC.\n  - Answers {\"from\", \"to\", \"figures\", \"kinds\", \"enough\", \"message\"}.\nAfter AppFactory is rewired, the old modules erp_devops.api.v1.budget.budget, cost.cost, quality.quality and devops_agent.devops_agent are deleted. AppFactory stores budget_service, cost_service, quality_service and devops_agent_service on app.state.\nTest helper modules after the move (names unchanged):\n- tests.api.v1.spend.cost.helpers: ROLE_HEADER, FEATURE_WORKFLOW, BUG_WORKFLOW, TURN_LIMIT, PROBLEM_KEYS, as_role, build_client(folder: str, budgets: Optional[BudgetsConfig] = None, quality: Optional[QualityConfig] = None) -> TestClient (through AppFactory(DevOpsConfig(...)).build()), a_cost_run, money, is_problem.\n- tests.api.v1.agent.devops_agent.helpers: REPOSITORY, OTHER_CUSTOMER, OWN_CUSTOMER, build_client(folder: str) -> TestClient, a_run, a_right_change, a_read_request.",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/devops/tests/api/v1/spend backend/devops/tests/api/v1/agent` collects every file, the only errors being imports of erp_devops.api.v1.spend.budget, spend.cost, agent.quality and agent.devops_agent, not written yet. None of the old files listed is left.",
    "interface": "Shape of every router module (D585):\n- It holds only `router = APIRouter(...)` and the `async def` endpoints it decorates: no class, no helper function, no module constant and no module-level logger.\n- Each endpoint gets its services through `Annotated[<Service>, Depends(get_<x>_service)]` and its logger through `logger: Annotated[Logger, Depends(get_logger)]`, both from erp_devops.api.dependencies. These come after the parameters that have no default and before those that have one.\n- Each endpoint logs at INFO what it did. Its docstring holds a description, a line holding only `\\f`, then Google sections.\n- Each endpoint function keeps the name of the method it replaces, so that its operationId stays.\n- Each path, method, role (RoleGuard dependencies), status code, summary, parameter (name, order, Path/Query/Body constraints and description) and return annotation stays as in the class it replaces. The former private helpers are written inside the endpoints.\nerp_devops.api.dependencies (existing providers kept): def get_logger(request: Request) -> Logger; def get_budget_service(request: Request) -> BudgetService; def get_devops_agent_service(request: Request) -> DevOpsAgentService. New providers: def get_cost_service(request: Request) -> CostService, which returns request.app.state.cost_service; def get_quality_service(request: Request) -> QualityService, which returns request.app.state.quality_service.\nerp_devops.api.v1.spend.budget (replaces BudgetsRouter of api/v1/budget/budget.py):\n- router = APIRouter(prefix=\"/v1\", tags=[\"budgets\"])\n- @router.put(\"/requests/{request_id}/budget\", dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER)))], summary=\"Set the budget of a request.\") async def set_budget(request: Request, request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description=\"The request number.\")], payload: Annotated[Dict[str, JsonValue], Body(description=\"The budget: its amount in euros.\")], budgets: Annotated[BudgetService, Depends(get_budget_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Dict[str, JsonValue]\n  - Raises SERequestBudgetInvalidAmountEur (answered 422) when the body is not exactly {\"amount_eur\": <str or int, not bool>} or the amount is no number.\n  - The role is ActorRole(request.headers[RoleGuard.HEADER]).\n  - Answers the saved budget with \"request\" renamed \"request_id\".\n- @router.get(\"/requests/{request_id}/budget\", dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER, RoleGuard.OWNER)))], summary=\"Give where a request stands against its budget.\") async def budget(request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description=\"The request number.\")], budgets: Annotated[BudgetService, Depends(get_budget_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Dict[str, JsonValue]\n- @router.get(\"/requests/{request_id}/run-admission\", same readers, summary=\"Decide whether the next run of a request may start.\") async def run_admission(request_id: <as above>, kind: Annotated[str, Query(pattern=r\"^[A-Za-z0-9][A-Za-z0-9._-]*$\", description=\"The kind of work the run would do.\")], budgets: <as above>, logger: <as above>) -> Dict[str, JsonValue]\n  - Answers {\"request_id\", \"kind\", \"decision\", \"turn_limit\", \"status\"}.\n- @router.get(\"/budget-notices\", same readers, summary=\"Page the notices to the maintainers, newest first.\") async def notices(budgets: <as above>, logger: <as above>, page: Annotated[int, Query(ge=1, description=\"The page, from the first.\")] = 1, size: Annotated[int, Query(ge=1, le=200, description=\"How many notices a page holds.\")] = 50) -> Dict[str, JsonValue]\n  - Answers {\"items\", \"page\", \"size\", \"total\"}.\nerp_devops.api.v1.spend.cost (replaces CostsRouter):\n- router = APIRouter(prefix=\"/v1/costs\", tags=[\"costs\"], dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER, RoleGuard.OWNER)))])\n- @router.get(\"/requests\", summary=\"Page the costs of the requests.\") async def page(costs: Annotated[CostService, Depends(get_cost_service)], logger: Annotated[Logger, Depends(get_logger)], page: Annotated[int, Query(ge=RequestCostsPage.PAGE_MIN, description=\"The page, from the first.\")] = 1, size: Annotated[int, Query(ge=RequestCostsPage.SIZE_MIN, le=RequestCostsPage.SIZE_MAX, description=\"How many requests a page holds.\")] = 50) -> Dict[str, JsonValue]\n- @router.get(\"/requests/{request_id}\", summary=\"Give the costs of one request.\") async def request_costs(request_id: Annotated[int, Path(ge=RequestCosts.REQUEST_MIN, description=\"The request number.\")], costs: <as above>, logger: <as above>) -> Dict[str, JsonValue]\nerp_devops.api.v1.agent.devops_agent (moved from api/v1/devops_agent/devops_agent.py and unchanged but for its tags):\n- router = APIRouter(prefix=\"/v1\")\n- record_run, list_runs, authorise_read and get_run are decorated with tags=[\"agent-runs\"]; change_right and list_rights with tags=[\"agent-rights\"]. Signatures are unchanged.\nerp_devops.api.v1.agent.quality (replaces QualityRouter):\n- router = APIRouter(prefix=\"/v1/quality\", tags=[\"quality\"], dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER,)))])\n- @router.get(\"\", summary=\"Give the quality of the agents' work.\") async def report(period_from: Annotated[datetime, Query(alias=\"from\", description=\"The start of the period, included.\")], period_to: Annotated[datetime, Query(alias=\"to\", description=\"The end of the period, excluded.\")], quality: Annotated[QualityService, Depends(get_quality_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Dict[str, JsonValue]\n  - A date without a time zone is read as UTC.\n  - Answers {\"from\", \"to\", \"figures\", \"kinds\", \"enough\", \"message\"}.\nAfter AppFactory is rewired, the old modules erp_devops.api.v1.budget.budget, cost.cost, quality.quality and devops_agent.devops_agent are deleted. AppFactory stores budget_service, cost_service, quality_service and devops_agent_service on app.state.\nTest helper modules after the move (names unchanged):\n- tests.api.v1.spend.cost.helpers: ROLE_HEADER, FEATURE_WORKFLOW, BUG_WORKFLOW, TURN_LIMIT, PROBLEM_KEYS, as_role, build_client(folder: str, budgets: Optional[BudgetsConfig] = None, quality: Optional[QualityConfig] = None) -> TestClient (through AppFactory(DevOpsConfig(...)).build()), a_cost_run, money, is_problem.\n- tests.api.v1.agent.devops_agent.helpers: REPOSITORY, OTHER_CUSTOMER, OWN_CUSTOMER, build_client(folder: str) -> TestClient, a_run, a_right_change, a_read_request.",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "devops api tests: github (vulnerability cases, user features, user tickets) in the mirrored tree",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/api/v1/vulnerability_case/vulnerability_case/conftest.py",
      "backend/devops/tests/api/v1/vulnerability_case/vulnerability_case/helpers.py",
      "backend/devops/tests/api/v1/vulnerability_case/vulnerability_case/test_actions.py",
      "backend/devops/tests/api/v1/vulnerability_case/vulnerability_case/test_create.py",
      "backend/devops/tests/api/v1/vulnerability_case/vulnerability_case/test_rights.py",
      "backend/devops/tests/api/v1/vulnerability_case/vulnerability_case/test_reads.py",
      "backend/devops/tests/api/v1/user_feature/test_user_features.py",
      "backend/devops/tests/api/v1/user_ticket/test_user_tickets_lists.py",
      "backend/devops/tests/api/v1/user_ticket/test_user_tickets_reads.py",
      "backend/devops/tests/api/v1/github/vulnerability_case/conftest.py",
      "backend/devops/tests/api/v1/github/vulnerability_case/helpers.py",
      "backend/devops/tests/api/v1/github/vulnerability_case/test_actions.py",
      "backend/devops/tests/api/v1/github/vulnerability_case/test_create.py",
      "backend/devops/tests/api/v1/github/vulnerability_case/test_rights.py",
      "backend/devops/tests/api/v1/github/vulnerability_case/test_reads.py",
      "backend/devops/tests/api/v1/github/user/test_feature.py",
      "backend/devops/tests/api/v1/github/user/ticket/ticket/test_lists.py",
      "backend/devops/tests/api/v1/github/user/ticket/ticket/test_reads.py"
    ],
    "brief": "Move the api tests of the github domain of backend/devops into the tree that mirrors service/github/, and adapt them to the standard FastAPI routers. This applies [D585](docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md) and rules 1 and 3 of [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md).\n\nMoves (create the new file, delete the old one):\n- tests/api/v1/vulnerability_case/vulnerability_case/*.py become tests/api/v1/github/vulnerability_case/*.py, with the same names.\n- tests/api/v1/user_feature/test_user_features.py becomes tests/api/v1/github/user/test_feature.py.\n- tests/api/v1/user_ticket/test_user_tickets_lists.py and test_user_tickets_reads.py become tests/api/v1/github/user/ticket/ticket/test_lists.py and test_reads.py.\n\nThe new names avoid repeating a folder prefix (D582). After the moves:\n- Update imports to the helper path pinned below. Fix __file__-relative paths, such as ERROR_CODES in conftest.py.\n- conftest.py builds `app = FastAPI()`, registers RunProblemHandler(ERROR_CODES), sets app.state.vulnerability_case_service = build_service(tmp_path, advisories, moment), and includes the module-level `router` of erp_devops.api.v1.github.vulnerability_case.\n- test_reads.py and test_rights.py no longer read VulnerabilityCaseRouter.PREFIX, HANDLERS or READERS:\n  - assert router.prefix == \"/v1/vulnerability-cases\" and router.tags == [\"vulnerability-cases\"];\n  - the OpenAPI tags of every route become {\"vulnerability-cases\"};\n  - the roles are proven by behaviour: the maintainer changes, the hosting engineer only reads, and OUTSIDERS get 403 on CHANGES and READS.\n- The user feature and ticket tests import their routers from erp_devops.api.v1.github.user.feature and erp_devops.api.v1.github.user.ticket.ticket, if they import them at all. Assert their routers' tags user-features and user-tickets.\n- Keep every other test. Paths, status codes and bodies are unchanged.\n\ntests/api/test_lifespan_run.py imports these helpers at the pinned path. Style: AGENT.md, Tests. Report, do not work around, the imports of the new modules not written yet.\n\nInterface (the tests and the code meet on it): Shape of every router module (D585):\n- It holds only `router = APIRouter(...)` and the `async def` endpoints it decorates: no class, no helper function, no module constant and no module-level logger.\n- Each endpoint gets its services through `Annotated[<Service>, Depends(get_<x>_service)]` and its logger through `logger: Annotated[Logger, Depends(get_logger)]`, both from erp_devops.api.dependencies. These come after the parameters that have no default and before those that have one.\n- Each endpoint logs at INFO what it did. Its docstring holds a description, a line holding only `\\f`, then Google sections.\n- Each endpoint function keeps the name of the method it replaces, so that its operationId stays.\n- Each path, method, role (RoleGuard dependencies), status code, summary, parameter (name, order, Path/Query/Body constraints and description) and return annotation stays as in the class it replaces. The former private helpers are written inside the endpoints.\nerp_devops.api.dependencies, new provider: def get_vulnerability_case_service(request: Request) -> VulnerabilityCaseService, which returns request.app.state.vulnerability_case_service. Existing providers kept: get_logger, get_user_feature_service and get_user_ticket_service.\nerp_devops.api.v1.github.vulnerability_case (replaces VulnerabilityCaseRouter):\n- router = APIRouter(prefix=\"/v1/vulnerability-cases\", tags=[\"vulnerability-cases\"])\n- HANDLE means dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER,)))]; READ means dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER)))].\n- S stands for service: Annotated[VulnerabilityCaseService, Depends(get_vulnerability_case_service)]; L stands for logger: Annotated[Logger, Depends(get_logger)].\n- @router.post(\"\", status_code=201, HANDLE, summary=\"Report one vulnerability case.\") async def create_case(request: Request, payload: Annotated[Dict[str, JsonValue], Body(description=\"The case to report.\")], S, L) -> Dict[str, JsonValue]\n- @router.get(\"\", READ, summary=\"Page the vulnerability cases.\") async def list_cases(S, L, view: Optional[str] = None, state: Optional[str] = None, severity: Optional[str] = None, exploited: Optional[str] = None, advisory: Optional[str] = None, cursor: Optional[str] = None, limit: int = 50) -> Dict[str, JsonValue]\n- @router.get(\"/{advisory}\", READ, summary=\"Give one vulnerability case.\") async def case(advisory: str, S, L) -> Dict[str, JsonValue]\n- @router.get(\"/{advisory}/history\", READ, summary=\"Give every version of one vulnerability case.\") async def history(advisory: str, S, L) -> List[Dict[str, JsonValue]]\n- @router.patch(\"/{advisory}\", HANDLE, summary=\"Change the severity or the exploitation of one case.\") async def change(request: Request, advisory: str, payload: Annotated[Dict[str, JsonValue], Body(description=\"The severity and the exploitation.\")], S, L) -> Dict[str, JsonValue]\n- @router.post(\"/{advisory}/confirmation\", HANDLE, summary=\"Confirm one reported case.\") async def confirm(request: Request, advisory: str, payload: Annotated[Dict[str, JsonValue], Body(description=\"The severity and the exploitation.\")], S, L) -> Dict[str, JsonValue]\n- @router.post(\"/{advisory}/closure\", HANDLE, summary=\"Close one reported case.\") async def close(request: Request, advisory: str, S, L) -> Dict[str, JsonValue]\n- @router.post(\"/{advisory}/reports/{deadline}\", HANDLE, summary=\"Record one report of the CRA as sent.\") async def send_report(request: Request, advisory: str, deadline: str, S, L) -> Dict[str, JsonValue]\n- @router.post(\"/{advisory}/fix\", HANDLE, summary=\"Record the fix of one confirmed case.\") async def record_fix(request: Request, advisory: str, payload: Annotated[Dict[str, JsonValue], Body(description=\"The release, its time and the failing test.\")], S, L) -> Dict[str, JsonValue]\n- @router.post(\"/{advisory}/disclosure\", HANDLE, summary=\"Disclose one fixed case and publish its advisory.\") async def disclose(request: Request, advisory: str, S, L) -> Dict[str, JsonValue]\n- Behaviour kept:\n  - the author is request.headers.get(RoleGuard.HEADER, \"\");\n  - a body holding \"changed_by\" raises SEVulnerabilityCaseCreationInvalidChangedBy, SEVulnerabilityCaseChangeInvalidChangedBy or SEVulnerabilityCaseFixInvalidChangedBy (422);\n  - a Pydantic ValidationError is re-raised as RequestValidationError(error.errors(include_input=False, include_context=False));\n  - an unknown deadline raises RequestValidationError on loc (\"path\", \"deadline\");\n  - an advisory with no case raises SEVulnerabilityCaseNotFoundError (404).\nerp_devops.api.v1.github.user.feature (moved from api/v1/user_feature/user_feature.py): router = APIRouter(prefix=\"/v1/intake/user-features\", tags=[\"user-features\"]); list_user_features is unchanged.\nerp_devops.api.v1.github.user.ticket.ticket (moved from api/v1/user_ticket/user_ticket.py): router = APIRouter(prefix=\"/v1/intake/user-tickets\", tags=[\"user-tickets\"]); list_user_tickets, get_draft and get_user_ticket are unchanged.\nAfter AppFactory is rewired, the old modules api/v1/vulnerability_case/, user_feature/ and user_ticket/ are deleted. AppFactory stores vulnerability_case_service on app.state.\nTest helper module after the move (names unchanged): tests.api.v1.github.vulnerability_case.helpers: NOW, ROLE_HEADER, MAINTAINER, ADVISORY, OTHER_ADVISORY, UNKNOWN_ADVISORY, BASE, FAILING_TEST, PROBLEM_KEYS, RecordingAdvisories, as_role, when, build_service, is_problem, create_case, confirm_case, fix_body, fix_case, CHANGES, READS, OUTSIDERS.",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/devops/tests/api/v1/github` collects every file, the only errors being imports of erp_devops.api.v1.github.vulnerability_case, github.user.feature and github.user.ticket.ticket, not written yet. None of the old files listed is left.",
    "interface": "Shape of every router module (D585):\n- It holds only `router = APIRouter(...)` and the `async def` endpoints it decorates: no class, no helper function, no module constant and no module-level logger.\n- Each endpoint gets its services through `Annotated[<Service>, Depends(get_<x>_service)]` and its logger through `logger: Annotated[Logger, Depends(get_logger)]`, both from erp_devops.api.dependencies. These come after the parameters that have no default and before those that have one.\n- Each endpoint logs at INFO what it did. Its docstring holds a description, a line holding only `\\f`, then Google sections.\n- Each endpoint function keeps the name of the method it replaces, so that its operationId stays.\n- Each path, method, role (RoleGuard dependencies), status code, summary, parameter (name, order, Path/Query/Body constraints and description) and return annotation stays as in the class it replaces. The former private helpers are written inside the endpoints.\nerp_devops.api.dependencies, new provider: def get_vulnerability_case_service(request: Request) -> VulnerabilityCaseService, which returns request.app.state.vulnerability_case_service. Existing providers kept: get_logger, get_user_feature_service and get_user_ticket_service.\nerp_devops.api.v1.github.vulnerability_case (replaces VulnerabilityCaseRouter):\n- router = APIRouter(prefix=\"/v1/vulnerability-cases\", tags=[\"vulnerability-cases\"])\n- HANDLE means dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER,)))]; READ means dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER)))].\n- S stands for service: Annotated[VulnerabilityCaseService, Depends(get_vulnerability_case_service)]; L stands for logger: Annotated[Logger, Depends(get_logger)].\n- @router.post(\"\", status_code=201, HANDLE, summary=\"Report one vulnerability case.\") async def create_case(request: Request, payload: Annotated[Dict[str, JsonValue], Body(description=\"The case to report.\")], S, L) -> Dict[str, JsonValue]\n- @router.get(\"\", READ, summary=\"Page the vulnerability cases.\") async def list_cases(S, L, view: Optional[str] = None, state: Optional[str] = None, severity: Optional[str] = None, exploited: Optional[str] = None, advisory: Optional[str] = None, cursor: Optional[str] = None, limit: int = 50) -> Dict[str, JsonValue]\n- @router.get(\"/{advisory}\", READ, summary=\"Give one vulnerability case.\") async def case(advisory: str, S, L) -> Dict[str, JsonValue]\n- @router.get(\"/{advisory}/history\", READ, summary=\"Give every version of one vulnerability case.\") async def history(advisory: str, S, L) -> List[Dict[str, JsonValue]]\n- @router.patch(\"/{advisory}\", HANDLE, summary=\"Change the severity or the exploitation of one case.\") async def change(request: Request, advisory: str, payload: Annotated[Dict[str, JsonValue], Body(description=\"The severity and the exploitation.\")], S, L) -> Dict[str, JsonValue]\n- @router.post(\"/{advisory}/confirmation\", HANDLE, summary=\"Confirm one reported case.\") async def confirm(request: Request, advisory: str, payload: Annotated[Dict[str, JsonValue], Body(description=\"The severity and the exploitation.\")], S, L) -> Dict[str, JsonValue]\n- @router.post(\"/{advisory}/closure\", HANDLE, summary=\"Close one reported case.\") async def close(request: Request, advisory: str, S, L) -> Dict[str, JsonValue]\n- @router.post(\"/{advisory}/reports/{deadline}\", HANDLE, summary=\"Record one report of the CRA as sent.\") async def send_report(request: Request, advisory: str, deadline: str, S, L) -> Dict[str, JsonValue]\n- @router.post(\"/{advisory}/fix\", HANDLE, summary=\"Record the fix of one confirmed case.\") async def record_fix(request: Request, advisory: str, payload: Annotated[Dict[str, JsonValue], Body(description=\"The release, its time and the failing test.\")], S, L) -> Dict[str, JsonValue]\n- @router.post(\"/{advisory}/disclosure\", HANDLE, summary=\"Disclose one fixed case and publish its advisory.\") async def disclose(request: Request, advisory: str, S, L) -> Dict[str, JsonValue]\n- Behaviour kept:\n  - the author is request.headers.get(RoleGuard.HEADER, \"\");\n  - a body holding \"changed_by\" raises SEVulnerabilityCaseCreationInvalidChangedBy, SEVulnerabilityCaseChangeInvalidChangedBy or SEVulnerabilityCaseFixInvalidChangedBy (422);\n  - a Pydantic ValidationError is re-raised as RequestValidationError(error.errors(include_input=False, include_context=False));\n  - an unknown deadline raises RequestValidationError on loc (\"path\", \"deadline\");\n  - an advisory with no case raises SEVulnerabilityCaseNotFoundError (404).\nerp_devops.api.v1.github.user.feature (moved from api/v1/user_feature/user_feature.py): router = APIRouter(prefix=\"/v1/intake/user-features\", tags=[\"user-features\"]); list_user_features is unchanged.\nerp_devops.api.v1.github.user.ticket.ticket (moved from api/v1/user_ticket/user_ticket.py): router = APIRouter(prefix=\"/v1/intake/user-tickets\", tags=[\"user-tickets\"]); list_user_tickets, get_draft and get_user_ticket are unchanged.\nAfter AppFactory is rewired, the old modules api/v1/vulnerability_case/, user_feature/ and user_ticket/ are deleted. AppFactory stores vulnerability_case_service on app.state.\nTest helper module after the move (names unchanged): tests.api.v1.github.vulnerability_case.helpers: NOW, ROLE_HEADER, MAINTAINER, ADVISORY, OTHER_ADVISORY, UNKNOWN_ADVISORY, BASE, FAILING_TEST, PROBLEM_KEYS, RecordingAdvisories, as_role, when, build_service, is_problem, create_case, confirm_case, fix_body, fix_case, CHANGES, READS, OUTSIDERS.",
    "wave": 1
  },
  {
    "id": "K06",
    "title": "devops api tests: platform (audit, health) in the mirrored tree, and copy on the module router",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/api/v1/audit/conftest.py",
      "backend/devops/tests/api/v1/audit/test_audit.py",
      "backend/devops/tests/api/v1/health/test_health.py",
      "backend/devops/tests/api/v1/platform/audit/conftest.py",
      "backend/devops/tests/api/v1/platform/audit/test_audit.py",
      "backend/devops/tests/api/v1/platform/test_health.py",
      "backend/devops/tests/api/v1/copy/conftest.py",
      "backend/devops/tests/api/v1/copy/test_copy.py",
      "backend/devops/tests/api/v1/copy/test_wiring.py"
    ],
    "brief": "Move the api tests of the audit and health routers of backend/devops into the tree that mirrors service/platform/, and adapt the copy tests to the standard FastAPI router. This applies [D585](docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md) and rules 1 and 3 of [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md).\n\nAudit and health:\n- Move tests/api/v1/audit/{conftest,test_audit}.py to tests/api/v1/platform/audit/, and tests/api/v1/health/test_health.py to tests/api/v1/platform/test_health.py. Delete the old files.\n- Update the imports to tests.api.v1.agent.devops_agent.helpers and to erp_devops.api.v1.platform.health and erp_devops.api.v1.platform.audit.\n- The health router's tags become [\"health\"]. Add an assertion that the audit router's tags are [\"audit\"].\n\nCopy (files in place):\n- conftest.py's client builds `app = FastAPI()`, registers RunProblemHandler(ERROR_CODES), sets app.state.copy_service = copy_service, and includes the module-level `router` of erp_devops.api.v1.copy.copy.\n- test_copy.py no longer builds CopiesRouter: it asserts router.prefix == \"/v1/copies\" and router.tags == [\"copies\"].\n- test_wiring.py keeps building through AppFactory. Add that the OpenAPI operations of /v1/copies carry the one tag copies.\n- Keep every other test: paths, status codes and bodies are unchanged.\n\nStyle: AGENT.md, Tests. Report, do not work around, imports of modules not written yet.\n\nInterface (the tests and the code meet on it): Shape of every router module (D585):\n- It holds only `router = APIRouter(...)` and the `async def` endpoints it decorates: no class, no helper function, no module constant and no module-level logger.\n- Each endpoint gets its services through `Annotated[<Service>, Depends(get_<x>_service)]` and its logger through `logger: Annotated[Logger, Depends(get_logger)]`, both from erp_devops.api.dependencies. These come after the parameters that have no default and before those that have one.\n- Each endpoint logs at INFO what it did. Its docstring holds a description, a line holding only `\\f`, then Google sections.\n- Each endpoint function keeps the name of the method it replaces, so that its operationId stays.\n- Each path, method, role (RoleGuard dependencies), status code, summary, parameter (name, order, Path/Query/Body constraints and description) and return annotation stays as in the class it replaces. The former private helpers are written inside the endpoints.\nerp_devops.api.dependencies, new provider: def get_copy_service(request: Request) -> CopyService, which returns request.app.state.copy_service. Existing providers kept: get_logger, get_audit_service and get_health_service.\nerp_devops.api.v1.platform.audit (moved from api/v1/audit/audit.py): router = APIRouter(prefix=\"/v1/audit\", tags=[\"audit\"]); async def list_audit(...) is unchanged.\nerp_devops.api.v1.platform.health (moved from api/v1/health/health.py): router = APIRouter(prefix=\"/v1/health\", tags=[\"health\"]); async def health(...) is unchanged.\nerp_devops.api.v1.copy.copy (replaces CopiesRouter, same file):\n- router = APIRouter(prefix=\"/v1/copies\", tags=[\"copies\"])\n- @router.post(\"\", summary=\"Refresh the masked copy of a run.\") async def refresh(payload: Annotated[Dict[str, JsonValue], Body(description=\"The company and run to copy.\")], copies: Annotated[CopyService, Depends(get_copy_service)], logger: Annotated[Logger, Depends(get_logger)]) -> JSONResponse\n  - The body is validated with RefreshRequest.\n  - Raises SECopyNotFoundError (404) when the cause of SECopyRefreshFailedError is named SECompanySourceNotFoundError.\n  - Re-raises SECopyRefreshFailedError (502) otherwise, and also raises it when the job saved no copy.\n  - Answers the CopySummary with 200.\n- @router.get(\"/{run_id}\", summary=\"Give the state of a copy.\") async def status(run_id: str, copies: <as above>, logger: <as above>) -> JSONResponse\n- @router.get(\"/{run_id}/mcp-config\", summary=\"Give the MCP configuration of a copy.\") async def mcp_config(run_id: str, request: Request, copies: <as above>, logger: <as above>) -> JSONResponse\n  - Raises SECopyReadRefusedError (409) when the copy is not ready.\n  - Answers McpConfig(mcpServers={\"simpleerp-copy\": McpServerEntry(type=McpServerEntry.TYPE_HTTP, url=f\"{request.base_url}mcp/\", headers={\"X-SimpleERP-Run\": run_id})}) dumped by alias.\n- The module does not import the name `status` from fastapi, since the endpoint holds that name. JSONResponse answers 200 by default.\nAfter AppFactory is rewired, the old modules api/v1/audit/ and api/v1/health/ are deleted. AppFactory stores copy_service on app.state.\nTest helper module used: tests.api.v1.agent.devops_agent.helpers (REPOSITORY, OTHER_CUSTOMER, OWN_CUSTOMER, build_client(folder: str) -> TestClient, a_run, a_right_change, a_read_request).",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/devops/tests/api/v1/platform backend/devops/tests/api/v1/copy` collects every file, the only errors being imports of erp_devops.api.v1.platform.audit, erp_devops.api.v1.platform.health, the module-level router of erp_devops.api.v1.copy.copy, and tests.api.v1.agent.devops_agent.helpers, not written yet. The old audit and health test files are gone.",
    "interface": "Shape of every router module (D585):\n- It holds only `router = APIRouter(...)` and the `async def` endpoints it decorates: no class, no helper function, no module constant and no module-level logger.\n- Each endpoint gets its services through `Annotated[<Service>, Depends(get_<x>_service)]` and its logger through `logger: Annotated[Logger, Depends(get_logger)]`, both from erp_devops.api.dependencies. These come after the parameters that have no default and before those that have one.\n- Each endpoint logs at INFO what it did. Its docstring holds a description, a line holding only `\\f`, then Google sections.\n- Each endpoint function keeps the name of the method it replaces, so that its operationId stays.\n- Each path, method, role (RoleGuard dependencies), status code, summary, parameter (name, order, Path/Query/Body constraints and description) and return annotation stays as in the class it replaces. The former private helpers are written inside the endpoints.\nerp_devops.api.dependencies, new provider: def get_copy_service(request: Request) -> CopyService, which returns request.app.state.copy_service. Existing providers kept: get_logger, get_audit_service and get_health_service.\nerp_devops.api.v1.platform.audit (moved from api/v1/audit/audit.py): router = APIRouter(prefix=\"/v1/audit\", tags=[\"audit\"]); async def list_audit(...) is unchanged.\nerp_devops.api.v1.platform.health (moved from api/v1/health/health.py): router = APIRouter(prefix=\"/v1/health\", tags=[\"health\"]); async def health(...) is unchanged.\nerp_devops.api.v1.copy.copy (replaces CopiesRouter, same file):\n- router = APIRouter(prefix=\"/v1/copies\", tags=[\"copies\"])\n- @router.post(\"\", summary=\"Refresh the masked copy of a run.\") async def refresh(payload: Annotated[Dict[str, JsonValue], Body(description=\"The company and run to copy.\")], copies: Annotated[CopyService, Depends(get_copy_service)], logger: Annotated[Logger, Depends(get_logger)]) -> JSONResponse\n  - The body is validated with RefreshRequest.\n  - Raises SECopyNotFoundError (404) when the cause of SECopyRefreshFailedError is named SECompanySourceNotFoundError.\n  - Re-raises SECopyRefreshFailedError (502) otherwise, and also raises it when the job saved no copy.\n  - Answers the CopySummary with 200.\n- @router.get(\"/{run_id}\", summary=\"Give the state of a copy.\") async def status(run_id: str, copies: <as above>, logger: <as above>) -> JSONResponse\n- @router.get(\"/{run_id}/mcp-config\", summary=\"Give the MCP configuration of a copy.\") async def mcp_config(run_id: str, request: Request, copies: <as above>, logger: <as above>) -> JSONResponse\n  - Raises SECopyReadRefusedError (409) when the copy is not ready.\n  - Answers McpConfig(mcpServers={\"simpleerp-copy\": McpServerEntry(type=McpServerEntry.TYPE_HTTP, url=f\"{request.base_url}mcp/\", headers={\"X-SimpleERP-Run\": run_id})}) dumped by alias.\n- The module does not import the name `status` from fastapi, since the endpoint holds that name. JSONResponse answers 200 by default.\nAfter AppFactory is rewired, the old modules api/v1/audit/ and api/v1/health/ are deleted. AppFactory stores copy_service on app.state.\nTest helper module used: tests.api.v1.agent.devops_agent.helpers (REPOSITORY, OTHER_CUSTOMER, OWN_CUSTOMER, build_client(folder: str) -> TestClient, a_run, a_right_change, a_read_request).",
    "wave": 1
  },
  {
    "id": "K07",
    "title": "devops api tests: AppFactory state, kebab-case TAGS and the new Depends providers",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/api/test_app.py",
      "backend/devops/tests/api/test_dependencies.py",
      "backend/devops/tests/api/test_lifespan_run.py"
    ],
    "brief": "Adapt the top-level api tests of backend/devops to [D585](docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md) (the services come through Depends providers reading app.state, and AppFactory builds no router class) and to [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md) (kebab-case tags, routers at the path of their service). The providers follow [the service and repository layers](docs/technical/architecture/service-and-repository-layers.md).\n\ntest_dependencies.py:\n- Add get_copy_service, get_cost_service, get_quality_service and get_vulnerability_case_service, each proven on a bare `FastAPI()` whose state holds a sentinel service object under the pinned name, so these tests pass as soon as the providers exist.\n- Add one parametrized test that AppFactory(DevOpsConfig()).build() stores those four names.\n\ntest_app.py:\n- Import a_run from tests.api.v1.agent.devops_agent.helpers.\n- test_the_services_are_built_once_and_stored_on_the_state also lists copy_service, cost_service, quality_service and vulnerability_case_service.\n- The tag test reads 'vulnerability-cases'. Add a test that the names of the OpenAPI tags are exactly the 14 pinned, in order, with their descriptions unchanged, and that every operation carries one tag among them.\n- Keep the count of 49 endpoint routes.\n\ntest_lifespan_run.py: import RecordingAdvisories and build_service from tests.api.v1.github.vulnerability_case.helpers.\n\nKeep every other test. Style: AGENT.md, Tests.\n\nInterface (the tests and the code meet on it): erp_devops.api.dependencies keeps get_logger, get_company, get_health_service, get_request_service, get_user_ticket_service, get_user_feature_service, get_devops_agent_service, get_audit_service, get_budget_service, get_request_status_service and get_request_vote_service. It gains four module-level providers. Each logs at DEBUG \"Resolved the %s of the application.\" with its state name and returns that attribute of request.app.state:\n- def get_copy_service(request: Request) -> CopyService (app.state.copy_service; CopyService of erp_devops.service.copy.copy)\n- def get_cost_service(request: Request) -> CostService (app.state.cost_service; erp_devops.service.spend.cost)\n- def get_quality_service(request: Request) -> QualityService (app.state.quality_service; erp_devops.service.agent.quality)\n- def get_vulnerability_case_service(request: Request) -> VulnerabilityCaseService (app.state.vulnerability_case_service; erp_devops.service.github.vulnerability_case)\nerp_devops.api.app.AppFactory keeps its signatures: def __init__(self, config: DevOpsConfig, logger: Optional[Logger] = None) -> None; def build(self) -> FastAPI; @classmethod def create(cls) -> FastAPI.\n- build() also stores copy_service, cost_service, quality_service and vulnerability_case_service on app.state, beside logger, health_service, request_service, user_ticket_service, user_feature_service, devops_agent_service, audit_service, budget_service, request_status_service and request_vote_service.\n- It builds no router class. It includes the module-level `router` of api/v1/platform/health.py, request/request.py, github/user/feature.py, github/user/ticket/ticket.py, agent/devops_agent.py, platform/audit.py, copy/copy.py, spend/cost.py, spend/budget.py, agent/quality.py, request/status.py, request/vote.py and github/vulnerability_case.py, in this order.\n- It serves 49 endpoint routes, as today.\n- TAGS: ClassVar[List[Dict[str, str]]] names, in this order, health, intake-requests, user-features, user-tickets, agent-runs, agent-rights, audit, copies, costs, budgets, quality, request-statuses, request-votes and vulnerability-cases. Each keeps its description of today; for example vulnerability-cases is \"The vulnerability cases handled under the CRA (UC-F25-22).\"\n- Every operation of the OpenAPI document carries exactly one of these tags.\nOnce AppFactory is rewired, erp_devops.api.v1.resource and the old packages api/v1/budget, cost, quality, devops_agent, vulnerability_case, user_feature, user_ticket, audit and health are removed.\nTest helper modules used: tests.api.v1.agent.devops_agent.helpers (a_run and the rest, names unchanged); tests.api.v1.github.vulnerability_case.helpers (RecordingAdvisories, build_service, NOW and the rest, names unchanged).",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/devops/tests/api/test_app.py backend/devops/tests/api/test_dependencies.py backend/devops/tests/api/test_lifespan_run.py` collects every test, the only errors being imports of the four new providers and the moved test helpers, which are not written yet.",
    "interface": "erp_devops.api.dependencies keeps get_logger, get_company, get_health_service, get_request_service, get_user_ticket_service, get_user_feature_service, get_devops_agent_service, get_audit_service, get_budget_service, get_request_status_service and get_request_vote_service. It gains four module-level providers. Each logs at DEBUG \"Resolved the %s of the application.\" with its state name and returns that attribute of request.app.state:\n- def get_copy_service(request: Request) -> CopyService (app.state.copy_service; CopyService of erp_devops.service.copy.copy)\n- def get_cost_service(request: Request) -> CostService (app.state.cost_service; erp_devops.service.spend.cost)\n- def get_quality_service(request: Request) -> QualityService (app.state.quality_service; erp_devops.service.agent.quality)\n- def get_vulnerability_case_service(request: Request) -> VulnerabilityCaseService (app.state.vulnerability_case_service; erp_devops.service.github.vulnerability_case)\nerp_devops.api.app.AppFactory keeps its signatures: def __init__(self, config: DevOpsConfig, logger: Optional[Logger] = None) -> None; def build(self) -> FastAPI; @classmethod def create(cls) -> FastAPI.\n- build() also stores copy_service, cost_service, quality_service and vulnerability_case_service on app.state, beside logger, health_service, request_service, user_ticket_service, user_feature_service, devops_agent_service, audit_service, budget_service, request_status_service and request_vote_service.\n- It builds no router class. It includes the module-level `router` of api/v1/platform/health.py, request/request.py, github/user/feature.py, github/user/ticket/ticket.py, agent/devops_agent.py, platform/audit.py, copy/copy.py, spend/cost.py, spend/budget.py, agent/quality.py, request/status.py, request/vote.py and github/vulnerability_case.py, in this order.\n- It serves 49 endpoint routes, as today.\n- TAGS: ClassVar[List[Dict[str, str]]] names, in this order, health, intake-requests, user-features, user-tickets, agent-runs, agent-rights, audit, copies, costs, budgets, quality, request-statuses, request-votes and vulnerability-cases. Each keeps its description of today; for example vulnerability-cases is \"The vulnerability cases handled under the CRA (UC-F25-22).\"\n- Every operation of the OpenAPI document carries exactly one of these tags.\nOnce AppFactory is rewired, erp_devops.api.v1.resource and the old packages api/v1/budget, cost, quality, devops_agent, vulnerability_case, user_feature, user_ticket, audit and health are removed.\nTest helper modules used: tests.api.v1.agent.devops_agent.helpers (a_run and the rest, names unchanged); tests.api.v1.github.vulnerability_case.helpers (RecordingAdvisories, build_service, NOW and the rest, names unchanged).",
    "wave": 1
  },
  {
    "id": "K08",
    "title": "devops service tests: HealthDataGuard under service/platform/utils/",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/service/health_data_guard/utils/test_guard.py",
      "backend/devops/tests/service/platform/utils/test_guard.py",
      "backend/devops/tests/conftest.py",
      "backend/devops/tests/service/copy/copy/test_reads.py",
      "backend/devops/tests/service/factories/test_copy_refresh_job.py",
      "backend/devops/tests/service/jobs/test_copy_refresh_job.py"
    ],
    "brief": "Move the tests of HealthDataGuard with its module, as rule 2 of [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md) states. The module moves from service/health_data_guard/utils/guard.py to service/platform/utils/guard.py, which supersedes the example of [D582](docs/specs/06-decisions/technical/d582-folders-grouped-by-domain.md).\n\nWhat to do:\n- Move backend/devops/tests/service/health_data_guard/utils/test_guard.py to backend/devops/tests/service/platform/utils/test_guard.py and delete the old file. The tests are unchanged but for the import.\n- Change the import of HealthDataGuard to erp_devops.service.platform.utils.guard in tests/conftest.py, tests/service/copy/copy/test_reads.py, tests/service/factories/test_copy_refresh_job.py and tests/service/jobs/test_copy_refresh_job.py.\n- Change nothing else.\n\nStyle: AGENT.md, Tests.\n\nInterface (the tests and the code meet on it): erp_devops.service.platform.utils.guard: class HealthDataGuard, moved unchanged from erp_devops.service.health_data_guard.utils.guard:\n- def __init__(self, health_sectors: List[str], hds_certified_path: bool, logger: Optional[Logger] = None) -> None\n- def allows(self, profile: CompanyProfile) -> bool\nerp_devops.service.platform.utils is a package (__init__.py). The package erp_devops.service.health_data_guard is removed with its utils/ sub-package. Every importer of the guard (service/copy/copy.py, service/factories/copy_refresh_job.py, service/jobs/copy_refresh_job.py) imports it from erp_devops.service.platform.utils.guard.",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/devops/tests/service/platform/utils backend/devops/tests/service/copy backend/devops/tests/service/factories backend/devops/tests/service/jobs` collects every file, the only error being the import of erp_devops.service.platform.utils.guard, which is not written yet. `grep -rn health_data_guard backend/devops/tests` finds nothing.",
    "interface": "erp_devops.service.platform.utils.guard: class HealthDataGuard, moved unchanged from erp_devops.service.health_data_guard.utils.guard:\n- def __init__(self, health_sectors: List[str], hds_certified_path: bool, logger: Optional[Logger] = None) -> None\n- def allows(self, profile: CompanyProfile) -> bool\nerp_devops.service.platform.utils is a package (__init__.py). The package erp_devops.service.health_data_guard is removed with its utils/ sub-package. Every importer of the guard (service/copy/copy.py, service/factories/copy_refresh_job.py, service/jobs/copy_refresh_job.py) imports it from erp_devops.service.platform.utils.guard.",
    "wave": 1
  },
  {
    "id": "K09",
    "title": "platform tests: the health endpoint tagged 'health' in kebab case",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/platform/tests/api/v1/health/test_health.py",
      "backend/platform/tests/api/test_app.py"
    ],
    "brief": "Rule 1 of [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md) covers every service: the platform's one tag becomes `health`. The OpenAPI document changes only in its tags.\n\nWhat to change:\n- backend/platform/tests/api/v1/health/test_health.py: the router's tags are [\"health\"].\n- backend/platform/tests/api/test_app.py: add that AppFactory.TAGS is [{\"name\": \"health\", \"description\": \"Whether the service is alive.\"}], and that every operation of the built application's OpenAPI document carries exactly the tag health.\n- Keep every other test.\n\nStyle: AGENT.md, Tests.\n\nInterface (the tests and the code meet on it): erp_platform.api.v1.health.health: router = APIRouter(prefix=\"/v1/health\", tags=[\"health\"]); its endpoint is unchanged in path, method, summary, operationId and response.\nerp_platform.api.app.AppFactory.TAGS: ClassVar[List[Dict[str, str]]] = [{\"name\": \"health\", \"description\": \"Whether the service is alive.\"}].\nbackend/platform/openapi.json is regenerated with `uv run --package platform python .github/scripts/api/export_openapi.py backend/platform`, and only its tags change. The Bruno collection bruno/platform/ keeps its requests/health/ folder.",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/platform/tests/api` collects every test. The changed assertions fail only on today's 'Health' tag.",
    "interface": "erp_platform.api.v1.health.health: router = APIRouter(prefix=\"/v1/health\", tags=[\"health\"]); its endpoint is unchanged in path, method, summary, operationId and response.\nerp_platform.api.app.AppFactory.TAGS: ClassVar[List[Dict[str, str]]] = [{\"name\": \"health\", \"description\": \"Whether the service is alive.\"}].\nbackend/platform/openapi.json is regenerated with `uv run --package platform python .github/scripts/api/export_openapi.py backend/platform`, and only its tags change. The Bruno collection bruno/platform/ keeps its requests/health/ folder.",
    "wave": 1
  },
  {
    "id": "K10",
    "title": "Move HealthDataGuard to service/platform/utils/guard.py",
    "agent": "implementer",
    "depends_on": [
      "K08",
      "K03"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/platform/utils/__init__.py",
      "backend/devops/src/erp_devops/service/platform/utils/guard.py",
      "backend/devops/src/erp_devops/service/health_data_guard/__init__.py",
      "backend/devops/src/erp_devops/service/health_data_guard/utils/__init__.py",
      "backend/devops/src/erp_devops/service/health_data_guard/utils/guard.py",
      "backend/devops/src/erp_devops/service/copy/copy.py",
      "backend/devops/src/erp_devops/service/factories/copy_refresh_job.py",
      "backend/devops/src/erp_devops/service/jobs/copy_refresh_job.py"
    ],
    "brief": "Apply rule 2 of [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md). Move backend/devops/src/erp_devops/service/health_data_guard/utils/guard.py, unchanged, to backend/devops/src/erp_devops/service/platform/utils/guard.py, with an __init__.py like the one of the old utils/ package. Then delete the old guard.py, utils/__init__.py and health_data_guard/__init__.py, so that service/health_data_guard/ is gone.\n\nChange the import in service/copy/copy.py, service/factories/copy_refresh_job.py and service/jobs/copy_refresh_job.py. jobs/copy_refresh_job.py has an `# isort : skip` comment: keep the import under the First-party comment, as AGENT.md 'Imports' requires.\n\nservice/platform/ holds 4 Python files; utils/ is a sub-folder, so the folder limit holds. Follow AGENT.md and [D582](docs/specs/06-decisions/technical/d582-folders-grouped-by-domain.md) as refined by D586.\n\nThe tests are written first in backend/devops/tests/service/platform/utils/test_guard.py and tests/conventions/layouts/test_domain_layout.py. Do not edit them. If one blocks you, report it in blocked_by (TKT-19).\n\nInterface (the tests and the code meet on it): erp_devops.service.platform.utils.guard: class HealthDataGuard, moved unchanged from erp_devops.service.health_data_guard.utils.guard:\n- def __init__(self, health_sectors: List[str], hds_certified_path: bool, logger: Optional[Logger] = None) -> None\n- def allows(self, profile: CompanyProfile) -> bool\nerp_devops.service.platform.utils is a package (__init__.py). The package erp_devops.service.health_data_guard is removed with its utils/ sub-package. Every importer of the guard (service/copy/copy.py, service/factories/copy_refresh_job.py, service/jobs/copy_refresh_job.py) imports it from erp_devops.service.platform.utils.guard.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service -n 2` passes. `uv run pytest tests/conventions/layouts/test_domain_layout.py -n 2` passes. `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` pass. `grep -rn health_data_guard backend/devops/src` finds nothing.",
    "interface": "erp_devops.service.platform.utils.guard: class HealthDataGuard, moved unchanged from erp_devops.service.health_data_guard.utils.guard:\n- def __init__(self, health_sectors: List[str], hds_certified_path: bool, logger: Optional[Logger] = None) -> None\n- def allows(self, profile: CompanyProfile) -> bool\nerp_devops.service.platform.utils is a package (__init__.py). The package erp_devops.service.health_data_guard is removed with its utils/ sub-package. Every importer of the guard (service/copy/copy.py, service/factories/copy_refresh_job.py, service/jobs/copy_refresh_job.py) imports it from erp_devops.service.platform.utils.guard.",
    "wave": 2
  },
  {
    "id": "K11",
    "title": "Four Depends providers in api/dependencies.py for the copy, cost, quality and vulnerability-case services",
    "agent": "implementer",
    "depends_on": [
      "K07"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/dependencies.py"
    ],
    "brief": "Add four module-level providers to backend/devops/src/erp_devops/api/dependencies.py, so that the routers converted by [D585](docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md) reach their services through Depends. Write each exactly like get_budget_service: a Google docstring with Args and Returns, a DEBUG log through get_logger(request), and a read of request.app.state. Import the services under the First-party comment, sorted. See [the service and repository layers](docs/technical/architecture/service-and-repository-layers.md).\n\nChange nothing else. app.py stores these services, in a later task.\n\nThe tests written first are backend/devops/tests/api/test_dependencies.py. Its test of the factory's state passes only once AppFactory is rewired; that one failure is expected. Do not edit the tests.\n\nInterface (the tests and the code meet on it): erp_devops.api.dependencies keeps get_logger, get_company, get_health_service, get_request_service, get_user_ticket_service, get_user_feature_service, get_devops_agent_service, get_audit_service, get_budget_service, get_request_status_service and get_request_vote_service. It gains four module-level providers. Each logs at DEBUG \"Resolved the %s of the application.\" with its state name and returns that attribute of request.app.state:\n- def get_copy_service(request: Request) -> CopyService (app.state.copy_service; CopyService of erp_devops.service.copy.copy)\n- def get_cost_service(request: Request) -> CostService (app.state.cost_service; erp_devops.service.spend.cost)\n- def get_quality_service(request: Request) -> QualityService (app.state.quality_service; erp_devops.service.agent.quality)\n- def get_vulnerability_case_service(request: Request) -> VulnerabilityCaseService (app.state.vulnerability_case_service; erp_devops.service.github.vulnerability_case)\nerp_devops.api.app.AppFactory keeps its signatures: def __init__(self, config: DevOpsConfig, logger: Optional[Logger] = None) -> None; def build(self) -> FastAPI; @classmethod def create(cls) -> FastAPI.\n- build() also stores copy_service, cost_service, quality_service and vulnerability_case_service on app.state, beside logger, health_service, request_service, user_ticket_service, user_feature_service, devops_agent_service, audit_service, budget_service, request_status_service and request_vote_service.\n- It builds no router class. It includes the module-level `router` of api/v1/platform/health.py, request/request.py, github/user/feature.py, github/user/ticket/ticket.py, agent/devops_agent.py, platform/audit.py, copy/copy.py, spend/cost.py, spend/budget.py, agent/quality.py, request/status.py, request/vote.py and github/vulnerability_case.py, in this order.\n- It serves 49 endpoint routes, as today.\n- TAGS: ClassVar[List[Dict[str, str]]] names, in this order, health, intake-requests, user-features, user-tickets, agent-runs, agent-rights, audit, copies, costs, budgets, quality, request-statuses, request-votes and vulnerability-cases. Each keeps its description of today; for example vulnerability-cases is \"The vulnerability cases handled under the CRA (UC-F25-22).\"\n- Every operation of the OpenAPI document carries exactly one of these tags.\nOnce AppFactory is rewired, erp_devops.api.v1.resource and the old packages api/v1/budget, cost, quality, devops_agent, vulnerability_case, user_feature, user_ticket, audit and health are removed.\nTest helper modules used: tests.api.v1.agent.devops_agent.helpers (a_run and the rest, names unchanged); tests.api.v1.github.vulnerability_case.helpers (RecordingAdvisories, build_service, NOW and the rest, names unchanged).",
    "done_when": "The new provider tests of `uv run --package devops pytest backend/devops/tests/api/test_dependencies.py -n 2` pass on a bare FastAPI state; only the factory-state test may fail until AppFactory is rewired. `uv run ruff check backend/devops/src/erp_devops/api/dependencies.py` and `uv run mypy backend/devops/src` pass.",
    "interface": "erp_devops.api.dependencies keeps get_logger, get_company, get_health_service, get_request_service, get_user_ticket_service, get_user_feature_service, get_devops_agent_service, get_audit_service, get_budget_service, get_request_status_service and get_request_vote_service. It gains four module-level providers. Each logs at DEBUG \"Resolved the %s of the application.\" with its state name and returns that attribute of request.app.state:\n- def get_copy_service(request: Request) -> CopyService (app.state.copy_service; CopyService of erp_devops.service.copy.copy)\n- def get_cost_service(request: Request) -> CostService (app.state.cost_service; erp_devops.service.spend.cost)\n- def get_quality_service(request: Request) -> QualityService (app.state.quality_service; erp_devops.service.agent.quality)\n- def get_vulnerability_case_service(request: Request) -> VulnerabilityCaseService (app.state.vulnerability_case_service; erp_devops.service.github.vulnerability_case)\nerp_devops.api.app.AppFactory keeps its signatures: def __init__(self, config: DevOpsConfig, logger: Optional[Logger] = None) -> None; def build(self) -> FastAPI; @classmethod def create(cls) -> FastAPI.\n- build() also stores copy_service, cost_service, quality_service and vulnerability_case_service on app.state, beside logger, health_service, request_service, user_ticket_service, user_feature_service, devops_agent_service, audit_service, budget_service, request_status_service and request_vote_service.\n- It builds no router class. It includes the module-level `router` of api/v1/platform/health.py, request/request.py, github/user/feature.py, github/user/ticket/ticket.py, agent/devops_agent.py, platform/audit.py, copy/copy.py, spend/cost.py, spend/budget.py, agent/quality.py, request/status.py, request/vote.py and github/vulnerability_case.py, in this order.\n- It serves 49 endpoint routes, as today.\n- TAGS: ClassVar[List[Dict[str, str]]] names, in this order, health, intake-requests, user-features, user-tickets, agent-runs, agent-rights, audit, copies, costs, budgets, quality, request-statuses, request-votes and vulnerability-cases. Each keeps its description of today; for example vulnerability-cases is \"The vulnerability cases handled under the CRA (UC-F25-22).\"\n- Every operation of the OpenAPI document carries exactly one of these tags.\nOnce AppFactory is rewired, erp_devops.api.v1.resource and the old packages api/v1/budget, cost, quality, devops_agent, vulnerability_case, user_feature, user_ticket, audit and health are removed.\nTest helper modules used: tests.api.v1.agent.devops_agent.helpers (a_run and the rest, names unchanged); tests.api.v1.github.vulnerability_case.helpers (RecordingAdvisories, build_service, NOW and the rest, names unchanged).",
    "wave": 2
  },
  {
    "id": "K12",
    "title": "Kebab-case tags on the three request routers",
    "agent": "implementer",
    "depends_on": [
      "K02"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/v1/request/request.py",
      "backend/devops/src/erp_devops/api/v1/request/status.py",
      "backend/devops/src/erp_devops/api/v1/request/vote.py"
    ],
    "brief": "Apply rule 1 of [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md) to the three request routers of backend/devops, which already follow [D585](docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md) and stay at their paths:\n- request.py: tags=[\"Intake requests\"] becomes tags=[\"intake-requests\"];\n- status.py: tags=[\"Request statuses\"] becomes [\"request-statuses\"];\n- vote.py: tags=[\"Request votes\"] becomes [\"request-votes\"].\n\nChange only the APIRouter(...) tags; nothing else. AppFactory.TAGS is changed by the application task.\n\nThe test written first is tests/conventions/tags/test_tags.py. It passes on the whole repository only once every router and both AppFactory.TAGS are converted, so check your three modules with the scanner itself.\n\nInterface (the tests and the code meet on it): Test module of the repository's tests/ (no __init__.py; it reads a tree with ast and never imports it; offenders are returned sorted):\n- tests/conventions/tags/tag_scanner.py: class TagScanner\n  - KEBAB_CASE: ClassVar[re.Pattern[str]] = re.compile(r\"^[a-z0-9]+(?:-[a-z0-9]+)*$\")\n  - ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"get\", \"post\", \"put\", \"patch\", \"delete\", \"head\", \"options\", \"api_route\"})\n  - APP_FILE: ClassVar[str] = \"app.py\"\n  - APP_CLASS: ClassVar[str] = \"AppFactory\"\n  - TAGS_NAME: ClassVar[str] = \"TAGS\"\n  - def __init__(self, root: Path) -> None\n  - def tags_not_in_kebab_case(self) -> List[str]: covers every string of a `tags=[...]` keyword of an APIRouter(...) call or a route decorator in a file under <pkg>/api/ of a service, and every \"name\" of AppFactory.TAGS in <pkg>/api/app.py, that does not match KEBAB_CASE. Each offender reads \"<path>:<line> '<tag>'\".\n  - def endpoints_without_one_tag(self) -> List[str]: covers every module-level function under <pkg>/api/ decorated with @<router>.<method>(...) whose tags are not exactly one. Its tags are those of its module's `router = APIRouter(tags=[...])` plus those of its decorator. Each offender reads \"<path>:<line> <function> has <n> tags\".\n  - def tags_missing_from_app_tags(self) -> List[str]: covers every tag of an endpoint of a service that is not a \"name\" in that service's AppFactory.TAGS. Each offender reads \"<path>:<line> '<tag>'\".\nThe tags the repository must carry (D586):\n- devops tags: health, audit, costs, budgets, copies, quality, agent-runs, agent-rights, intake-requests, user-features, user-tickets, request-statuses, request-votes and vulnerability-cases. Each is set once on its module's APIRouter(tags=[...]), except agent-runs and agent-rights, which sit on the decorators of api/v1/agent/devops_agent.py.\n- devops AppFactory.TAGS names the same 14 tags in this order, each with its description unchanged: health, intake-requests, user-features, user-tickets, agent-runs, agent-rights, audit, copies, costs, budgets, quality, request-statuses, request-votes, vulnerability-cases.\n- platform: the tag health, set on the APIRouter of api/v1/health/health.py, and AppFactory.TAGS = [{\"name\": \"health\", \"description\": \"Whether the service is alive.\"}].",
    "done_when": "`uv run --package devops pytest backend/devops/tests/api/v1/request -n 2` passes. `uv run ruff check backend/devops/src/erp_devops/api/v1/request` passes. `uv run python -c \"from pathlib import Path; from tests.conventions.tags.tag_scanner import TagScanner; print([o for o in TagScanner(Path('.')).tags_not_in_kebab_case() if '/api/v1/request/' in o])\"` prints [].",
    "interface": "Test module of the repository's tests/ (no __init__.py; it reads a tree with ast and never imports it; offenders are returned sorted):\n- tests/conventions/tags/tag_scanner.py: class TagScanner\n  - KEBAB_CASE: ClassVar[re.Pattern[str]] = re.compile(r\"^[a-z0-9]+(?:-[a-z0-9]+)*$\")\n  - ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"get\", \"post\", \"put\", \"patch\", \"delete\", \"head\", \"options\", \"api_route\"})\n  - APP_FILE: ClassVar[str] = \"app.py\"\n  - APP_CLASS: ClassVar[str] = \"AppFactory\"\n  - TAGS_NAME: ClassVar[str] = \"TAGS\"\n  - def __init__(self, root: Path) -> None\n  - def tags_not_in_kebab_case(self) -> List[str]: covers every string of a `tags=[...]` keyword of an APIRouter(...) call or a route decorator in a file under <pkg>/api/ of a service, and every \"name\" of AppFactory.TAGS in <pkg>/api/app.py, that does not match KEBAB_CASE. Each offender reads \"<path>:<line> '<tag>'\".\n  - def endpoints_without_one_tag(self) -> List[str]: covers every module-level function under <pkg>/api/ decorated with @<router>.<method>(...) whose tags are not exactly one. Its tags are those of its module's `router = APIRouter(tags=[...])` plus those of its decorator. Each offender reads \"<path>:<line> <function> has <n> tags\".\n  - def tags_missing_from_app_tags(self) -> List[str]: covers every tag of an endpoint of a service that is not a \"name\" in that service's AppFactory.TAGS. Each offender reads \"<path>:<line> '<tag>'\".\nThe tags the repository must carry (D586):\n- devops tags: health, audit, costs, budgets, copies, quality, agent-runs, agent-rights, intake-requests, user-features, user-tickets, request-statuses, request-votes and vulnerability-cases. Each is set once on its module's APIRouter(tags=[...]), except agent-runs and agent-rights, which sit on the decorators of api/v1/agent/devops_agent.py.\n- devops AppFactory.TAGS names the same 14 tags in this order, each with its description unchanged: health, intake-requests, user-features, user-tickets, agent-runs, agent-rights, audit, copies, costs, budgets, quality, request-statuses, request-votes, vulnerability-cases.\n- platform: the tag health, set on the APIRouter of api/v1/health/health.py, and AppFactory.TAGS = [{\"name\": \"health\", \"description\": \"Whether the service is alive.\"}].",
    "wave": 2
  },
  {
    "id": "K13",
    "title": "platform: the 'health' tag, its OpenAPI document and its Bruno collection",
    "agent": "implementer",
    "depends_on": [
      "K09",
      "K02"
    ],
    "files": [
      "backend/platform/src/erp_platform/api/v1/health/health.py",
      "backend/platform/src/erp_platform/api/app.py",
      "backend/platform/openapi.json",
      "bruno/platform/collection.bru",
      "bruno/platform/requests/health/get_health_v1_health_get.bru"
    ],
    "brief": "Apply rule 1 of [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md) to backend/platform.\n\nWhat to do:\n- In api/v1/health/health.py, APIRouter(prefix=\"/v1/health\", tags=[\"Health\"]) becomes tags=[\"health\"].\n- In api/app.py, AppFactory.TAGS names \"health\", with the same description.\n- Regenerate backend/platform/openapi.json with `uv run --package platform python .github/scripts/api/export_openapi.py backend/platform`. Check with `git diff backend/platform/openapi.json` that only the tag strings changed.\n- Run `python3 .github/scripts/api/bruno_collection.py check --service backend/platform`. Only if it reports the collection stale, run `generate`. The collection keeps its requests/health/ folder, as D586 states.\n\nPaths, operationId, summary and schemas do not change. api/v1/health/health.py already mirrors service/health/health.py.\n\nThe tests written first are backend/platform/tests/api/v1/health/test_health.py and tests/api/test_app.py. Do not edit them.\n\nInterface (the tests and the code meet on it): erp_platform.api.v1.health.health: router = APIRouter(prefix=\"/v1/health\", tags=[\"health\"]); its endpoint is unchanged in path, method, summary, operationId and response.\nerp_platform.api.app.AppFactory.TAGS: ClassVar[List[Dict[str, str]]] = [{\"name\": \"health\", \"description\": \"Whether the service is alive.\"}].\nbackend/platform/openapi.json is regenerated with `uv run --package platform python .github/scripts/api/export_openapi.py backend/platform`, and only its tags change. The Bruno collection bruno/platform/ keeps its requests/health/ folder.",
    "done_when": "`uv run --package platform pytest backend/platform/tests -n 2` passes. `uv run --package platform python .github/scripts/api/export_openapi.py --check backend/platform` exits 0. `python3 .github/scripts/api/bruno_collection.py check --service backend/platform` exits 0. `uv run ruff check backend/platform` and `uv run mypy backend/platform/src` pass.",
    "interface": "erp_platform.api.v1.health.health: router = APIRouter(prefix=\"/v1/health\", tags=[\"health\"]); its endpoint is unchanged in path, method, summary, operationId and response.\nerp_platform.api.app.AppFactory.TAGS: ClassVar[List[Dict[str, str]]] = [{\"name\": \"health\", \"description\": \"Whether the service is alive.\"}].\nbackend/platform/openapi.json is regenerated with `uv run --package platform python .github/scripts/api/export_openapi.py backend/platform`, and only its tags change. The Bruno collection bruno/platform/ keeps its requests/health/ folder.",
    "wave": 2
  },
  {
    "id": "K17",
    "title": "Move the audit and health routers into api/v1/platform/",
    "agent": "implementer",
    "depends_on": [
      "K06",
      "K01",
      "K02"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/v1/platform/__init__.py",
      "backend/devops/src/erp_devops/api/v1/platform/audit.py",
      "backend/devops/src/erp_devops/api/v1/platform/health.py"
    ],
    "brief": "Move the audit and health routers of backend/devops to the paths of their services, as rule 3 of [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md) requires:\n- api/v1/audit/audit.py becomes api/v1/platform/audit.py (service/platform/audit.py);\n- api/v1/health/health.py becomes api/v1/platform/health.py (service/platform/health.py).\n\nBoth already follow [D585](docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md). Copy them unchanged, but for their tags: \"Audit\" becomes \"audit\" and \"Health\" becomes \"health\". Add the package __init__.py.\n\nDo not delete the old packages and do not edit api/app.py: the application task rewires AppFactory and deletes them.\n\nThe tests written first are backend/devops/tests/api/v1/platform/. Do not edit them.\n\nInterface (the tests and the code meet on it): Shape of every router module (D585):\n- It holds only `router = APIRouter(...)` and the `async def` endpoints it decorates: no class, no helper function, no module constant and no module-level logger.\n- Each endpoint gets its services through `Annotated[<Service>, Depends(get_<x>_service)]` and its logger through `logger: Annotated[Logger, Depends(get_logger)]`, both from erp_devops.api.dependencies. These come after the parameters that have no default and before those that have one.\n- Each endpoint logs at INFO what it did. Its docstring holds a description, a line holding only `\\f`, then Google sections.\n- Each endpoint function keeps the name of the method it replaces, so that its operationId stays.\n- Each path, method, role (RoleGuard dependencies), status code, summary, parameter (name, order, Path/Query/Body constraints and description) and return annotation stays as in the class it replaces. The former private helpers are written inside the endpoints.\nerp_devops.api.dependencies, new provider: def get_copy_service(request: Request) -> CopyService, which returns request.app.state.copy_service. Existing providers kept: get_logger, get_audit_service and get_health_service.\nerp_devops.api.v1.platform.audit (moved from api/v1/audit/audit.py): router = APIRouter(prefix=\"/v1/audit\", tags=[\"audit\"]); async def list_audit(...) is unchanged.\nerp_devops.api.v1.platform.health (moved from api/v1/health/health.py): router = APIRouter(prefix=\"/v1/health\", tags=[\"health\"]); async def health(...) is unchanged.\nerp_devops.api.v1.copy.copy (replaces CopiesRouter, same file):\n- router = APIRouter(prefix=\"/v1/copies\", tags=[\"copies\"])\n- @router.post(\"\", summary=\"Refresh the masked copy of a run.\") async def refresh(payload: Annotated[Dict[str, JsonValue], Body(description=\"The company and run to copy.\")], copies: Annotated[CopyService, Depends(get_copy_service)], logger: Annotated[Logger, Depends(get_logger)]) -> JSONResponse\n  - The body is validated with RefreshRequest.\n  - Raises SECopyNotFoundError (404) when the cause of SECopyRefreshFailedError is named SECompanySourceNotFoundError.\n  - Re-raises SECopyRefreshFailedError (502) otherwise, and also raises it when the job saved no copy.\n  - Answers the CopySummary with 200.\n- @router.get(\"/{run_id}\", summary=\"Give the state of a copy.\") async def status(run_id: str, copies: <as above>, logger: <as above>) -> JSONResponse\n- @router.get(\"/{run_id}/mcp-config\", summary=\"Give the MCP configuration of a copy.\") async def mcp_config(run_id: str, request: Request, copies: <as above>, logger: <as above>) -> JSONResponse\n  - Raises SECopyReadRefusedError (409) when the copy is not ready.\n  - Answers McpConfig(mcpServers={\"simpleerp-copy\": McpServerEntry(type=McpServerEntry.TYPE_HTTP, url=f\"{request.base_url}mcp/\", headers={\"X-SimpleERP-Run\": run_id})}) dumped by alias.\n- The module does not import the name `status` from fastapi, since the endpoint holds that name. JSONResponse answers 200 by default.\nAfter AppFactory is rewired, the old modules api/v1/audit/ and api/v1/health/ are deleted. AppFactory stores copy_service on app.state.\nTest helper module used: tests.api.v1.agent.devops_agent.helpers (REPOSITORY, OTHER_CUSTOMER, OWN_CUSTOMER, build_client(folder: str) -> TestClient, a_run, a_right_change, a_read_request).",
    "done_when": "`uv run --package devops pytest backend/devops/tests/api/v1/platform/test_health.py -n 2` passes. `uv run ruff check backend/devops/src/erp_devops/api/v1/platform` and `uv run mypy backend/devops/src` pass.",
    "interface": "Shape of every router module (D585):\n- It holds only `router = APIRouter(...)` and the `async def` endpoints it decorates: no class, no helper function, no module constant and no module-level logger.\n- Each endpoint gets its services through `Annotated[<Service>, Depends(get_<x>_service)]` and its logger through `logger: Annotated[Logger, Depends(get_logger)]`, both from erp_devops.api.dependencies. These come after the parameters that have no default and before those that have one.\n- Each endpoint logs at INFO what it did. Its docstring holds a description, a line holding only `\\f`, then Google sections.\n- Each endpoint function keeps the name of the method it replaces, so that its operationId stays.\n- Each path, method, role (RoleGuard dependencies), status code, summary, parameter (name, order, Path/Query/Body constraints and description) and return annotation stays as in the class it replaces. The former private helpers are written inside the endpoints.\nerp_devops.api.dependencies, new provider: def get_copy_service(request: Request) -> CopyService, which returns request.app.state.copy_service. Existing providers kept: get_logger, get_audit_service and get_health_service.\nerp_devops.api.v1.platform.audit (moved from api/v1/audit/audit.py): router = APIRouter(prefix=\"/v1/audit\", tags=[\"audit\"]); async def list_audit(...) is unchanged.\nerp_devops.api.v1.platform.health (moved from api/v1/health/health.py): router = APIRouter(prefix=\"/v1/health\", tags=[\"health\"]); async def health(...) is unchanged.\nerp_devops.api.v1.copy.copy (replaces CopiesRouter, same file):\n- router = APIRouter(prefix=\"/v1/copies\", tags=[\"copies\"])\n- @router.post(\"\", summary=\"Refresh the masked copy of a run.\") async def refresh(payload: Annotated[Dict[str, JsonValue], Body(description=\"The company and run to copy.\")], copies: Annotated[CopyService, Depends(get_copy_service)], logger: Annotated[Logger, Depends(get_logger)]) -> JSONResponse\n  - The body is validated with RefreshRequest.\n  - Raises SECopyNotFoundError (404) when the cause of SECopyRefreshFailedError is named SECompanySourceNotFoundError.\n  - Re-raises SECopyRefreshFailedError (502) otherwise, and also raises it when the job saved no copy.\n  - Answers the CopySummary with 200.\n- @router.get(\"/{run_id}\", summary=\"Give the state of a copy.\") async def status(run_id: str, copies: <as above>, logger: <as above>) -> JSONResponse\n- @router.get(\"/{run_id}/mcp-config\", summary=\"Give the MCP configuration of a copy.\") async def mcp_config(run_id: str, request: Request, copies: <as above>, logger: <as above>) -> JSONResponse\n  - Raises SECopyReadRefusedError (409) when the copy is not ready.\n  - Answers McpConfig(mcpServers={\"simpleerp-copy\": McpServerEntry(type=McpServerEntry.TYPE_HTTP, url=f\"{request.base_url}mcp/\", headers={\"X-SimpleERP-Run\": run_id})}) dumped by alias.\n- The module does not import the name `status` from fastapi, since the endpoint holds that name. JSONResponse answers 200 by default.\nAfter AppFactory is rewired, the old modules api/v1/audit/ and api/v1/health/ are deleted. AppFactory stores copy_service on app.state.\nTest helper module used: tests.api.v1.agent.devops_agent.helpers (REPOSITORY, OTHER_CUSTOMER, OWN_CUSTOMER, build_client(folder: str) -> TestClient, a_run, a_right_change, a_read_request).",
    "wave": 2
  },
  {
    "id": "K14",
    "title": "Convert the budget and cost routers into api/v1/spend/",
    "agent": "implementer",
    "depends_on": [
      "K04",
      "K11",
      "K01",
      "K02"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/v1/spend/__init__.py",
      "backend/devops/src/erp_devops/api/v1/spend/budget.py",
      "backend/devops/src/erp_devops/api/v1/spend/cost.py"
    ],
    "brief": "Write the budget and cost routers of backend/devops to the FastAPI standard of [D585](docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md), at the paths of their services, as rule 3 of [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md) requires: api/v1/spend/budget.py for service/spend/budget.py, and api/v1/spend/cost.py for service/spend/cost.py.\n\nHow to write them:\n- Model them on api/v1/request/vote.py and api/v1/devops_agent/devops_agent.py.\n- Port the endpoints of BudgetsRouter (api/v1/budget/budget.py) and CostsRouter (api/v1/cost/cost.py) one by one, with their names, paths, roles, summaries, parameters and bodies exactly as pinned.\n- Write the private helpers (_status_of, _notice_of, _amount_of, _costs_of) inside the endpoints that use them. Write the class constants as literals or as the existing ClassVars of RoleGuard, RequestBudget and RequestCostsPage. No module-level helper, constant or class (AGENT.md 'File shape').\n- Docstrings: a description, a `\\f` line, then Args, Returns and Raises. Log at INFO in every endpoint, and at ERROR before each raise (AGENT.md 'Logging' and 'Messages').\n- Add an empty-docstring-free __init__.py like the other api/v1 packages.\n\nDo not delete the old api/v1/budget/ and api/v1/cost/ packages and do not edit api/app.py: the application task rewires AppFactory and deletes them, so the application keeps building meanwhile.\n\nThe tests written first are backend/devops/tests/api/v1/spend/. Their behaviour tests go through AppFactory and fully pass only once the application is rewired. Do not edit them; report a blocking test in blocked_by (TKT-19).\n\nInterface (the tests and the code meet on it): Shape of every router module (D585):\n- It holds only `router = APIRouter(...)` and the `async def` endpoints it decorates: no class, no helper function, no module constant and no module-level logger.\n- Each endpoint gets its services through `Annotated[<Service>, Depends(get_<x>_service)]` and its logger through `logger: Annotated[Logger, Depends(get_logger)]`, both from erp_devops.api.dependencies. These come after the parameters that have no default and before those that have one.\n- Each endpoint logs at INFO what it did. Its docstring holds a description, a line holding only `\\f`, then Google sections.\n- Each endpoint function keeps the name of the method it replaces, so that its operationId stays.\n- Each path, method, role (RoleGuard dependencies), status code, summary, parameter (name, order, Path/Query/Body constraints and description) and return annotation stays as in the class it replaces. The former private helpers are written inside the endpoints.\nerp_devops.api.dependencies (existing providers kept): def get_logger(request: Request) -> Logger; def get_budget_service(request: Request) -> BudgetService; def get_devops_agent_service(request: Request) -> DevOpsAgentService. New providers: def get_cost_service(request: Request) -> CostService, which returns request.app.state.cost_service; def get_quality_service(request: Request) -> QualityService, which returns request.app.state.quality_service.\nerp_devops.api.v1.spend.budget (replaces BudgetsRouter of api/v1/budget/budget.py):\n- router = APIRouter(prefix=\"/v1\", tags=[\"budgets\"])\n- @router.put(\"/requests/{request_id}/budget\", dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER)))], summary=\"Set the budget of a request.\") async def set_budget(request: Request, request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description=\"The request number.\")], payload: Annotated[Dict[str, JsonValue], Body(description=\"The budget: its amount in euros.\")], budgets: Annotated[BudgetService, Depends(get_budget_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Dict[str, JsonValue]\n  - Raises SERequestBudgetInvalidAmountEur (answered 422) when the body is not exactly {\"amount_eur\": <str or int, not bool>} or the amount is no number.\n  - The role is ActorRole(request.headers[RoleGuard.HEADER]).\n  - Answers the saved budget with \"request\" renamed \"request_id\".\n- @router.get(\"/requests/{request_id}/budget\", dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER, RoleGuard.OWNER)))], summary=\"Give where a request stands against its budget.\") async def budget(request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description=\"The request number.\")], budgets: Annotated[BudgetService, Depends(get_budget_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Dict[str, JsonValue]\n- @router.get(\"/requests/{request_id}/run-admission\", same readers, summary=\"Decide whether the next run of a request may start.\") async def run_admission(request_id: <as above>, kind: Annotated[str, Query(pattern=r\"^[A-Za-z0-9][A-Za-z0-9._-]*$\", description=\"The kind of work the run would do.\")], budgets: <as above>, logger: <as above>) -> Dict[str, JsonValue]\n  - Answers {\"request_id\", \"kind\", \"decision\", \"turn_limit\", \"status\"}.\n- @router.get(\"/budget-notices\", same readers, summary=\"Page the notices to the maintainers, newest first.\") async def notices(budgets: <as above>, logger: <as above>, page: Annotated[int, Query(ge=1, description=\"The page, from the first.\")] = 1, size: Annotated[int, Query(ge=1, le=200, description=\"How many notices a page holds.\")] = 50) -> Dict[str, JsonValue]\n  - Answers {\"items\", \"page\", \"size\", \"total\"}.\nerp_devops.api.v1.spend.cost (replaces CostsRouter):\n- router = APIRouter(prefix=\"/v1/costs\", tags=[\"costs\"], dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER, RoleGuard.OWNER)))])\n- @router.get(\"/requests\", summary=\"Page the costs of the requests.\") async def page(costs: Annotated[CostService, Depends(get_cost_service)], logger: Annotated[Logger, Depends(get_logger)], page: Annotated[int, Query(ge=RequestCostsPage.PAGE_MIN, description=\"The page, from the first.\")] = 1, size: Annotated[int, Query(ge=RequestCostsPage.SIZE_MIN, le=RequestCostsPage.SIZE_MAX, description=\"How many requests a page holds.\")] = 50) -> Dict[str, JsonValue]\n- @router.get(\"/requests/{request_id}\", summary=\"Give the costs of one request.\") async def request_costs(request_id: Annotated[int, Path(ge=RequestCosts.REQUEST_MIN, description=\"The request number.\")], costs: <as above>, logger: <as above>) -> Dict[str, JsonValue]\nerp_devops.api.v1.agent.devops_agent (moved from api/v1/devops_agent/devops_agent.py and unchanged but for its tags):\n- router = APIRouter(prefix=\"/v1\")\n- record_run, list_runs, authorise_read and get_run are decorated with tags=[\"agent-runs\"]; change_right and list_rights with tags=[\"agent-rights\"]. Signatures are unchanged.\nerp_devops.api.v1.agent.quality (replaces QualityRouter):\n- router = APIRouter(prefix=\"/v1/quality\", tags=[\"quality\"], dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER,)))])\n- @router.get(\"\", summary=\"Give the quality of the agents' work.\") async def report(period_from: Annotated[datetime, Query(alias=\"from\", description=\"The start of the period, included.\")], period_to: Annotated[datetime, Query(alias=\"to\", description=\"The end of the period, excluded.\")], quality: Annotated[QualityService, Depends(get_quality_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Dict[str, JsonValue]\n  - A date without a time zone is read as UTC.\n  - Answers {\"from\", \"to\", \"figures\", \"kinds\", \"enough\", \"message\"}.\nAfter AppFactory is rewired, the old modules erp_devops.api.v1.budget.budget, cost.cost, quality.quality and devops_agent.devops_agent are deleted. AppFactory stores budget_service, cost_service, quality_service and devops_agent_service on app.state.\nTest helper modules after the move (names unchanged):\n- tests.api.v1.spend.cost.helpers: ROLE_HEADER, FEATURE_WORKFLOW, BUG_WORKFLOW, TURN_LIMIT, PROBLEM_KEYS, as_role, build_client(folder: str, budgets: Optional[BudgetsConfig] = None, quality: Optional[QualityConfig] = None) -> TestClient (through AppFactory(DevOpsConfig(...)).build()), a_cost_run, money, is_problem.\n- tests.api.v1.agent.devops_agent.helpers: REPOSITORY, OTHER_CUSTOMER, OWN_CUSTOMER, build_client(folder: str) -> TestClient, a_run, a_right_change, a_read_request.",
    "done_when": "`uv run ruff check backend/devops/src/erp_devops/api/v1/spend` and `uv run mypy backend/devops/src` pass. The router-shape tests of `uv run --package devops pytest backend/devops/tests/api/v1/spend -n 2 -k router` pass (module-level router, prefix and tag). `uv run python -c \"from erp_devops.api.v1.spend.budget import router as b; from erp_devops.api.v1.spend.cost import router as c; print(len(b.routes), len(c.routes))\"` prints `4 2`.",
    "interface": "Shape of every router module (D585):\n- It holds only `router = APIRouter(...)` and the `async def` endpoints it decorates: no class, no helper function, no module constant and no module-level logger.\n- Each endpoint gets its services through `Annotated[<Service>, Depends(get_<x>_service)]` and its logger through `logger: Annotated[Logger, Depends(get_logger)]`, both from erp_devops.api.dependencies. These come after the parameters that have no default and before those that have one.\n- Each endpoint logs at INFO what it did. Its docstring holds a description, a line holding only `\\f`, then Google sections.\n- Each endpoint function keeps the name of the method it replaces, so that its operationId stays.\n- Each path, method, role (RoleGuard dependencies), status code, summary, parameter (name, order, Path/Query/Body constraints and description) and return annotation stays as in the class it replaces. The former private helpers are written inside the endpoints.\nerp_devops.api.dependencies (existing providers kept): def get_logger(request: Request) -> Logger; def get_budget_service(request: Request) -> BudgetService; def get_devops_agent_service(request: Request) -> DevOpsAgentService. New providers: def get_cost_service(request: Request) -> CostService, which returns request.app.state.cost_service; def get_quality_service(request: Request) -> QualityService, which returns request.app.state.quality_service.\nerp_devops.api.v1.spend.budget (replaces BudgetsRouter of api/v1/budget/budget.py):\n- router = APIRouter(prefix=\"/v1\", tags=[\"budgets\"])\n- @router.put(\"/requests/{request_id}/budget\", dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER)))], summary=\"Set the budget of a request.\") async def set_budget(request: Request, request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description=\"The request number.\")], payload: Annotated[Dict[str, JsonValue], Body(description=\"The budget: its amount in euros.\")], budgets: Annotated[BudgetService, Depends(get_budget_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Dict[str, JsonValue]\n  - Raises SERequestBudgetInvalidAmountEur (answered 422) when the body is not exactly {\"amount_eur\": <str or int, not bool>} or the amount is no number.\n  - The role is ActorRole(request.headers[RoleGuard.HEADER]).\n  - Answers the saved budget with \"request\" renamed \"request_id\".\n- @router.get(\"/requests/{request_id}/budget\", dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER, RoleGuard.OWNER)))], summary=\"Give where a request stands against its budget.\") async def budget(request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description=\"The request number.\")], budgets: Annotated[BudgetService, Depends(get_budget_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Dict[str, JsonValue]\n- @router.get(\"/requests/{request_id}/run-admission\", same readers, summary=\"Decide whether the next run of a request may start.\") async def run_admission(request_id: <as above>, kind: Annotated[str, Query(pattern=r\"^[A-Za-z0-9][A-Za-z0-9._-]*$\", description=\"The kind of work the run would do.\")], budgets: <as above>, logger: <as above>) -> Dict[str, JsonValue]\n  - Answers {\"request_id\", \"kind\", \"decision\", \"turn_limit\", \"status\"}.\n- @router.get(\"/budget-notices\", same readers, summary=\"Page the notices to the maintainers, newest first.\") async def notices(budgets: <as above>, logger: <as above>, page: Annotated[int, Query(ge=1, description=\"The page, from the first.\")] = 1, size: Annotated[int, Query(ge=1, le=200, description=\"How many notices a page holds.\")] = 50) -> Dict[str, JsonValue]\n  - Answers {\"items\", \"page\", \"size\", \"total\"}.\nerp_devops.api.v1.spend.cost (replaces CostsRouter):\n- router = APIRouter(prefix=\"/v1/costs\", tags=[\"costs\"], dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER, RoleGuard.OWNER)))])\n- @router.get(\"/requests\", summary=\"Page the costs of the requests.\") async def page(costs: Annotated[CostService, Depends(get_cost_service)], logger: Annotated[Logger, Depends(get_logger)], page: Annotated[int, Query(ge=RequestCostsPage.PAGE_MIN, description=\"The page, from the first.\")] = 1, size: Annotated[int, Query(ge=RequestCostsPage.SIZE_MIN, le=RequestCostsPage.SIZE_MAX, description=\"How many requests a page holds.\")] = 50) -> Dict[str, JsonValue]\n- @router.get(\"/requests/{request_id}\", summary=\"Give the costs of one request.\") async def request_costs(request_id: Annotated[int, Path(ge=RequestCosts.REQUEST_MIN, description=\"The request number.\")], costs: <as above>, logger: <as above>) -> Dict[str, JsonValue]\nerp_devops.api.v1.agent.devops_agent (moved from api/v1/devops_agent/devops_agent.py and unchanged but for its tags):\n- router = APIRouter(prefix=\"/v1\")\n- record_run, list_runs, authorise_read and get_run are decorated with tags=[\"agent-runs\"]; change_right and list_rights with tags=[\"agent-rights\"]. Signatures are unchanged.\nerp_devops.api.v1.agent.quality (replaces QualityRouter):\n- router = APIRouter(prefix=\"/v1/quality\", tags=[\"quality\"], dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER,)))])\n- @router.get(\"\", summary=\"Give the quality of the agents' work.\") async def report(period_from: Annotated[datetime, Query(alias=\"from\", description=\"The start of the period, included.\")], period_to: Annotated[datetime, Query(alias=\"to\", description=\"The end of the period, excluded.\")], quality: Annotated[QualityService, Depends(get_quality_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Dict[str, JsonValue]\n  - A date without a time zone is read as UTC.\n  - Answers {\"from\", \"to\", \"figures\", \"kinds\", \"enough\", \"message\"}.\nAfter AppFactory is rewired, the old modules erp_devops.api.v1.budget.budget, cost.cost, quality.quality and devops_agent.devops_agent are deleted. AppFactory stores budget_service, cost_service, quality_service and devops_agent_service on app.state.\nTest helper modules after the move (names unchanged):\n- tests.api.v1.spend.cost.helpers: ROLE_HEADER, FEATURE_WORKFLOW, BUG_WORKFLOW, TURN_LIMIT, PROBLEM_KEYS, as_role, build_client(folder: str, budgets: Optional[BudgetsConfig] = None, quality: Optional[QualityConfig] = None) -> TestClient (through AppFactory(DevOpsConfig(...)).build()), a_cost_run, money, is_problem.\n- tests.api.v1.agent.devops_agent.helpers: REPOSITORY, OTHER_CUSTOMER, OWN_CUSTOMER, build_client(folder: str) -> TestClient, a_run, a_right_change, a_read_request.",
    "wave": 3
  },
  {
    "id": "K15",
    "title": "Move devops_agent and convert quality into api/v1/agent/",
    "agent": "implementer",
    "depends_on": [
      "K04",
      "K11",
      "K01",
      "K02"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/v1/agent/__init__.py",
      "backend/devops/src/erp_devops/api/v1/agent/devops_agent.py",
      "backend/devops/src/erp_devops/api/v1/agent/quality.py"
    ],
    "brief": "Write the agent routers of backend/devops at the paths of their services, as rule 3 of [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md) requires. Both follow the FastAPI standard of [D585](docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md).\n\napi/v1/agent/devops_agent.py:\n- Copy api/v1/devops_agent/devops_agent.py unchanged, but for its tags: \"Agent runs\" becomes \"agent-runs\" on the four runs decorators, and the two rights decorators keep \"agent-rights\". Rule 1 of D586 keeps its tags on the decorators.\n\napi/v1/agent/quality.py:\n- Convert QualityRouter (api/v1/quality/quality.py) into a module-level router with one endpoint `report`, as pinned.\n- Write _aware inside the endpoint, and the constants as RoleGuard literals: no module-level helper, constant or class (AGENT.md 'File shape').\n- Docstring: a description, a `\\f` line, then Args and Returns. Log at INFO.\n\nAlso add the package __init__.py. Do not delete the old api/v1/devops_agent/ and api/v1/quality/ packages and do not edit api/app.py: the application task rewires AppFactory and deletes them.\n\nThe tests written first are backend/devops/tests/api/v1/agent/. Their behaviour tests go through AppFactory and fully pass once the application is rewired. Do not edit them.\n\nInterface (the tests and the code meet on it): Shape of every router module (D585):\n- It holds only `router = APIRouter(...)` and the `async def` endpoints it decorates: no class, no helper function, no module constant and no module-level logger.\n- Each endpoint gets its services through `Annotated[<Service>, Depends(get_<x>_service)]` and its logger through `logger: Annotated[Logger, Depends(get_logger)]`, both from erp_devops.api.dependencies. These come after the parameters that have no default and before those that have one.\n- Each endpoint logs at INFO what it did. Its docstring holds a description, a line holding only `\\f`, then Google sections.\n- Each endpoint function keeps the name of the method it replaces, so that its operationId stays.\n- Each path, method, role (RoleGuard dependencies), status code, summary, parameter (name, order, Path/Query/Body constraints and description) and return annotation stays as in the class it replaces. The former private helpers are written inside the endpoints.\nerp_devops.api.dependencies (existing providers kept): def get_logger(request: Request) -> Logger; def get_budget_service(request: Request) -> BudgetService; def get_devops_agent_service(request: Request) -> DevOpsAgentService. New providers: def get_cost_service(request: Request) -> CostService, which returns request.app.state.cost_service; def get_quality_service(request: Request) -> QualityService, which returns request.app.state.quality_service.\nerp_devops.api.v1.spend.budget (replaces BudgetsRouter of api/v1/budget/budget.py):\n- router = APIRouter(prefix=\"/v1\", tags=[\"budgets\"])\n- @router.put(\"/requests/{request_id}/budget\", dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER)))], summary=\"Set the budget of a request.\") async def set_budget(request: Request, request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description=\"The request number.\")], payload: Annotated[Dict[str, JsonValue], Body(description=\"The budget: its amount in euros.\")], budgets: Annotated[BudgetService, Depends(get_budget_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Dict[str, JsonValue]\n  - Raises SERequestBudgetInvalidAmountEur (answered 422) when the body is not exactly {\"amount_eur\": <str or int, not bool>} or the amount is no number.\n  - The role is ActorRole(request.headers[RoleGuard.HEADER]).\n  - Answers the saved budget with \"request\" renamed \"request_id\".\n- @router.get(\"/requests/{request_id}/budget\", dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER, RoleGuard.OWNER)))], summary=\"Give where a request stands against its budget.\") async def budget(request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description=\"The request number.\")], budgets: Annotated[BudgetService, Depends(get_budget_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Dict[str, JsonValue]\n- @router.get(\"/requests/{request_id}/run-admission\", same readers, summary=\"Decide whether the next run of a request may start.\") async def run_admission(request_id: <as above>, kind: Annotated[str, Query(pattern=r\"^[A-Za-z0-9][A-Za-z0-9._-]*$\", description=\"The kind of work the run would do.\")], budgets: <as above>, logger: <as above>) -> Dict[str, JsonValue]\n  - Answers {\"request_id\", \"kind\", \"decision\", \"turn_limit\", \"status\"}.\n- @router.get(\"/budget-notices\", same readers, summary=\"Page the notices to the maintainers, newest first.\") async def notices(budgets: <as above>, logger: <as above>, page: Annotated[int, Query(ge=1, description=\"The page, from the first.\")] = 1, size: Annotated[int, Query(ge=1, le=200, description=\"How many notices a page holds.\")] = 50) -> Dict[str, JsonValue]\n  - Answers {\"items\", \"page\", \"size\", \"total\"}.\nerp_devops.api.v1.spend.cost (replaces CostsRouter):\n- router = APIRouter(prefix=\"/v1/costs\", tags=[\"costs\"], dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER, RoleGuard.OWNER)))])\n- @router.get(\"/requests\", summary=\"Page the costs of the requests.\") async def page(costs: Annotated[CostService, Depends(get_cost_service)], logger: Annotated[Logger, Depends(get_logger)], page: Annotated[int, Query(ge=RequestCostsPage.PAGE_MIN, description=\"The page, from the first.\")] = 1, size: Annotated[int, Query(ge=RequestCostsPage.SIZE_MIN, le=RequestCostsPage.SIZE_MAX, description=\"How many requests a page holds.\")] = 50) -> Dict[str, JsonValue]\n- @router.get(\"/requests/{request_id}\", summary=\"Give the costs of one request.\") async def request_costs(request_id: Annotated[int, Path(ge=RequestCosts.REQUEST_MIN, description=\"The request number.\")], costs: <as above>, logger: <as above>) -> Dict[str, JsonValue]\nerp_devops.api.v1.agent.devops_agent (moved from api/v1/devops_agent/devops_agent.py and unchanged but for its tags):\n- router = APIRouter(prefix=\"/v1\")\n- record_run, list_runs, authorise_read and get_run are decorated with tags=[\"agent-runs\"]; change_right and list_rights with tags=[\"agent-rights\"]. Signatures are unchanged.\nerp_devops.api.v1.agent.quality (replaces QualityRouter):\n- router = APIRouter(prefix=\"/v1/quality\", tags=[\"quality\"], dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER,)))])\n- @router.get(\"\", summary=\"Give the quality of the agents' work.\") async def report(period_from: Annotated[datetime, Query(alias=\"from\", description=\"The start of the period, included.\")], period_to: Annotated[datetime, Query(alias=\"to\", description=\"The end of the period, excluded.\")], quality: Annotated[QualityService, Depends(get_quality_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Dict[str, JsonValue]\n  - A date without a time zone is read as UTC.\n  - Answers {\"from\", \"to\", \"figures\", \"kinds\", \"enough\", \"message\"}.\nAfter AppFactory is rewired, the old modules erp_devops.api.v1.budget.budget, cost.cost, quality.quality and devops_agent.devops_agent are deleted. AppFactory stores budget_service, cost_service, quality_service and devops_agent_service on app.state.\nTest helper modules after the move (names unchanged):\n- tests.api.v1.spend.cost.helpers: ROLE_HEADER, FEATURE_WORKFLOW, BUG_WORKFLOW, TURN_LIMIT, PROBLEM_KEYS, as_role, build_client(folder: str, budgets: Optional[BudgetsConfig] = None, quality: Optional[QualityConfig] = None) -> TestClient (through AppFactory(DevOpsConfig(...)).build()), a_cost_run, money, is_problem.\n- tests.api.v1.agent.devops_agent.helpers: REPOSITORY, OTHER_CUSTOMER, OWN_CUSTOMER, build_client(folder: str) -> TestClient, a_run, a_right_change, a_read_request.",
    "done_when": "`uv run ruff check backend/devops/src/erp_devops/api/v1/agent` and `uv run mypy backend/devops/src` pass. The router-shape tests of `uv run --package devops pytest backend/devops/tests/api/v1/agent -n 2 -k router` pass. `uv run python -c \"from erp_devops.api.v1.agent.devops_agent import router as a; from erp_devops.api.v1.agent.quality import router as q; print(len(a.routes), len(q.routes))\"` prints `6 1`.",
    "interface": "Shape of every router module (D585):\n- It holds only `router = APIRouter(...)` and the `async def` endpoints it decorates: no class, no helper function, no module constant and no module-level logger.\n- Each endpoint gets its services through `Annotated[<Service>, Depends(get_<x>_service)]` and its logger through `logger: Annotated[Logger, Depends(get_logger)]`, both from erp_devops.api.dependencies. These come after the parameters that have no default and before those that have one.\n- Each endpoint logs at INFO what it did. Its docstring holds a description, a line holding only `\\f`, then Google sections.\n- Each endpoint function keeps the name of the method it replaces, so that its operationId stays.\n- Each path, method, role (RoleGuard dependencies), status code, summary, parameter (name, order, Path/Query/Body constraints and description) and return annotation stays as in the class it replaces. The former private helpers are written inside the endpoints.\nerp_devops.api.dependencies (existing providers kept): def get_logger(request: Request) -> Logger; def get_budget_service(request: Request) -> BudgetService; def get_devops_agent_service(request: Request) -> DevOpsAgentService. New providers: def get_cost_service(request: Request) -> CostService, which returns request.app.state.cost_service; def get_quality_service(request: Request) -> QualityService, which returns request.app.state.quality_service.\nerp_devops.api.v1.spend.budget (replaces BudgetsRouter of api/v1/budget/budget.py):\n- router = APIRouter(prefix=\"/v1\", tags=[\"budgets\"])\n- @router.put(\"/requests/{request_id}/budget\", dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER)))], summary=\"Set the budget of a request.\") async def set_budget(request: Request, request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description=\"The request number.\")], payload: Annotated[Dict[str, JsonValue], Body(description=\"The budget: its amount in euros.\")], budgets: Annotated[BudgetService, Depends(get_budget_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Dict[str, JsonValue]\n  - Raises SERequestBudgetInvalidAmountEur (answered 422) when the body is not exactly {\"amount_eur\": <str or int, not bool>} or the amount is no number.\n  - The role is ActorRole(request.headers[RoleGuard.HEADER]).\n  - Answers the saved budget with \"request\" renamed \"request_id\".\n- @router.get(\"/requests/{request_id}/budget\", dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER, RoleGuard.OWNER)))], summary=\"Give where a request stands against its budget.\") async def budget(request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description=\"The request number.\")], budgets: Annotated[BudgetService, Depends(get_budget_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Dict[str, JsonValue]\n- @router.get(\"/requests/{request_id}/run-admission\", same readers, summary=\"Decide whether the next run of a request may start.\") async def run_admission(request_id: <as above>, kind: Annotated[str, Query(pattern=r\"^[A-Za-z0-9][A-Za-z0-9._-]*$\", description=\"The kind of work the run would do.\")], budgets: <as above>, logger: <as above>) -> Dict[str, JsonValue]\n  - Answers {\"request_id\", \"kind\", \"decision\", \"turn_limit\", \"status\"}.\n- @router.get(\"/budget-notices\", same readers, summary=\"Page the notices to the maintainers, newest first.\") async def notices(budgets: <as above>, logger: <as above>, page: Annotated[int, Query(ge=1, description=\"The page, from the first.\")] = 1, size: Annotated[int, Query(ge=1, le=200, description=\"How many notices a page holds.\")] = 50) -> Dict[str, JsonValue]\n  - Answers {\"items\", \"page\", \"size\", \"total\"}.\nerp_devops.api.v1.spend.cost (replaces CostsRouter):\n- router = APIRouter(prefix=\"/v1/costs\", tags=[\"costs\"], dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER, RoleGuard.OWNER)))])\n- @router.get(\"/requests\", summary=\"Page the costs of the requests.\") async def page(costs: Annotated[CostService, Depends(get_cost_service)], logger: Annotated[Logger, Depends(get_logger)], page: Annotated[int, Query(ge=RequestCostsPage.PAGE_MIN, description=\"The page, from the first.\")] = 1, size: Annotated[int, Query(ge=RequestCostsPage.SIZE_MIN, le=RequestCostsPage.SIZE_MAX, description=\"How many requests a page holds.\")] = 50) -> Dict[str, JsonValue]\n- @router.get(\"/requests/{request_id}\", summary=\"Give the costs of one request.\") async def request_costs(request_id: Annotated[int, Path(ge=RequestCosts.REQUEST_MIN, description=\"The request number.\")], costs: <as above>, logger: <as above>) -> Dict[str, JsonValue]\nerp_devops.api.v1.agent.devops_agent (moved from api/v1/devops_agent/devops_agent.py and unchanged but for its tags):\n- router = APIRouter(prefix=\"/v1\")\n- record_run, list_runs, authorise_read and get_run are decorated with tags=[\"agent-runs\"]; change_right and list_rights with tags=[\"agent-rights\"]. Signatures are unchanged.\nerp_devops.api.v1.agent.quality (replaces QualityRouter):\n- router = APIRouter(prefix=\"/v1/quality\", tags=[\"quality\"], dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER,)))])\n- @router.get(\"\", summary=\"Give the quality of the agents' work.\") async def report(period_from: Annotated[datetime, Query(alias=\"from\", description=\"The start of the period, included.\")], period_to: Annotated[datetime, Query(alias=\"to\", description=\"The end of the period, excluded.\")], quality: Annotated[QualityService, Depends(get_quality_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Dict[str, JsonValue]\n  - A date without a time zone is read as UTC.\n  - Answers {\"from\", \"to\", \"figures\", \"kinds\", \"enough\", \"message\"}.\nAfter AppFactory is rewired, the old modules erp_devops.api.v1.budget.budget, cost.cost, quality.quality and devops_agent.devops_agent are deleted. AppFactory stores budget_service, cost_service, quality_service and devops_agent_service on app.state.\nTest helper modules after the move (names unchanged):\n- tests.api.v1.spend.cost.helpers: ROLE_HEADER, FEATURE_WORKFLOW, BUG_WORKFLOW, TURN_LIMIT, PROBLEM_KEYS, as_role, build_client(folder: str, budgets: Optional[BudgetsConfig] = None, quality: Optional[QualityConfig] = None) -> TestClient (through AppFactory(DevOpsConfig(...)).build()), a_cost_run, money, is_problem.\n- tests.api.v1.agent.devops_agent.helpers: REPOSITORY, OTHER_CUSTOMER, OWN_CUSTOMER, build_client(folder: str) -> TestClient, a_run, a_right_change, a_read_request.",
    "wave": 3
  },
  {
    "id": "K16",
    "title": "Convert the vulnerability-case router and move the user feature and ticket routers into api/v1/github/",
    "agent": "implementer",
    "depends_on": [
      "K05",
      "K11",
      "K01",
      "K02"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/v1/github/__init__.py",
      "backend/devops/src/erp_devops/api/v1/github/vulnerability_case.py",
      "backend/devops/src/erp_devops/api/v1/github/user/__init__.py",
      "backend/devops/src/erp_devops/api/v1/github/user/feature.py",
      "backend/devops/src/erp_devops/api/v1/github/user/ticket/__init__.py",
      "backend/devops/src/erp_devops/api/v1/github/user/ticket/ticket.py"
    ],
    "brief": "Write the github routers of backend/devops at the paths of their services, as rule 3 of [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md) requires, in the FastAPI standard of [D585](docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md).\n\napi/v1/github/vulnerability_case.py (for service/github/vulnerability_case.py):\n- Convert VulnerabilityCaseRouter (api/v1/vulnerability_case/vulnerability_case.py) endpoint by endpoint into the module-level router pinned below.\n- Paths: the old routes used the full path with no prefix. Now the prefix carries /v1/vulnerability-cases and the decorators carry \"\" and \"/{advisory}...\", so the full paths are unchanged.\n- Write _role, _signed, _read and _deadline inside the endpoints that use them, keeping their exact behaviour and their ERROR logs before each raise. No module-level helper, constant or class (AGENT.md 'File shape').\n\napi/v1/github/user/feature.py and api/v1/github/user/ticket/ticket.py:\n- Copy api/v1/user_feature/user_feature.py and api/v1/user_ticket/user_ticket.py unchanged, but for their tags: user-features and user-tickets.\n\nAlso add the __init__.py of each new package. Docstrings: a description, a `\\f` line, then Google sections, the Raises of each endpoint kept.\n\nDo not delete the old packages and do not edit api/app.py: the application task rewires AppFactory and deletes them.\n\nThe tests written first are backend/devops/tests/api/v1/github/. The vulnerability-case tests build their own app on app.state and should pass once get_vulnerability_case_service exists. Do not edit them.\n\nInterface (the tests and the code meet on it): Shape of every router module (D585):\n- It holds only `router = APIRouter(...)` and the `async def` endpoints it decorates: no class, no helper function, no module constant and no module-level logger.\n- Each endpoint gets its services through `Annotated[<Service>, Depends(get_<x>_service)]` and its logger through `logger: Annotated[Logger, Depends(get_logger)]`, both from erp_devops.api.dependencies. These come after the parameters that have no default and before those that have one.\n- Each endpoint logs at INFO what it did. Its docstring holds a description, a line holding only `\\f`, then Google sections.\n- Each endpoint function keeps the name of the method it replaces, so that its operationId stays.\n- Each path, method, role (RoleGuard dependencies), status code, summary, parameter (name, order, Path/Query/Body constraints and description) and return annotation stays as in the class it replaces. The former private helpers are written inside the endpoints.\nerp_devops.api.dependencies, new provider: def get_vulnerability_case_service(request: Request) -> VulnerabilityCaseService, which returns request.app.state.vulnerability_case_service. Existing providers kept: get_logger, get_user_feature_service and get_user_ticket_service.\nerp_devops.api.v1.github.vulnerability_case (replaces VulnerabilityCaseRouter):\n- router = APIRouter(prefix=\"/v1/vulnerability-cases\", tags=[\"vulnerability-cases\"])\n- HANDLE means dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER,)))]; READ means dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER)))].\n- S stands for service: Annotated[VulnerabilityCaseService, Depends(get_vulnerability_case_service)]; L stands for logger: Annotated[Logger, Depends(get_logger)].\n- @router.post(\"\", status_code=201, HANDLE, summary=\"Report one vulnerability case.\") async def create_case(request: Request, payload: Annotated[Dict[str, JsonValue], Body(description=\"The case to report.\")], S, L) -> Dict[str, JsonValue]\n- @router.get(\"\", READ, summary=\"Page the vulnerability cases.\") async def list_cases(S, L, view: Optional[str] = None, state: Optional[str] = None, severity: Optional[str] = None, exploited: Optional[str] = None, advisory: Optional[str] = None, cursor: Optional[str] = None, limit: int = 50) -> Dict[str, JsonValue]\n- @router.get(\"/{advisory}\", READ, summary=\"Give one vulnerability case.\") async def case(advisory: str, S, L) -> Dict[str, JsonValue]\n- @router.get(\"/{advisory}/history\", READ, summary=\"Give every version of one vulnerability case.\") async def history(advisory: str, S, L) -> List[Dict[str, JsonValue]]\n- @router.patch(\"/{advisory}\", HANDLE, summary=\"Change the severity or the exploitation of one case.\") async def change(request: Request, advisory: str, payload: Annotated[Dict[str, JsonValue], Body(description=\"The severity and the exploitation.\")], S, L) -> Dict[str, JsonValue]\n- @router.post(\"/{advisory}/confirmation\", HANDLE, summary=\"Confirm one reported case.\") async def confirm(request: Request, advisory: str, payload: Annotated[Dict[str, JsonValue], Body(description=\"The severity and the exploitation.\")], S, L) -> Dict[str, JsonValue]\n- @router.post(\"/{advisory}/closure\", HANDLE, summary=\"Close one reported case.\") async def close(request: Request, advisory: str, S, L) -> Dict[str, JsonValue]\n- @router.post(\"/{advisory}/reports/{deadline}\", HANDLE, summary=\"Record one report of the CRA as sent.\") async def send_report(request: Request, advisory: str, deadline: str, S, L) -> Dict[str, JsonValue]\n- @router.post(\"/{advisory}/fix\", HANDLE, summary=\"Record the fix of one confirmed case.\") async def record_fix(request: Request, advisory: str, payload: Annotated[Dict[str, JsonValue], Body(description=\"The release, its time and the failing test.\")], S, L) -> Dict[str, JsonValue]\n- @router.post(\"/{advisory}/disclosure\", HANDLE, summary=\"Disclose one fixed case and publish its advisory.\") async def disclose(request: Request, advisory: str, S, L) -> Dict[str, JsonValue]\n- Behaviour kept:\n  - the author is request.headers.get(RoleGuard.HEADER, \"\");\n  - a body holding \"changed_by\" raises SEVulnerabilityCaseCreationInvalidChangedBy, SEVulnerabilityCaseChangeInvalidChangedBy or SEVulnerabilityCaseFixInvalidChangedBy (422);\n  - a Pydantic ValidationError is re-raised as RequestValidationError(error.errors(include_input=False, include_context=False));\n  - an unknown deadline raises RequestValidationError on loc (\"path\", \"deadline\");\n  - an advisory with no case raises SEVulnerabilityCaseNotFoundError (404).\nerp_devops.api.v1.github.user.feature (moved from api/v1/user_feature/user_feature.py): router = APIRouter(prefix=\"/v1/intake/user-features\", tags=[\"user-features\"]); list_user_features is unchanged.\nerp_devops.api.v1.github.user.ticket.ticket (moved from api/v1/user_ticket/user_ticket.py): router = APIRouter(prefix=\"/v1/intake/user-tickets\", tags=[\"user-tickets\"]); list_user_tickets, get_draft and get_user_ticket are unchanged.\nAfter AppFactory is rewired, the old modules api/v1/vulnerability_case/, user_feature/ and user_ticket/ are deleted. AppFactory stores vulnerability_case_service on app.state.\nTest helper module after the move (names unchanged): tests.api.v1.github.vulnerability_case.helpers: NOW, ROLE_HEADER, MAINTAINER, ADVISORY, OTHER_ADVISORY, UNKNOWN_ADVISORY, BASE, FAILING_TEST, PROBLEM_KEYS, RecordingAdvisories, as_role, when, build_service, is_problem, create_case, confirm_case, fix_body, fix_case, CHANGES, READS, OUTSIDERS.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/api/v1/github/vulnerability_case -n 2` passes. `uv run ruff check backend/devops/src/erp_devops/api/v1/github` and `uv run mypy backend/devops/src` pass. `uv run python -c \"from erp_devops.api.v1.github.vulnerability_case import router; print(len(router.routes))\"` prints 10.",
    "interface": "Shape of every router module (D585):\n- It holds only `router = APIRouter(...)` and the `async def` endpoints it decorates: no class, no helper function, no module constant and no module-level logger.\n- Each endpoint gets its services through `Annotated[<Service>, Depends(get_<x>_service)]` and its logger through `logger: Annotated[Logger, Depends(get_logger)]`, both from erp_devops.api.dependencies. These come after the parameters that have no default and before those that have one.\n- Each endpoint logs at INFO what it did. Its docstring holds a description, a line holding only `\\f`, then Google sections.\n- Each endpoint function keeps the name of the method it replaces, so that its operationId stays.\n- Each path, method, role (RoleGuard dependencies), status code, summary, parameter (name, order, Path/Query/Body constraints and description) and return annotation stays as in the class it replaces. The former private helpers are written inside the endpoints.\nerp_devops.api.dependencies, new provider: def get_vulnerability_case_service(request: Request) -> VulnerabilityCaseService, which returns request.app.state.vulnerability_case_service. Existing providers kept: get_logger, get_user_feature_service and get_user_ticket_service.\nerp_devops.api.v1.github.vulnerability_case (replaces VulnerabilityCaseRouter):\n- router = APIRouter(prefix=\"/v1/vulnerability-cases\", tags=[\"vulnerability-cases\"])\n- HANDLE means dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER,)))]; READ means dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER)))].\n- S stands for service: Annotated[VulnerabilityCaseService, Depends(get_vulnerability_case_service)]; L stands for logger: Annotated[Logger, Depends(get_logger)].\n- @router.post(\"\", status_code=201, HANDLE, summary=\"Report one vulnerability case.\") async def create_case(request: Request, payload: Annotated[Dict[str, JsonValue], Body(description=\"The case to report.\")], S, L) -> Dict[str, JsonValue]\n- @router.get(\"\", READ, summary=\"Page the vulnerability cases.\") async def list_cases(S, L, view: Optional[str] = None, state: Optional[str] = None, severity: Optional[str] = None, exploited: Optional[str] = None, advisory: Optional[str] = None, cursor: Optional[str] = None, limit: int = 50) -> Dict[str, JsonValue]\n- @router.get(\"/{advisory}\", READ, summary=\"Give one vulnerability case.\") async def case(advisory: str, S, L) -> Dict[str, JsonValue]\n- @router.get(\"/{advisory}/history\", READ, summary=\"Give every version of one vulnerability case.\") async def history(advisory: str, S, L) -> List[Dict[str, JsonValue]]\n- @router.patch(\"/{advisory}\", HANDLE, summary=\"Change the severity or the exploitation of one case.\") async def change(request: Request, advisory: str, payload: Annotated[Dict[str, JsonValue], Body(description=\"The severity and the exploitation.\")], S, L) -> Dict[str, JsonValue]\n- @router.post(\"/{advisory}/confirmation\", HANDLE, summary=\"Confirm one reported case.\") async def confirm(request: Request, advisory: str, payload: Annotated[Dict[str, JsonValue], Body(description=\"The severity and the exploitation.\")], S, L) -> Dict[str, JsonValue]\n- @router.post(\"/{advisory}/closure\", HANDLE, summary=\"Close one reported case.\") async def close(request: Request, advisory: str, S, L) -> Dict[str, JsonValue]\n- @router.post(\"/{advisory}/reports/{deadline}\", HANDLE, summary=\"Record one report of the CRA as sent.\") async def send_report(request: Request, advisory: str, deadline: str, S, L) -> Dict[str, JsonValue]\n- @router.post(\"/{advisory}/fix\", HANDLE, summary=\"Record the fix of one confirmed case.\") async def record_fix(request: Request, advisory: str, payload: Annotated[Dict[str, JsonValue], Body(description=\"The release, its time and the failing test.\")], S, L) -> Dict[str, JsonValue]\n- @router.post(\"/{advisory}/disclosure\", HANDLE, summary=\"Disclose one fixed case and publish its advisory.\") async def disclose(request: Request, advisory: str, S, L) -> Dict[str, JsonValue]\n- Behaviour kept:\n  - the author is request.headers.get(RoleGuard.HEADER, \"\");\n  - a body holding \"changed_by\" raises SEVulnerabilityCaseCreationInvalidChangedBy, SEVulnerabilityCaseChangeInvalidChangedBy or SEVulnerabilityCaseFixInvalidChangedBy (422);\n  - a Pydantic ValidationError is re-raised as RequestValidationError(error.errors(include_input=False, include_context=False));\n  - an unknown deadline raises RequestValidationError on loc (\"path\", \"deadline\");\n  - an advisory with no case raises SEVulnerabilityCaseNotFoundError (404).\nerp_devops.api.v1.github.user.feature (moved from api/v1/user_feature/user_feature.py): router = APIRouter(prefix=\"/v1/intake/user-features\", tags=[\"user-features\"]); list_user_features is unchanged.\nerp_devops.api.v1.github.user.ticket.ticket (moved from api/v1/user_ticket/user_ticket.py): router = APIRouter(prefix=\"/v1/intake/user-tickets\", tags=[\"user-tickets\"]); list_user_tickets, get_draft and get_user_ticket are unchanged.\nAfter AppFactory is rewired, the old modules api/v1/vulnerability_case/, user_feature/ and user_ticket/ are deleted. AppFactory stores vulnerability_case_service on app.state.\nTest helper module after the move (names unchanged): tests.api.v1.github.vulnerability_case.helpers: NOW, ROLE_HEADER, MAINTAINER, ADVISORY, OTHER_ADVISORY, UNKNOWN_ADVISORY, BASE, FAILING_TEST, PROBLEM_KEYS, RecordingAdvisories, as_role, when, build_service, is_problem, create_case, confirm_case, fix_body, fix_case, CHANGES, READS, OUTSIDERS.",
    "wave": 3
  },
  {
    "id": "K18",
    "title": "Convert the copy router to the FastAPI standard",
    "agent": "implementer",
    "depends_on": [
      "K06",
      "K11",
      "K01",
      "K02"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/v1/copy/copy.py"
    ],
    "brief": "Rewrite backend/devops/src/erp_devops/api/v1/copy/copy.py in the FastAPI standard of [D585](docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md). It already sits at the path of service/copy/copy.py, so rule 3 of [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md) is met; its tag becomes copies.\n\nHow to write it:\n- Replace the class CopiesRouter by the module-level router and the three endpoints pinned below (refresh, status, mcp_config), which keep their names, paths, summaries and behaviour.\n- Write _summary_of inside the two endpoints that use it. Write the constants as literals (\"simpleerp-copy\", \"X-SimpleERP-Run\", \"mcp/\", \"SECompanySourceNotFoundError\").\n- The function `status` keeps its name so that its operationId stays, so do not import `status` from fastapi.\n- Docstrings: a description, a `\\f` line, then Args, Returns and Raises. Log at INFO, and at ERROR before each raise.\n\nAs the class is removed, the application keeps building only once api/app.py includes `router`. AppFactory is the application task's file, so tests/api/v1/copy/test_wiring.py passes only after it. The tests written first are backend/devops/tests/api/v1/copy/. Do not edit them.\n\nInterface (the tests and the code meet on it): Shape of every router module (D585):\n- It holds only `router = APIRouter(...)` and the `async def` endpoints it decorates: no class, no helper function, no module constant and no module-level logger.\n- Each endpoint gets its services through `Annotated[<Service>, Depends(get_<x>_service)]` and its logger through `logger: Annotated[Logger, Depends(get_logger)]`, both from erp_devops.api.dependencies. These come after the parameters that have no default and before those that have one.\n- Each endpoint logs at INFO what it did. Its docstring holds a description, a line holding only `\\f`, then Google sections.\n- Each endpoint function keeps the name of the method it replaces, so that its operationId stays.\n- Each path, method, role (RoleGuard dependencies), status code, summary, parameter (name, order, Path/Query/Body constraints and description) and return annotation stays as in the class it replaces. The former private helpers are written inside the endpoints.\nerp_devops.api.dependencies, new provider: def get_copy_service(request: Request) -> CopyService, which returns request.app.state.copy_service. Existing providers kept: get_logger, get_audit_service and get_health_service.\nerp_devops.api.v1.platform.audit (moved from api/v1/audit/audit.py): router = APIRouter(prefix=\"/v1/audit\", tags=[\"audit\"]); async def list_audit(...) is unchanged.\nerp_devops.api.v1.platform.health (moved from api/v1/health/health.py): router = APIRouter(prefix=\"/v1/health\", tags=[\"health\"]); async def health(...) is unchanged.\nerp_devops.api.v1.copy.copy (replaces CopiesRouter, same file):\n- router = APIRouter(prefix=\"/v1/copies\", tags=[\"copies\"])\n- @router.post(\"\", summary=\"Refresh the masked copy of a run.\") async def refresh(payload: Annotated[Dict[str, JsonValue], Body(description=\"The company and run to copy.\")], copies: Annotated[CopyService, Depends(get_copy_service)], logger: Annotated[Logger, Depends(get_logger)]) -> JSONResponse\n  - The body is validated with RefreshRequest.\n  - Raises SECopyNotFoundError (404) when the cause of SECopyRefreshFailedError is named SECompanySourceNotFoundError.\n  - Re-raises SECopyRefreshFailedError (502) otherwise, and also raises it when the job saved no copy.\n  - Answers the CopySummary with 200.\n- @router.get(\"/{run_id}\", summary=\"Give the state of a copy.\") async def status(run_id: str, copies: <as above>, logger: <as above>) -> JSONResponse\n- @router.get(\"/{run_id}/mcp-config\", summary=\"Give the MCP configuration of a copy.\") async def mcp_config(run_id: str, request: Request, copies: <as above>, logger: <as above>) -> JSONResponse\n  - Raises SECopyReadRefusedError (409) when the copy is not ready.\n  - Answers McpConfig(mcpServers={\"simpleerp-copy\": McpServerEntry(type=McpServerEntry.TYPE_HTTP, url=f\"{request.base_url}mcp/\", headers={\"X-SimpleERP-Run\": run_id})}) dumped by alias.\n- The module does not import the name `status` from fastapi, since the endpoint holds that name. JSONResponse answers 200 by default.\nAfter AppFactory is rewired, the old modules api/v1/audit/ and api/v1/health/ are deleted. AppFactory stores copy_service on app.state.\nTest helper module used: tests.api.v1.agent.devops_agent.helpers (REPOSITORY, OTHER_CUSTOMER, OWN_CUSTOMER, build_client(folder: str) -> TestClient, a_run, a_right_change, a_read_request).",
    "done_when": "`uv run --package devops pytest backend/devops/tests/api/v1/copy/test_copy.py -n 2` passes (bare app with app.state.copy_service). `uv run ruff check backend/devops/src/erp_devops/api/v1/copy` and `uv run mypy backend/devops/src` pass. `grep -n 'class ' backend/devops/src/erp_devops/api/v1/copy/copy.py` finds nothing.",
    "interface": "Shape of every router module (D585):\n- It holds only `router = APIRouter(...)` and the `async def` endpoints it decorates: no class, no helper function, no module constant and no module-level logger.\n- Each endpoint gets its services through `Annotated[<Service>, Depends(get_<x>_service)]` and its logger through `logger: Annotated[Logger, Depends(get_logger)]`, both from erp_devops.api.dependencies. These come after the parameters that have no default and before those that have one.\n- Each endpoint logs at INFO what it did. Its docstring holds a description, a line holding only `\\f`, then Google sections.\n- Each endpoint function keeps the name of the method it replaces, so that its operationId stays.\n- Each path, method, role (RoleGuard dependencies), status code, summary, parameter (name, order, Path/Query/Body constraints and description) and return annotation stays as in the class it replaces. The former private helpers are written inside the endpoints.\nerp_devops.api.dependencies, new provider: def get_copy_service(request: Request) -> CopyService, which returns request.app.state.copy_service. Existing providers kept: get_logger, get_audit_service and get_health_service.\nerp_devops.api.v1.platform.audit (moved from api/v1/audit/audit.py): router = APIRouter(prefix=\"/v1/audit\", tags=[\"audit\"]); async def list_audit(...) is unchanged.\nerp_devops.api.v1.platform.health (moved from api/v1/health/health.py): router = APIRouter(prefix=\"/v1/health\", tags=[\"health\"]); async def health(...) is unchanged.\nerp_devops.api.v1.copy.copy (replaces CopiesRouter, same file):\n- router = APIRouter(prefix=\"/v1/copies\", tags=[\"copies\"])\n- @router.post(\"\", summary=\"Refresh the masked copy of a run.\") async def refresh(payload: Annotated[Dict[str, JsonValue], Body(description=\"The company and run to copy.\")], copies: Annotated[CopyService, Depends(get_copy_service)], logger: Annotated[Logger, Depends(get_logger)]) -> JSONResponse\n  - The body is validated with RefreshRequest.\n  - Raises SECopyNotFoundError (404) when the cause of SECopyRefreshFailedError is named SECompanySourceNotFoundError.\n  - Re-raises SECopyRefreshFailedError (502) otherwise, and also raises it when the job saved no copy.\n  - Answers the CopySummary with 200.\n- @router.get(\"/{run_id}\", summary=\"Give the state of a copy.\") async def status(run_id: str, copies: <as above>, logger: <as above>) -> JSONResponse\n- @router.get(\"/{run_id}/mcp-config\", summary=\"Give the MCP configuration of a copy.\") async def mcp_config(run_id: str, request: Request, copies: <as above>, logger: <as above>) -> JSONResponse\n  - Raises SECopyReadRefusedError (409) when the copy is not ready.\n  - Answers McpConfig(mcpServers={\"simpleerp-copy\": McpServerEntry(type=McpServerEntry.TYPE_HTTP, url=f\"{request.base_url}mcp/\", headers={\"X-SimpleERP-Run\": run_id})}) dumped by alias.\n- The module does not import the name `status` from fastapi, since the endpoint holds that name. JSONResponse answers 200 by default.\nAfter AppFactory is rewired, the old modules api/v1/audit/ and api/v1/health/ are deleted. AppFactory stores copy_service on app.state.\nTest helper module used: tests.api.v1.agent.devops_agent.helpers (REPOSITORY, OTHER_CUSTOMER, OWN_CUSTOMER, build_client(folder: str) -> TestClient, a_run, a_right_change, a_read_request).",
    "wave": 3
  },
  {
    "id": "K21",
    "title": "platform README and code graph after the kebab-case tag",
    "agent": "doc-writer",
    "depends_on": [
      "K13"
    ],
    "files": [
      "backend/platform/README.md",
      "backend/platform/.graphify/graph.svg",
      "backend/platform/.graphify/GRAPH_REPORT.md"
    ],
    "brief": "Update backend/platform/README.md for rule 1 of [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md): the health endpoint and AppFactory.TAGS carry the kebab-case tag `health`, the OpenAPI document changed only in its tags, and the Bruno collection keeps its requests/health/ folder. Follow the `readme` skill (TKT-29).\n\nWhere the README describes the router of api/v1/health/health.py, say that it mirrors service/health/health.py (D586 rule 3). Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/platform`.\n\nState nothing the code does not do (TKT-8).",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/platform` prints nothing. `grep -n '\"Health\"' backend/platform/README.md` finds nothing.",
    "interface": "",
    "wave": 3
  },
  {
    "id": "K19",
    "title": "Rewire AppFactory on the module routers, kebab-case TAGS, remove ResourceRouter and the old router packages, regenerate the OpenAPI snapshot",
    "agent": "implementer",
    "depends_on": [
      "K01",
      "K02",
      "K03",
      "K07",
      "K10",
      "K11",
      "K12",
      "K14",
      "K15",
      "K16",
      "K17",
      "K18"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/app.py",
      "backend/devops/src/erp_devops/api/v1/resource.py",
      "backend/devops/src/erp_devops/api/v1/budget/__init__.py",
      "backend/devops/src/erp_devops/api/v1/budget/budget.py",
      "backend/devops/src/erp_devops/api/v1/cost/__init__.py",
      "backend/devops/src/erp_devops/api/v1/cost/cost.py",
      "backend/devops/src/erp_devops/api/v1/quality/__init__.py",
      "backend/devops/src/erp_devops/api/v1/quality/quality.py",
      "backend/devops/src/erp_devops/api/v1/devops_agent/__init__.py",
      "backend/devops/src/erp_devops/api/v1/devops_agent/devops_agent.py",
      "backend/devops/src/erp_devops/api/v1/vulnerability_case/__init__.py",
      "backend/devops/src/erp_devops/api/v1/vulnerability_case/vulnerability_case.py",
      "backend/devops/src/erp_devops/api/v1/user_feature/__init__.py",
      "backend/devops/src/erp_devops/api/v1/user_feature/user_feature.py",
      "backend/devops/src/erp_devops/api/v1/user_ticket/__init__.py",
      "backend/devops/src/erp_devops/api/v1/user_ticket/user_ticket.py",
      "backend/devops/src/erp_devops/api/v1/audit/__init__.py",
      "backend/devops/src/erp_devops/api/v1/audit/audit.py",
      "backend/devops/src/erp_devops/api/v1/health/__init__.py",
      "backend/devops/src/erp_devops/api/v1/health/health.py",
      "backend/devops/tests/api/openapi-before.json"
    ],
    "brief": "Finish [D585](docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md) and [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md) in backend/devops/src/erp_devops/api/app.py.\n\napp.py:\n- Import the module-level `router` of each new module.\n- Build CopyService, CostService(store), QualityService(self.config.quality, store) and VulnerabilityCaseService once, as today, and store them on app.state as copy_service, cost_service, quality_service and vulnerability_case_service. The copy service is shared with CopyMcpServer; the vulnerability-case service is shared with the deadline alert job.\n- Include the 13 routers in the pinned order, and build no router class.\n- Rename TAGS to kebab case, with order and descriptions unchanged.\n- Keep the lifespan set after the last include_router, and the mounts.\n- Update the class docstring Notes, and the INFO log's router count (13, then the mounts).\n\nDeletions:\n- api/v1/resource.py, since no ResourceRouter subclass is left: all five routers were converted, so api/v1/routers/ is not created.\n- The old packages api/v1/budget/, cost/, quality/, devops_agent/, vulnerability_case/, user_feature/, user_ticket/, audit/ and health/, with their __init__.py.\n\nOpenAPI snapshot:\n- Regenerate backend/devops/tests/api/openapi-before.json with `uv run --package devops python -c \"import json; from erp_devops.api.app import AppFactory; from erp_models.configuration.platform.devops_config.devops_config import DevOpsConfig; print(json.dumps(AppFactory(DevOpsConfig()).build().openapi(), indent=2, sort_keys=True))\" > backend/devops/tests/api/openapi-before.json`.\n- Check it against `git show HEAD:backend/devops/tests/api/openapi-before.json` with a short script that removes every `tags`, `description` and top-level `tags` key from both and finds them equal. Only the tags change, plus the descriptions of the converted endpoints, which now end at `\\f`: every path, method, status code, body, problem, summary and operationId is unchanged (D585 Consequences).\n\nThe tests written first:\n- backend/devops/tests/api/ (test_app.py, test_dependencies.py, test_lifespan_run.py and the moved api/v1/ folders);\n- tests/conventions/routers/, tags/ and api_mirror/;\n- the updated tests/conventions/helpers.py, file_names/ and layouts/.\nDo not edit them. Report a blocking test in blocked_by (TKT-19).\n\nInterface (the tests and the code meet on it): erp_devops.api.dependencies keeps get_logger, get_company, get_health_service, get_request_service, get_user_ticket_service, get_user_feature_service, get_devops_agent_service, get_audit_service, get_budget_service, get_request_status_service and get_request_vote_service. It gains four module-level providers. Each logs at DEBUG \"Resolved the %s of the application.\" with its state name and returns that attribute of request.app.state:\n- def get_copy_service(request: Request) -> CopyService (app.state.copy_service; CopyService of erp_devops.service.copy.copy)\n- def get_cost_service(request: Request) -> CostService (app.state.cost_service; erp_devops.service.spend.cost)\n- def get_quality_service(request: Request) -> QualityService (app.state.quality_service; erp_devops.service.agent.quality)\n- def get_vulnerability_case_service(request: Request) -> VulnerabilityCaseService (app.state.vulnerability_case_service; erp_devops.service.github.vulnerability_case)\nerp_devops.api.app.AppFactory keeps its signatures: def __init__(self, config: DevOpsConfig, logger: Optional[Logger] = None) -> None; def build(self) -> FastAPI; @classmethod def create(cls) -> FastAPI.\n- build() also stores copy_service, cost_service, quality_service and vulnerability_case_service on app.state, beside logger, health_service, request_service, user_ticket_service, user_feature_service, devops_agent_service, audit_service, budget_service, request_status_service and request_vote_service.\n- It builds no router class. It includes the module-level `router` of api/v1/platform/health.py, request/request.py, github/user/feature.py, github/user/ticket/ticket.py, agent/devops_agent.py, platform/audit.py, copy/copy.py, spend/cost.py, spend/budget.py, agent/quality.py, request/status.py, request/vote.py and github/vulnerability_case.py, in this order.\n- It serves 49 endpoint routes, as today.\n- TAGS: ClassVar[List[Dict[str, str]]] names, in this order, health, intake-requests, user-features, user-tickets, agent-runs, agent-rights, audit, copies, costs, budgets, quality, request-statuses, request-votes and vulnerability-cases. Each keeps its description of today; for example vulnerability-cases is \"The vulnerability cases handled under the CRA (UC-F25-22).\"\n- Every operation of the OpenAPI document carries exactly one of these tags.\nOnce AppFactory is rewired, erp_devops.api.v1.resource and the old packages api/v1/budget, cost, quality, devops_agent, vulnerability_case, user_feature, user_ticket, audit and health are removed.\nTest helper modules used: tests.api.v1.agent.devops_agent.helpers (a_run and the rest, names unchanged); tests.api.v1.github.vulnerability_case.helpers (RecordingAdvisories, build_service, NOW and the rest, names unchanged).\nRepository state the convention tests then find:\n- no class of backend/ inherits from ResourceRouter, api/v1/resource.py is gone and api/v1/routers/ does not exist;\n- every file below api/v1/ but __init__.py has a service module at the same path;\n- every endpoint of devops and platform has exactly one kebab-case tag named in its service's AppFactory.TAGS.",
    "done_when": "`uv run --package devops pytest backend/devops/tests -n 2` passes, test_openapi.py included. `uv run pytest tests/conventions -n 2` passes. `uv run ruff check backend plugins sdk tests` and `uv run mypy backend/*/src backend/shared/*/src plugins/*/src sdk/src` pass. `grep -rn ResourceRouter backend` finds nothing. The comparison script shows the snapshot changed only in tags and descriptions.",
    "interface": "erp_devops.api.dependencies keeps get_logger, get_company, get_health_service, get_request_service, get_user_ticket_service, get_user_feature_service, get_devops_agent_service, get_audit_service, get_budget_service, get_request_status_service and get_request_vote_service. It gains four module-level providers. Each logs at DEBUG \"Resolved the %s of the application.\" with its state name and returns that attribute of request.app.state:\n- def get_copy_service(request: Request) -> CopyService (app.state.copy_service; CopyService of erp_devops.service.copy.copy)\n- def get_cost_service(request: Request) -> CostService (app.state.cost_service; erp_devops.service.spend.cost)\n- def get_quality_service(request: Request) -> QualityService (app.state.quality_service; erp_devops.service.agent.quality)\n- def get_vulnerability_case_service(request: Request) -> VulnerabilityCaseService (app.state.vulnerability_case_service; erp_devops.service.github.vulnerability_case)\nerp_devops.api.app.AppFactory keeps its signatures: def __init__(self, config: DevOpsConfig, logger: Optional[Logger] = None) -> None; def build(self) -> FastAPI; @classmethod def create(cls) -> FastAPI.\n- build() also stores copy_service, cost_service, quality_service and vulnerability_case_service on app.state, beside logger, health_service, request_service, user_ticket_service, user_feature_service, devops_agent_service, audit_service, budget_service, request_status_service and request_vote_service.\n- It builds no router class. It includes the module-level `router` of api/v1/platform/health.py, request/request.py, github/user/feature.py, github/user/ticket/ticket.py, agent/devops_agent.py, platform/audit.py, copy/copy.py, spend/cost.py, spend/budget.py, agent/quality.py, request/status.py, request/vote.py and github/vulnerability_case.py, in this order.\n- It serves 49 endpoint routes, as today.\n- TAGS: ClassVar[List[Dict[str, str]]] names, in this order, health, intake-requests, user-features, user-tickets, agent-runs, agent-rights, audit, copies, costs, budgets, quality, request-statuses, request-votes and vulnerability-cases. Each keeps its description of today; for example vulnerability-cases is \"The vulnerability cases handled under the CRA (UC-F25-22).\"\n- Every operation of the OpenAPI document carries exactly one of these tags.\nOnce AppFactory is rewired, erp_devops.api.v1.resource and the old packages api/v1/budget, cost, quality, devops_agent, vulnerability_case, user_feature, user_ticket, audit and health are removed.\nTest helper modules used: tests.api.v1.agent.devops_agent.helpers (a_run and the rest, names unchanged); tests.api.v1.github.vulnerability_case.helpers (RecordingAdvisories, build_service, NOW and the rest, names unchanged).\nRepository state the convention tests then find:\n- no class of backend/ inherits from ResourceRouter, api/v1/resource.py is gone and api/v1/routers/ does not exist;\n- every file below api/v1/ but __init__.py has a service module at the same path;\n- every endpoint of devops and platform has exactly one kebab-case tag named in its service's AppFactory.TAGS.",
    "wave": 4
  },
  {
    "id": "K20",
    "title": "devops README and code graph after the router conversion and the D586 moves",
    "agent": "doc-writer",
    "depends_on": [
      "K19",
      "K10"
    ],
    "files": [
      "backend/devops/README.md",
      "backend/devops/.graphify/graph.svg",
      "backend/devops/.graphify/GRAPH_REPORT.md"
    ],
    "brief": "Update backend/devops/README.md to the code after [D585](docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md) and [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md), in the shape of the `readme` skill (.claude/skills/readme/), as TKT-29 requires.\n\nWhat to update:\n- Every router is a module-level APIRouter with Depends providers of api/dependencies.py, and the routers sit at the paths of their services: api/v1/platform/{audit,health}.py, spend/{budget,cost}.py, agent/{devops_agent,quality}.py, github/vulnerability_case.py, github/user/feature.py, github/user/ticket/ticket.py, copy/copy.py and request/. There is no ResourceRouter.\n- The 14 kebab-case tags.\n- HealthDataGuard is in service/platform/utils/guard.py.\n- Fix every link that names a moved or removed file (the ones today near lines 340-344, 456, 483, 556, 614 and the tree near line 893), the Mermaid diagram and the Structure tree.\n- Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/devops`.\n\nWrite nothing the code does not do (TKT-8). backend/README.md is a container: the integration redraws it.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/devops` prints nothing. `grep -nE 'health_data_guard|ResourceRouter|api/v1/(budget|cost|quality|devops_agent|vulnerability_case|user_feature|user_ticket|audit|health)/' backend/devops/README.md` finds nothing.",
    "interface": "",
    "wave": 5
  },
  {
    "id": "K22",
    "title": "AGENT.md and the architecture pages: standard endpoints, kebab-case tags, api/v1 mirroring service/",
    "agent": "doc-writer",
    "depends_on": [
      "K19",
      "K10",
      "K01",
      "K02",
      "K03"
    ],
    "files": [
      "AGENT.md",
      "docs/technical/architecture/conventions.md",
      "docs/technical/architecture/repository-layout.md",
      "docs/technical/architecture/service-and-repository-layers.md"
    ],
    "brief": "Write the rules of [D585](docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md) and [D586](docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md) into the documents, and fix every mention of a moved file. These refine [D584](docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md) and [D582](docs/specs/06-decisions/technical/d582-folders-grouped-by-domain.md).\n\nAGENT.md:\n- Layout: the standard-endpoint bullet names api/v1/agent/devops_agent.py as its example, and states that api/v1/ mirrors service/ (api/v1/<domain>/<entity>.py for service/<domain>/<entity>.py; resource.py and routers/ are the only exceptions) and that each endpoint has one kebab-case tag, set once on APIRouter(tags=[...]).\n- File shape: the router path rule is reworded to the mirror of D586, and a router module holds no class.\n- Rules a test enforces: name tests/conventions/routers/, tags/ and api_mirror/ beside the existing ones.\n\ndocs/technical/architecture/conventions.md:\n- Add the three new tests (routers/, tags/, api_mirror/), each with what it fails on and its decision link.\n- Update the file_names/ entry for the deeper domain paths.\n\ndocs/technical/architecture/repository-layout.md: HealthDataGuard is in service/platform/utils/guard.py, health_data_guard/ leaves the devops target groups, and api/v1/ follows the domains of service/.\n\ndocs/technical/architecture/service-and-repository-layers.md: the example api/v1/budget/budget.py becomes api/v1/spend/budget.py.\n\nPlain British English, no em dashes. Do not touch docs/technical/delivery/ci-cd-and-stages.md or docs/technical/operations/devops.md, which T1.36 holds. The specifications in docs/specs/ are read-only.",
    "done_when": "`grep -nE 'health_data_guard|api/v1/devops_agent/|api/v1/budget/budget' AGENT.md docs/technical/architecture/*.md` finds nothing. `grep -nE 'tests/conventions/(routers|tags|api_mirror)/' AGENT.md docs/technical/architecture/conventions.md` finds each of the three in both files.",
    "interface": "",
    "wave": 5
  }
]
```

</details>
