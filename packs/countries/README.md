<p align="center">
  <h1 align="center">🌍 Country packs</h1>
</p>

<p align="center">
  <img alt="Licence AGPL-3.0" src="https://img.shields.io/badge/licence-AGPL--3.0-663399">
  <img alt="Status: specified, not built" src="https://img.shields.io/badge/status-specified%2C%20not%20built-F59E0B">
</p>

<p align="center">
  A <b>country pack</b> holds the <b>law</b> of one country: its legal texts and every <b>legal rule</b> SimpleERP
  enforces there, with its value, its article and its <b>dates in force</b>. It is <b>signed</b> data, released apart
  from the software.
</p>

> [!NOTE]
> **Status:** no pack exists yet. The reader exists: [`erp_country_rules`](../../backend/shared/country-rules/README.md)
> (`T0.12`, phase P0). The pack format and registry come with `T2.07`, the rules library with `T2.15`, the France pack
> with `T2.45` and the themes of each phase (for example `T6.01`), all in phase P2 and after.

## 📑 Table of contents

- [🔭 Overview](#-overview)
- [💼 Business logic](#-business-logic)
- [⚙️ How it works](#️-how-it-works)
- [🕸️ Code graph](#️-code-graph)
- [📁 Structure](#-structure)
- [📖 Related documentation](#-related-documentation)
## 🔭 Overview

`packs/countries/` holds one folder per country, France first. Each is installed as a plugin from the store
([D292](../../docs/specs/06-decisions/country-packs/d292-one-country-pack-per-country.md)). The layout is fixed by
[D438](../../docs/specs/06-decisions/technical/d438-repository-layout.md).

| Delivers | Specification |
| --- | --- |
| A pack signed, versioned and dated, released apart from the software | [REQ-T11-01](../../docs/specs/03-technical/t11-legal-corpora/requirements/req-t11-01-signed-packs.md) |
| Values read by the date of the fact | [REQ-T11-02](../../docs/specs/03-technical/t11-legal-corpora/requirements/req-t11-02-rules-library.md), [I-T11-01](../../docs/specs/03-technical/t11-legal-corpora/interfaces/i-t11-01-rules-library.md) |
| The pack registry | [I-T11-02](../../docs/specs/03-technical/t11-legal-corpora/interfaces/i-t11-02-pack-registry.md) |
| One page per rule, `CR-<country>-nnn` | [Country packs](../../docs/specs/10-country-packs/README.md), [France](../../docs/specs/10-country-packs/france/README.md) |

## 💼 Business logic

- **The law is a table of dated values.** VAT rates, invoice mentions, payment terms, retention periods, closing rules
  and till rules are read from the pack, never written in a capability
  ([D293](../../docs/specs/06-decisions/country-packs/d293-capabilities-take-legal-rules-from-the-pack.md)).
- **A past fact keeps the rule of its day.** The value is the one in force on the date of the fact, so an old invoice
  is judged by the law of its date.
- **A change of law is flagged, then fixed by an update.** When a cited article changes, its rules are flagged and the
  fix ships as a pack update
  ([D294](../../docs/specs/06-decisions/country-packs/d294-flag-then-pack-update.md),
  [REQ-T11-04](../../docs/specs/03-technical/t11-legal-corpora/requirements/req-t11-04-change-flags.md)).
- **Without a pack, the legal checks are off** and the administrator is told.
- **Signed and reviewed.** An unsigned pack is refused, and community packs are reviewed and signed before release
  ([REQ-T11-05](../../docs/specs/03-technical/t11-legal-corpora/requirements/req-t11-05-community-packs.md)).
- **Updates are free** for everyone, whoever hosts SimpleERP
  ([D447](../../docs/specs/06-decisions/vision/d447-country-pack-updates-free-hosted-only-named.md)).

## ⚙️ How it works

```mermaid
flowchart LR
    PACK["packs/countries/&lt;country&gt;/rules.yaml"]
    SIG[Signature and version check]
    STORE["CountryPackRepository (storage)"]
    SVC["CountryRules.value(rule, country, date)"]
    CAP[A capability, for example invoicing]
    PACK --> SIG --> STORE --> SVC --> CAP
```

1. **Reading.** [`CountryPackRepository`](../../backend/shared/country-rules/src/erp_country_rules/storage/packs/country_pack_repository.py)
   reads `<packs_dir>/<country in lower case>/rules.yaml`. `packs_dir` is `packs/countries` by default.
2. **Shape.** A pack holds `country`, `version` and `rules`. Each rule holds versions with `valid_from`, an optional
   inclusive `valid_to` and a `value`
   ([`CountryPack`](../../backend/shared/country-rules/src/erp_country_rules/models/packs/country_pack.py)).
3. **Answering.** [`CountryRules.value`](../../backend/shared/country-rules/src/erp_country_rules/service/rules/country_rules.py)
   returns the `Decimal` or `Money` in force on the date.
4. **Still to come.** The signature check, the registry and the change flags are specified and not built
   (`T2.07`, `T2.15`, `T2.45`).

## 🕸️ Code graph

> No code graph: this folder holds no code yet. The graphify graph appears here with the first ticket that adds a pack,
> phase P2 (`T2.07`).

## 📁 Structure

```text
packs/countries/
├── README.md              # This page (exists)
└── <country>/             # One folder per country (planned, first with T2.07 and T2.45, phase P2)
    ├── rules.yaml         # Country, version, and each rule with its dated versions
    └── law/               # The law corpus read by the legal assistant (planned)
```

The roadmap names the France pack `packs/countries/fr` in some places and `erp_country_rules` reads the folder named
after the country in lower case. The ticket that adds the first pack settles the folder name.

## 📖 Related documentation

- [Country packs](../../docs/specs/10-country-packs/README.md) and [France](../../docs/specs/10-country-packs/france/README.md)
- [D448 Law texts and signed rule packs](../../docs/specs/06-decisions/f15-legal-assistant/d448-law-texts-and-signed-rule-packs.md)
- [T11 Legal corpora](../../docs/specs/03-technical/t11-legal-corpora/README.md)
- [`erp_country_rules`](../../backend/shared/country-rules/README.md)

<p align="center"><sub>Part of <a href="../../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · AGPL-3.0</sub></p>
