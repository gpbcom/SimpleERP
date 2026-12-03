# Architecture

How the code is laid out and configured: layers, repository, back end, front end.

| Chapter | Holds |
|---|---|
| [Architecture](architecture.md) | The layers, the current layout and the target mono-repo |
| [Configuration](configuration.md) | The configuration files and the logging |
| [Back end](backend.md) | The back-end services: language, frameworks, service boundaries, data access, jobs and workers, events |
| [Front end](frontend.md) | The front ends: framework, design system in code, offline and mobile, accessibility, Playwright tests |
| [Repository layout](repository-layout.md) | The mono-repo: backend/ (models, shared, services), frontend/, plugins/, sdk/, infra/, packs/ |
| [The service and repository layers](service-and-repository-layers.md) | One `<Entity>Service` and one `<Entity>Repository` per entity on the bases of `erp_entities`, CRUDL, the 405 error, the rules the tests enforce |
| [Rules a test enforces](conventions.md) | Every rule `tests/conventions/` and the other tests fail on, with its link into `AGENT.md` |

⬆️ [Technical documentation](../README.md)

Last reviewed: 2026-11-15 (GH-2)
