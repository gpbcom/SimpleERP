# T1.46: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- A service package holds only `api`, `service`, `storage` and `utils`, and every operation on one entity is in one class and one file ([D581](../../specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md), [`AGENT.md`](../../../AGENT.md)).
- Entity folders are in the singular ([D580](../../specs/06-decisions/technical/d580-one-folder-per-entity.md)).
- The agents' URLs are unchanged (acceptance criterion 5 of [TICKET.md](TICKET.md)).
- No test-only exception: the convention tests judge the repository as it is ([the conventions page](../../technical/architecture/conventions.md)).
- One class per file, and at most five files per folder ([`AGENT.md`](../../../AGENT.md)).

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | Where the agent rights live | Methods of `DevOpsAgentRepository` | Keep `AgentRightRepository` | One repository manages two files |
| [D2](#d2) | How the rights reach the file | The inherited helpers with a path argument | A mixin or helper class | The generic CRUD stays the runs' |
| [D3](#d3) | The `DevOps` class names | Rename the classes | Rename the files, or add an exception to the test | Every importer changed |
| [D4](#d4) | The special spelling in the scanners | One `SPECIAL_WORDS` ClassVar | A copy per scanner, or a YAML catalogue | The entity scanner imports `ExceptionScanner` |
| [D5](#d5) | The file stem of a `DevOps` class | A `file_stem` method | Change `WORD_BOUNDARY`, or a second regex | `ShapeScanner` builds a scanner per check |
| [D6](#d6) | The PascalCase of a folder | A word-by-word lookup | A post-replace of `Devops` | None noted |
| [D7](#d7) | The rights fixture of the service tests | An alias of the repository fixture | Delete it | Less tidy than deleting it |
| [D8](#d8) | The twin models of `erp_models` | Keep `erp_models`'s copy | Keep the `devops` copy | Approved with the plan |

## <a id="d1"></a>D1: Where the agent rights live

**Chosen:** `create_right`, `read_right` and `list_rights` on `DevOpsAgentRepository` · **Where:** [`backend/devops/src/erp_devops/storage/devops_agent/devops_agent.py:264-298`](../../../backend/devops/src/erp_devops/storage/devops_agent/devops_agent.py#L264-L298) · **Source:** K02+K03+K10+K13 fix, the reviewer's round 1

| Option | For | Against |
| --- | --- | --- |
| ✅ Methods of `DevOpsAgentRepository` | D581: one class per entity, and the rights are records of the agent entity | The repository manages two files, so the README's "one file" is now wrong |
| Keep `AgentRightRepository` | Smaller diff | A twin folder `agent_right/` next to `devops_agent/`, which D581 forbids |

**Trade-off:** one repository with two files, in return for one class per entity.

**Revisit when:** the rights get their own lifecycle (update, delete), which would justify a separate entity.

## <a id="d2"></a>D2: How the rights reach the file

**Chosen:** the inherited `_read_lines(path)` and `_append(line, path)` · **Where:** [`backend/devops/src/erp_devops/storage/devops_agent/devops_agent.py:264-296`](../../../backend/devops/src/erp_devops/storage/devops_agent/devops_agent.py#L264-L296) · **Source:** worker K02+, accepted by the reviewer

| Option | For | Against |
| --- | --- | --- |
| ✅ The helpers with a path | They already take an optional path, so one copy of the file I/O | The generic `create`, `read` and `list` stay the runs' |
| A mixin or helper class | Separates the two files | A second class for one entity, against D581 |

**Trade-off:** a reader must know which methods are for the rights. **Revisit when:** a third record type is added to this entity.

## <a id="d3"></a>D3: The `DevOps` class names

**Chosen:** `DevOpsAgentService` and `DevOpsAgentRepository`, with a word-boundary rename of importers · **Where:** [`backend/devops/src/erp_devops/service/devops_agent/devops_agent.py:29`](../../../backend/devops/src/erp_devops/service/devops_agent/devops_agent.py#L29) · **Source:** workers K13 to K28

| Option | For | Against |
| --- | --- | --- |
| ✅ Rename the classes | Follows the file name and the ticket's `DevOps` spelling, and leaves the convention test as it is | Touches every importer |
| Rename the files to `devopsagent.py` | No class rename | Breaks the folder-names-the-entity reading of D580 |
| An exception in the convention test | Small | A test-only exception |

**Trade-off:** a wide mechanical rename for a tidy rule. **Revisit when:** another special word appears (see D4).

## <a id="d4"></a>D4: The special spelling in the scanners

**Chosen:** `SPECIAL_WORDS = {"devops": "DevOps"}` on `ExceptionScanner`, reused by the others · **Where:** [`tests/conventions/exceptions/exception_scanner.py:34`](../../../tests/conventions/exceptions/exception_scanner.py#L34) · **Source:** K30

| Option | For | Against |
| --- | --- | --- |
| ✅ One ClassVar | Defined once, a new word is one line | `EntityLayerScanner` imports `ExceptionScanner` |
| A copy in each scanner | No import | Three places to keep in step |
| A catalogue YAML file | Data out of Python (AGENT.md) | Not chosen by the worker, reason not recorded: open point |

**Trade-off:** a coupling between two scanners. **Revisit when:** the list outgrows a line or two.

## <a id="d5"></a>D5: The file stem of a `DevOps` class

**Chosen:** a public `file_stem` method · **Where:** [`tests/conventions/exceptions/exception_scanner.py:110-114`](../../../tests/conventions/exceptions/exception_scanner.py#L110-L114), called at [`tests/conventions/shapes/shape_scanner.py:125`](../../../tests/conventions/shapes/shape_scanner.py#L125) · **Source:** K30

| Option | For | Against |
| --- | --- | --- |
| ✅ A method that swaps the spelling before `WORD_BOUNDARY` | The file-name logic stays in one place, and the regex is unchanged | `ShapeScanner` builds a scanner instance for each check |
| Change `WORD_BOUNDARY` | One line | A harder regex |
| A second regex in `ShapeScanner` | Local | Duplicate logic |

**Trade-off:** one extra object per check. **Revisit when:** the scanner gets costly to build.

## <a id="d6"></a>D6: The PascalCase of a folder

**Chosen:** look each word up in `SPECIAL_WORDS`, else `capitalize()` · **Where:** [`tests/conventions/entities/entity_layer_scanner.py:103-105`](../../../tests/conventions/entities/entity_layer_scanner.py#L103-L105) · **Source:** K30

| Option | For | Against |
| --- | --- | --- |
| ✅ Word-by-word lookup | It cannot rewrite `Devops` inside another word | Needs the words split first |
| Post-replace `Devops` with `DevOps` | One line | Could touch a longer word |

**Trade-off:** none beyond D4's coupling. **Revisit when:** a word has a spelling that is not a single capital change.

## <a id="d7"></a>D7: The rights fixture of the service tests

**Chosen:** the rights fixture aliases `devops_agent_repository` · **Where:** [`backend/devops/tests/service/devops_agent/conftest.py`](../../../backend/devops/tests/service/devops_agent/conftest.py) · **Source:** the fix of round 1

| Option | For | Against |
| --- | --- | --- |
| ✅ An alias | Smaller diff in `test_devops_agent_rights_changes.py` | Two names for one object |
| Delete the fixture | One name | A larger diff |

**Trade-off:** a little redundancy for a smaller diff. **Revisit when:** the rights tests are next edited.

## <a id="d8"></a>D8: The twin models of `erp_models`

**Chosen:** keep `erp_models`'s `NoPayload`, `YamlCatalog` and `SEOperationNotSupportedError`, and delete the `devops` copies · **Where:** [`PLAN.md`](PLAN.md) · **Source:** the plan, approved by the person

| Option | For | Against |
| --- | --- | --- |
| ✅ Keep `erp_models`'s copy | One definition, as the models library demands | `devops` keeps its own 405 handler |
| Keep the `devops` copy | No change to the handler | Two copies of one model |

**Trade-off:** none recorded. **Revisit when:** the copies diverge in behaviour.

## 📝 Assumptions behind the choices

- Rights tests split into a behaviour class and a failure class in two files: supports [D1](#d1).
- The rights unsupported-operation test is dropped, since the right methods have no update or delete: supports [D1](#d1).
- The rights file is read and written through the path argument of the inherited helpers: supports [D2](#d2).
