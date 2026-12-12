# Graph Report - country-rules

## Corpus Check
- 7 files · ~1,025 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 57 nodes · 69 edges · 15 communities (0 shown, 15 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 2 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- .value
- CountryPackRepository

## God Nodes (most connected - your core abstractions)
1. `CountryPackRepository` - 12 edges
2. `CountryRules` - 7 edges
3. `The rules library: the value of a legal rule in force on the date of a fact.…` - 1 edges
4. `Initialise the library. Args: repository (CountryPackRepository): Where the…` - 1 edges
5. `Find a rule of a pack by its name. Args: pack (CountryPack): The pack of the…` - 1 edges
6. `Find the version of a rule in force on a date. Args: found (CountryRule): The…` - 1 edges
7. `Get the value of a rule in force on a date. Args: rule (str): The name of the…` - 1 edges
8. `Reads a country's pack catalogue from disk, and nothing else. Attributes:…` - 1 edges
9. `Initialise the repository. Args: config (CountryRulesConfig): The…` - 1 edges
10. `Read the pack of one country, reading its file the first time. Args: key…` - 1 edges

## Surprising Connections (you probably didn't know these)
- `CountryRules` --uses--> `CountryPackRepository`  [INFERRED]
  src/erp_country_rules/service/country_rules/country_rules.py → src/erp_country_rules/storage/country_pack/country_pack.py

## Import Cycles
- None detected.

## Communities (15 total, 15 thin omitted)

## Knowledge Gaps
- **15 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `CountryPackRepository` connect `CountryPackRepository` to `.value`, `country_rules.py`, `country_pack.py`, `.__init__`, `.create`, `.__init__`, `.read`, `.list`, `.update`?**
  _High betweenness centrality (0.482) - this node is a cross-community bridge._
- **Why does `CountryRules` connect `.value` to `country_rules.py`, `CountryPackRepository`, `.__init__`?**
  _High betweenness centrality (0.252) - this node is a cross-community bridge._