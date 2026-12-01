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
repository), `update`, `delete` and `list`.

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
    Service->>Base: operation not supported
    Base->>Handler: SEOperationNotSupportedError
    Handler-->>Client: problem+json, status 405
```

1. **Five typed parameters.** `BaseService` takes `ResourceT`, `KeyT`, `CreateT`, `ChangeT` and `QueryT`, and
   `BaseRepository` takes `RecordT` and the same key, create, change and query types. The key must be `Hashable`. An
   entity with nothing to select uses `NoPayload` as its query type, as in [`no_payload.py`](../../models/src/erp_models/base/no_payload.py).
   See [`base_service.py`](src/erp_entities/service/base_service.py) and
   [`base_repository.py`](src/erp_entities/storage/base_repository.py).
2. **The base is abstract.** `create`, `get`, `update`, `delete` and `list` are abstract methods of `BaseService`, and
   `create`, `read`, `update`, `delete` and `list` of `BaseRepository`. A subclass that leaves one out cannot be
   instantiated. Both bases are async, so a subclass awaits its storage.
3. **A single resource is `get(None)`.** A resource with one instance per company, such as settings, is read with
   `get(None)`, and the router answers 404 when it returns `None`.
4. **An unsupported operation is refused by `_not_supported`.** A subclass that does not support an operation calls
   `self._not_supported("delete")` in [`base_service.py`](src/erp_entities/service/base_service.py). It logs the refusal
   at `ERROR`, then raises `SEOperationNotSupportedError` from [`erp_models`](../../models/src/erp_models/exceptions/errors/operations/operation_not_supported_errors.py).
5. **The 405 answer.** The exception reaches the `OperationNotSupportedHandler` of
   [`erp_context`](../context/src/erp_context/api/problems/operation_not_supported_handler.py), registered by each
   application, which answers problem+json with the status 405.
6. **Listing is ordered and paged.** `list` returns every matching record in order at the repository, and a
   `CursorPage` of resources at the service. The cursor is opaque: the service that pages encodes it, and the client only
   hands it back ([`cursor_page.py`](../../models/src/erp_models/paging/cursor_page.py)).
7. **Logging.** Both bases take an optional logger, defaulting to the logger of their module. Only the refusal is logged
   here, the operations of a subclass log what they do.

## 🕸️ Code graph

![graphify graph of backend/shared/entities](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the code of this folder, its tests left
out: each node is a module, a class, a function or a method, each colour a community of code that works together,
and a dashed edge a link graphify inferred rather than read. Its most connected nodes are `BaseService` and
`BaseRepository`, each with ten edges, the operations they declare and `_not_supported`; the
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
│   │   └── base_service.py            # BaseService: the five operations of a service
│   └── storage/
│       └── base_repository.py         # BaseRepository: the five operations of a repository
└── tests/                             # Mirrors src/erp_entities/, with stand-in entities
```

## 🚀 Usage

A subclass declares its types and implements the five operations. An operation the entity does not support calls
`_not_supported`:

```python
from typing import List, Optional

from erp_entities.service.base_service import BaseService
from erp_models.base.no_payload import NoPayload
from erp_models.paging.cursor_page import CursorPage


class SettingsService(BaseService[str, int, str, str, NoPayload]):
    async def create(self, payload: str) -> str:
        self._not_supported("create")

    async def get(self, key: int) -> Optional[str]:
        return "stored value"

    async def update(self, key: int, change: str) -> str:
        return change

    async def delete(self, key: int) -> None:
        self._not_supported("delete")

    async def list(self, query: NoPayload) -> CursorPage[str]:
        self._not_supported("list")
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
