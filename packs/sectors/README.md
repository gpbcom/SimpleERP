<p align="center">
  <h1 align="center">🏷️ Sector packs</h1>
</p>

<p align="center">
  <img alt="Licence AGPL-3.0" src="https://img.shields.io/badge/licence-AGPL--3.0-663399">
  <img alt="Status: specified, not built" src="https://img.shields.io/badge/status-specified%2C%20not%20built-F59E0B">
</p>

<p align="center">
  A <b>sector pack</b> is the <b>ready-made setup</b> of one kind of company: its <b>record types</b>, fields,
  statuses, workflows, roles, documents and dashboards. There are <b>twenty</b> specified sectors, SC01 to SC20.
</p>

> [!NOTE]
> **Status:** no pack exists yet, this folder holds only a README. The first packs, `SC01` and `SC02`, come with
> tickets `T10.01` and `T10.02` in phase P10 (Proposed). They install on the plugin store of phase P8.

## 📑 Table of contents

- [🔭 Overview](#-overview)
- [💼 Business logic](#-business-logic)
- [⚙️ How it works](#️-how-it-works)
- [🕸️ Code graph](#️-code-graph)
- [📁 Structure](#-structure)
- [📖 Related documentation](#-related-documentation)
## 🔭 Overview

`packs/sectors/<sector>/` is the planned home of each sector pack, by the roadmap
([phase P10](../../docs/specs/00-vision/roadmap/phases/11-p10-sectors.md)). The layout is fixed by
[D438](../../docs/specs/06-decisions/technical/d438-repository-layout.md). Every sector pack is AGPL-3.0
([D377](../../docs/specs/06-decisions/vision/d377-plugins-agpl-only.md)).

| Delivers | Specification |
| --- | --- |
| Twenty sectors, each interviewed and specified | [Sectors](../../docs/specs/08-sectors/README.md), [D114](../../docs/specs/06-decisions/sectors/d114-sixteen-sectors.md), [D116](../../docs/specs/06-decisions/sectors/d116-sectors-section.md) |
| Installation through the store | [F14 Plugin store](../../docs/specs/02-functional/f14-plugin-store/README.md) |
| Set-up through no-code configuration | [F2](../../docs/specs/02-functional/f02-no-code-configuration/README.md), [D113](../../docs/specs/06-decisions/f02-no-code-configuration/d113-record-type-gallery.md) |

## 💼 Business logic

- **A sector starts ready.** A company picks its sector and gets the record types, rules, documents and screens of its
  trade, with a demo company to try them.
- **Adapted without a developer.** The pack installs through no-code configuration, so the company changes fields and
  workflows itself.
- **Law stays in the country pack.** A sector's legal values come from the country pack of the company's country
  ([D293](../../docs/specs/06-decisions/country-packs/d293-capabilities-take-legal-rules-from-the-pack.md)), not from the
  sector pack.
- **Open.** A sector pack is AGPL-3.0, and a paid one sells support, updates and hosting, not closed code
  ([D443](../../docs/specs/06-decisions/vision/d443-paid-plugins-sell-support-updates-hosting.md)).
- **Independent sectors.** The twenty sectors do not depend on each other, so they are built in parallel.

## ⚙️ How it works

The design below is the specified target. Nothing of it is built.

```mermaid
flowchart LR
    PACK["packs/sectors/&lt;sector&gt;/"]
    STORE[Plugin store F14: install]
    CFG[No-code configuration F2]
    OBJ[Record types, fields, statuses, workflows]
    DOC[Roles, documents, dashboards]
    CO[The company, adapted by its administrator]
    PACK --> STORE --> CFG
    CFG --> OBJ --> CO
    CFG --> DOC --> CO
```

1. **Pick.** An administrator chooses the sector during set-up
   ([F21](../../docs/specs/02-functional/f21-onboarding-and-modules/README.md)) or finds the pack in the store.
2. **Install.** The store installs the signed pack ([UC-F14-02](../../docs/specs/02-functional/f14-plugin-store/use-cases/01-find-and-install/uc-f14-02-install-a-plugin-or-sector-pack.md)).
3. **Apply.** F2 creates the record types, fields, statuses and workflows, then the roles, documents and dashboards.
4. **Adapt.** The company edits what it needs, without a developer.

## 🕸️ Code graph

> No code graph: this folder holds no code yet. The graphify graph appears here with the first ticket that adds a pack,
> phase P10 (`T10.01`).

## 📁 Structure

```text
packs/sectors/
├── README.md                     # This page (exists)
├── sc01-construction/            # SC01 pack (planned, T10.01, phase P10)
├── sc02-retail/                  # SC02 pack (planned, T10.02)
├── ...                           # sc03 to sc19, one folder per sector (planned, phase P10)
└── sc20-public-bodies/           # SC20 pack (planned, T10.36)
```

## 📖 Related documentation

- [Sectors](../../docs/specs/08-sectors/README.md)
- [Roadmap, phase P10](../../docs/specs/00-vision/roadmap/phases/11-p10-sectors.md)
- [Repository layout](../../docs/technical/architecture/repository-layout.md)

<p align="center"><sub>Part of <a href="../../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · AGPL-3.0</sub></p>
