# Graph Report - entities

## Corpus Check
- 5 files · ~866 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 59 nodes · 70 edges · 19 communities (0 shown, 19 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- BaseService
- BaseRepository

## God Nodes (most connected - your core abstractions)
1. `BaseService` - 10 edges
2. `BaseRepository` - 10 edges
3. `The abstract, generic base of every service. Attributes: logger (Logger):…` - 1 edges
4. `Initialise the base. Args: logger (Optional[Logger]): Logger instance,…` - 1 edges
5. `Refuse an operation that the service does not support. Args: operation (str):…` - 1 edges
6. `Create one resource. Args: payload (CreateT): What creates the resource.…` - 1 edges
7. `Get one resource. Args: key (KeyT): The key of the resource, or None for a…` - 1 edges
8. `Update one resource. Args: key (KeyT): The key of the resource. change…` - 1 edges
9. `Delete one resource. Args: key (KeyT): The key of the resource. Raises:…` - 1 edges
10. `List the resources that match a query. Args: query (QueryT): What selects the…` - 1 edges

## Surprising Connections (you probably didn't know these)
- None detected - all connections are within the same source files.

## Import Cycles
- None detected.

## Communities (19 total, 19 thin omitted)

## Knowledge Gaps
- **19 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `BaseService` connect `BaseService` to `base_service.py`, `.__init__`, `.list`, `ResourceT`, `.create`, `.delete`, `.update`?**
  _High betweenness centrality (0.552) - this node is a cross-community bridge._
- **Why does `BaseRepository` connect `BaseRepository` to `base_service.py`, `RecordT`, `.create`, `.delete`, `.__init__`, `.list`, `._not_supported`, `.update`?**
  _High betweenness centrality (0.538) - this node is a cross-community bridge._