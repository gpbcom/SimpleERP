# Graph Report - lifecycle

## Corpus Check
- 7 files · ~656 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 50 nodes · 72 edges · 8 communities (0 shown, 8 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 2 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- runnable_factory.py
- RunnableFactory
- AsyncRunnable
- Runnable

## God Nodes (most connected - your core abstractions)
1. `AsyncRunnable` - 10 edges
2. `Runnable` - 10 edges
3. `BaseRunnable` - 8 edges
4. `RunnableFactory` - 7 edges
5. `Abstract factory that builds one kind of runnable. Attributes: logger (Logger):…` - 1 edges
6. `Create the factory. Args: logger (Optional[Logger]): Logger to use. A logger…` - 1 edges
7. `Build a new runnable. Returns: RunnableT: A new runnable, not yet initialised.` - 1 edges
8. `The asynchronous lifecycle base class.` - 1 edges
9. `A unit of asynchronous work with an ``initialize``, ``run`` and ``close``…` - 1 edges
10. `Store the logger. Args: logger (Optional[Logger]): Logger to use. A logger…` - 1 edges

## Surprising Connections (you probably didn't know these)
- `RunnableFactory` --uses--> `AsyncRunnable`  [INFERRED]
  src/erp_lifecycle/factories/runnable_factory.py → src/erp_lifecycle/runnables/async_runnable.py
- `RunnableFactory` --uses--> `Runnable`  [INFERRED]
  src/erp_lifecycle/factories/runnable_factory.py → src/erp_lifecycle/runnables/runnable.py
- `AsyncRunnable` --inherits--> `BaseRunnable`  [EXTRACTED]
  src/erp_lifecycle/runnables/async_runnable.py → src/erp_lifecycle/runnables/base_runnable.py
- `Runnable` --inherits--> `BaseRunnable`  [EXTRACTED]
  src/erp_lifecycle/runnables/runnable.py → src/erp_lifecycle/runnables/base_runnable.py

## Import Cycles
- None detected.

## Communities (8 total, 8 thin omitted)

## Knowledge Gaps
- **8 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `AsyncRunnable` connect `AsyncRunnable` to `runnable_factory.py`, `RunnableFactory`, `.__init__`?**
  _High betweenness centrality (0.361) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `RunnableFactory` (e.g. with `AsyncRunnable` and `Runnable`) actually correct?**
  _`RunnableFactory` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Why does `Runnable` connect `Runnable` to `runnable_factory.py`, `RunnableFactory`, `.__init__`?**
  _High betweenness centrality (0.357) - this node is a cross-community bridge._
- **Why does `RunnableFactory` connect `RunnableFactory` to `runnable_factory.py`, `AsyncRunnable`, `Runnable`?**
  _High betweenness centrality (0.289) - this node is a cross-community bridge._