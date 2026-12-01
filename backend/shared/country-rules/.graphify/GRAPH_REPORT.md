# Graph Report - country-rules

## Corpus Check
- 7 files · ~829 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 45 nodes · 52 edges · 13 communities (0 shown, 13 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 2 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- CountryRules

## God Nodes (most connected - your core abstractions)
1. `CountryRules` - 7 edges
2. `CountryPackRepository` - 7 edges
3. `The rules library: the value of a legal rule in force on the date of a fact.…` - 1 edges
4. `Initialise the library. Args: repository (CountryPackRepository): Where the…` - 1 edges
5. `Find a rule of a pack by its name. Args: pack (CountryPack): The pack of the…` - 1 edges
6. `Find the version of a rule in force on a date. Args: found (CountryRule): The…` - 1 edges
7. `Get the value of a rule in force on a date. Args: rule (str): The name of the…` - 1 edges
8. `Reads a country's pack catalogue from disk, and nothing else. Attributes:…` - 1 edges
9. `Initialise the repository. Args: config (CountryRulesConfig): The…` - 1 edges
10. `Get the pack of one country, reading its file the first time. Args: country…` - 1 edges

## Surprising Connections (you probably didn't know these)
- `CountryRules` --uses--> `CountryPackRepository`  [INFERRED]
  src/erp_country_rules/service/rules/country_rules.py → src/erp_country_rules/storage/packs/country_pack_repository.py

## Import Cycles
- None detected.

## Communities (13 total, 13 thin omitted)

## Knowledge Gaps
- **13 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `CountryPackRepository` connect `CountryRules` to `country_rules.py`, `country_pack_repository.py`, `.__init__`, `.get`?**
  _High betweenness centrality (0.309) - this node is a cross-community bridge._
- **Why does `CountryRules` connect `CountryRules` to `country_rules.py`, `._find_rule`, `._find_version`, `.value`?**
  _High betweenness centrality (0.286) - this node is a cross-community bridge._