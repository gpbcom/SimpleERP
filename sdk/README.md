<p align="center">
  <h1 align="center">🧰 Plugin SDK</h1>
</p>

<p align="center">
  <img alt="Licence AGPL-3.0" src="https://img.shields.io/badge/licence-AGPL--3.0-663399">
  <img alt="Python 3.13 (specified)" src="https://img.shields.io/badge/python-3.13-3776AB?logo=python&logoColor=white">
  <img alt="Tests: pytest (specified)" src="https://img.shields.io/badge/tests-pytest-0A9EDC?logo=pytest&logoColor=white">
  <img alt="Status: specified, not built" src="https://img.shields.io/badge/status-specified%2C%20not%20built-F59E0B">
</p>

<p align="center">
  The <b>plugin SDK</b> is the <b>library</b> that third parties and the feature factory build <b>plugins</b> with.
  It is a plain package with <b>no command line</b>: a plugin is scaffolded, tested, packaged and signed through the
  local sandbox's API, the SDK's <b>pytest fixtures</b> and the scripts of the plugin template.
</p>

> [!NOTE]
> **Status:** `sdk/` is a uv package (`erp-sdk`, version `0.1.0`, see [`pyproject.toml`](pyproject.toml)) with no
> dependency and no code yet. The first code comes with `T2.40` (phase P2), and the automated checks it shares with the
> store with `T8.63` (phase P8).

## 📑 Table of contents

- [🔭 Overview](#-overview)
- [💼 Business logic](#-business-logic)
- [⚙️ How it works](#️-how-it-works)
- [🕸️ Code graph](#️-code-graph)
- [📁 Structure](#-structure)
- [📖 Related documentation](#-related-documentation)
## 🔭 Overview

`sdk/` is built on [`backend/models`](../backend/models/README.md) and imports `erp_models` only
([D438](../docs/specs/06-decisions/technical/d438-repository-layout.md)). Its users are plugin authors, the first-party
[plugins](../plugins/README.md) and the feature factory
([F19](../docs/specs/02-functional/f19-feature-factory/README.md)).

| Delivers | Specification |
| --- | --- |
| A Python SDK (TypeScript for widgets), a local Compose sandbox, the store's checks, generated documentation | [D425](../docs/specs/06-decisions/technical/d425-plugin-sdk-and-cli.md) |
| The design of the developer experience | [Plugin SDK and developer experience](../docs/technical/interfaces/plugin-sdk.md) |
| The runtime a plugin is built for | [T4 Plugin runtime](../docs/specs/03-technical/t04-plugin-runtime/README.md) |

D425 is decided. The SDK is specified and not built.

## 💼 Business logic

- **Anyone can extend SimpleERP.** A third party builds a plugin with the same tools as the publisher.
- **Same checks as the store.** A plugin tested with the SDK passes the store's automated checks
  ([F14](../docs/specs/02-functional/f14-plugin-store/README.md)), so a publisher knows before submitting.
- **One door for all.** A plugin reaches SimpleERP only through the public API with its declared permissions
  ([REQ-T04-02](../docs/specs/03-technical/t04-plugin-runtime/requirements/req-t04-02-public-api-only.md)).
- **No command line anywhere.** The owner decided on 2026-11-27 that no package has one: a test of
  `tests/conventions/entrypoints/` enforces it ([D425](../docs/specs/06-decisions/technical/d425-plugin-sdk-and-cli.md)).
- **Open.** Plugins built with it are AGPL-3.0
  ([D377](../docs/specs/06-decisions/vision/d377-plugins-agpl-only.md)).

## ⚙️ How it works

The design below is the target of D425. Nothing of it is built.

```mermaid
flowchart LR
    DEV[Plugin author or feature factory]
    TPL[Plugin template: scripts]
    SDK["sdk/: library and pytest fixtures"]
    SB[Local sandbox: Compose, seeded company]
    API[Public API]
    CHK[Store checks]
    PKG[Signed package]
    DEV --> TPL
    TPL --> SDK
    SDK --> SB --> API
    SDK --> CHK --> PKG
    SDK -.->|imports| MODELS[["backend/models: erp_models"]]
```

1. **Scaffold.** The scripts of the plugin template create a plugin package. They live outside `sdk/`.
2. **Write.** The author codes the plugin against `erp_models` and the SDK.
3. **Test.** The SDK's pytest fixtures run the plugin against the local sandbox, a Compose stack with a seeded
   company, through its API.
4. **Check.** The same automated checks as the store run locally.
5. **Package and sign.** The template's scripts build and sign the package
   ([REQ-T04-04](../docs/specs/03-technical/t04-plugin-runtime/requirements/req-t04-04-signed-packages.md)).

## 🕸️ Code graph

> No code graph: this folder holds no code yet. The graphify graph appears here with the first ticket that adds SDK
> code, phase P2 (`T2.40`).

## 📁 Structure

```text
sdk/
├── README.md          # This page (exists)
├── pyproject.toml     # The uv package erp-sdk, no dependency, no script (exists)
├── src/               # The library and its pytest fixtures (planned, T2.40, phase P2)
└── tests/             # Mirrors src/ (planned)
```

## 📖 Related documentation

- [D425 Plugin SDK and developer tools](../docs/specs/06-decisions/technical/d425-plugin-sdk-and-cli.md)
- [Plugin SDK and developer experience](../docs/technical/interfaces/plugin-sdk.md)
- [Repository layout](../docs/technical/architecture/repository-layout.md)

<p align="center"><sub>Part of <a href="../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · AGPL-3.0</sub></p>
