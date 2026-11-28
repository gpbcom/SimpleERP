# Graph Report - country-rules

## Corpus Check
- 41 files · ~3,202 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 172 nodes · 349 edges · 19 communities (5 shown, 14 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 9 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- country_rules.py
- SEInvalidCountryRuleException
- exceptions/__init__.py
- SEInvalidCountryPackException
- CountryPackRepository
- SECountryRulesError
- CountryPack
- SECountryRulesConfigInvalidPacksDir

## God Nodes (most connected - your core abstractions)
1. `CountryPack` - 14 edges
2. `SEInvalidCountryPackException` - 13 edges
3. `SEInvalidRuleVersionException` - 13 edges
4. `CountryRule` - 13 edges
5. `RuleVersion` - 13 edges
6. `SECountryRulesError` - 11 edges
7. `SEInvalidCountryRuleException` - 11 edges
8. `CountryRules` - 10 edges
9. `CountryPackRepository` - 9 edges
10. `SECountryPackInvalidRules` - 8 edges

## Surprising Connections (you probably didn't know these)
- `CountryPack` --uses--> `CountryRule`  [INFERRED]
  src/erp_country_rules/models/packs/country_pack.py → src/erp_country_rules/models/rules/country_rule.py
- `CountryRules` --uses--> `CountryPack`  [INFERRED]
  src/erp_country_rules/service/rules/country_rules.py → src/erp_country_rules/models/packs/country_pack.py
- `CountryPackRepository` --uses--> `CountryPack`  [INFERRED]
  src/erp_country_rules/storage/packs/country_pack_repository.py → src/erp_country_rules/models/packs/country_pack.py
- `CountryRules` --uses--> `CountryPackRepository`  [INFERRED]
  src/erp_country_rules/service/rules/country_rules.py → src/erp_country_rules/storage/packs/country_pack_repository.py
- `CountryPackRepository` --uses--> `CountryRulesConfig`  [INFERRED]
  src/erp_country_rules/storage/packs/country_pack_repository.py → src/erp_country_rules/models/config/country_rules_config.py

## Import Cycles
- None detected.

## Communities (19 total, 14 thin omitted)

### Community 0 - "country_rules.py"
Cohesion: 0.18
Nodes (3): CountryRule, RuleVersion, CountryRules

### Community 1 - "SEInvalidCountryRuleException"
Cohesion: 0.15
Nodes (4): SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions, SEInvalidCountryRuleException

### Community 2 - "exceptions/__init__.py"
Cohesion: 0.20
Nodes (5): SEInvalidRuleVersionException, SERuleVersionEndsBeforeStart, SERuleVersionInvalidValidFrom, SERuleVersionInvalidValidTo, SERuleVersionInvalidValue

### Community 3 - "SEInvalidCountryPackException"
Cohesion: 0.20
Nodes (5): SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException

### Community 5 - "SECountryRulesError"
Cohesion: 0.29
Nodes (4): SECountryPackNotFoundError, SECountryRuleNotFoundError, SECountryRuleNotInForceError, SECountryRulesError

## Knowledge Gaps
- **14 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `RuleVersion` connect `country_rules.py` to `.value`, `exceptions/__init__.py`, `.validate_value`?**
  _High betweenness centrality (0.114) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `CountryPack` (e.g. with `CountryRule` and `CountryRules`) actually correct?**
  _`CountryPack` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `SEInvalidCountryRuleException` be split into smaller, more focused modules?**
  _Cohesion score 0.14624505928853754 - nodes in this community are weakly interconnected._
- **Why does `CountryPack` connect `CountryPack` to `country_rules.py`, `.value`, `CountryPackRepository`?**
  _High betweenness centrality (0.094) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `CountryRule` (e.g. with `CountryPack` and `RuleVersion`) actually correct?**
  _`CountryRule` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `CountryPackRepository` be split into smaller, more focused modules?**
  _Cohesion score 0.14285714285714285 - nodes in this community are weakly interconnected._
- **Why does `CountryRule` connect `country_rules.py` to `.value`, `SEInvalidCountryRuleException`, `CountryPack`?**
  _High betweenness centrality (0.091) - this node is a cross-community bridge._