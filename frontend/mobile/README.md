<p align="center">
  <h1 align="center">📱 Mobile</h1>
</p>

<p align="center">
  <img alt="Vue 3" src="https://img.shields.io/badge/front%20end-Vue%203-42B883?logo=vuedotjs&logoColor=white">
  <img alt="TypeScript" src="https://img.shields.io/badge/lang-TypeScript-3178C6?logo=typescript&logoColor=white">
  <img alt="pnpm" src="https://img.shields.io/badge/packaging-pnpm-F69220?logo=pnpm&logoColor=white">
  <img alt="Status: not built" src="https://img.shields.io/badge/status-not%20built-F59E0B">
  <img alt="Licence AGPL-3.0" src="https://img.shields.io/badge/licence-AGPL--3.0-663399">
</p>

<p align="center">
  <b>Mobile</b> is the <b>offline-first mobile app</b> of SimpleERP, a <b>progressive web app</b> for field work and
  the warehouse. It must keep working <b>without a network</b> and synchronise when the network returns.
</p>

> [!NOTE]
> **Status:** not built. The folder holds only [`package.json`](package.json), which names the package
> `@simpleerp/mobile` and marks it private. It has no source, no Vite configuration, no image and no `e2e/` folder.
> The roadmap brings the device store in phase P2 (`T2.52`) and the warehouse barcode app in phase P5 (epic `E5.3`).

## 📑 Table of contents

- [🔭 Overview](#-overview)
- [💼 Business logic](#-business-logic)
- [⚙️ How it works](#️-how-it-works)
- [🕸️ Code graph](#️-code-graph)
- [📁 Structure](#-structure)
- [📖 Related documentation](#-related-documentation)

## 🔭 Overview

The package reserves the place of the mobile app in the layout of
[D438](../../docs/specs/06-decisions/technical/d438-repository-layout.md), as the first ticket of phase P0 (`T0.01`)
created it. [D407](../../docs/specs/06-decisions/technical/d407-front-end.md) says what it will be: an offline-first
progressive web app on the same stack as the back office. Its Playwright tests will go in its `e2e/` folder, against
its own image.

| Will deliver | Specification | When |
| --- | --- | --- |
| The device side of offline sync: a local encrypted store | [REQ-T05-07](../../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-07-offline-devices-and-sync.md) | `T2.52`, phase [P2](../../docs/specs/00-vision/roadmap/phases/03-p2-platform-core.md) |
| Live positions on a phone, within the law | [REQ-T13-05](../../docs/specs/03-technical/t13-maps-and-geodata/requirements/req-t13-05-live-positions.md) | `T2.69`, phase P2 |
| The warehouse barcode app: receipts, picking, counts | [F7](../../docs/specs/02-functional/f07-purchasing-and-stock/README.md) | Epics `E5.3`, `E5.5`, `E5.6`, phase [P5](../../docs/specs/00-vision/roadmap/phases/06-p5-purchasing-and-stock.md) |

## 💼 Business logic

Nothing of this is built. The specifications state what the app is for:

- **Field screens for people who use them rarely**, with few steps and large controls
  ([D50](../../docs/specs/06-decisions/ux/d50-field-screens-for-rare-users.md)).
- **A phone experience** designed for the phone, not a shrunken desktop
  ([D34](../../docs/specs/06-decisions/ux/d34-phone-experience.md)).
- **Work that survives a lost network**, with the conflict rule shown to the person
  ([D38](../../docs/specs/06-decisions/ux/d38-offline-field-tasks.md),
  [REQ-T05-07](../../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-07-offline-devices-and-sync.md)).

## ⚙️ How it works

Today the package only declares its name. The diagram shows what the specifications plan, not what exists.

```mermaid
flowchart LR
    subgraph NOW["Built"]
        PKG["package.json: @simpleerp/mobile"]
    end
    subgraph PLANNED["Planned (not built)"]
        APP["PWA shell"]
        STORE[("Encrypted device store")]
        SYNC["Sync with the API"]
    end
    PKG -.-> APP
    APP --> STORE
    STORE <--> SYNC
    SYNC --> API[["platform API, /v1"]]
```

1. **The package exists.** [`package.json`](package.json) gives it its name in the `@simpleerp` scope, so the pnpm
   workspace and the naming test of `tests/conventions/` already cover it.
2. **The app will use the shared packages.** Like the [back office](../backoffice/README.md), it will take its tokens,
   components, messages and API client from [`../packages/`](../packages/README.md).
3. **Its tests will run on its image**, started by [`compose.e2e.yaml`](../../compose.e2e.yaml), as
   [AGENT.md](../../AGENT.md) requires of every front end.

## 🕸️ Code graph

![graphify graph of mobile](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the code of this folder, its tests left
out: each node is a module, a class, a function or a method, each colour a community of code that works together,
and a dashed edge a link graphify inferred rather than read. With only a `package.json`, the graph has four nodes
and one community. Its only god node is `private`. The [graph report](.graphify/GRAPH_REPORT.md) says so.

```bash
python3 .claude/scripts/docs/readmes.py graph --folder frontend/mobile
```

## 📁 Structure

```text
mobile/
├── package.json            # The private package @simpleerp/mobile, with no script and no dependency
└── README.md
```

## 📖 Related documentation

- [D407 Front end](../../docs/specs/06-decisions/technical/d407-front-end.md)
- [D438 Repository layout](../../docs/specs/06-decisions/technical/d438-repository-layout.md) and
  [the design page](../../docs/technical/architecture/repository-layout.md)
- [Front end design](../../docs/technical/architecture/frontend.md)

<p align="center"><sub>Part of <a href="../../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · AGPL-3.0</sub></p>
