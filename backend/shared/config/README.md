<p align="center">
  <h1 align="center">⚙️ erp_config</h1>
</p>

<p align="center">
  <img alt="Python 3.13" src="https://img.shields.io/badge/python-3.13-3776AB?logo=python&logoColor=white">
  <img alt="Pydantic" src="https://img.shields.io/badge/models-Pydantic%202-E92063">
  <img alt="YAML" src="https://img.shields.io/badge/config-YAML-CB171E?logo=yaml&logoColor=white">
  <img alt="Tests: pytest" src="https://img.shields.io/badge/tests-pytest-0A9EDC?logo=pytest&logoColor=white">
  <img alt="Licence AGPL-3.0" src="https://img.shields.io/badge/licence-AGPL--3.0-663399">
</p>

<p align="center">
  <b>erp_config</b> reads the <b>configuration</b> of a SimpleERP service: typed sections, every default written out in
  <code>conf/app.yaml</code>, and <b>environment overrides</b> on top. It guarantees that a setting is never hidden in
  code and that a <b>secret never sits in a configuration file</b>.
</p>

> [!NOTE]
> **Status:** built by `T0.06` (with the logging library). It holds no business rule. The services that use it come
> with the platform skeleton (`T0.14`) and the domain services of later phases.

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

`erp_config` is one of the eight [shared libraries](../README.md) of the layout of
[D438](../../../docs/specs/06-decisions/technical/d438-repository-layout.md). It imports only Pydantic, PyYAML and
[`erp_models`](../../models/README.md), where its section base and its errors live, and every service imports it.

| Delivers | Specification |
| --- | --- |
| Configuration in layers, defaults first, then the environment | [D413](../../../docs/specs/06-decisions/technical/d413-configuration-layers.md) |
| Secrets named, never held | [D240](../../../docs/specs/06-decisions/security-and-compliance/d240-credential-vault.md) |
| The back-end stack it serves | [D406](../../../docs/specs/06-decisions/technical/d406-back-end.md) |

## 💼 Business logic

- **Every setting is visible.** The file `conf/app.yaml` writes out every default, so an operator reads one place to
  know what a service does. A field the file omits is refused, not filled silently
  ([D413](../../../docs/specs/06-decisions/technical/d413-configuration-layers.md)).
- **An operator changes a value without touching a file.** A variable such as `ERP__SERVER__PORT` replaces
  `server.port`. A variable that names a setting that does not exist is refused, so a typo never goes unnoticed.
- **A secret is never in configuration or in a log.** A field ending in `_key` holds only the name of a credential
  vault entry. The secret itself lives in the vault ([D240](../../../docs/specs/06-decisions/security-and-compliance/d240-credential-vault.md)).
  The value of a `_key` field is masked when the section is printed.
- **A bad configuration stops the service at start-up,** with an error that names the field and never quotes the
  value.

## ⚙️ How it works

```mermaid
flowchart LR
    file[conf/app.yaml] --> read[Read the YAML mapping]
    read --> defaults{Every field written?}
    defaults -- no --> refused1[SEAppConfigMissingDefaultError]
    defaults -- yes --> env[Apply ERP__ overrides]
    env --> path{Path exists?}
    path -- no --> refused2[SEAppConfigUnknownOverrideError]
    path -- yes --> validate[Validate against the ConfigSection model]
    validate --> config[Frozen configuration]
```

1. **Declare the sections.** Each section of a service subclasses [`ConfigSection`](../../models/src/erp_models/configuration/section.py) of
   `erp_models`, the shared models of every public contract.
   It refuses unknown keys, validates its defaults and is frozen.
2. **Read the file.** [`AppConfigLoader.read`](src/erp_config/loading/app_config_loader.py) loads the YAML. A file that
   cannot be read, or is not a mapping, raises `SEAppConfigUnreadableError`.
3. **Check the defaults.** It walks the model and its nested sections, and refuses any field the file does not write
   (`SEAppConfigMissingDefaultError`).
4. **Apply the overrides.** [`EnvironmentOverrides.apply`](src/erp_config/loading/environment_overrides.py) takes a
   `RawConfiguration` of [`erp_models`](../../models/src/erp_models/configuration/raw.py) and returns a new one. It
   works on a deep copy of the data, so the model it is given stays unchanged. Each variable that starts with the prefix
   and `__` is split into path segments in lower case, and its value is parsed as YAML, so `8080` is a number. An absent
   path raises `SEAppConfigUnknownOverrideError`. The public signatures use `RawConfiguration` rather than a JSON
   dictionary, as [D590](../../../docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md)
   states.
5. **Validate.** The merged data goes through the model. A mismatch raises `SEAppConfigInvalidError`, and a section
   that refuses a value raises its own exception unchanged.
6. **Guard the `_key` fields.** A `model_validator` of `ConfigSection` accepts a `_key` value only if it is `None` or
   a vault entry name of at most 128 characters. It runs before the field types, so a number raises
   `SEConfigSectionInvalidKey`.

**Nothing logs a value:** a validation error is logged by its type only, because its text may quote the input. The
overrides log the names of the variables they apply, at `DEBUG`, and an unknown path at `ERROR` before it is raised.

## 🕸️ Code graph

![graphify graph of backend/shared/config](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the code of this folder, its tests left
out: each node is a module, a class, a function or a method, each colour a community of code that works together,
and a dashed edge a link graphify inferred rather than read. Its most connected nodes are `SEAppConfigError` (the base
of every loading error), `EnvironmentOverrides`, `AppConfigLoader` and `ConfigSection`. The
[graph report](.graphify/GRAPH_REPORT.md) lists its communities, which are the loader, the overrides and the exceptions.

```bash
python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/config
```

## 📁 Structure

```text
backend/shared/config/
├── pyproject.toml                       # The uv package erp-config (erp-models, pydantic, pyyaml)
├── src/erp_config/
│   └── loading/
│       ├── app_config_loader.py         # Reads, checks, merges and validates the file
│       └── environment_overrides.py     # The ERP__SECTION__FIELD variables
└── tests/                               # Mirrors src/erp_config/
```

The models moved to `erp_models`: `ConfigSection`, the base of every section, is in `erp_models.configuration.section`, its `SEConfigSection*` errors in `erp_models.configuration.exceptions`, and the `SEAppConfig*` loading errors in `erp_models.exceptions.errors.configuration`. The sections sit beside it, by domain: `platform/platform.py`, `context.py`, `country_rules.py` and `spend/budgets.py`.

## 🚀 Usage

```python
config = AppConfigLoader(Model, Path("conf/app.yaml"), EnvironmentOverrides("ERP", os.environ)).read()
```

1. Subclass `ConfigSection` for each section of the service.
2. Write every default in `conf/app.yaml`.
3. Call `AppConfigLoader(...).read()` at start-up.

## 🔧 Configuration

| Variable | Replaces | Example |
| --- | --- | --- |
| `ERP__<SECTION>__<FIELD>` | The value at `<section>.<field>` of `conf/app.yaml` | `ERP__SERVER__PORT=8080` |

The prefix is the first argument of `EnvironmentOverrides`, and the separator is `__`. The layers of configuration are
in [D413](../../../docs/specs/06-decisions/technical/d413-configuration-layers.md), and the technical view is in
[configuration](../../../docs/technical/architecture/configuration.md).

## ✅ Testing

```bash
uv run pytest backend/shared/config/tests -n 2
```

## 📖 Related documentation

- [D413 Configuration layers](../../../docs/specs/06-decisions/technical/d413-configuration-layers.md)
- [D240 Credential vault](../../../docs/specs/06-decisions/security-and-compliance/d240-credential-vault.md)
- [Configuration, technical view](../../../docs/technical/architecture/configuration.md)
- [Ticket T0.06](../../../docs/tickets/T0.06/TICKET.md) and its [EXPLAIN](../../../docs/tickets/T0.06/EXPLAIN.md)

<p align="center"><sub>Part of <a href="../../../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · AGPL-3.0</sub></p>
