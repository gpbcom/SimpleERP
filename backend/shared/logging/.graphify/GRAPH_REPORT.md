# Graph Report - logging

## Corpus Check
- 15 files · ~1,570 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 127 nodes · 154 edges · 14 communities (5 shown, 9 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 1 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- file
- LogContext
- console
- LoggingSetup
- SELoggingConfigInvalidError
- json
- json_lines_formatter.py
- log_colors

## God Nodes (most connected - your core abstractions)
1. `file` - 9 edges
2. `SELoggingConfigInvalidError` - 9 edges
3. `LogContext` - 8 edges
4. `SELoggingSetupError` - 8 edges
5. `LoggingSetup` - 8 edges
6. `console` - 6 edges
7. `log_colors` - 6 edges
8. `file` - 6 edges
9. `log_colors` - 6 edges
10. `console` - 6 edges

## Surprising Connections (you probably didn't know these)
- `ContextFilter` --uses--> `LogContext`  [INFERRED]
  src/erp_logging/filters/context_filter.py → src/erp_logging/context/log_context.py
- `SELoggingConfigInvalidError` --inherits--> `SELoggingSetupError`  [EXTRACTED]
  src/erp_logging/models/exceptions/se_logging_config_invalid_error.py → src/erp_logging/models/exceptions/se_logging_setup_error.py
- `SELoggingConfigUnreadableError` --inherits--> `SELoggingSetupError`  [EXTRACTED]
  src/erp_logging/models/exceptions/se_logging_config_unreadable_error.py → src/erp_logging/models/exceptions/se_logging_setup_error.py

## Import Cycles
- None detected.

## Communities (14 total, 9 thin omitted)

### Community 0 - "file"
Cohesion: 0.09
Nodes (21): level, service, disable_existing_loggers, backupCount, class, encoding, filename, filters (+13 more)

### Community 2 - "console"
Cohesion: 0.10
Nodes (21): class, datefmt, filters, format, formatter, level, secondary_log_colors, stream (+13 more)

### Community 4 - "SELoggingConfigInvalidError"
Cohesion: 0.24
Nodes (3): SELoggingConfigInvalidError, SELoggingConfigUnreadableError, SELoggingSetupError

### Community 5 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 7 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

## Knowledge Gaps
- **9 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `handlers` connect `file` to `console`, `json`?**
  _High betweenness centrality (0.112) - this node is a cross-community bridge._
- **Should `file` be split into smaller, more focused modules?**
  _Cohesion score 0.09090909090909091 - nodes in this community are weakly interconnected._
- **Why does `formatters` connect `console` to `file`?**
  _High betweenness centrality (0.079) - this node is a cross-community bridge._
- **Should `LogContext` be split into smaller, more focused modules?**
  _Cohesion score 0.11255411255411256 - nodes in this community are weakly interconnected._
- **Why does `SELoggingConfigInvalidError` connect `SELoggingConfigInvalidError` to `LogContext`, `LoggingSetup`?**
  _High betweenness centrality (0.066) - this node is a cross-community bridge._
- **Should `console` be split into smaller, more focused modules?**
  _Cohesion score 0.1 - nodes in this community are weakly interconnected._