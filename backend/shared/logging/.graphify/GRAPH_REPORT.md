# Graph Report - logging

## Corpus Check
- 13 files · ~2,961 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 172 nodes · 227 edges · 17 communities (4 shown, 13 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 4 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- LogContext
- json
- console
- .__call__
- LoggingSetup
- file
- log_colors
- ContextFilter
- JsonLinesFormatter

## God Nodes (most connected - your core abstractions)
1. `LogContext` - 14 edges
2. `RequestContextMiddleware` - 12 edges
3. `file` - 9 edges
4. `LoggingSetup` - 8 edges
5. `console` - 6 edges
6. `log_colors` - 6 edges
7. `file` - 6 edges
8. `log_colors` - 6 edges
9. `console` - 6 edges
10. `ContextFilter` - 6 edges

## Surprising Connections (you probably didn't know these)
- `ContextFilter` --uses--> `LogContext`  [INFERRED]
  src/erp_logging/filters/context_filter.py → src/erp_logging/context/log_context.py
- `RequestContextMiddleware` --uses--> `LogContext`  [INFERRED]
  src/erp_logging/middlewares/request_context.py → src/erp_logging/context/log_context.py
- `RequestContextErrorHandler` --uses--> `RequestContextMiddleware`  [INFERRED]
  src/erp_logging/middlewares/request_context_error.py → src/erp_logging/middlewares/request_context.py
- `RequestContextErrorHandler` --uses--> `LogContext`  [INFERRED]
  src/erp_logging/middlewares/request_context_error.py → src/erp_logging/context/log_context.py

## Import Cycles
- None detected.

## Communities (17 total, 13 thin omitted)

### Community 2 - "json"
Cohesion: 0.09
Nodes (21): level, service, disable_existing_loggers, filters, context, handlers, json, backupCount (+13 more)

### Community 3 - "console"
Cohesion: 0.10
Nodes (21): class, datefmt, filters, format, formatter, level, secondary_log_colors, stream (+13 more)

### Community 6 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 7 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

## Knowledge Gaps
- **13 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `RequestContextMiddleware` connect `.__call__` to `LogContext`, `request_context.py`, `.__init__`?**
  _High betweenness centrality (0.120) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `LogContext` (e.g. with `ContextFilter` and `RequestContextErrorHandler`) actually correct?**
  _`LogContext` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `LogContext` be split into smaller, more focused modules?**
  _Cohesion score 0.10344827586206896 - nodes in this community are weakly interconnected._
- **Why does `LoggingSetup` connect `LoggingSetup` to `request_context.py`?**
  _High betweenness centrality (0.104) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `RequestContextMiddleware` (e.g. with `RequestContextErrorHandler` and `LogContext`) actually correct?**
  _`RequestContextMiddleware` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `request_context.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11076923076923077 - nodes in this community are weakly interconnected._
- **Why does `LogContext` connect `LogContext` to `ContextFilter`, `request_context.py`, `.__call__`?**
  _High betweenness centrality (0.100) - this node is a cross-community bridge._