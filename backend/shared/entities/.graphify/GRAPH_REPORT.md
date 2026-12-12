# Graph Report - entities

## Corpus Check
- 7 files · ~980 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 59 nodes · 81 edges · 19 communities (0 shown, 19 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 1 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- BaseService
- BaseRepository
- RepositoryOptions

## God Nodes (most connected - your core abstractions)
1. `BaseRepository` - 10 edges
2. `RepositoryOptions` - 10 edges
3. `BaseService` - 9 edges
4. `The abstract, generic base of every service. Attributes: logger (Logger):…` - 1 edges
5. `Build the error of an operation that the service does not support. Args:…` - 1 edges
6. `Create one resource. Args: payload (CreateT): What creates the resource.…` - 1 edges
7. `Get one resource. Args: key (KeyT): The key of the resource, or None for a…` - 1 edges
8. `Update one resource. Args: key (KeyT): The key of the resource. change…` - 1 edges
9. `Delete one resource. Args: key (KeyT): The key of the resource. Raises:…` - 1 edges
10. `List the resources that match a query. Args: query (QueryT): What selects the…` - 1 edges

## Surprising Connections (you probably didn't know these)
- `BaseRepository` --uses--> `RepositoryOptions`  [INFERRED]
  src/erp_entities/storage/base.py → src/erp_entities/storage/internals/options.py

## Import Cycles
- None detected.

## Communities (19 total, 19 thin omitted)

## Knowledge Gaps
- **19 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `BaseService` connect `BaseService` to `storage/base.py`, `.list`, `ResourceT`, `.create`, `.delete`, `._unsupported`, `.update`?**
  _High betweenness centrality (0.482) - this node is a cross-community bridge._
- **Why does `BaseRepository` connect `BaseRepository` to `storage/base.py`, `.read`, `.create`, `.list`, `._unsupported`, `.update`, `RepositoryOptions`?**
  _High betweenness centrality (0.271) - this node is a cross-community bridge._
- **Why does `RepositoryOptions` connect `RepositoryOptions` to `storage/base.py`, `.read`, `.create`, `BaseRepository`, `.list`, `.update`?**
  _High betweenness centrality (0.241) - this node is a cross-community bridge._