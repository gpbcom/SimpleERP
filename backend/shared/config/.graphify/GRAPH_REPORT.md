# Graph Report - config

## Corpus Check
- 9 files · ~1,671 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 74 nodes · 123 edges · 9 communities (1 shown, 8 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 4 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- EnvironmentOverrides
- AppConfigLoader
- exceptions/__init__.py
- ConfigSection
- SEConfigSectionInvalidKey

## God Nodes (most connected - your core abstractions)
1. `EnvironmentOverrides` - 11 edges
2. `AppConfigLoader` - 9 edges
3. `ConfigSection` - 8 edges
4. `SEAppConfigError` - 8 edges
5. `SEAppConfigInvalidError` - 6 edges
6. `SEAppConfigMissingDefaultError` - 6 edges
7. `SEAppConfigUnknownOverrideError` - 6 edges
8. `SEAppConfigUnreadableError` - 6 edges
9. `SEInvalidConfigSectionException` - 6 edges
10. `SEConfigSectionInvalidKey` - 6 edges

## Surprising Connections (you probably didn't know these)
- `AppConfigLoader` --uses--> `EnvironmentOverrides`  [INFERRED]
  src/erp_config/loading/app_config_loader.py → src/erp_config/loading/environment_overrides.py
- `AppConfigLoader` --uses--> `ConfigSection`  [INFERRED]
  src/erp_config/loading/app_config_loader.py → src/erp_config/models/config_section.py

## Import Cycles
- None detected.

## Communities (9 total, 8 thin omitted)

### Community 2 - "exceptions/__init__.py"
Cohesion: 0.27
Nodes (5): SEAppConfigError, SEAppConfigInvalidError, SEAppConfigMissingDefaultError, SEAppConfigUnknownOverrideError, SEAppConfigUnreadableError

## Knowledge Gaps
- **8 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `EnvironmentOverrides` connect `EnvironmentOverrides` to `AppConfigLoader`, `app_config_loader.py`?**
  _High betweenness centrality (0.312) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `AppConfigLoader` (e.g. with `EnvironmentOverrides` and `ConfigSection`) actually correct?**
  _`AppConfigLoader` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Why does `ConfigSection` connect `ConfigSection` to `AppConfigLoader`, `app_config_loader.py`?**
  _High betweenness centrality (0.180) - this node is a cross-community bridge._
- **Why does `AppConfigLoader` connect `AppConfigLoader` to `EnvironmentOverrides`, `app_config_loader.py`, `ConfigSection`?**
  _High betweenness centrality (0.178) - this node is a cross-community bridge._