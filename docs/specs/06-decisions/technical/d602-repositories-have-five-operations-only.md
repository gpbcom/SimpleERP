🏠 [Specs](../../README.md) › 📜 [Decisions](../README.md) › ⚙️ [Decisions: Technical](README.md) ›
📜 D602 A repository has only `create`, `read`, `update`, `delete` and `list`

# 📜 D602 A repository has only `create`, `read`, `update`, `delete` and `list`

**Status:** ✅ decided

## Context

[D578](d578-every-service-and-repository-built-like-devops.md) gave every repository five operations.
[D581](d581-a-service-package-holds-only-its-layers-and-utils.md) then let the other records of an entity have named
methods in the same class, such as `list_rights` of `DevOpsAgentRepository`. On 10 December 2026, in the working tree
of [T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53), eight repositories of `devops` have 58 such
methods, and `RequestStatusRepository` alone has 20. The two repositories of the shared libraries,
`MeteringServerRepository` and `CountryPackRepository`, have five methods with other names, and no repository base.

## Options

- **Keep the named methods.** Each one has an exact signature, but every repository has its own list of methods.
- **Five operations, with untyped options** (`*args: Any, **kwargs: Any`). One shape, but it breaks
  [D577](d577-no-any-and-no-object-in-type-annotations.md), and a wrong option is found only when the code runs.
- **Five operations, with the options of each repository typed by a `TypedDict`.** One shape, and mypy refuses a
  missing, wrong or unknown option. A repository with many kinds of results needs one `@overload` for each.

## Choice

The third option: **the public methods of a repository are `create`, `read`, `update`, `delete` and `list`, and nothing
else.** What another method did is an option of one of the five:

```python
rights = await self.agents.list(record=AgentRecord.RIGHT, repository="gpbcom/SimpleERP")
```

- **The bases take options.** Each operation of `BaseRepository` ends with `**kwargs: Unpack[RepositoryOptions]`, an
  empty `TypedDict`. The key of `read` and the query of `list` become optional. There is no `*args`, because every
  option is named. `EntityOperations` and `BaseService` do not change.
- **A repository that needs options overrides the operation** with `@override` and its own `TypedDict`:
  `**kwargs: Unpack[AgentListOptions]`. One `@overload` per kind of result gives each call its exact type.
- **`record` says what to return**, when it is not the main record of the entity. It is a `StrEnum`, and a `match`
  sends each case to a private helper. It is needed because several reads take the same arguments: the rating, the
  offer choice and the offer notice of a request are all read with a request and a company.
- **`create` needs no option.** The type of what is given says what to create, and a list creates several at once, in
  one statement.
- **A read that locks the row** is `read(key, for_update=True)`.
- **The layout**, in each folder of `storage/` whose repositories take options:

  | Path | Holds |
  | --- | --- |
  | `storage/agent/devops_agent.py` | `DevOpsAgentRepository` |
  | `storage/agent/internals/enums.py` | `AgentRecord`, the kinds of results of the repositories of this folder |
  | `storage/agent/internals/devops_agent/read.py` | `AgentReadOptions` |
  | `storage/agent/internals/devops_agent/list.py` | `AgentListOptions` |
  | `storage/bases/internals/options.py` | `RepositoryOptions`, for the bases of `devops`. `erp_entities` has its own |

  One `TypedDict` per file, in `internals/<entity>/<operation>.py`. `request/` holds three repositories, so it has
  `internals/request/`, `internals/status/` and `internals/vote/`.
- **`internals/` is private to its folder**, but for `enums.py`, which the services import to say what they want, and
  for the bases' `internals/options.py`, whose `RepositoryOptions` each option `TypedDict` extends.
- **The shared libraries follow.** `CountryPackRepository` and `MeteringServerRepository` take the base of
  `erp_entities`:

  | Today | Becomes |
  | --- | --- |
  | `MeteringServerRepository.check_budget` | `read` |
  | `MeteringServerRepository.reserve` | `create` |
  | `MeteringServerRepository.settle` | `update` |
  | `MeteringServerRepository.release` | `delete` |
  | `CountryPackRepository.get` | `read`, now `async` |

- **The services keep their named commands** (D578). Only their calls to the repositories change.

## Decided by

The owner, on 10 December 2026, during phase P1, who asked that the repositories have only these five methods, that the
`list_rights` method should not exist, and that the options be strongly typed by `TypedDict`s in an `internals` folder.
The owner approved the same day the layout above, the empty `TypedDict` in the bases in place of `Any`, the `record`
option and its enums, the two shared libraries, and the order of the tickets.

The rule is applied by [T1.76](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-76).

## Consequences

- **Revises [D581](d581-a-service-package-holds-only-its-layers-and-utils.md)** for the repositories: the other records
  of an entity are options of the five operations, no longer named methods. One class and one file per entity stand.
- **Completes [D578](d578-every-service-and-repository-built-like-devops.md)**: the bases gain their options.
- **An exception to [D576](d576-repository-layout-after-mega-trends.md)**: the enums of `internals/` are not in
  `erp_models`, because they only serve the storage layer.
- **Keeps [D577](d577-no-any-and-no-object-in-type-annotations.md) and
  [D590](d590-no-json-dictionaries-in-public-signatures.md)**: no `Any`, and no plain dictionary. A `TypedDict` used as
  the options of an operation is not a dictionary in a signature: each option is a named argument with its type.
- **The behaviour, the SQL statements and the HTTP contract do not change.**
- **Tests of `tests/conventions/` fail on**: a public method of a repository other than the five; an option that no
  `TypedDict` types; a `TypedDict` of options outside `internals/`; an import of `internals/`, but for `enums.py`, from
  outside its folder. The tests on logs leave out the `@overload` stubs, which have no body. Each stub has its own
  docstring, what that overload does with its `Args:` and `Returns:`, judged by the docstring tests like any other.
- **T1.76 runs after [T1.57](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-57)**, which takes the
  conversions out of the same repositories, and before T1.75, T1.55, T1.29, T1.30 and T1.31, so that new operations are
  written in this form. T1.53 ends as it was planned, with its named methods.
- **`AGENT.md`, [the service and repository layers](../../../technical/architecture/service-and-repository-layers.md)
  and [the conventions page](../../../technical/architecture/conventions.md) are updated by T1.76**, with the code.
- Rules out: a named method in a repository, and an untyped option.
- **Assumption**, the most conservative option where the owner did not say (TKT-8): `OutboxStore` and
  `RequestContextStore` are not repositories, and keep their methods. One runs the event queue, the other holds the
  context of the current request. The owner approved it with the layout.

## Related

- [D578 Every service and repository built like devops's](d578-every-service-and-repository-built-like-devops.md): the
  five operations.
- [D581 A service package holds only its layers and
  `utils/`](d581-a-service-package-holds-only-its-layers-and-utils.md): one class and one file per entity.
- [D601 One storage library, `common-storage-lib`](d601-common-storage-lib-and-no-json-in-postgresql.md): the tables
  and the adapters that the repositories use.
- [P1 DevOps agents](../../00-vision/roadmap/phases/02-p1-devops-agents.md), epic E1.10

---

⬅️ [D601 One storage library, `common-storage-lib`, and no JSON in PostgreSQL](d601-common-storage-lib-and-no-json-in-postgresql.md) ·
⬆️ [Up](README.md) ·
➡️ [D603 The tests run the same way locally and in the CI](d603-tests-run-the-same-way-locally-and-in-the-ci.md)
