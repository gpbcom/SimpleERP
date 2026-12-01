# Graph Report - logging

## Corpus Check
- 10 files · ~1,469 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 116 nodes · 128 edges · 16 communities (6 shown, 10 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 1 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- LogContext
- LoggingSetup
- logger.yaml
- console
- file
- file
- json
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
9. `message` - 5 edges
10. `ContextFilter` - 5 edges

## Surprising Connections (you probably didn't know these)
- `ContextFilter` --uses--> `LogContext`  [INFERRED]
  src/erp_logging/filters/context_filter.py → src/erp_logging/context/log_context.py

## Import Cycles
- None detected.

## Communities (16 total, 10 thin omitted)

### Community 2 - "logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 3 - "console"
Cohesion: 0.18
Nodes (11): class, datefmt, filters, format, formatter, level, stream, formatters (+3 more)

### Community 4 - "file"
Cohesion: 0.20
Nodes (10): secondary_log_colors, datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR (+2 more)

### Community 5 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 6 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 7 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

## Knowledge Gaps
- **10 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `handlers` connect `logger.yaml` to `console`, `file`, `json`?**
  _High betweenness centrality (0.135) - this node is a cross-community bridge._
- **Should `LogContext` be split into smaller, more focused modules?**
  _Cohesion score 0.12380952380952381 - nodes in this community are weakly interconnected._
- **Why does `formatters` connect `console` to `logger.yaml`, `file`?**
  _High betweenness centrality (0.095) - this node is a cross-community bridge._
- **Why does `LoggingSetup` connect `LoggingSetup` to `LogContext`?**
  _High betweenness centrality (0.092) - this node is a cross-community bridge._