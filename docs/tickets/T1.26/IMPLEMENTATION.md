# T1.26: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- Every status change reaches the reporter in the app and by email, with the AI disclosed, from the catalogue and not from Python ([TICKET.md](TICKET.md), acceptance criterion 1; [`AGENT.md`](../../../AGENT.md), "Data and enums").
- A declined request is listed with no company or person name, and a company votes once ([TICKET.md](TICKET.md), criteria 6 and 7).
- 26 votes against a threshold of 25 study the request again ([TICKET.md](TICKET.md), criterion 8).
- One class per file, five Python files per folder at most, and one folder per entity ([`AGENT.md`](../../../AGENT.md), "File shape"; [D580](../../specs/06-decisions/technical/d580-one-folder-per-entity.md)).
- A file name names the entity, not the layer ([D579](../../specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md), [D584](../../specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md)).
- Every folder README explains its folder, and a changed folder updates it (TKT-29).
- A worker never edits another task's file (TKT-19).

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | Whether an event for an unknown or not allowed request raises or is skipped at the route | Route tests expect 200 with an empty list; the 422 body is checked through its `fields` key | Make the K12 service tests raise | The 422 check is looser than `is_problem`. |
| [D2](#d2) | How the layer-name scanner reads a folder named `request_status` | An early return in `_singular` for names ending in `status` | Special-case the `request_status` folder, or add `status` to the plural-ending exclusions | Any folder ending in `status` passes as singular. |
| [D3](#d3) | Where the status seeding helper of the API tests lives | A callable `RequestStatusSeeder` class in its own file, imported by both conftests | Duplicate the class in `request_vote/`, add a seed method to a test class, or edit `helpers.py` | The vote tests depend on a file of the status tests. |
| [D4](#d4) | Where the nested fixture factories of the status service tests go | Module-level functions in `seeding/seeding.py`; the fixtures return `functools.partial` of them | Helper classes, one per file; inline the setup in each test; `helpers.py` or `status_helpers/` beside the tests | The helpers are not classes as [`AGENT.md`](../../../AGENT.md) prefers. |
| [D5](#d5) | How the nested async decline helper is made a named unit | A `Decliner` class with `__call__`, in `support/decliner.py`; fixture values passed to its constructor | Put the class in `conftest.py`; add `helpers.py` beside the tests; move it to `tests/support/` | An extra folder and a longer constructor. |
| [D6](#d6) | How the builders of the storage tests are shared | Module-level functions `build_status`, `build_notice`, `build_webhook` and `build_vote` in the conftests, returned by the fixtures | One builder class per file; a lambda or `functools.partial` | A departure from the spirit of [`AGENT.md`](../../../AGENT.md). |
| [D7](#d7) | How the status, notice, vote and webhook flow is documented in the devops README | One How-it-works subsection with a flowchart | One section per feature, or a table of routes only | Less room per feature. |
| [D8](#d8) | How the event-to-status mapping is described | A bullet list that follows `RequestStatusService.record`, one bullet per event kind, with the refusal of a not-planned close without a reason | Keep the single prose sentence and only correct the event list | Some duplication in the section. |
| [D9](#d9) | Whether `PublicRequest` joins the list of entity-named files | Update the two tests to expect six entity-named files and leave `helpers.py` listing `PublicRequest` | Remove `PublicRequest` from `helpers.py` and rename the file; leave the tests at four | D579's text is behind the list. This is for the owner to confirm. |
| [D10](#d10) | How the new models are documented in the models README | One table in How it works, one row per kind (record, configuration, catalogue, request and response schema) | One paragraph per model, or a README section per domain folder | Short descriptions. |
| [D11](#d11) | How the eight routes are documented in Usage | Two tables, one per resource, with the roles from the router constants | One combined table, or no roles | Two places to update. |
| [D12](#d12) | Where the paging helpers of the services live | One `PagedService` base | Keep a copy in each service | Every paged service now depends on one base class. |
| [D13](#d13) | Where the clock of the services lives | One `Clock` class in `utils/clock/` | Keep a clock in each service | A new small class used by the services. |
| [D14](#d14) | Where the company of the caller is read | One `get_company` dependency, refusing a missing header with 403 | Keep `_company_of` in each router | The header is trusted as the role header is. |
| [D15](#d15) | Where the one `ListPage(` call lives | An optional `facets` argument on `_page`, called by `_filtered_page` | Build the `ListPage` in `_filtered_page`, or keep the three `_page` overrides | One more optional parameter. |
| [D16](#d16) | Where the GitHub read helpers of the user services live | A new generic `UserIssueService` base | Put them in `PagedService`, or a mixin class | One more file and a layer of inheritance. |
| [D17](#d17) | What `VIEWS` and `FACETS` are on `PagedService` | Empty-tuple `ClassVar` defaults | Abstract `ClassVar`s, or constructor arguments | `_view_of` raises IndexError if a subclass forgets `VIEWS`. |
| [D18](#d18) | How the README names the new bases | Two bullets under the `PagedService` entry and the `bases/` tree line extended in place | Rewrite the paragraph as one list, or a separate section for `UserIssueService` | A longer tree line. |
| [D19](#d19) | How the logger-passing scanner recognises a logger argument | A dotted-name match over each file's AST | A regex over the source text, or reuse `LoggerArgumentScanner` | Aliases of the logger are not followed. |
| [D20](#d20) | Which folders the logger-passing test scans | A `SCANNED` class variable with a second one giving the reason | Scan every `src` folder now, or hard-code the folder in the scanner | Only `backend/devops/src` is protected until a later ticket. |
| [D21](#d21) | How the classes of the devops service get their logger | Each class makes its own logger, the optional parameter stays | Remove the parameter from the constructors | The log name is the class's module, not the service logger. |

## <a id="d1"></a>D1: Whether an event for an unknown or not allowed request raises or is skipped at the route

**Chosen:** Route tests expect 200 with an empty list; the 422 body is checked through its `fields` key · **Where:** [`test_events.py`](../../../backend/devops/tests/api/v1/request/status/test_events.py) · **Source:** K07

| Option | For | Against |
| --- | --- | --- |
| ✅ Route tests expect 200 with an empty list; the 422 body is checked through its `fields` key | The API tests now agree with the K12 service tests, which skip without an error ([`_apply`](../../../backend/devops/src/erp_devops/service/request/status.py#L321) logs and returns None). | Changing the service tests would have altered a behaviour K12 had settled. |
| Make the K12 service tests raise | None reported beyond the review of the task. | Adding `fields` to the keys `is_problem` knows needs `helpers.py`, which K07 did not own (TKT-19). |

**Trade-off:** The 422 check is looser than `is_problem`.

**Revisit when:** `helpers.py` is opened for a later ticket.

## <a id="d2"></a>D2: How the layer-name scanner reads a folder named `request_status`

**Chosen:** An early return in `_singular` for names ending in `status` · **Where:** [`layer_name_scanner.py:76-79`](../../../tests/conventions/file_names/layer_name_scanner.py#L76-L79) · **Source:** K10

| Option | For | Against |
| --- | --- | --- |
| ✅ An early return in `_singular` for names ending in `status` | General and simple, and it covers the new `request_status` and `request_vote` folders without a list to maintain. | Any folder ending in `status` is read as singular, not only this one. A name-specific rule would not cover a later entity. |
| Special-case the `request_status` folder, or add `status` to the plural-ending exclusions | None reported beyond the review of the task. | A special case would have to be extended for each new entity ending in `status`. |

**Trade-off:** Any folder ending in `status` passes as singular.

**Revisit when:** a folder ending in `status` is a real plural.

## <a id="d3"></a>D3: Where the status seeding helper of the API tests lives

**Chosen:** A callable `RequestStatusSeeder` class in its own file, imported by both conftests · **Where:** [`seeder.py`](../../../backend/devops/tests/api/v1/request/status/seeder.py), [`request/vote/conftest.py:39`](../../../backend/devops/tests/api/v1/request/vote/conftest.py#L39) · **Source:** K07

| Option | For | Against |
| --- | --- | --- |
| ✅ A callable `RequestStatusSeeder` class in its own file, imported by both conftests | One class per file follows [`AGENT.md`](../../../AGENT.md) (File shape), and the tests keep calling `seed(id, ticket)` unchanged. One class serves both folders. | The vote folder imports from the status folder. Duplication would avoid that but would keep two copies. |
| Duplicate the class in `request_vote/`, add a seed method to a test class, or edit `helpers.py` | None reported beyond the review of the task. | `helpers.py` was not K07's file. |

**Trade-off:** The vote tests depend on a file of the status tests.

**Revisit when:** a third API test folder needs it, when it could move to a shared test folder.

## <a id="d4"></a>D4: Where the nested fixture factories of the status service tests go

**Chosen:** Module-level functions in `seeding/seeding.py`; the fixtures return `functools.partial` of them · **Where:** [`seeding.py`](../../../backend/devops/tests/service/request/status/seeding/seeding.py), [`conftest.py:98-110`](../../../backend/devops/tests/service/request/status/conftest.py#L98-L110) · **Source:** K05

| Option | For | Against |
| --- | --- | --- |
| ✅ Module-level functions in `seeding/seeding.py`; the fixtures return `functools.partial` of them | The fixtures keep their call signature, so the five test files are unchanged, and the pattern matches the existing tests `helpers.py`. | Functions are not classes, and `seeding/` mirrors no source folder (review follow-up). |
| Helper classes, one per file; inline the setup in each test; `helpers.py` or `status_helpers/` beside the tests | None reported beyond the review of the task. | A sixth Python file in the folder broke the five-file limit, and a `status_` prefix broke the repeated-prefix rule. |

**Trade-off:** The helpers are not classes as [`AGENT.md`](../../../AGENT.md) prefers.

**Revisit when:** the follow-up on test builders is taken.

## <a id="d5"></a>D5: How the nested async decline helper is made a named unit

**Chosen:** A `Decliner` class with `__call__`, in `support/decliner.py`; fixture values passed to its constructor · **Where:** [`decliner.py:18`](../../../backend/devops/tests/service/request/vote/support/decliner.py#L18), [`conftest.py`](../../../backend/devops/tests/service/request/vote/conftest.py) · **Source:** K06

| Option | For | Against |
| --- | --- | --- |
| ✅ A `Decliner` class with `__call__`, in `support/decliner.py`; fixture values passed to its constructor | A class in its own file follows one class per file, and the folder stays within five files. | It needs a new `support/` sub-folder that mirrors no source folder, and the constructor must take company, reporter, title, reason and date, because importing them from `conftest.py` would be circular. |
| Put the class in `conftest.py`; add `helpers.py` beside the tests; move it to `tests/support/` | None reported beyond the review of the task. | A class in `conftest.py` breaks one class per file, `helpers.py` would be a sixth file, and `tests/support/` was outside the files allowed. |

**Trade-off:** An extra folder and a longer constructor.

**Revisit when:** the follow-up on test builders is taken.

## <a id="d6"></a>D6: How the builders of the storage tests are shared

**Chosen:** Module-level functions `build_status`, `build_notice`, `build_webhook` and `build_vote` in the conftests, returned by the fixtures · **Where:** [`status/conftest.py:39`](../../../backend/devops/tests/storage/request/status/conftest.py#L39), [`vote/conftest.py:26`](../../../backend/devops/tests/storage/request/vote/conftest.py#L26) · **Source:** K04

| Option | For | Against |
| --- | --- | --- |
| ✅ Module-level functions `build_status`, `build_notice`, `build_webhook` and `build_vote` in the conftests, returned by the fixtures | The folder stays within five files and the builders keep readable keyword defaults. | Module-level code in a conftest is off the no-module-level-code rule, though the scanner accepts it. |
| One builder class per file; a lambda or `functools.partial` | None reported beyond the review of the task. | One class per file would push the status folder past five Python files, and a lambda hides the defaults. |

**Trade-off:** A departure from the spirit of [`AGENT.md`](../../../AGENT.md).

**Revisit when:** the follow-up on test builders is taken.

## <a id="d7"></a>D7: How the status, notice, vote and webhook flow is documented in the devops README

**Chosen:** One How-it-works subsection with a flowchart · **Where:** [`backend/devops/README.md`](../../../backend/devops/README.md) · **Source:** K15

| Option | For | Against |
| --- | --- | --- |
| ✅ One How-it-works subsection with a flowchart | One diagram shows how the records relate, as TKT-29 asks of a README. | The detail of each rule sits in bullets, not in sections of its own. |
| One section per feature, or a table of routes only | None reported beyond the review of the task. | Per-feature sections would split a flow whose parts depend on each other. |

**Trade-off:** Less room per feature.

**Revisit when:** the flow grows past a page.

## <a id="d8"></a>D8: How the event-to-status mapping is described

**Chosen:** A bullet list that follows `RequestStatusService.record`, one bullet per event kind, with the refusal of a not-planned close without a reason · **Where:** [`status.py:419`](../../../backend/devops/src/erp_devops/service/request/status.py#L419), [`backend/devops/README.md`](../../../backend/devops/README.md) · **Source:** K15, review round 2

| Option | For | Against |
| --- | --- | --- |
| ✅ A bullet list that follows `RequestStatusService.record`, one bullet per event kind, with the refusal of a not-planned close without a reason | A reader can check each bullet against `record()` branch by branch. The first review found the prose claimed a `reopen` event that does not exist. | The list is longer, and the opening paragraph repeats item 1 (follow-up). |
| Keep the single prose sentence and only correct the event list | None reported beyond the review of the task. | A corrected sentence would still hide the branches. |

**Trade-off:** Some duplication in the section.

**Revisit when:** `record` gains an event kind: update the list.

## <a id="d9"></a>D9: Whether `PublicRequest` joins the list of entity-named files

**Chosen:** Update the two tests to expect six entity-named files and leave `helpers.py` listing `PublicRequest` · **Where:** [`helpers.py:58-59`](../../../tests/conventions/helpers.py#L58-L59), [`test_transition_removed.py`](../../../tests/conventions/layouts/test_transition_removed.py), [`test_layer_name_scanner.py`](../../../tests/conventions/file_names/test_layer_name_scanner.py) · **Source:** K10

| Option | For | Against |
| --- | --- | --- |
| ✅ Update the two tests to expect six entity-named files and leave `helpers.py` listing `PublicRequest` | It keeps the `PublicRequest` entity folder and file name, and D579 provides for such a list. | The D579 list widens from four to six paths, and [D579](../../specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md) still names only the first files. |
| Remove `PublicRequest` from `helpers.py` and rename the file; leave the tests at four | None reported beyond the review of the task. | Renaming would break the entity-folder rule and the suffix rule. |

**Trade-off:** D579's text is behind the list. This is for the owner to confirm.

**Revisit when:** the owner decides to record the addition in D579.

## <a id="d10"></a>D10: How the new models are documented in the models README

**Chosen:** One table in How it works, one row per kind (record, configuration, catalogue, request and response schema) · **Where:** [`backend/models/README.md`](../../../backend/models/README.md) · **Source:** K15

| Option | For | Against |
| --- | --- | --- |
| ✅ One table in How it works, one row per kind (record, configuration, catalogue, request and response schema) | A table is easy to scan against the folder tree. | Descriptions are short, and two lines are inexact: the AI disclosure and the release of `RequestStatus` (follow-up). |
| One paragraph per model, or a README section per domain folder | None reported beyond the review of the task. | Paragraphs per model would lengthen a README that lists many kinds. |

**Trade-off:** Short descriptions.

**Revisit when:** the models of the domain outgrow one table.

## <a id="d11"></a>D11: How the eight routes are documented in Usage

**Chosen:** Two tables, one per resource, with the roles from the router constants · **Where:** [`request_status.py:42-46`](../../../backend/devops/src/erp_devops/api/v1/request/status.py#L42-L46), [`request_vote.py:40-43`](../../../backend/devops/src/erp_devops/api/v1/request/vote.py#L40-L43) · **Source:** K15

| Option | For | Against |
| --- | --- | --- |
| ✅ Two tables, one per resource, with the roles from the router constants | Each resource's role rules sit next to its routes, and the roles come from the router constants. | Two tables to keep in step with the code. |
| One combined table, or no roles | None reported beyond the review of the task. | A combined table would mix the maintainer and owner roles. |

**Trade-off:** Two places to update.

**Revisit when:** a router changes its roles.

## <a id="d12"></a>D12: Where the paging helpers of the services live

**Chosen:** One `PagedService` base holding the page size bounds and the cursor encoding · **Where:** [`paged.py:16`](../../../backend/devops/src/erp_devops/service/bases/paged.py#L16), [`status.py:41`](../../../backend/devops/src/erp_devops/service/request/status.py#L41) · **Source:** plan change K16, approved by the person; the first review listed the duplicated `_encode`, `_offset_of`, `CURSOR_PREFIX` and `CURSOR_PATTERN`

| Option | For | Against |
| --- | --- | --- |
| ✅ One `PagedService` base | Five services carried the same helpers, and the review found them copied again in the status and vote services. [`AGENT.md`](../../../AGENT.md) says classes of one layer that share a public method name share a base class. | The status and vote services, and the three older ones, now depend on one base, so a change to the cursor reaches all of them. |
| Keep a copy in each service | The new services would not have touched the older ones. | The review marked the copy as a follow-up, and it grows with each service. |
| A paging helper in `utils/` (the review's other suggestion) | The helper stays outside the class tree. | Not chosen. No reason is recorded: open point. |

**Trade-off:** One cursor format for every service, in exchange for a shared base. The page builder itself is decided in [D15](#d15).

**Revisit when:** a service needs a different cursor, or the base grows past paging.

## <a id="d13"></a>D13: Where the clock of the services lives

**Chosen:** One `Clock` class, in its own folder · **Where:** [`clock.py:9`](../../../backend/devops/src/erp_devops/utils/clock/clock.py#L9), [`request.py:143`](../../../backend/devops/src/erp_devops/service/request/request.py#L143) · **Source:** plan change K16

| Option | For | Against |
| --- | --- | --- |
| ✅ One `Clock` class in `utils/clock/` | `utils/` is the layer several others share ([`AGENT.md`](../../../AGENT.md), "Layout"), and the `now` method takes a given source or reads the system time in UTC ([`clock.py:31`](../../../backend/devops/src/erp_devops/utils/clock/clock.py#L31)). Tests give a fixed clock. | The services take a `Callable` and wrap it, so the constructor argument keeps its old type. |
| Keep a `_now` in each service | No new class. | The same method was copied in each service, as the review noted. |

**Trade-off:** One more small class, for one place to read the time.

**Revisit when:** a service needs a clock the class does not give.

## <a id="d14"></a>D14: Where the company of the caller is read

**Chosen:** One `get_company` dependency, which refuses a missing or blank `X-SimpleERP-Company` header with 403 · **Where:** [`dependencies.py:35`](../../../backend/devops/src/erp_devops/api/dependencies.py#L35), [`request_status.py:134`](../../../backend/devops/src/erp_devops/api/v1/request/status.py#L134), [`request_vote.py:122`](../../../backend/devops/src/erp_devops/api/v1/request/vote.py#L122) · **Source:** plan change K16, with the review's note on `_company_of`

| Option | For | Against |
| --- | --- | --- |
| ✅ One `get_company` provider in `api/dependencies.py` | The routers had the same `_company_of` and `COMPANY_HEADER`. [`AGENT.md`](../../../AGENT.md) puts the `get_<x>` providers in `api/dependencies.py`. | The header is trusted as the role header is, since both are set upstream (an accepted assumption). |
| Keep `_company_of` in each router | Each router stays self-contained. | The copy was a review follow-up. |

**Trade-off:** One place to change, but the header carries no proof of its own.

**Revisit when:** the authentication of the service signs the header (T1.04, T1.23).

## <a id="d15"></a>D15: Where the one `ListPage(` call lives

**Chosen:** `_page` takes an optional `facets` argument, and `_filtered_page` calls it · **Where:** [`paged.py:59`](../../../backend/devops/src/erp_devops/service/bases/paged.py#L59), [`paged.py:129`](../../../backend/devops/src/erp_devops/service/bases/paged.py#L129) · **Source:** K19

| Option | For | Against |
| --- | --- | --- |
| ✅ Optional `facets` on `_page` | `ListPage(` appears once under `service/` and no service overrides `_page`. The default `{}` matches the earlier pages. | `_page` gets one more parameter. |
| Build the `ListPage` in `_filtered_page` | Keeps `_page` as it was. | A second place builds a `ListPage` beside `_page`, which the status and vote services still call. |
| Keep the three `_page` overrides | No change to the older services. | The `ListPage(` call stays in three places. |

**Trade-off:** One optional parameter, in exchange for one page builder.

**Revisit when:** a list needs a page shape that `ListPage` and its facets cannot give.

## <a id="d16"></a>D16: Where the GitHub read helpers of the user services live

**Chosen:** a new generic `UserIssueService` base file, with `user_tickets` and `requests` as annotated attributes the subclasses set · **Where:** [`user_issue.py:26`](../../../backend/devops/src/erp_devops/service/bases/user_issue.py#L26) · **Source:** K19

| Option | For | Against |
| --- | --- | --- |
| ✅ `UserIssueService` | The user ticket and user feature services hold the five helpers once. `RequestService` and the status and vote services do not carry GitHub helpers. The reviewer found it sound. | One file and a layer of inheritance. Its `__init__` only delegates to `super()`, as the convention scanners need a constructor (accepted). |
| Put the helpers in `PagedService` | No new file. | Every paged service, the request ones included, would carry GitHub helpers it never uses. |
| A mixin class | No inheritance below `PagedService`. | Named by the worker only. No reason against is recorded: open point. |

**Trade-off:** A subclass chain of three levels, in exchange for helpers that only the services that read GitHub carry.

**Revisit when:** a service that is not a GitHub reader needs one of the helpers.

## <a id="d17"></a>D17: What `VIEWS` and `FACETS` are on `PagedService`

**Chosen:** empty-tuple `ClassVar` defaults · **Where:** [`paged.py:44-45`](../../../backend/devops/src/erp_devops/service/bases/paged.py#L44-L45) · **Source:** K19

| Option | For | Against |
| --- | --- | --- |
| ✅ Empty-tuple defaults | The status and vote services set neither and need none. [`AGENT.md`](../../../AGENT.md) puts constants as `ClassVar`s above the constructor. | `_view_of` raises IndexError on `VIEWS[0]` ([`paged.py:101`](../../../backend/devops/src/erp_devops/service/bases/paged.py#L101)) if a subclass that calls it forgot `VIEWS`. Every service that calls it sets `VIEWS`. The reviewer accepted it and logged a follow-up. |
| Abstract `ClassVar`s | Named by the worker only: open point. | No reason against is recorded: open point. |
| Pass them to the constructor | Named by the worker only: open point. | The subclasses already declare them as `ClassVar`s ([`request.py:106`](../../../backend/devops/src/erp_devops/service/request/request.py#L106)). |

**Trade-off:** A silent default, in exchange for no empty settings in the services that do not list.

**Revisit when:** a subclass is added that calls `_view_of`, or the follow-up on `_view_of(None)` is done.

## <a id="d18"></a>D18: How the README names the new bases

**Chosen:** two bullets under the `PagedService` entry, and the `bases/` tree line extended in place · **Where:** [`README.md:273-281`](../../../backend/devops/README.md#L273-L281) · **Source:** K20

| Option | For | Against |
| --- | --- | --- |
| ✅ Two bullets and a longer tree line | Smallest diff that keeps the bullet structure. The reviewer found it accurate. | The tree line is longer and may wrap past the width of the others. |
| Rewrite the paragraph as one list | One consistent list. | A larger diff for the same content. |
| A separate section for `UserIssueService` | Room for detail. | Named by the worker only. No reason against is recorded: open point. |

**Trade-off:** A tree line that is longer than its neighbours, for a small diff.

**Revisit when:** the bases grow further and the paragraph no longer fits as bullets.

## <a id="d19"></a>D19: How the logger-passing scanner recognises a logger argument

**Chosen:** match the dotted name (`logger`, `self.logger`) of each positional and keyword argument over the AST of each file · **Where:** [`logger_passing_scanner.py:50-53`](../../../tests/conventions/logger_passing/logger_passing_scanner.py#L50-L53) · **Source:** K24

| Option | For | Against |
| --- | --- | --- |
| ✅ AST, dotted names | Exact on keyword and positional arguments, and it gives line numbers ([`logger_passing_scanner.py:63`](../../../tests/conventions/logger_passing/logger_passing_scanner.py#L63)). | Does not follow an alias of the logger. |
| A regex over the source text | Named by the worker: open point on its merits. | No reason against is recorded: open point. |
| Reuse `LoggerArgumentScanner` | Named by the worker: open point on its merits. | No reason against is recorded: open point. |

**Trade-off:** an aliased logger (`log = self.logger; Thing(log)`) is missed, for an exact match on every call that is written plainly.

**Revisit when:** a class is found built through an alias, or the ticket that extends the scan to other packages is planned.

## <a id="d20"></a>D20: Which folders the logger-passing test scans

**Chosen:** a `SCANNED` class variable, with `NOT_SCANNED_YET` giving the reason the other packages are left out · **Where:** [`test_logger_passing.py:12-16`](../../../tests/conventions/logger_passing/test_logger_passing.py#L12-L16) · **Source:** K24

| Option | For | Against |
| --- | --- | --- |
| ✅ A class variable, devops only | Other packages still pass loggers, so scanning them would fail. Extending it later is a one-line change. | The other packages are not protected yet. |
| Scan all `src` folders now | Covers every package at once. | `backend/platform`, `backend/shared/outbox` and `backend/shared/testing` still pass loggers, so it fails now. |
| Hard-code the folder in the scanner | Named by the worker: open point on its merits. | [`AGENT.md`](../../../AGENT.md) puts constants as `ClassVar`s: the folders would sit in the wrong class. |

**Trade-off:** only the devops service is held to the rule, until the ticket that converts the other packages.

**Revisit when:** that ticket is opened (follow-up K24 in [EXPLAIN.md](EXPLAIN.md)).

## <a id="d21"></a>D21: How the classes of the devops service get their logger

**Chosen:** each class makes its own logger with `getLogger(__name__)`, constructors keep their optional `logger` parameter, and callers drop the argument · **Where:** [`api/app.py:207-210`](../../../backend/devops/src/erp_devops/api/app.py#L207-L210), [`service/request/status.py:104`](../../../backend/devops/src/erp_devops/service/request/status.py#L104) · **Source:** K24

| Option | For | Against |
| --- | --- | --- |
| ✅ Own logger, parameter kept | Matches the Logging section of [`AGENT.md`](../../../AGENT.md) and the person's rule. | The log name is now the class's module, not the service logger. |
| Remove the parameter from the constructors | Named by the worker: open point on its merits. | Departs from the constructor shape [`AGENT.md`](../../../AGENT.md) gives (`logger` as the last optional argument). |

**Trade-off:** the logger name changes for the lines of these classes, and the root handlers of [`conf/logger.yaml`](../../../backend/devops/conf/logger.yaml) still catch every line, as the review checked.

**Revisit when:** the logger parameter is removed from [`AGENT.md`](../../../AGENT.md) for every class.

## 📝 Assumptions behind the choices

- The company comes from the `X-SimpleERP-Company` header, trusted as `X-SimpleERP-Role` already is: supports [D14](#d14).
- "Studied" is delivered as a status although E-F25-09 leaves it out: no choice above depends on it.
- `UserIssueService` has its own `__init__(logger)` that calls `super()`, because it only delegates and the convention scanners need a constructor: supports [D16](#d16).
- The API and `openapi-before.json` were not touched by K19, as `test_openapi.py` passes: supports [D15](#d15).
- The README helpers were named without re-reading the bodies, and the redrawn graph is unchanged: supports [D18](#d18).
- K24: the uv package is `devops`, and services keep their `super().__init__(repo, logger)` calls because they build no other class: supports [D21](#d21).
- K24: the scanner treats a CapWords callee or `cls` as a class build, which is exact for this code: supports [D19](#d19).
