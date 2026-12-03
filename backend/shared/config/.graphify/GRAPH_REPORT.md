# Graph Report - config

## Corpus Check
- 4 files · ~1,192 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 48 nodes · 69 edges · 11 communities (0 shown, 11 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 3 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- EnvironmentOverrides
- AppConfigLoader

## God Nodes (most connected - your core abstractions)
1. `EnvironmentOverrides` - 11 edges
2. `AppConfigLoader` - 8 edges
3. `Read ``conf/app.yaml``, apply the environment overrides and validate the…` - 1 edges
4. `Create the loader. Args: model (Type[T]): The configuration model. path (Path):…` - 1 edges
5. `Read the file as a YAML mapping. Returns: Dict[str, JsonValue]: The content of…` - 1 edges
6. `Check that every field of a model is written in the data, recursing into…` - 1 edges
7. `Validate the data against the model. Args: data (Dict[str, JsonValue]): The…` - 1 edges
8. `Read the file, apply the overrides and validate the result. Returns: T: The…` - 1 edges
9. `Environment variables that replace the defaults written in a configuration…` - 1 edges
10. `Create the overrides. Args: prefix (str): Prefix of the variables that apply,…` - 1 edges

## Surprising Connections (you probably didn't know these)
- `AppConfigLoader` --uses--> `EnvironmentOverrides`  [INFERRED]
  src/erp_config/loading/app_config_loader.py → src/erp_config/loading/environment_overrides.py

## Import Cycles
- None detected.

## Communities (11 total, 11 thin omitted)

## Knowledge Gaps
- **11 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `EnvironmentOverrides` connect `EnvironmentOverrides` to `app_config_loader.py`, `._unknown`, `.__init__`, `.__init__`, `AppConfigLoader`?**
  _High betweenness centrality (0.486) - this node is a cross-community bridge._
- **Why does `AppConfigLoader` connect `AppConfigLoader` to `app_config_loader.py`, `EnvironmentOverrides`, `.read`, `.__init__`, `._check_defaults`, `._read_file`?**
  _High betweenness centrality (0.288) - this node is a cross-community bridge._