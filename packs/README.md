<p align="center">
  <h1 align="center">📦 Packs</h1>
</p>

<p align="center">
  <img alt="Licence AGPL-3.0" src="https://img.shields.io/badge/licence-AGPL--3.0-663399">
  <img alt="Status: specified, not built" src="https://img.shields.io/badge/status-specified%2C%20not%20built-F59E0B">
</p>

<p align="center">
  <b>Packs</b> are the <b>data</b> that adapt SimpleERP to a <b>country</b> and to a <b>sector</b>. A country pack holds
  the <b>legal rules</b> of one country, a sector pack the <b>ready-made setup</b> of one kind of company. Both are
  <b>signed, versioned data</b>, never code in the core.
</p>

> [!NOTE]
> **Status:** this folder holds no pack yet. Its two sub-folders hold only a README. The country-pack reader exists in
> [`backend/shared/country-rules`](../backend/shared/country-rules/README.md) (ticket `T0.12`, phase P0). The first
> country pack arrives with ticket `T2.07` (phase P2), the first sector pack with `T10.01` (phase P10).

## 📑 Table of contents

- [🔭 Overview](#-overview)
- [💼 Business logic](#-business-logic)
- [⚙️ How it works](#️-how-it-works)
- [🕸️ Code graph](#️-code-graph)
- [📁 Structure](#-structure)
- [📖 Related documentation](#-related-documentation)
## 🔭 Overview

`packs/` is the folder of the layout fixed by [D438](../docs/specs/06-decisions/technical/d438-repository-layout.md) that
holds data only. It holds no code, so no Python package and no front end. It has two parts.

| Folder | Holds | Specification |
| --- | --- | --- |
| [`countries/`](countries/README.md) | One signed pack per country: its law corpus and the legal rules SimpleERP enforces there | [Country packs](../docs/specs/10-country-packs/README.md), [D292](../docs/specs/06-decisions/country-packs/d292-one-country-pack-per-country.md) |
| [`sectors/`](sectors/README.md) | One pack per sector: record types, fields, statuses, workflows, roles, documents and dashboards | [Sectors](../docs/specs/08-sectors/README.md), [D114](../docs/specs/06-decisions/sectors/d114-sixteen-sectors.md) |

Packs are read by the back-end services and installed through the plugin store
([F14](../docs/specs/02-functional/f14-plugin-store/README.md)). Both are AGPL-3.0, like the core
([D377](../docs/specs/06-decisions/vision/d377-plugins-agpl-only.md)).

## 💼 Business logic

A company does not configure its law or its trade from a blank page.

- **Its country's law is data, not code.** Every capability takes each legal value it enforces from the pack of the
  company's country and hard-codes none
  ([D293](../docs/specs/06-decisions/country-packs/d293-capabilities-take-legal-rules-from-the-pack.md)). A new country
  needs a new pack, not a new release.
- **Its sector comes ready.** A construction firm, a shop or a health practice installs a pack and finds its record
  types, workflows and documents in place, then adapts them without a developer
  ([D113](../docs/specs/06-decisions/f02-no-code-configuration/d113-record-type-gallery.md)).
- **Updates do not wait for a release.** A pack is released apart from the software
  ([REQ-T11-01](../docs/specs/03-technical/t11-legal-corpora/requirements/req-t11-01-signed-packs.md)), so a change of law
  reaches every company quickly
  ([D294](../docs/specs/06-decisions/country-packs/d294-flag-then-pack-update.md)).
- **Nothing unsigned is installed.** An unsigned pack is refused.

## ⚙️ How it works

The design below is the specified target. Only the reader of country packs exists today.

```mermaid
flowchart LR
    subgraph REPO["packs/ (data only)"]
        C["countries/&lt;country&gt;/"]
        S["sectors/&lt;sector&gt;/"]
    end
    STORE[Plugin store F14]
    REG[Pack registry, signature check]
    RULES[Rules library: value by rule, country and date]
    F2[No-code configuration F2]
    CAP[Capabilities F1 to F16]
    C --> STORE
    S --> STORE
    STORE --> REG
    REG --> RULES --> CAP
    REG --> F2 --> CAP
```

1. **Packaging.** A pack is data in this folder, one folder per country or sector.
2. **Installing.** The store installs it, and the pack registry refuses a pack whose signature does not check
   ([REQ-T11-01](../docs/specs/03-technical/t11-legal-corpora/requirements/req-t11-01-signed-packs.md)).
3. **Reading a country pack.** The rules library answers `value(rule, country, date)` with the value in force on the
   date of the fact. Today [`erp_country_rules`](../backend/shared/country-rules/README.md) does it from
   `<packs_dir>/<country>/rules.yaml`.
4. **Applying a sector pack.** Its record types, statuses and workflows are created through the no-code configuration
   of [F2](../docs/specs/02-functional/f02-no-code-configuration/README.md).

## 🕸️ Code graph

> No code graph: this folder holds no code yet. The graphify graph appears here with the first ticket that adds code to
> it, none planned before phase P2 (`T2.07`, country pack format and registry).

## 📁 Structure

```text
packs/
├── README.md       # This page (exists)
├── countries/      # Signed country packs (README only today; first pack with T2.07, phase P2)
└── sectors/        # Sector packs (README only today; first pack with T10.01, phase P10)
```

## 📖 Related documentation

- [D438 Repository layout](../docs/specs/06-decisions/technical/d438-repository-layout.md) and its
  [tree](../docs/technical/architecture/repository-layout.md)
- [T11 Legal corpora](../docs/specs/03-technical/t11-legal-corpora/README.md)
- [Roadmap, phase P2](../docs/specs/00-vision/roadmap/phases/03-p2-platform-core.md) and
  [phase P10](../docs/specs/00-vision/roadmap/phases/11-p10-sectors.md)

<p align="center"><sub>Part of <a href="../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · AGPL-3.0</sub></p>
