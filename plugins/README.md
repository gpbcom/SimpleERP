<p align="center">
  <h1 align="center">🔌 Plugins</h1>
</p>

<p align="center">
  <img alt="Licence AGPL-3.0" src="https://img.shields.io/badge/licence-AGPL--3.0-663399">
  <img alt="Python 3.13 (specified)" src="https://img.shields.io/badge/python-3.13-3776AB?logo=python&logoColor=white">
  <img alt="Status: specified, not built" src="https://img.shields.io/badge/status-specified%2C%20not%20built-F59E0B">
</p>

<p align="center">
  <b>Plugins</b> are the <b>first-party extensions</b> of SimpleERP: point of sale, online shop, manufacturing and
  payroll. Each is a uv package that reaches SimpleERP <b>only through the public API</b>, exactly as a third-party
  plugin does.
</p>

> [!NOTE]
> **Status:** this folder holds no plugin yet, only this README. The first plugin, `pos`, is ticket `T8.01` in phase P8.
> The runtime that hosts plugins is built before, in phase P2 (`T2.26`, `T2.40`, `T2.51`).

## 📑 Table of contents

- [🔭 Overview](#-overview)
- [💼 Business logic](#-business-logic)
- [⚙️ How it works](#️-how-it-works)
- [🕸️ Code graph](#️-code-graph)
- [📁 Structure](#-structure)
- [📖 Related documentation](#-related-documentation)
## 🔭 Overview

`plugins/<plugin>/` holds one uv package per first-party plugin, built on
[`backend/models`](../backend/models/README.md) and the [SDK](../sdk/README.md). The layout is fixed by
[D438](../docs/specs/06-decisions/technical/d438-repository-layout.md).

| Plugin | Delivers | Specification |
| --- | --- | --- |
| `pos` | Tills, payments, kitchen screens, offline selling | [F10](../docs/specs/02-functional/f10-point-of-sale/README.md) |
| `shop` | Catalogue, checkout, delivery, returns, B2B | [F11](../docs/specs/02-functional/f11-online-shop/README.md) |
| `manufacturing` | Bills of materials, planning, shop-floor tablet, quality | [F12](../docs/specs/02-functional/f12-manufacturing/README.md) |
| `payroll` | Gross to net, payslips, the monthly declaration | [F13](../docs/specs/02-functional/f13-payroll/README.md) |

The runtime they run in is [T4 Plugin runtime](../docs/specs/03-technical/t04-plugin-runtime/README.md).

## 💼 Business logic

- **Extend without touching the core.** A company adds a till or payroll as it adds an app, and the core stays the
  same for everyone.
- **One door.** A plugin reaches SimpleERP only through the public API with its declared permissions, and a new
  permission asks for consent
  ([REQ-T04-02](../docs/specs/03-technical/t04-plugin-runtime/requirements/req-t04-02-public-api-only.md)).
- **Trust by level.** First-party modules run as services, store plugins and generated features in an isolated
  sandbox ([REQ-T04-01](../docs/specs/03-technical/t04-plugin-runtime/requirements/req-t04-01-sandbox-by-trust.md)).
- **Signed.** Only signed packages install
  ([REQ-T04-04](../docs/specs/03-technical/t04-plugin-runtime/requirements/req-t04-04-signed-packages.md)).
- **Open.** Every plugin is AGPL-3.0 and a paid one sells support, updates and hosting
  ([D377](../docs/specs/06-decisions/vision/d377-plugins-agpl-only.md),
  [D443](../docs/specs/06-decisions/vision/d443-paid-plugins-sell-support-updates-hosting.md)).
- **Generated features are plugins too**
  ([D389](../docs/specs/06-decisions/f19-feature-factory/d389-generated-features-are-plugins.md)).

## ⚙️ How it works

The design below is specified and not built.

```mermaid
flowchart LR
    U[User or front end] --> GW[Gateway, public API T5]
    GW --> HOST["Plugin host (I-T04-02)"]
    subgraph PL["plugins/&lt;plugin&gt;"]
        LOGIC[Plugin back end]
        SCR[Declared screens]
    end
    HOST --> LOGIC
    LOGIC -->|declared permissions| GW
    LOGIC -.->|imports| MODELS[["backend/models: erp_models"]]
    GW --> SV[Services]
```

1. **Build.** A plugin is a uv package that imports `erp_models` and nothing else of the repository. A test of
   `tests/conventions/` enforces it (`T0.02`).
2. **Declare.** Its manifest lists its permissions and its back-office screens
   ([REQ-T04-06](../docs/specs/03-technical/t04-plugin-runtime/requirements/req-t04-06-declared-screens.md)).
3. **Install.** The signed package is checked and installed, its migrations run on a copy first
   ([T2.40](../docs/specs/00-vision/roadmap/phases/03-p2-platform-core.md)).
4. **Run.** The host starts it, and each call it makes goes through the public API, checked against its permissions
   ([I-T04-02](../docs/specs/03-technical/t04-plugin-runtime/interfaces/i-t04-02-plugin-host.md)).

## 🕸️ Code graph

> No code graph: this folder holds no code yet. The graphify graph appears here with the first ticket that adds a
> plugin, phase P8 (`T8.01`, the `pos` plugin).

## 📁 Structure

```text
plugins/
├── README.md          # This page (exists)
├── pos/               # Point of sale (planned, T8.01, phase P8)
├── shop/              # Online shop (planned, T8.18)
├── manufacturing/     # Manufacturing (planned, T8.33)
└── payroll/           # Payroll (planned, T8.47)
    ├── pyproject.toml # Each plugin is a uv package
    ├── src/           # Its back end and declared screens
    └── tests/         # Mirrors src/
```

## 📖 Related documentation

- [Roadmap, phase P8](../docs/specs/00-vision/roadmap/phases/09-p8-plugins-and-the-plugin-store.md)
- [F14 Plugin store](../docs/specs/02-functional/f14-plugin-store/README.md)
- [D438 Repository layout](../docs/specs/06-decisions/technical/d438-repository-layout.md)

<p align="center"><sub>Part of <a href="../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · AGPL-3.0</sub></p>
