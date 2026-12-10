🏠 [Specs](../../README.md) › 📜 [Decisions](../README.md) › ⚙️ Decisions: Technical

# ⚙️ Decisions: Technical

**Status:** ✅ specified

The decisions of this theme, in number order.

## Contents

| | ID | Page | Status |
|---|---|---|---|
| 📜 | D32 | [Several locations per company](d32-several-locations.md) | ✅ |
| 📜 | D55 | [How users get an account](d55-user-onboarding.md) | ✅ |
| 📜 | D146 | [Technical design interviews before T1 to T11](d146-technical-interviews-placement.md) | ✅ |
| 📜 | D147 | [Target design sections in docs/technical](d147-technical-docs-target-design.md) | ✅ |
| 📜 | D148 | [The 15 technical design topics](d148-technical-interview-topics.md) | ✅ |
| 📜 | D189 | [Step 19c becomes Storage](d189-storage-topic.md) | ✅ |
| 📜 | D405 | [Architecture and scalability](d405-architecture-and-scalability.md) | ✅ |
| 📜 | D406 | [Back end](d406-back-end.md) | ✅ |
| 📜 | D407 | [Front end](d407-front-end.md) | ✅ |
| 📜 | D408 | [Performance targets and resource profiles](d408-performance-and-profiles.md) | ✅ |
| 📜 | D409 | [Storage choices](d409-storage-choices.md) | ✅ |
| 📜 | D410 | [API style and authentication](d410-api-style-and-auth.md) | ✅ |
| 📜 | D411 | [MCP server and client](d411-mcp-server-and-client.md) | ✅ |
| 📜 | D412 | [A2A agents](d412-a2a-agents.md) | ✅ |
| 📜 | D413 | [Configuration layers](d413-configuration-layers.md) | ✅ |
| 📜 | D414 | [Security design](d414-security-design.md) | ✅ |
| 📜 | D415 | [Supply chain controls](d415-supply-chain-controls.md) | ✅ |
| 📜 | D416 | [Observability design](d416-observability-design.md) | ✅ |
| 📜 | D417 | [AI operations design](d417-ai-operations-design.md) | ✅ |
| 📜 | D419 | [CI/CD and the image registry](d419-ci-cd-and-registry.md) | ✅ |
| 📜 | D420 | [DevOps practice](d420-devops-practice.md) | ✅ |
| 📜 | D421 | [Infrastructure: fully CNCF compatible](d421-infrastructure-cncf.md) | ✅ |
| 📜 | D422 | [Backups and recovery targets](d422-backups-and-recovery.md) | ✅ |
| 📜 | D423 | [Release train and long-term support](d423-release-train-and-lts.md) | ✅ |
| 📜 | D424 | [Importers from other ERPs](d424-importers.md) | ✅ |
| 📜 | D425 | [Plugin SDK and developer tools](d425-plugin-sdk-and-cli.md) | ✅ |
| 📜 | D426 | [Testing strategy](d426-testing-strategy.md) | ✅ |
| 📜 | D438 | [Repository layout](d438-repository-layout.md) | ✅ |
| 📜 | D444 | [Backup targets per edition](d444-backups-per-edition.md) | ✅ |
| 📜 | D576 | [Repository layout after mega-trends](d576-repository-layout-after-mega-trends.md) | ✅ |
| 📜 | D577 | [No `Any` and no `object` in type annotations](d577-no-any-and-no-object-in-type-annotations.md) | ✅ |
| 📜 | D578 | [Every service and repository built like devops's](d578-every-service-and-repository-built-like-devops.md) | ✅ |
| 📜 | D579 | [Product file names name the entity, not the layer](d579-product-file-names-name-the-entity-not-the-layer.md) | ✅ |
| 📜 | D580 | [One folder per entity, in the back end and the front ends](d580-one-folder-per-entity.md) | ✅ |
| 📜 | D581 | [A service package holds only its layers and `utils/`](d581-a-service-package-holds-only-its-layers-and-utils.md) | ✅ |
| 📜 | D582 | [Folders grouped by domain in the service, storage and models layers](d582-folders-grouped-by-domain.md) | ✅ |
| 📜 | D583 | [Hyphens, not underscores, in values and file names](d583-hyphens-not-underscores-in-values-and-file-names.md) | ✅ |
| 📜 | D584 | [No kind suffix in file names, in every layer](d584-no-kind-suffix-in-file-names.md) | ✅ |
| 📜 | D585 | [Every endpoint follows the FastAPI standard, and a router class lives in `api/v1/routers/`](d585-endpoints-follow-the-fastapi-standard.md) | ✅ |
| 📜 | D586 | [Kebab-case router tags, and `api/v1/` mirrors `service/`](d586-kebab-case-tags-and-api-mirrors-service.md) | ✅ |
| 📜 | D587 | [Every endpoint returns a Pydantic model](d587-endpoints-return-pydantic-models.md) | ✅ |
| 📜 | D588 | [`erp_models` is grouped by domain and entity, as the service layer, with one model per entity](d588-erp-models-grouped-by-entity.md) | ✅ |
| 📜 | D589 | [Every endpoint, service and repository entry, and every case, logs at INFO, with the request's context](d589-logs-trace-every-entry-and-case.md) | ✅ |
| 📜 | D590 | [No JSON dictionary in a public signature: every public method and endpoint takes and returns models](d590-no-json-dictionaries-in-public-signatures.md) | ✅ |
| 📜 | D591 | [Every identifier is typed with its opaque id, never held as plain text](d591-identifiers-are-typed-never-plain-text.md) | ✅ |
| 📜 | D592 | [The caller comes from a verified token, never from a header](d592-caller-from-a-verified-token-never-a-header.md) | ✅ |
| 📜 | D593 | [Data is stored in PostgreSQL, never in files](d593-data-in-postgresql-never-in-files.md) | ✅ |
| 📜 | D594 | [Every operation an entity supports has its route, and customer data can be deleted](d594-every-supported-operation-has-its-route.md) | ✅ |
| 📜 | D595 | [Everything runs locally with Docker Compose, from one file with profiles](d595-everything-runs-locally-from-one-compose-file.md) | ✅ |
| 📜 | D596 | [One data model, written in the specifications and enforced by the repositories](d596-one-data-model-enforced-by-the-repositories.md) | ✅ |
| 📜 | D597 | [Every file is in the S3 bucket of its company](d597-files-in-the-company-s-s3-bucket.md) | ✅ |
| 📜 | D598 | [Every table with its columns, keys and indexes](d598-every-table-with-its-columns-keys-and-indexes.md) | ✅ |
| 📜 | D600 | [One layout for the `api` layer](d600-one-layout-for-the-api-layer.md) | ✅ |
| 📜 | D601 | [One storage library, `common-storage-lib`, and no JSON in PostgreSQL](d601-common-storage-lib-and-no-json-in-postgresql.md) | ✅ |
| 📜 | D602 | [A repository has only `create`, `read`, `update`, `delete` and `list`](d602-repositories-have-five-operations-only.md) | ✅ |
| 📜 | D603 | [The tests run the same way locally and in the CI](d603-tests-run-the-same-way-locally-and-in-the-ci.md) | ✅ |
| 📜 | D606 | [A planning service for planning, calculation and scheduling](d606-a-planning-service-for-planning-calculation-and-scheduling.md) | ✅ |
