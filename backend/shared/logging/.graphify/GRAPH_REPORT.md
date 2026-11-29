# Graph Report - logging

## Corpus Check
- 13 files · ~1,550 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 125 nodes · 148 edges · 15 communities (6 shown, 9 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 1 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- LogContext
- console
- LoggingSetup
- logger.yaml
- SELoggingConfigInvalidError
- file
- json
- json_lines_formatter.py
- log_colors

## God Nodes (most connected - your core abstractions)
1. `file` - 9 edges
2. `SELoggingConfigInvalidError` - 9 edges
3. `LogContext` - 8 edges
4. `LoggingSetup` - 8 edges
5. `console` - 6 edges
6. `log_colors` - 6 edges
7. `file` - 6 edges
8. `log_colors` - 6 edges
9. `console` - 6 edges
10. `SELoggingSetupError` - 6 edges

## Surprising Connections (you probably didn't know these)
- `ContextFilter` --uses--> `LogContext`  [INFERRED]
  src/erp_logging/filters/context_filter.py → src/erp_logging/context/log_context.py

## Import Cycles
- None detected.

## Communities (15 total, 9 thin omitted)

### Community 1 - "console"
Cohesion: 0.10
Nodes (21): class, datefmt, filters, format, formatter, level, secondary_log_colors, stream (+13 more)

### Community 3 - "logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 4 - "SELoggingConfigInvalidError"
Cohesion: 0.24
Nodes (3): SELoggingConfigInvalidError, SELoggingConfigUnreadableError, SELoggingSetupError

### Community 5 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 6 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 8 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

## Knowledge Gaps
- **9 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `handlers` connect `logger.yaml` to `console`, `file`, `json`?**
  _High betweenness centrality (0.116) - this node is a cross-community bridge._
- **Should `LogContext` be split into smaller, more focused modules?**
  _Cohesion score 0.11255411255411256 - nodes in this community are weakly interconnected._
- **Why does `formatters` connect `console` to `logger.yaml`?**
  _High betweenness centrality (0.082) - this node is a cross-community bridge._
- **Should `console` be split into smaller, more focused modules?**
  _Cohesion score 0.1 - nodes in this community are weakly interconnected._
- **Why does `SELoggingConfigInvalidError` connect `SELoggingConfigInvalidError` to `LogContext`, `LoggingSetup`?**
  _High betweenness centrality (0.065) - this node is a cross-community bridge._