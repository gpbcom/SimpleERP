# Graph Report - lifecycle

## Corpus Check
- 6 files · ~560 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 44 nodes · 57 edges · 12 communities (0 shown, 12 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 2 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- RunnableFactory
- Runnable
- AsyncRunnable

## God Nodes (most connected - your core abstractions)
1. `AsyncRunnable` - 10 edges
2. `Runnable` - 10 edges
3. `RunnableFactory` - 7 edges
4. `Abstract factory that builds one kind of runnable. Attributes: logger (Logger):…` - 1 edges
5. `Create the factory. Args: logger (Optional[Logger]): Logger to use. A logger…` - 1 edges
6. `Build a new runnable. Returns: RunnableT: A new runnable, not yet initialised.` - 1 edges
7. `The asynchronous lifecycle base class.` - 1 edges
8. `A unit of asynchronous work with an ``initialize``, ``run`` and ``close``…` - 1 edges
9. `Store the logger. Args: logger (Optional[Logger]): Logger to use. A logger…` - 1 edges
10. `Acquire what the work needs.` - 1 edges

## Surprising Connections (you probably didn't know these)
- `RunnableFactory` --uses--> `AsyncRunnable`  [INFERRED]
  src/erp_lifecycle/factories/runnable_factory.py → src/erp_lifecycle/runnables/async_runnable.py
- `RunnableFactory` --uses--> `Runnable`  [INFERRED]
  src/erp_lifecycle/factories/runnable_factory.py → src/erp_lifecycle/runnables/runnable.py

## Import Cycles
- None detected.

## Communities (12 total, 12 thin omitted)

## Knowledge Gaps
- **12 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `AsyncRunnable` connect `AsyncRunnable` to `RunnableFactory`, `runnable_factory.py`, `.execute`, `.__init__`, `.close`, `.initialize`?**
  _High betweenness centrality (0.421) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `RunnableFactory` (e.g. with `AsyncRunnable` and `Runnable`) actually correct?**
  _`RunnableFactory` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Why does `Runnable` connect `Runnable` to `RunnableFactory`, `runnable_factory.py`, `.__init__`?**
  _High betweenness centrality (0.416) - this node is a cross-community bridge._
- **Why does `RunnableFactory` connect `RunnableFactory` to `Runnable`, `runnable_factory.py`, `AsyncRunnable`?**
  _High betweenness centrality (0.375) - this node is a cross-community bridge._