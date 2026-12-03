# Graph Report - entities

## Corpus Check
- 5 files · ~862 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 53 nodes · 64 edges · 18 communities (0 shown, 18 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- BaseService
- BaseRepository

## God Nodes (most connected - your core abstractions)
1. `BaseService` - 9 edges
2. `BaseRepository` - 9 edges
3. `The abstract, generic base of every service. Attributes: logger (Logger):…` - 1 edges
4. `Build the error of an operation that the service does not support. Args:…` - 1 edges
5. `Create one resource. Args: payload (CreateT): What creates the resource.…` - 1 edges
6. `Get one resource. Args: key (KeyT): The key of the resource, or None for a…` - 1 edges
7. `Update one resource. Args: key (KeyT): The key of the resource. change…` - 1 edges
8. `Delete one resource. Args: key (KeyT): The key of the resource. Raises:…` - 1 edges
9. `List the resources that match a query. Args: query (QueryT): What selects the…` - 1 edges
10. `The abstract, generic base of every repository. Attributes: logger (Logger):…` - 1 edges

## Surprising Connections (you probably didn't know these)
- None detected - all connections are within the same source files.

## Import Cycles
- None detected.

## Communities (18 total, 18 thin omitted)

## Knowledge Gaps
- **18 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `BaseService` connect `BaseService` to `service/base.py`, `.list`, `ResourceT`, `.create`, `.delete`, `._unsupported`, `.update`?**
  _High betweenness centrality (0.526) - this node is a cross-community bridge._
- **Why does `BaseRepository` connect `BaseRepository` to `service/base.py`, `RecordT`, `.create`, `.delete`, `.list`, `._unsupported`, `.update`?**
  _High betweenness centrality (0.510) - this node is a cross-community bridge._