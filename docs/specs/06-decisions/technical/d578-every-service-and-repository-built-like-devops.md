🏠 [Specs](../../README.md) › 📜 [Decisions](../README.md) › ⚙️ [Decisions: Technical](README.md) ›
📜 D578 Every service and repository built like devops's

# 📜 D578 Every service and repository built like devops's

**Status:** ✅ decided

## Context

[D576](d576-repository-layout-after-mega-trends.md) gives every service one `<Entity>Service` and one
`<Entity>Repository` per entity, on the abstract bases `BaseService` and `BaseRepository`. T1.39 built them in
`erp_entities` for the open product, and T1.40 converted the closed `devops` service on its own copies,
`erp_devops/entities/base_service.py` and `base_repository.py` ([D388](../vision/d388-hosted-edition-open-core.md)).
Building the eight services and four repositories of `devops`, T1.40 settled a shape that D576 does not state, and the
two editions already differ:

- **The bases.** Both are `BaseService[ResourceT, KeyT: Hashable, CreateT, ChangeT, QueryT]` and
  `BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT]`, subclasses of `ABC` with five
  `@abstractmethod async` operations: `create`, `get`, `update`, `delete`, `list` for a service, `create`, `read`,
  `update`, `delete`, `list` for a repository. The `devops` copies have no `__init__`, and their helper
  `_unsupported(operation)` logs at `ERROR` and returns the `SEOperationNotSupportedError` that the operation raises.
  The bases of `erp_entities` have an `__init__(logger)`, and their helper `_not_supported(operation)` raises by itself
  (`NoReturn`), with another message text.
- **The classes.** In `devops`, every service and repository defines its `__init__`, ending with
  `logger: Optional[Logger] = None`; each repository a service uses is a constructor parameter, built by default inside
  the constructor and named after its entity; an unsupported operation is `raise self._unsupported("<operation>")`,
  listed in the class's `Notes:`; blocking work sits in private sync helpers called through `asyncio.to_thread`; and
  each class has a parametrised test of its unsupported operations.
- **The tests.** No test of `tests/conventions/` checks any of these traits today: that the five operations are
  `async`, `get` against `read`, the unsupported helper and its body, the logger parameter, the injection of the
  repositories, the `Notes:` listing the commands and the unsupported operations, or the per-class test. And
  `ENTITY_LAYERS_PENDING` of `tests/conventions/helpers.py` still lists `devops`, so even the layer rules of T1.39 skip
  it.
- **The design page**, [The service and repository layers](../../../technical/architecture/service-and-repository-layers.md),
  still describes a raising `_not_supported` helper and `erp_context`'s `OperationNotSupportedHandler`, and says that the
  skips end with T1.40 for `devops`.

`platform` (T1.43) and every service after it would otherwise be built on bases that differ from the ones of `devops`,
and the next service would pick either shape.

## Options

- **Leave each edition its own shape.** Nothing changes, but the open product and `devops` diverge, and no test says
  which shape a new service takes.
- **Take the shape of `erp_entities`** (a base `__init__`, a raising `_not_supported`) and convert `devops` back to it.
  It undoes a converted service, and an operation whose helper raises by itself does not show its `raise` to the
  reader.
- **Take the shape of `devops` after T1.40 as the reference for every service and repository**, align the bases of
  `erp_entities` with the `devops` copies, build `platform` in it (T1.43), and enforce it everywhere with a test per
  trait (T1.44).
- **Share one copy of the bases between the editions.** `devops` may not link or copy AGPL code
  ([D388](../vision/d388-hosted-edition-open-core.md)), and the open product does not import the closed service, so
  each edition keeps its own copy: the alignment is about the shape, not about sharing classes.

## Choice

The third option: every service and every repository of SimpleERP, open and closed, is built in the shape of the
`devops` ones after T1.40, which is the reference, with these rules:

- **The bases.** `BaseService[ResourceT, KeyT: Hashable, CreateT, ChangeT, QueryT]` and
  `BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT]`, subclasses of `ABC`, have five
  `@abstractmethod async` operations: `create`, `get`, `update`, `delete` and `list` for a service, `create`,
  `read`, `update`, `delete` and `list` for a repository. A repository's `list` returns `List[RecordT]`, and the
  service builds the page. A base has no `__init__`.
- **Unsupported operations.** Each base has `_unsupported(operation) -> SEOperationNotSupportedError`, which logs at
  `ERROR` and **returns** the error. An unsupported operation's body is `raise self._unsupported("<operation>")`, its
  docstring has `Raises: SEOperationNotSupportedError: Always.`, and the class's docstring lists the unsupported
  operations under `Notes:`. The error family is `SEOperationError`, then `SEOperationNotSupportedError`, which the
  service's handler answers 405.
- **The constructor.** Every service and repository defines its `__init__`, whose last parameter is
  `logger: Optional[Logger] = None`, set by `self.logger = logger if logger else getLogger(__name__)`.
- **Repositories in a service.** Each repository a service uses is an `Optional[<X>Repository] = None` parameter of its
  constructor, built by default inside it (`self.requests = requests if requests else RequestRepository(...)`), in an
  attribute named after the entity (`requests`, `user_tickets`), never `repository`. The service passes its logger to
  the repositories it builds. A service may call the repository of another entity, and never takes a collaborator
  class: every helper is a private method.
- **Commands.** A command beyond the five operations is a named public method of the service, listed in the `Notes:`
  of its docstring. A repository has no public method other than the five, which
  take typed options since [D602](d602-repositories-have-five-operations-only.md).
- **Single resources and unused payloads.** A single resource answers `get(None)`, with `KeyT` `None`. `NoPayload`
  stands for a payload or a query the entity never takes.
- **Blocking work** sits in private sync helpers called through `asyncio.to_thread`. None of the five operations is a
  sync method.
- **Tests.** The tests mirror `src` per entity. Each service and repository has a parametrised
  `test_unsupported_operations.py` with `pytest.raises(SEOperationNotSupportedError)`; a repository's also asserts the
  `ERROR` log and that a refused `delete` keeps the record.
- **Wiring.** `api/dependencies.py` holds one `get_<entity>_service(request)` per service, which reads
  `request.app.state.<entity>_service`. The application factory builds each service once and registers the 405
  handler.
- **The bases of `erp_entities` are aligned with the `devops` copies**: `_unsupported` returns the error instead of
  `_not_supported` raising it, the base's `__init__` goes and each subclass sets its logger in its own constructor, and
  the message text and the docstring sections are the same. Each edition keeps its own page type (`CursorPage` of
  `erp_models` in the open product) and its own import of the error, since `devops` cannot import `erp_models`
  ([D388](../vision/d388-hosted-edition-open-core.md)).

## Decided by

The owner, on 1 December 2026, during phase P1, to be applied by
[T1.43](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-43) and
[T1.44](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-44).

## Consequences

- **T1.43 aligns `erp_entities` first**, its bases, their tests and its README, then builds the services and
  repositories of `platform` in this shape from the start.
- **T1.44 enforces it everywhere**, with one test of `tests/conventions/` per trait that a test can check, each failing
  on a fixture of its breach: the five operations `async`; `get` in a service and `read` in a repository; the
  `_unsupported` helper and the `raise self._unsupported(...)` body; the logger as the last constructor parameter;
  the injection of each repository a service uses; the `Notes:` listing the commands and the unsupported operations;
  and the per-class `test_unsupported_operations.py`. Every remaining service and repository is converted, `devops`
  leaves `ENTITY_LAYERS_PENDING`, so that the layer rules of T1.39 judge it too, and the design page
  [The service and repository layers](../../../technical/architecture/service-and-repository-layers.md) is brought up
  to date.
- **D576 stands**: this decision adds to its rules of the service and storage layers, and changes neither the layout
  nor the five operations.
- A new service needs no change to `tests/conventions/`: the shape is judged in every package, the closed one included.
- Rules out: a base with its own `__init__`, a helper that raises in place of the operation, a service or repository
  without a logger parameter, a service that builds a repository it cannot be given, an attribute named `repository`,
  and a public sync method among the five operations.

## Related

- [D576 Repository layout after mega-trends](d576-repository-layout-after-mega-trends.md): the one service and one
  repository per entity that this decision completes.
- [D388 Hosted edition: closed services around the open core](../vision/d388-hosted-edition-open-core.md): why
  `devops` keeps its own copies of the bases.
- [D577 No `Any` and no `object` in type annotations](d577-no-any-and-no-object-in-type-annotations.md): also applied
  by T1.44.
- [The service and repository layers](../../../technical/architecture/service-and-repository-layers.md)
- [P1 DevOps agents](../../00-vision/roadmap/phases/02-p1-devops-agents.md), epic E1.10

---

⬅️ [D577 No `Any` and no `object` in type annotations](d577-no-any-and-no-object-in-type-annotations.md) · ⬆️ [Up](README.md) · ➡️ [D579](d579-product-file-names-name-the-entity-not-the-layer.md)
