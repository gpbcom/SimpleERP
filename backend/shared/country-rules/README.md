<p align="center">
  <h1 align="center">🌍 erp_country_rules</h1>
</p>

<p align="center">
  <img alt="Python 3.13" src="https://img.shields.io/badge/python-3.13-3776AB?logo=python&logoColor=white">
  <img alt="Pydantic" src="https://img.shields.io/badge/models-Pydantic%202-E92063">
  <img alt="YAML" src="https://img.shields.io/badge/packs-YAML-CB171E?logo=yaml&logoColor=white">
  <img alt="Tests: pytest" src="https://img.shields.io/badge/tests-pytest-0A9EDC?logo=pytest&logoColor=white">
  <img alt="Licence AGPL-3.0" src="https://img.shields.io/badge/licence-AGPL--3.0-663399">
</p>

<p align="center">
  <b>erp_country_rules</b> reads the <b>legal rules of the country packs</b>: the rates, thresholds and amounts that
  the law sets and changes over time. One call returns the <b>value in force on the date of the fact</b>, so an
  invoice of last year keeps last year's rate.
</p>

> [!NOTE]
> **Status:** built by `T0.12`. It reads a pack from a folder of YAML files. The packs themselves, signed and
> versioned ([REQ-T11-01](../../../docs/specs/03-technical/t11-legal-corpora/requirements/req-t11-01-signed-packs.md)),
> the registry, the ingestion of the law and the change flags are **not built yet**, and
> [`packs/countries/`](../../../packs/countries/README.md) holds no pack yet. The library holds no rule of its own.

## 📑 Table of contents

- [🔭 Overview](#-overview)
- [💼 Business logic](#-business-logic)
- [⚙️ How it works](#️-how-it-works)
- [🕸️ Code graph](#️-code-graph)
- [📁 Structure](#-structure)
- [🚀 Usage](#-usage)
- [🔧 Configuration](#-configuration)
- [✅ Testing](#-testing)
- [📖 Related documentation](#-related-documentation)

## 🔭 Overview

`erp_country_rules` sits in [`backend/shared/`](../README.md), in the layout of
[D438](../../../docs/specs/06-decisions/technical/d438-repository-layout.md). It imports `erp_models` (for `Money`),
Pydantic and PyYAML. It has the layers `models`, `storage` and `service`, and no `api` layer, because a library serves
no request.

| Delivers | Specification |
| --- | --- |
| One rules library by date | [REQ-T11-02](../../../docs/specs/03-technical/t11-legal-corpora/requirements/req-t11-02-rules-library.md) |
| The rules library interface | [I-T11-01](../../../docs/specs/03-technical/t11-legal-corpora/interfaces/i-t11-01-rules-library.md) |
| The country pack and its rule, as data | [E-T11-01](../../../docs/specs/03-technical/t11-legal-corpora/data/e-t11-01-country-pack.md), [E-T11-02](../../../docs/specs/03-technical/t11-legal-corpora/data/e-t11-02-country-rule.md) |
| Rules testable per date in force | [REQ-T11-06](../../../docs/specs/03-technical/t11-legal-corpora/requirements/req-t11-06-tests-per-date.md) |
| The architecture it follows | [D405](../../../docs/specs/06-decisions/technical/d405-architecture-and-scalability.md) |

## 💼 Business logic

A company is bound by the law of the day. A VAT rate or a stamp duty changes, and the books of the past must not.

- **The date of the fact decides.** An invoice of last year gets last year's rate, and a rule written for the future
  applies from its start date ([REQ-T11-02](../../../docs/specs/03-technical/t11-legal-corpora/requirements/req-t11-02-rules-library.md)).
- **Exactly one value is in force at a date.** The versions of a rule never overlap, and the pack is refused at load
  time otherwise. An open-ended version can only be the last.
- **No silent guess.** A country with no pack, a rule the pack does not hold, or a date with no version in force
  raises an error. The service never falls back to the nearest value.
- **Exact amounts.** A value is a `Decimal` or a `Money` with its currency, never a float.
- **Rules tested per date.** Each rule can be tested on each of its dates in force
  ([REQ-T11-06](../../../docs/specs/03-technical/t11-legal-corpora/requirements/req-t11-06-tests-per-date.md)).

The country packs are the way a country's law reaches the product ([Country packs](../../../docs/specs/10-country-packs/README.md)).

## ⚙️ How it works

```mermaid
flowchart LR
    caller[Service] -->|"value(rule, country, date)"| service[CountryRules]
    service --> repo[CountryPackRepository]
    repo -->|first read| file[(packs/fr/rules.yaml)]
    repo -->|kept| cache[CountryPack in memory]
    service --> rule[Find the rule]
    rule --> version[Find the version in force]
    version --> value[Decimal or Money]
```

1. **Ask for a value.** [`CountryRules.value(rule, country, date)`](src/erp_country_rules/service/rules/country_rules.py)
   is the one public call.
2. **Find the pack.** [`CountryPackRepository.get`](src/erp_country_rules/storage/packs/country_pack_repository.py)
   upper-cases the country and requires two ASCII letters. It reads `<packs_dir>/<country in lower case>/rules.yaml`
   once and keeps the pack in memory. A missing file raises `SECountryPackNotFoundError`, and an unreadable one
   `SECountryPackUnreadable`.
3. **Validate the pack.** [`CountryPack`](src/erp_country_rules/models/packs/country_pack.py) holds `country`,
   `version` and `rules`, and refuses duplicate rule names. A [`CountryRule`](src/erp_country_rules/models/rules/country_rule.py)
   refuses overlapping versions.
4. **Find the rule.** An unknown name raises `SECountryRuleNotFoundError`.
5. **Find the version.** A [`RuleVersion`](src/erp_country_rules/models/rules/rule_version.py) has `valid_from`, an
   optional inclusive `valid_to` and a `value`. The one with `valid_from <= date <= valid_to` wins. When none does,
   `SECountryRuleNotInForceError` is raised.
6. **Return the value,** a `Decimal` or an `erp_models` `Money`, and log which version answered.

## 🕸️ Code graph

![graphify graph of backend/shared/country-rules](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the code of this folder, its tests left
out: each node is a module, a class, a function or a method, each colour a community of code that works together,
and a dashed edge a link graphify inferred rather than read. Its most connected nodes are `CountryPack`,
`SEInvalidCountryPackException`, `SEInvalidRuleVersionException`, `CountryRule`, `RuleVersion`, `SECountryRulesError`,
`CountryRules` and `CountryPackRepository`. Its communities are the service, the pack, the rule, the repository and the
exception families. The [graph report](.graphify/GRAPH_REPORT.md) lists them all.

```bash
python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/country-rules
```

## 📁 Structure

```text
backend/shared/country-rules/
├── pyproject.toml                    # The uv package erp-country-rules (erp-models, pydantic, pyyaml)
├── src/erp_country_rules/
│   ├── models/
│   │   ├── config/                   # CountryRulesConfig (packs_dir)
│   │   ├── packs/                    # CountryPack
│   │   ├── rules/                    # CountryRule and RuleVersion
│   │   └── exceptions/               # SE exceptions, grouped by model and family (see below)
│   │       ├── country_rules_config_exceptions.py  # SEInvalidCountryRulesConfigException and its errors
│   │       ├── country_pack_exceptions.py          # SEInvalidCountryPackException and its errors
│   │       ├── country_rule_exceptions.py          # SEInvalidCountryRuleException and its errors
│   │       ├── rule_version_exceptions.py          # SEInvalidRuleVersionException and its errors
│   │       └── country_rules_errors.py             # SECountryRulesError family
│   ├── storage/packs/                # CountryPackRepository, reads and keeps the packs
│   └── service/rules/                # CountryRules, answers the value in force
└── tests/                            # Mirrors src/erp_country_rules/, with a sample pack for a made-up country
```

## 🚀 Usage

A pack file:

```yaml
country: ZZ
version: "2026.11"
rules:
  - rule: standard-rate
    versions:
      - {valid_from: 2024-01-01, valid_to: 2025-12-31, value: "19.6"}
      - {valid_from: 2026-01-01, valid_to: 2027-06-30, value: "20"}
      - {valid_from: 2027-07-01, value: "21"}
  - rule: stamp-duty
    versions:
      - {valid_from: 2024-01-01, valid_to: 2026-12-31, value: {amount: "0.10", currency: EUR}}
      - {valid_from: 2027-01-01, value: {amount: "0.20", currency: EUR}}
```

`CountryRules(repository).value("standard-rate", "ZZ", date(2026, 3, 1))` returns `Decimal("20")`.

## 🔧 Configuration

| Field | Default | Meaning |
| --- | --- | --- |
| `packs_dir` | `packs/countries` | The folder that holds one sub-folder per country, each with its `rules.yaml` |

## ✅ Testing

```bash
uv run --package erp-country-rules pytest backend/shared/country-rules/tests -n 2
```

## 📖 Related documentation

- [T11 Legal corpora](../../../docs/specs/03-technical/t11-legal-corpora/README.md) and its
  [architecture](../../../docs/specs/03-technical/t11-legal-corpora/architecture.md)
- [Country packs](../../../docs/specs/10-country-packs/README.md)
- [Ticket T0.12](../../../docs/tickets/T0.12/TICKET.md) and its [EXPLAIN](../../../docs/tickets/T0.12/EXPLAIN.md)

<p align="center"><sub>Part of <a href="../../../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · AGPL-3.0</sub></p>
