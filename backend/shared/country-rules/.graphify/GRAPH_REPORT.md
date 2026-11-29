# Graph Report - country-rules

## Corpus Check
- 21 files · ~2,872 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 152 nodes · 279 edges · 16 communities (4 shown, 12 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 9 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- country_rules.py
- exceptions/__init__.py
- country_pack_exceptions.py
- CountryRule
- RuleVersion
- SEInvalidRuleVersionException
- CountryRulesConfig

## God Nodes (most connected - your core abstractions)
1. `CountryPack` - 14 edges
2. `CountryRule` - 13 edges
3. `RuleVersion` - 13 edges
4. `CountryRules` - 10 edges
5. `CountryPackRepository` - 9 edges
6. `SEInvalidCountryPackException` - 8 edges
7. `SEInvalidRuleVersionException` - 8 edges
8. `CountryRulesConfig` - 7 edges
9. `SECountryPackInvalidRules` - 7 edges
10. `SECountryPackUnreadable` - 7 edges

## Surprising Connections (you probably didn't know these)
- `CountryPackRepository` --uses--> `CountryRulesConfig`  [INFERRED]
  src/erp_country_rules/storage/packs/country_pack_repository.py → src/erp_country_rules/models/config/country_rules_config.py
- `CountryPack` --uses--> `CountryRule`  [INFERRED]
  src/erp_country_rules/models/packs/country_pack.py → src/erp_country_rules/models/rules/country_rule.py
- `CountryRule` --uses--> `RuleVersion`  [INFERRED]
  src/erp_country_rules/models/rules/country_rule.py → src/erp_country_rules/models/rules/rule_version.py
- `CountryRules` --uses--> `CountryRule`  [INFERRED]
  src/erp_country_rules/service/rules/country_rules.py → src/erp_country_rules/models/rules/country_rule.py
- `CountryRules` --uses--> `RuleVersion`  [INFERRED]
  src/erp_country_rules/service/rules/country_rules.py → src/erp_country_rules/models/rules/rule_version.py

## Import Cycles
- None detected.

## Communities (16 total, 12 thin omitted)

### Community 0 - "country_rules.py"
Cohesion: 0.14
Nodes (3): CountryPack, CountryRules, CountryPackRepository

### Community 1 - "exceptions/__init__.py"
Cohesion: 0.12
Nodes (10): SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions, SEInvalidCountryRuleException, SECountryRulesConfigInvalidPacksDir, SEInvalidCountryRulesConfigException, SECountryPackNotFoundError, SECountryRuleNotFoundError (+2 more)

### Community 2 - "country_pack_exceptions.py"
Cohesion: 0.11
Nodes (5): SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException

### Community 5 - "SEInvalidRuleVersionException"
Cohesion: 0.17
Nodes (5): SEInvalidRuleVersionException, SERuleVersionEndsBeforeStart, SERuleVersionInvalidValidFrom, SERuleVersionInvalidValidTo, SERuleVersionInvalidValue

## Knowledge Gaps
- **12 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `RuleVersion` connect `RuleVersion` to `country_rules.py`, `CountryRule`, `SEInvalidRuleVersionException`?**
  _High betweenness centrality (0.134) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `CountryPack` (e.g. with `CountryRule` and `CountryRules`) actually correct?**
  _`CountryPack` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `country_rules.py` be split into smaller, more focused modules?**
  _Cohesion score 0.14285714285714285 - nodes in this community are weakly interconnected._
- **Why does `CountryPack` connect `country_rules.py` to `country_pack_exceptions.py`, `CountryRule`?**
  _High betweenness centrality (0.114) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `CountryRule` (e.g. with `CountryPack` and `RuleVersion`) actually correct?**
  _`CountryRule` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12169312169312169 - nodes in this community are weakly interconnected._
- **Why does `CountryRule` connect `CountryRule` to `country_rules.py`, `RuleVersion`?**
  _High betweenness centrality (0.110) - this node is a cross-community bridge._