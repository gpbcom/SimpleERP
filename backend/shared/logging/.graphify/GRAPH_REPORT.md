# Graph Report - logging

## Corpus Check
- 10 files · ~1,549 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 119 nodes · 134 edges · 13 communities (4 shown, 9 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 1 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- json
- console
- LogContext
- LoggingSetup
- ContextFilter
- file
- log_colors
- JsonLinesFormatter

## God Nodes (most connected - your core abstractions)
1. `file` - 9 edges
2. `LogContext` - 8 edges
3. `LoggingSetup` - 8 edges
4. `console` - 6 edges
5. `log_colors` - 6 edges
6. `file` - 6 edges
7. `log_colors` - 6 edges
8. `console` - 6 edges
9. `ContextFilter` - 6 edges
10. `message` - 5 edges

## Surprising Connections (you probably didn't know these)
- `ContextFilter` --uses--> `LogContext`  [INFERRED]
  src/erp_logging/filters/context_filter.py → src/erp_logging/context/log_context.py

## Import Cycles
- None detected.

## Communities (13 total, 9 thin omitted)

### Community 0 - "json"
Cohesion: 0.09
Nodes (21): level, service, disable_existing_loggers, filters, context, handlers, json, backupCount (+13 more)

### Community 1 - "console"
Cohesion: 0.10
Nodes (21): class, datefmt, filters, format, formatter, level, secondary_log_colors, stream (+13 more)

### Community 5 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 6 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

## Knowledge Gaps
- **9 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `handlers` connect `json` to `console`, `file`?**
  _High betweenness centrality (0.128) - this node is a cross-community bridge._
- **Should `json` be split into smaller, more focused modules?**
  _Cohesion score 0.09090909090909091 - nodes in this community are weakly interconnected._
- **Why does `LoggingSetup` connect `LoggingSetup` to `LogContext`?**
  _High betweenness centrality (0.098) - this node is a cross-community bridge._
- **Should `console` be split into smaller, more focused modules?**
  _Cohesion score 0.1 - nodes in this community are weakly interconnected._
- **Why does `formatters` connect `console` to `json`?**
  _High betweenness centrality (0.091) - this node is a cross-community bridge._
- **Should `LogContext` be split into smaller, more focused modules?**
  _Cohesion score 0.12631578947368421 - nodes in this community are weakly interconnected._