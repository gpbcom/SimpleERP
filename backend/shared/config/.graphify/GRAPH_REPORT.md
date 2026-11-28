# Graph Report - config

## Corpus Check
- 16 files · ~1,761 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 81 nodes · 147 edges · 8 communities (1 shown, 7 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 4 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- SEAppConfigError
- EnvironmentOverrides
- AppConfigLoader
- app_config_loader.py
- SEInvalidConfigSectionException

## God Nodes (most connected - your core abstractions)
1. `SEAppConfigError` - 13 edges
2. `EnvironmentOverrides` - 11 edges
3. `AppConfigLoader` - 9 edges
4. `ConfigSection` - 8 edges
5. `SEInvalidConfigSectionException` - 8 edges
6. `SEAppConfigInvalidError` - 7 edges
7. `SEAppConfigMissingDefaultError` - 7 edges
8. `SEAppConfigUnknownOverrideError` - 7 edges
9. `SEAppConfigUnreadableError` - 7 edges
10. `SEConfigSectionInvalidKey` - 7 edges

## Surprising Connections (you probably didn't know these)
- `AppConfigLoader` --uses--> `EnvironmentOverrides`  [INFERRED]
  src/erp_config/loading/app_config_loader.py → src/erp_config/loading/environment_overrides.py
- `AppConfigLoader` --uses--> `ConfigSection`  [INFERRED]
  src/erp_config/loading/app_config_loader.py → src/erp_config/models/config_section.py
- `SEAppConfigInvalidError` --inherits--> `SEAppConfigError`  [EXTRACTED]
  src/erp_config/models/exceptions/loading/se_app_config_invalid_error.py → src/erp_config/models/exceptions/loading/se_app_config_error.py
- `SEAppConfigMissingDefaultError` --inherits--> `SEAppConfigError`  [EXTRACTED]
  src/erp_config/models/exceptions/loading/se_app_config_missing_default_error.py → src/erp_config/models/exceptions/loading/se_app_config_error.py
- `SEAppConfigUnknownOverrideError` --inherits--> `SEAppConfigError`  [EXTRACTED]
  src/erp_config/models/exceptions/loading/se_app_config_unknown_override_error.py → src/erp_config/models/exceptions/loading/se_app_config_error.py

## Import Cycles
- None detected.

## Communities (8 total, 7 thin omitted)

### Community 0 - "SEAppConfigError"
Cohesion: 0.25
Nodes (5): SEAppConfigError, SEAppConfigInvalidError, SEAppConfigMissingDefaultError, SEAppConfigUnknownOverrideError, SEAppConfigUnreadableError

## Knowledge Gaps
- **7 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `EnvironmentOverrides` connect `EnvironmentOverrides` to `AppConfigLoader`, `app_config_loader.py`?**
  _High betweenness centrality (0.287) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `AppConfigLoader` (e.g. with `EnvironmentOverrides` and `ConfigSection`) actually correct?**
  _`AppConfigLoader` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Why does `ConfigSection` connect `app_config_loader.py` to `AppConfigLoader`, `SEInvalidConfigSectionException`?**
  _High betweenness centrality (0.160) - this node is a cross-community bridge._
- **Why does `AppConfigLoader` connect `AppConfigLoader` to `EnvironmentOverrides`, `app_config_loader.py`?**
  _High betweenness centrality (0.157) - this node is a cross-community bridge._