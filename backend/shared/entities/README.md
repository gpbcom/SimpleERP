<p align="center">
  <h1 align="center">🧩 erp_entities</h1>
</p>

<p align="center">
  <img alt="Python 3.13" src="https://img.shields.io/badge/python-3.13-3776AB?logo=python&logoColor=white">
  <img alt="uv" src="https://img.shields.io/badge/packages-uv-DE5FE9">
  <img alt="Tests: pytest" src="https://img.shields.io/badge/tests-pytest-0A9EDC?logo=pytest&logoColor=white">
  <img alt="Licence AGPL-3.0" src="https://img.shields.io/badge/licence-AGPL--3.0-663399">
</p>

<p align="center">
  <b>erp_entities</b> is the library of the <b>abstract repository and service bases</b> every SimpleERP entity builds
  on. Each entity has the <b>same five operations</b>, called the same way, and an operation it does not support is
  <b>refused plainly</b>, with a 405 answer, never by a crash.
</p>

> [!NOTE]
> **Status:** built by [T1.39](../../../docs/tickets/T1.39/TICKET.md). It holds `BaseRepository` and `BaseService`, the
> two generic bases. The services adopt them in T1.40 and T1.43, and the closed services keep their own copies, as
> [D388](../../../docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) requires.

## 📑 Table of contents

- [🔭 Overview](#-overview)
- [💼 Business logic](#-business-logic)
- [⚙️ How it works](#️-how-it-works)
- [🕸️ Code graph](#️-code-graph)
- [📁 Structure](#-structure)
- [🚀 Usage](#-usage)
- [✅ Testing](#-testing)
- [📖 Related documentation](#-related-documentation)

## 🔭 Overview

`erp_entities` is the shared shape of the entities of SimpleERP. An entity is a business object such as a customer, a
sale or a setting. Its service answers the API and its repository stores it. Both are generic classes parameterised by
the types of the entity, so that every entity offers the same five operations: `create`, `get` (or `read` for a
repository), `update`, `delete` and `list`. A repository is built on `BaseRepository`, whose five operations
end with `**kwargs: Unpack[RepositoryOptions]`, so each entity passes its options by name; the key of `read` and the
query of `list` are optional.

The library sits in the shared layer of [D438](../../../docs/specs/06-decisions/technical/d438-repository-layout.md)
(see [Repository layout](../../../docs/technical/architecture/repository-layout.md)). It imports
[`erp_models`](../../models/README.md) for the error and the paging types, and nothing else of `backend/shared/`. The
services import it, one layer each: their `api` calls their `service`, and their `service` calls their `storage`
(see [Back end](../../../docs/technical/architecture/backend.md)).

| Delivers | Specification |
| --- | --- |
| The uniform operations of every entity, and the refusal of an unsupported one | [D576](../../../docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) |
| The paged listing that every `list` answers with | [`CursorPage`](../../models/src/erp_models/paging/cursor_page.py) |

## 💼 Business logic

- **One way to call every entity.** A developer, a plugin author and an operator meet the same five operations on every
  entity. Learning one service teaches all of them, and a new entity costs a subclass, not a new design
  ([D576](../../../docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)).
- **An unsupported operation is refused plainly.** A settings entity has no list, and a log entity has no delete. The
  operation answers a clear error that the API turns into a 405 problem, instead of an unexpected failure. The client
  learns what it may not do, and the company's data is not touched.
- **Each service keeps its own copy.** The closed services of the hosted edition take their own copies of these bases,
  so the open core stays free of their rules ([D388](../../../docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md)).
  The open product and the closed `devops` service share one shape ([D578](../../../docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md)),
  but not one class: the open product keeps its own page type, `CursorPage` of `erp_models`, and its own import of the
  error, while `devops` keeps its own copies of both.

## ⚙️ How it works

```mermaid
sequenceDiagram
    autonumber
    participant Client
    participant Router as api router
    participant Service as Entity service
    participant Base as BaseService
    participant Repository as Entity repository
    participant Store as BaseRepository
    participant Handler as 405 handler
    Client->>Router: request on an entity
    Router->>Service: create, get, update, delete or list
    Service->>Repository: the matching storage call
    Repository->>Store: BaseRepository operation
    Store-->>Service: record or CursorPage
    Service-->>Router: resource
    Router-->>Client: answer
    Service->>Base: _unsupported("delete")
    Base-->>Service: SEOperationNotSupportedError, logged at ERROR
    Service-->>Handler: raise SEOperationNotSupportedError
    Handler-->>Client: problem+json, status 405
```

1. **Five typed parameters.** `BaseService` takes `ResourceT`, `KeyT`, `CreateT`, `ChangeT` and `QueryT`, and
   `BaseRepository` takes `RecordT` and the same key, create, change and query types. The key must be `Hashable`. An
   entity with nothing to select uses `NoPayload` as its query type, as in [`no_payload.py`](../../models/src/erp_models/base/no_payload.py).
   See [`base.py`](src/erp_entities/service/base.py) and
   [`base.py`](src/erp_entities/storage/base.py).
2. **The base is abstract.** `create`, `get`, `update`, `delete` and `list` are abstract methods of `BaseService`, and
   `create`, `read`, `update`, `delete` and `list` of `BaseRepository` (D602: a repository has these five
   operations only). A subclass that leaves one out cannot be
   instantiated. Both bases are async, so a subclass awaits its storage. Neither base has an `__init__`.
3. **A single resource is `get(None)`.** A resource with one instance per company, such as settings, is read with
   `get(None)`, and the router answers 404 when it returns `None`.
4. **An unsupported operation is refused by `_unsupported`.** A subclass that does not support an operation runs
   `raise self._unsupported("delete")`. The helper, in [`base.py`](src/erp_entities/service/base.py), logs
   the refusal at `ERROR` and returns the `SEOperationNotSupportedError` from [`erp_models`](../../models/src/erp_models/exceptions/errors/operations/operation_not_supported_errors.py),
   which the operation raises. The helper never raises by itself.
5. **The 405 answer.** The exception reaches the `OperationNotSupportedHandler` of
   [`erp_context`](../context/src/erp_context/api/operation_not_supported/operation_not_supported.py), registered by each
   application, which answers problem+json with the status 405.
6. **Listing is ordered and paged.** `list` returns every matching record in order at the repository, and a
   `CursorPage` of resources at the service. The cursor is opaque: the service that pages encodes it, and the client only
   hands it back ([`cursor_page.py`](../../models/src/erp_models/paging/cursor_page.py)).
7. **Logging.** Each subclass sets `self.logger` in its own constructor, whose last parameter is
   `logger: Optional[Logger] = None`, defaulting to the logger of its module. Only the refusal is logged by the base, at
   `ERROR`; the operations of a subclass log what they do.

## 🕸️ Code graph

![graphify graph of backend/shared/entities](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the code of this folder, its tests left
out: each node is a module, a class, a function or a method, each colour a community of code that works together,
and a dashed edge a link graphify inferred rather than read. Its most connected nodes are `BaseService` and
`BaseRepository`, each with ten edges, the operations they declare and `_unsupported`; the
[graph report](.graphify/GRAPH_REPORT.md) lists its communities.

```bash
python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/entities
```

## 📁 Structure

```text
entities/
├── pyproject.toml                     # The uv package erp-entities
├── src/erp_entities/
│   ├── service/
│   │   └── base.py                    # BaseService: the five operations of a service (get, not read)
│   └── storage/
│       └── base.py                    # BaseRepository: the five operations of a repository (read, not get)
└── tests/                             # Mirrors src/erp_entities/, with stand-in entities
```

## 🚀 Usage

A subclass declares its types, sets its logger in its constructor and implements the five operations. An operation the
entity does not support runs `raise self._unsupported(...)`:

```python
from logging import Logger, getLogger
from typing import Optional

from erp_entities.service.base import BaseService
from erp_models.base.no_payload import NoPayload
from erp_models.paging.cursor_pages.cursor_page import CursorPage


class SettingsService(BaseService[str, int, str, str, NoPayload]):
    def __init__(self, logger: Optional[Logger] = None) -> None:
        self.logger = logger if logger else getLogger(__name__)

    async def create(self, payload: str) -> str:
        raise self._unsupported("create")

    async def get(self, key: int) -> Optional[str]:
        return "stored value"

    async def update(self, key: int, change: str) -> str:
        return change

    async def delete(self, key: int) -> None:
        raise self._unsupported("delete")

    async def list(self, query: NoPayload) -> CursorPage[str]:
        raise self._unsupported("list")
```

## ✅ Testing

```bash
uv run --package erp-entities pytest backend/shared/entities/tests -n 2
```

## 📖 Related documentation

- [D576, repository layout after mega-trends](../../../docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)
  for the uniform entity operations.
- [D438, repository layout](../../../docs/specs/06-decisions/technical/d438-repository-layout.md) for the place of the
  library.
- [D388, hosted edition](../../../docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) for the closed
  services' own copies.
- [Repository layout](../../../docs/technical/architecture/repository-layout.md) and
  [Back end](../../../docs/technical/architecture/backend.md).

<p align="center"><sub>Part of <a href="../../../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · AGPL-3.0</sub></p>
