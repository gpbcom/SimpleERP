# T1.08: Intake API and sanitised USER issues, plan

**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [🏗️ DevOps](../../technical/operations/devops.md)
- [🏗️ Repository layout](../../technical/architecture/repository-layout.md)
- [D433](../../specs/06-decisions/f25-devops-agents/d433-user-family-and-labels.md)
- [🔀 FL-F25-01 Intake](../../specs/02-functional/f25-devops-agents/flows/fl-f25-01-intake.md)
- [📝 UC-F25-01 Report a bug from SimpleERP](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md)
- [📝 UC-F25-02 Request a feature from SimpleERP](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md)
- [📝 UC-F25-03 Open the USER feature with its ticket](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md)
- [📏 BR-F25-02 One USER feature, one ticket](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md)
- [📏 BR-F25-09 The customer is told in plain words](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md)
- [📏 BR-F25-12 Security reports stay private](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md)
- [📏 BR-F25-13 Health data out of the agents' reach](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md)
- [🗃️ E-F25-01 Bug or feature request](../../specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md)
- [🗃️ E-F25-02 USER feature](../../specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md)
- [🗃️ E-F25-03 USER ticket](../../specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md)
- [🗃️ E-F25-09 Request status](../../specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md)
- [📜 D435 The agents' access and limits](../../specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md)
- [📜 D388 Hosted edition: closed services around the open core](../../specs/06-decisions/vision/d388-hosted-edition-open-core.md)
- [📜 D438 Repository layout](../../specs/06-decisions/technical/d438-repository-layout.md)
- [🏗️ Development process](../../technical/delivery/development-process.md)
- [S-F25-01](../../specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-01-report-a-bug.md)
- [S-F25-02](../../specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-02-request-a-feature.md)
- [⚡ Performance](../../specs/05-non-functional/performance.md#measures)
- [🔒 Security](../../specs/05-non-functional/security.md)
- [🔒 Privacy and GDPR](../../specs/05-non-functional/privacy-gdpr.md)
<!-- /ticket:specs -->

## Summary

T1.08 builds the intake API of the closed `devops` service in `backend/services/devops`, on top of T1.06's skeleton and E-F25 models. The service accepts a bug report or a feature request from the hosted SimpleERP. It saves the submission before any outside call so the typed text is kept, masks the screenshot, and picks one of three routes:

- **A person** handles a request from a company holding health data (BR-F25-13). Nothing is sent to GitHub, so no agent runs on it.
- **A private security advisory** takes a possible vulnerability (BR-F25-12).
- **A public USER feature with exactly one ticket**, filed through the intake GitHub App (BR-F25-02, D433), takes every other request.

The issues carry a sanitised summary and an opaque reference that links them to the reporter. Each GitHub call is retried 3 times (BR-F3-32) and a resend never files twice. Every route returns the status "received" (BR-F25-09).

The graph has 21 tasks in 6 waves:

- **Wave 1:** 8 test-writer tasks (K01 to K08), one per behaviour, mirrored on the layers.
- **Wave 2:** K09 to K13: the models for intake, GitHub, and configuration with catalogues; the dependencies; the call retrier.
- **Wave 3:** K14 to K18: the GitHub App client with the secret reader, the record store, the sanitiser, the route selector and the screenshot masker.
- **Wave 4:** K19, the intake service.
- **Wave 5:** K20, the API router and its wiring.
- **Wave 6:** K21, a doc-writer task for the READMEs of `backend/services/devops`, `backend/services` and `backend` (TKT-29).

There are no screens: the intake screens belong to T1.09. The relayed user request (`/issue-plan P1`) was addressed to the coordinator, not to this planner, and nothing was changed for it (TKT-19).

## Assumptions

- The ticket builds on the models and service skeleton of T1.06 and adds no model beyond what the intake API needs.
- The roadmap row names no performance measure; the 5-second report target and D408 targets stated in the use cases are kept as the budget.
- The service lives in the private repository of the closed service; the ticket graph names its folder `backend/services/devops`.
- The design pages of `docs/technical/` describe the intake only through the DevOps page, the repository layout and the development process; the specification pages settle the behaviour.
- The ticket builds no screen (S-F25-01 and S-F25-02 belong to T1.09), so Screens touched says so.
- Could not run `check_ticket.py` or `spec_ids.py` (no shell available): link paths were taken from the roadmap and page titles, not machine-checked.
- T1.06 (a prerequisite with no plan yet) delivers `backend/services/devops` laid out like `backend/services/platform`: uv package `devops`, Python package `erp_devops`, root configuration `models/config/devops_config.py`, `api/http/app_builder.py`, `api/http/problem_handler.py`, `api/app_factory.py`, `conf/app.yaml`, `conf/catalogs/error_codes.yaml`, and possibly a committed `openapi.json`. It also delivers the E-F25-01 and E-F25-09 models. If T1.06's plan names these files differently, the `files` of K11 and K20 are re-pointed before approval.
- As the ticket graph says, the service is built in this repository's folder `backend/services/devops` (the TICKET.md assumption). The split into the private repository is T1.06's concern.
- The hosted SimpleERP sends a client-made `submission_id` (letters, digits and `-`, up to 64 characters) as an idempotency key, so that a resend after a failure never files a second feature or ticket (BR-F25-02).
- "What was typed is kept" (UC-F25-01 and UC-F25-02 error flows): the API saves each submission as a JSON file under `intake.records_dir` before any GitHub call, and a resend resumes from the first step not done. The intake screens of T1.09 also keep the text on screen. The file store is to be revisited when the closed service gets a database.
- The retries follow BR-F3-32, which UC-F25-01 cites: each GitHub call is retried up to 3 times after waits of 1, 2 and 4 s, and a refusal (a 4xx other than 429) is never retried. The base wait is in configuration (default 1000 ms) only so that tests can run fast. A request that fails after every retry can exceed the 5-second report budget of Performance; the success path is tested within 5 s.
- A report "may be a vulnerability" when the reporter flags it as a security problem (UC-F25-01 4a) or when one of the security terms of `conf/catalogs/security_terms.yaml` (English and French) appears in its text or examples, ignoring case. When in doubt it goes private.
- The private advisory is filed through GitHub's private vulnerability reporting endpoint (`POST /repos/{owner}/{repo}/security-advisories/reports`), seen by maintainers only. This assumes private vulnerability reporting is enabled and that the intake App of T1.02 is allowed to use it. No E-F25-12 vulnerability case is created; that is T1.28.
- Health data: the hosted SimpleERP sends the company's sector codes with the request. SC09 is the default health sector, and `hds_certified_model_path` defaults to false. Such a request is kept in the record store with route `person` and nothing is sent to GitHub, so no agent (for example T1.16's triage job) runs on it. Health is checked before security.
- Sanitising is deterministic, with no AI. It removes every string value of the request's company and reporter records, plus the catalogue patterns: emails, phone numbers, IBANs, amounts, SIREN and SIRET numbers, and runs of 6 or more digits.
- Masking: the client sends the regions to mask (T1.09 finds them). The service paints them again in opaque black and strips the image metadata. The masked PNG (up to 5 MiB) stays in the closed service and is never attached to a GitHub issue or advisory.
- "Linked to the reporter": the stored record links the reporter to the feature and ticket numbers. The public issue carries only the opaque reference (the submission id) and a reporters count (E-F25-03), never personal data.
- Labels: the feature issue carries `USER` (as in the E-F25-02 example). The ticket carries exactly one component label plus `needs-maintainer-approval`, following Development process (an issue created by an automation stays in Backlog until a maintainer removes the label), and is linked to the feature as a GitHub sub-issue.
- The format of the ticket rules (GIT-10, cited by BR-F25-02 and D433) is not defined anywhere in the repository, so the ticket body is a minimal sanitised layout: the summary, the examples, the reference and the reporters count.
- GitHub App authentication uses an RS256 JWT exchanged for an installation token. No secret store library exists yet, so the private key is read from a mounted secret file `<intake.secrets_dir>/<github.private_key_key>`. `app_id` and `installation_id` are null in `conf/app.yaml` and set at deployment through T1.06's `ERP_` environment overrides; while they are unset, every call is refused.
- The default target repository is `gpbcom/SimpleERP`, taken from `.claude/harness.json`.
- The endpoint is `POST /v1/intake/requests`, which answers 201 with `{reference, status: received}` for every route. The problem codes `DEVOPS-INTAKE-01` (503, not answering), `DEVOPS-INTAKE-02` (502, refused) and `DEVOPS-INTAKE-03` (422, unreadable screenshot) use D122 keys, following the platform service's catalogue.
- New runtime dependencies: `httpx`, `pyjwt[crypto]` and `pillow`. They are permissively licensed third-party libraries, not AGPL sources, so T1.06's boundary check is unaffected.
- Wave 1 holds exactly 8 test-writer tasks, the TKT-4 limit on agents running at once.
- The relayed user request (`/issue-plan P1`) was addressed to the coordinator. This planner acted only on its brief, T1.08, and changed nothing for it (TKT-19).

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K06](#k06), [K07](#k07), [K08](#k08) | 8 of 8 |
| 2 | [K09](#k09), [K10](#k10), [K11](#k11), [K12](#k12), [K13](#k13) | 5 of 5 |
| 3 | [K15](#k15), [K16](#k16), [K17](#k17), [K18](#k18), [K22](#k22) | 5 of 5 |
| 4 | [K14](#k14) | 1 of 1 |
| 5 | [K19](#k19) | 1 of 1 |
| 6 | [K20](#k20) | 1 of 1 |
| 7 | [K21](#k21) | 1 of 1 |
| 8 | [K23](#k23) | 1 of 1 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Tests: intake models (submission, screenshot, receipt, record, route) | 🧪 test-writer | none | [K09](#k09) |
| 1 | [K02](#k02) Tests: GitHub models (labels, drafts, answers) | 🧪 test-writer | none | [K10](#k10) |
| 1 | [K03](#k03) Tests: intake and GitHub App configuration, sanitiser and security-term catalogues | 🧪 test-writer | none | [K11](#k11) |
| 1 | [K04](#k04) Tests: GitHub App client and secret file reader (storage) | 🧪 test-writer | none | [K12](#k12), [K14](#k14) |
| 1 | [K05](#k05) Tests: intake record repository (storage) | 🧪 test-writer | none | [K15](#k15) |
| 1 | [K06](#k06) Tests: sanitiser, route selector, screenshot masker and call retrier (service units) | 🧪 test-writer | none | [K12](#k12), [K13](#k13), [K16](#k16), [K17](#k17), [K18](#k18) |
| 1 | [K07](#k07) Tests: intake service (filing, private routes, failed sends) | 🧪 test-writer | none | [K19](#k19) |
| 1 | [K08](#k08) Tests: intake HTTP API end to end | 🧪 test-writer | none | [K20](#k20) |
| 2 | [K09](#k09) Models: intake submission, masked screenshot, receipt, record and route | 🐍 implementer | [K01](#k01) | [K15](#k15), [K17](#k17), [K18](#k18) |
| 2 | [K10](#k10) Models: GitHub labels, drafts and answers | 🐍 implementer | [K02](#k02) | [K14](#k14), [K19](#k19), [K22](#k22) |
| 2 | [K11](#k11) Models and conf: intake and GitHub App configuration, sanitiser and security-term catalogues | 🐍 implementer | [K03](#k03) | [K14](#k14), [K16](#k16), [K17](#k17) |
| 2 | [K12](#k12) Dependencies: httpx, PyJWT with cryptography, Pillow for the devops service | 🐍 implementer | [K04](#k04), [K06](#k06) | [K14](#k14), [K18](#k18), [K22](#k22) |
| 2 | [K13](#k13) Service: call retrier (BR-F3-32) | 🐍 implementer | [K06](#k06) | [K19](#k19) |
| 4 | [K14](#k14) Storage: GitHub App client and secret file reader | 🐍 implementer | [K04](#k04), [K10](#k10), [K11](#k11), [K12](#k12), [K22](#k22) | [K19](#k19) |
| 3 | [K15](#k15) Storage: intake record repository | 🐍 implementer | [K05](#k05), [K09](#k09) | [K19](#k19) |
| 3 | [K16](#k16) Service: summary sanitiser | 🐍 implementer | [K06](#k06), [K11](#k11) | [K19](#k19) |
| 3 | [K17](#k17) Service: route selector (health data to a person, vulnerabilities private) | 🐍 implementer | [K06](#k06), [K09](#k09), [K11](#k11) | [K19](#k19) |
| 3 | [K18](#k18) Service: screenshot masker | 🐍 implementer | [K06](#k06), [K09](#k09), [K12](#k12) | [K19](#k19) |
| 5 | [K19](#k19) Service: intake service (one USER feature, one ticket, private routes, retries) | 🐍 implementer | [K07](#k07), [K10](#k10), [K13](#k13), [K14](#k14), [K15](#k15), [K16](#k16), [K17](#k17), [K18](#k18) | [K20](#k20) |
| 6 | [K20](#k20) API: POST /v1/intake/requests, its problem codes and its wiring | 🐍 implementer | [K08](#k08), [K19](#k19) | [K21](#k21) |
| 7 | [K21](#k21) READMEs: devops service, services and backend (TKT-29) | 📝 doc-writer | [K20](#k20) | [K23](#k23) |
| 3 | [K22](#k22) Models: GitHub models in entity sub-folders, and Pillow | 🐍 implementer | [K10](#k10), [K12](#k12) | [K14](#k14), [K23](#k23) |
| 8 | [K23](#k23) Tests: the devops service's own stand-in server, no AGPL code (D388) | 🐍 implementer | [K21](#k21), [K22](#k22) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Tests: intake models (submission, screenshot, receipt, record, route)"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Tests: GitHub models (labels, drafts, answers)"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Tests: intake and GitHub App configuration, sanitiser and security-term catalogues"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>Tests: GitHub App client and secret file reader (storage)"]:::test_writer
    K05["K05 · 🧪 test-writer<br/>Tests: intake record repository (storage)"]:::test_writer
    K06["K06 · 🧪 test-writer<br/>Tests: sanitiser, route selector, screenshot masker and call retrier (service units)"]:::test_writer
    K07["K07 · 🧪 test-writer<br/>Tests: intake service (filing, private routes, failed sends)"]:::test_writer
    K08["K08 · 🧪 test-writer<br/>Tests: intake HTTP API end to end"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K09["K09 · 🐍 implementer<br/>Models: intake submission, masked screenshot, receipt, record and route"]:::implementer
    K10["K10 · 🐍 implementer<br/>Models: GitHub labels, drafts and answers"]:::implementer
    K11["K11 · 🐍 implementer<br/>Models and conf: intake and GitHub App configuration, sanitiser and security-term catalogues"]:::implementer
    K12["K12 · 🐍 implementer<br/>Dependencies: httpx, PyJWT with cryptography, Pillow for the devops service"]:::implementer
    K13["K13 · 🐍 implementer<br/>Service: call retrier (BR-F3-32)"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K15["K15 · 🐍 implementer<br/>Storage: intake record repository"]:::implementer
    K16["K16 · 🐍 implementer<br/>Service: summary sanitiser"]:::implementer
    K17["K17 · 🐍 implementer<br/>Service: route selector (health data to a person, vulnerabilities private)"]:::implementer
    K18["K18 · 🐍 implementer<br/>Service: screenshot masker"]:::implementer
    K22["K22 · 🐍 implementer<br/>Models: GitHub models in entity sub-folders, and Pillow"]:::implementer
  end
  subgraph W4["Wave 4"]
    direction TB
    K14["K14 · 🐍 implementer<br/>Storage: GitHub App client and secret file reader"]:::implementer
  end
  subgraph W5["Wave 5"]
    direction TB
    K19["K19 · 🐍 implementer<br/>Service: intake service (one USER feature, one ticket, private routes, retries)"]:::implementer
  end
  subgraph W6["Wave 6"]
    direction TB
    K20["K20 · 🐍 implementer<br/>API: POST /v1/intake/requests, its problem codes and its wiring"]:::implementer
  end
  subgraph W7["Wave 7"]
    direction TB
    K21["K21 · 📝 doc-writer<br/>READMEs: devops service, services and backend (TKT-29)"]:::doc_writer
  end
  subgraph W8["Wave 8"]
    direction TB
    K23["K23 · 🐍 implementer<br/>Tests: the devops service's own stand-in server, no AGPL code (D388)"]:::implementer
  end
  K01 --> K09
  K02 --> K10
  K03 --> K11
  K04 --> K12
  K06 --> K12
  K06 --> K13
  K04 --> K14
  K10 --> K14
  K11 --> K14
  K12 --> K14
  K22 --> K14
  K05 --> K15
  K09 --> K15
  K06 --> K16
  K11 --> K16
  K06 --> K17
  K09 --> K17
  K11 --> K17
  K06 --> K18
  K09 --> K18
  K12 --> K18
  K07 --> K19
  K10 --> K19
  K13 --> K19
  K14 --> K19
  K15 --> K19
  K16 --> K19
  K17 --> K19
  K18 --> K19
  K08 --> K20
  K19 --> K20
  K20 --> K21
  K10 --> K22
  K12 --> K22
  K21 --> K23
  K22 --> K23
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Tests: intake models (submission, screenshot, receipt, record, route)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K09](#k09) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/tests/models/intake/test_intake_submission.py`
- `backend/services/devops/tests/models/intake/test_intake_receipt.py`
- `backend/services/devops/tests/models/intake/test_intake_record.py`
- `backend/services/devops/tests/models/intake/screenshots/test_mask_region.py`
- `backend/services/devops/tests/models/intake/screenshots/test_masked_screenshot.py`
- `backend/services/devops/tests/models/intake/enums/test_intake_route.py`

**Done when:** The six files exist and `uv run ruff check` and `uv run ruff format --check` pass on them. `uv run --package devops pytest backend/services/devops/tests/models/intake -n 2` passes once K09 is integrated.

**Brief:**

Write the tests of the intake API's own models, which K09 builds in `backend/services/devops/src/erp_devops/models/intake/`. Context: the closed `devops` service is `backend/services/devops` (uv package `devops`, Python package `erp_devops`), whose skeleton and E-F25 models come from prerequisite ticket T1.06. Read T1.06's `src/erp_devops/models/` first and import its E-F25-01 and E-F25-09 models by their real paths. Specifications: [E-F25-01](docs/specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md), [E-F25-09](docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md), [UC-F25-01](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md) (masked screenshot, step 4a security, error flow: what was typed stays), [UC-F25-02](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md) (examples), [BR-F25-09](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), [BR-F25-13](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md).

The models (every one `extra="forbid"`, `frozen=True`):
- `IntakeSubmission` in `erp_devops.models.intake.intake_submission`:
  - `submission_id`: str, stripped, 1 to 64 characters of letters, digits and `-` only. It is the idempotency key the hosted SimpleERP sends again on a retry, and the record's file name, so `../x`, `a/b`, an empty text and a non-text are refused.
  - `request`: T1.06's E-F25-01 model (company, reporter, kind bug or feature, text), required.
  - `examples`: List[str], default [], each stripped and non-empty.
  - `security`: bool, default False (the reporter flags a security problem). A non-bool is refused.
  - `company_sectors`: List[str], default [], each a sector code `SC` plus two digits, such as `SC09`.
  - `screenshot`: Optional[MaskedScreenshot], default None.
- `MaskRegion` in `erp_devops.models.intake.screenshots.mask_region`: `x_px` and `y_px` are int >= 0, `width_px` and `height_px` are int >= 1. A bool is refused.
- `MaskedScreenshot` in `erp_devops.models.intake.screenshots.masked_screenshot`:
  - `png_base64`: str of valid base64 whose bytes start with the PNG signature and are at most `PNG_BYTES_MAX` = 5242880 bytes.
  - `regions`: List[MaskRegion], default [].
  - `png_bytes` property: the decoded bytes. Build test PNGs with the standard library (struct, zlib) or a fixed literal.
- `IntakeReceipt` in `erp_devops.models.intake.intake_receipt`: `reference` is a non-empty str (the submission id), and `status` is T1.06's E-F25-09 status enum. Any status but received is refused (BR-F25-09).
- `IntakeRecord` in `erp_devops.models.intake.intake_record`:
  - `submission`: IntakeSubmission.
  - `route`: IntakeRoute.
  - `feature_number`, `ticket_number`, `ticket_id`: Optional[int] >= 1, default None.
  - `sub_issue_linked`: bool, default False.
  - `advisory_id`: Optional[str], default None.
  - `filed`: bool, default False.
- `IntakeRoute` StrEnum in `erp_devops.models.intake.enums`: PUBLIC_ISSUE `public_issue`, PRIVATE_ADVISORY `private_advisory`, PERSON `person`. Test its members and values.

Exceptions are imported from `erp_devops.models.intake.exceptions` and named as AGENT.md 'Exceptions' says: the model base is `SEInvalid<Model>Exception` and each field has `SE<Model>Invalid<Field>`, for example `SEInvalidIntakeSubmissionException`, `SEIntakeSubmissionInvalidSubmissionId`, `SEMaskRegionInvalidWidthPx`, `SEMaskedScreenshotInvalidPngBase64`, `SEIntakeReceiptInvalidStatus`. Each field exception subclasses its model base.

Every model gets the six tests of AGENT.md 'Tests': defaults, full valid construction, None becomes the default, bad values rejected with their own exception, unknown keys rejected, round trip. Follow AGENT.md 'Tests': no `__init__.py`, one `Test<Subject>` class per file, sentence names, parametrize, no mocks.

### <a id="k02"></a>K02: Tests: GitHub models (labels, drafts, answers)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K10](#k10) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/tests/models/github/test_github_issue.py`
- `backend/services/devops/tests/models/github/test_github_issue_draft.py`
- `backend/services/devops/tests/models/github/test_github_advisory.py`
- `backend/services/devops/tests/models/github/test_github_advisory_draft.py`
- `backend/services/devops/tests/models/github/test_github_installation_token.py`
- `backend/services/devops/tests/models/github/enums/test_user_label.py`

**Done when:** The six files exist and `uv run ruff check` and `uv run ruff format --check` pass on them. `uv run --package devops pytest backend/services/devops/tests/models/github -n 2` passes once K10 is integrated.

**Brief:**

Write the tests of the GitHub models of the intake App client, which K10 builds in `backend/services/devops/src/erp_devops/models/github/`. Context: service `backend/services/devops` (uv package `devops`, Python package `erp_devops`), with its skeleton from T1.06. Specifications: [D433](docs/specs/06-decisions/f25-devops-agents/d433-user-family-and-labels.md) (a USER feature holds exactly one ticket carrying exactly one of the component labels), [BR-F25-02](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md), [E-F25-02](docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md) (issue, label USER, ticket), [E-F25-03](docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md), [BR-F25-12](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md), the labels of [Development process](docs/technical/delivery/development-process.md).

The models (every one `extra="forbid"`, `frozen=True`):
- `UserLabel` StrEnum in `erp_devops.models.github.enums`: USER `USER`, USER_FEATURE_REQUEST `USER-FEATURE-REQUEST`, USER_REPORTED_BUG `USER-REPORTED-BUG`, NEEDS_MAINTAINER_APPROVAL `needs-maintainer-approval`.
- `GithubIssueDraft` in `erp_devops.models.github.github_issue_draft`:
  - `title`: stripped, non-empty, at most `TITLE_MAX` = 256 characters.
  - `body`: stripped, non-empty, at most `BODY_MAX` = 65536 characters.
  - `labels`: non-empty List[UserLabel] with no duplicate.
  - A model validator refuses a draft that carries both USER-FEATURE-REQUEST and USER-REPORTED-BUG (D433).
- `GithubAdvisoryDraft` in `erp_devops.models.github.github_advisory_draft`: `summary` is non-empty and at most `SUMMARY_MAX` = 1024 characters, and `description` is non-empty and at most `DESCRIPTION_MAX` = 65536 characters.
- These answer models give every field a default, so that `erp_testing`'s `StandInServer` can answer their empty value. A value that is given is validated: an int >= 0 and not a bool, or a str.
  - `GithubIssue` in `erp_devops.models.github.github_issue`: `id` int default 0, `number` int default 0, `html_url` str default ''.
  - `GithubAdvisory` in `erp_devops.models.github.github_advisory`: `ghsa_id` default '', `html_url` default ''.
  - `GithubInstallationToken` in `erp_devops.models.github.github_installation_token`: `token` default '', `expires_at` default ''.

Exceptions come from `erp_devops.models.github.exceptions`, named `SEInvalid<Model>Exception` and `SE<Model>Invalid<Field>` (AGENT.md 'Exceptions'), for example `SEGithubIssueDraftInvalidLabels`. Each model gets the six tests of AGENT.md 'Tests'. Follow AGENT.md 'Tests': no `__init__.py`, one class per file, sentence names, no mocks.

### <a id="k03"></a>K03: Tests: intake and GitHub App configuration, sanitiser and security-term catalogues

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K11](#k11) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/tests/models/config/intake/test_intake_config.py`
- `backend/services/devops/tests/models/config/intake/test_github_app_config.py`
- `backend/services/devops/tests/models/sanitising/test_sanitiser_catalog.py`
- `backend/services/devops/tests/models/routing/test_security_term_catalog.py`
- `backend/services/devops/tests/conf/test_intake_sections.py`

**Done when:** The five files exist and `uv run ruff check` and `uv run ruff format --check` pass on them. `uv run --package devops pytest backend/services/devops/tests/models/config/intake backend/services/devops/tests/models/sanitising backend/services/devops/tests/models/routing backend/services/devops/tests/conf/test_intake_sections.py -n 2` passes once K11 is integrated.

**Brief:**

Write the tests of the intake configuration and of its catalogues, which K11 builds. Context: service `backend/services/devops` (uv package `devops`, Python package `erp_devops`). T1.06 delivers its root configuration model and `conf/app.yaml`: read them first. Specifications: [BR-F25-13](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md) (SC09 health data, HDS-certified path), [BR-F25-12](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md) (examples table), [UC-F25-01](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md) error flows and [BR-F3-32](docs/specs/02-functional/f03-assistant/business-rules/br-f03-32-retry-before-an-error.md) (1, 2 and 4 s retries), the [Privacy and GDPR](docs/specs/05-non-functional/privacy-gdpr.md) budget (no name, amount or company data), [D435](docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md).

Configuration sections (`extra="forbid"`, `validate_default=True`):
- `IntakeConfig` in `erp_devops.models.config.intake.intake_config`:
  - `records_dir`: default `data/intake`.
  - `secrets_dir`: default `/run/secrets`.
  - `retry_base_wait_ms`: int, default 1000, bounds `RETRY_BASE_WAIT_MS_MIN` = 1 and `RETRY_BASE_WAIT_MS_MAX` = 60000, bool refused.
  - `health_sectors`: List[str], default ['SC09'], each `SC` plus two digits.
  - `hds_certified_model_path`: bool, default False.
  - `sanitiser_catalog_path`: default `conf/catalogs/sanitiser_patterns.yaml`.
  - `security_terms_path`: default `conf/catalogs/security_terms.yaml`.
- `GithubAppConfig` in `erp_devops.models.config.intake.github_app_config`:
  - `api_url`: default `https://api.github.com`, an http or https URL with its trailing slash stripped.
  - `owner`: default `gpbcom`. `repository`: default `SimpleERP`.
  - `app_id` and `installation_id`: Optional[int] >= 1, default None.
  - `private_key_key`: default `devops-intake-app-private-key`, the name of a secret entry and never a key.
  - `timeout_s`: float, default 10.0, bounds `TIMEOUT_S_MIN` = 0.1 and `TIMEOUT_S_MAX` = 60.
- Exceptions come from `erp_devops.models.config.intake.exceptions` (`SEInvalidIntakeConfigException`, `SEIntakeConfigInvalidRetryBaseWaitMs`, ...).

Catalogues, subclasses of `erp_models.catalogs.yaml_catalog.YamlCatalog` (read it), whose `load(path)` raises the model's UNREADABLE exception on a missing or invalid file:
- `SanitiserCatalog` in `erp_devops.models.sanitising.sanitiser_catalog`: `patterns` is a non-empty List[str], each a valid regular expression, and `replacement` is a non-empty str, default `[removed]`. Exceptions come from `erp_devops.models.sanitising.exceptions`.
- `SecurityTermCatalog` in `erp_devops.models.routing.security_term_catalog`: `terms` is a non-empty List[str], each stripped and lower-cased. Exceptions come from `erp_devops.models.routing.exceptions`.

Each model gets the six tests of AGENT.md 'Tests'. The catalogue tests also load the real files of `backend/services/devops/conf/catalogs/`, found from `Path(__file__)`:
- The patterns of `sanitiser_patterns.yaml` catch an email (`jean.dupont@acme.fr`), phone numbers (`+33 6 12 34 56 78`, `06 12 34 56 78`), an IBAN (`FR76 3000 6000 0112 3456 7890 189`), amounts (`1 234,56 €`, `€1,234.56`, `250 EUR`) and a SIRET (`73282932000074`).
- A term of `security_terms.yaml` matches `Anyone can read other companies' invoices with this link`, and none matches `The total is shown in the wrong colour` (BR-F25-12 examples).

`tests/conf/test_intake_sections.py` checks that `backend/services/devops/conf/app.yaml` holds an `intake` and a `github` section with every field written out at its model default, and that the whole file loads into T1.06's root configuration. Follow AGENT.md 'Tests'.

### <a id="k04"></a>K04: Tests: GitHub App client and secret file reader (storage)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K12](#k12), [K14](#k14) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/tests/storage/github/github_app_client/conftest.py`
- `backend/services/devops/tests/storage/github/github_app_client/helpers.py`
- `backend/services/devops/tests/storage/github/github_app_client/test_installation_tokens.py`
- `backend/services/devops/tests/storage/github/github_app_client/test_issues.py`
- `backend/services/devops/tests/storage/github/github_app_client/test_advisories.py`
- `backend/services/devops/tests/storage/github/github_app_client/test_failures.py`
- `backend/services/devops/tests/storage/secrets/test_secret_file_reader.py`

**Done when:** The seven files exist and `uv run ruff check` and `uv run ruff format --check` pass on them. `uv run --package devops pytest backend/services/devops/tests/storage/github backend/services/devops/tests/storage/secrets -n 2` passes once K14 is integrated.

**Brief:**

Write the tests of the intake GitHub App client and of the secret reader, which K14 builds in `backend/services/devops/src/erp_devops/storage/`. Context: service `backend/services/devops` (uv package `devops`, Python package `erp_devops`). The intake service files issues through its own GitHub App (T1.02). Specifications: [BR-F25-02](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md), [D433](docs/specs/06-decisions/f25-devops-agents/d433-user-family-and-labels.md), [BR-F25-12](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md) (a private advisory, seen by maintainers only, never a public issue), [UC-F25-03](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md), [Security](docs/specs/05-non-functional/security.md), [D388](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md).

Secret reader:
- `SecretFileReader(secrets_dir: Path, logger=None)` in `erp_devops.storage.secrets.secret_file_reader`.
- `read(key: str) -> str` returns the stripped UTF-8 content of `<secrets_dir>/<key>`.
- It raises `SESecretUnreadableError` (from `erp_devops.storage.secrets.exceptions`, base `SESecretError`) when the file is missing or empty, or when the key is not a plain file name (it holds `/` or is `..`).
- The value never appears in an exception message or a log. Assert it with `erp_testing`'s log capture.

GitHub App client:
- `GithubAppClient(config: GithubAppConfig, secrets: SecretFileReader, logger=None)` in `erp_devops.storage.github.github_app_client`. `GithubAppConfig` comes from `erp_devops.models.config.intake.github_app_config`, and the drafts and answers from `erp_devops.models.github` (K03 and K02 give their fields).
- It has three async methods:
  - `create_issue(draft: GithubIssueDraft) -> GithubIssue`
  - `add_sub_issue(parent_number: int, child_id: int) -> None`
  - `report_vulnerability(draft: GithubAdvisoryDraft) -> GithubAdvisory`
- Each call follows the same steps:
  1. It mints an App JWT with RS256: `iss` is the app_id, `iat` is at most now, and `exp` is at most `iat` plus 600 s. The private key comes from `secrets.read(config.private_key_key)`.
  2. It exchanges the JWT at `POST /app/installations/{installation_id}/access_tokens`, with the header `Authorization: Bearer <jwt>`.
  3. It calls the API under `config.api_url` with `Authorization: Bearer <installation token>`, `Accept: application/vnd.github+json` and `X-GitHub-Api-Version: 2022-11-28`.
- The API calls:
  - `create_issue` posts to `/repos/{owner}/{repository}/issues` with JSON {title, body, labels: the label values}.
  - `add_sub_issue` posts to `/repos/{owner}/{repository}/issues/{parent_number}/sub_issues` with JSON {sub_issue_id: child_id}.
  - `report_vulnerability` posts to `/repos/{owner}/{repository}/security-advisories/reports` with JSON {summary, description}, and never touches the issues endpoint.
- Errors come from `erp_devops.storage.github.exceptions`, with base `SEGithubError`:
  - `SEGithubNotAnsweringError` for a refused connection, a timeout of `timeout_s`, a 5xx or a 429.
  - `SEGithubRefusedError` for any other non-2xx answer, and when `app_id` or `installation_id` is None, in which case no request is sent.
- The client never retries by itself and never logs the JWT, the token or the key.

Test with a real `StandInServer` of `erp_testing` (read `backend/shared/testing/src/erp_testing/stand_in/stand_in_server.py` and its `StandInRoute` and `StandInAnswer` models):
- The routes answer `GithubInstallationToken`, `GithubIssue` and `GithubAdvisory`.
- Generate an RSA key in `tmp_path` with `cryptography` and write it as the secret file.
- Verify the JWT the token route received with PyJWT and the public key.
- Assert paths, headers and JSON bodies from `server.requests`.
- Cover failures with answers of status 503, 429, 422 and 404, and with a closed port.

Put the shared fixtures in `conftest.py` and the shared functions in `helpers.py` (AGENT.md 'Tests'), with one test class per file and no mocks.

### <a id="k05"></a>K05: Tests: intake record repository (storage)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K15](#k15) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/tests/storage/intake/test_intake_record_repository.py`

**Done when:** The file exists and `uv run ruff check` and `uv run ruff format --check` pass on it. `uv run --package devops pytest backend/services/devops/tests/storage/intake -n 2` passes once K15 is integrated.

**Brief:**

Write the tests of the store that keeps each submission before any outside call, so that what was typed is kept when a send fails. K15 builds it in `backend/services/devops/src/erp_devops/storage/intake/`. Context: service `backend/services/devops` (uv package `devops`, Python package `erp_devops`). Specifications: [UC-F25-01](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md) and [UC-F25-02](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md) error flows (send fails: retried, and what was typed stays), [E-F25-01](docs/specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md), [BR-F25-02](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md) (a resend never files twice).

The repository:
- `IntakeRecordRepository(records_dir: Path, logger=None)` in `erp_devops.storage.intake.intake_record_repository`.
- `save(record: IntakeRecord) -> None` writes `<records_dir>/<submission_id>.json` in UTF-8 from `model_dump_json`. The write is atomic (a temporary file in the same folder, then `os.replace`), and the folder is created when it is missing.
- `load(submission_id: str) -> Optional[IntakeRecord]` returns None when there is no record.
- Errors come from `erp_devops.storage.intake.exceptions`, with base `SEIntakeRecordStorageError`:
  - `SEIntakeRecordUnreadableError` for a file that is not JSON or does not validate.
  - `SEIntakeRecordUnwritableError` when the folder cannot be written, for example when `records_dir` is a file.

`IntakeRecord` and `IntakeSubmission` (K09, `erp_devops.models.intake`) are described in K01: the submission holds T1.06's E-F25-01 request, the examples, the security flag, the company sectors and an optional masked screenshot. The record adds the route, the feature and ticket numbers, the ticket id, `sub_issue_linked`, `advisory_id` and `filed`.

Cases to test:
- A round trip keeps the text, the examples and the screenshot bytes exactly.
- A second save replaces the first.
- No temporary file is left behind.
- A second repository on the same folder reads what the first saved, as after a restart.
- An absent record gives None.
- A corrupt file and an unwritable folder raise their own exceptions.

Use real files in `tmp_path`, with no mocks, and follow AGENT.md 'Tests'.

### <a id="k06"></a>K06: Tests: sanitiser, route selector, screenshot masker and call retrier (service units)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K12](#k12), [K13](#k13), [K16](#k16), [K17](#k17), [K18](#k18) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/tests/service/sanitising/test_summary_sanitiser.py`
- `backend/services/devops/tests/service/routing/test_route_selector.py`
- `backend/services/devops/tests/service/screenshots/test_screenshot_masker.py`
- `backend/services/devops/tests/service/retries/test_call_retrier.py`

**Done when:** The four files exist and `uv run ruff check` and `uv run ruff format --check` pass on them. `uv run --package devops pytest backend/services/devops/tests/service/sanitising backend/services/devops/tests/service/routing backend/services/devops/tests/service/screenshots backend/services/devops/tests/service/retries -n 2` passes once K13, K16, K17 and K18 are integrated.

**Brief:**

Write the tests of four small business-rule classes of the intake service, in `backend/services/devops/src/erp_devops/service/`. K16, K17, K18 and K13 build them. Context: service `backend/services/devops` (uv package `devops`, Python package `erp_devops`). The models are those of K01 (intake) and K03 (configuration and catalogues): read those briefs' field lists in this plan. Specifications: [BR-F25-12](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md), [BR-F25-13](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), [D435](docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md), [UC-F25-01](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md) (masked screenshot, retries), [UC-F25-02](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md), [BR-F3-32](docs/specs/02-functional/f03-assistant/business-rules/br-f03-32-retry-before-an-error.md), [Privacy and GDPR](docs/specs/05-non-functional/privacy-gdpr.md).

1. `SummarySanitiser(catalog: SanitiserCatalog, logger=None)` in `erp_devops.service.sanitising.summary_sanitiser`:
   - `sanitise(text: str, known_values: List[str]) -> str` replaces each known value (case-insensitive) and every catalogue pattern match with `catalog.replacement`, then collapses runs of whitespace.
   - `title(text: str, known_values: List[str]) -> str` returns the sanitised first sentence (up to the first `.`, `!`, `?` or line break), cut at `TITLE_LENGTH_MAX` = 120 characters.
   - Use the real `backend/services/devops/conf/catalogs/sanitiser_patterns.yaml`. With known values ['Acme SARL', 'Jean Dupont'], the text `Acme SARL invoices fail for Jean Dupont, jean.dupont@acme.fr, +33 6 12 34 56 78, 1 234,56 €, IBAN FR76 3000 6000 0112 3456 7890 189` keeps none of those values but keeps `invoices fail`. A text without such data is unchanged.
2. `RouteSelector(config: IntakeConfig, terms: SecurityTermCatalog, logger=None)` in `erp_devops.service.routing.route_selector`. `select(submission: IntakeSubmission) -> IntakeRoute` checks in this order:
   - PERSON when one of the company sectors is in `config.health_sectors` and `hds_certified_model_path` is False. This is checked first, even when the report is also a security one.
   - Otherwise PRIVATE_ADVISORY when `submission.security` is True, or when a catalogue term appears, case-insensitive, in the request text or the examples.
   - Otherwise PUBLIC_ISSUE.
   - Cover the example tables of BR-F25-12 and BR-F25-13: a medical practice SC09 goes to a person, and the same with an HDS-certified path follows the usual routes.
3. `ScreenshotMasker(logger=None)` in `erp_devops.service.screenshots.screenshot_masker`:
   - `mask(screenshot: MaskedScreenshot) -> MaskedScreenshot` decodes the PNG with Pillow and fills every region with opaque black, clipped to the image.
   - It writes a new PNG with no metadata (no text chunk, no EXIF) and returns it with the same regions.
   - It raises `SEScreenshotUnreadableError` (from `erp_devops.service.screenshots.exceptions`, base `SEScreenshotError`) on bytes that carry the PNG signature but do not decode.
   - Assert that every pixel inside a region is (0, 0, 0) and that a pixel outside is unchanged. A region past the edge is clipped without error. A tEXt chunk `Author: Jean Dupont` in the input is gone from the output.
4. `CallRetrier(base_wait_ms: int, logger=None)` in `erp_devops.service.retries.call_retrier`, with `RETRIES: ClassVar[int] = 3`:
   - Async `call(operation: Callable[[], Awaitable[T]], retryable: Tuple[Type[Exception], ...]) -> T`.
   - On a retryable error it waits base, then 2 times base, then 4 times base ms (1, 2 and 4 s by default, BR-F3-32) and calls again. After the third retry it re-raises the last error.
   - Any other exception (a refusal) propagates at once, with no retry.
   - Count calls with a small async callable class defined in the test file: 1 call on success, 3 calls for two failures then a success, 4 calls then the error when it always fails, and 1 call for a refusal. With a base of 20 ms, the total wait is at least 140 ms (`time.monotonic`).

No mocks. Follow AGENT.md 'Tests' (one class per file, sentence names, parametrize).

### <a id="k07"></a>K07: Tests: intake service (filing, private routes, failed sends)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K19](#k19) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/tests/service/intake/intake_service/conftest.py`
- `backend/services/devops/tests/service/intake/intake_service/helpers.py`
- `backend/services/devops/tests/service/intake/intake_service/test_bug_reports.py`
- `backend/services/devops/tests/service/intake/intake_service/test_feature_requests.py`
- `backend/services/devops/tests/service/intake/intake_service/test_private_routes.py`
- `backend/services/devops/tests/service/intake/intake_service/test_failed_sends.py`

**Done when:** The six files exist and `uv run ruff check` and `uv run ruff format --check` pass on them. `uv run --package devops pytest backend/services/devops/tests/service/intake -n 2` passes once K19 is integrated.

**Brief:**

Write the behaviour tests of the intake service, which K19 builds in `backend/services/devops/src/erp_devops/service/intake/intake_service.py`. Context: service `backend/services/devops` (uv package `devops`, Python package `erp_devops`), with T1.06's E-F25-01 and E-F25-09 models. The models and collaborators are described in K01 to K06 of this plan. Specifications: [FL-F25-01](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-01-intake.md), [UC-F25-01](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md), [UC-F25-02](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md), [UC-F25-03](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md), [BR-F25-02](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md), [BR-F25-09](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), [BR-F25-12](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md), [BR-F25-13](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), [E-F25-02](docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md), [E-F25-03](docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md), [E-F25-09](docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md), [D433](docs/specs/06-decisions/f25-devops-agents/d433-user-family-and-labels.md), [BR-F3-32](docs/specs/02-functional/f03-assistant/business-rules/br-f03-32-retry-before-an-error.md), [Performance](docs/specs/05-non-functional/performance.md), [Privacy and GDPR](docs/specs/05-non-functional/privacy-gdpr.md).

The interface:
- `IntakeService.from_config(intake: IntakeConfig, github: GithubAppConfig, logger=None) -> IntakeService` is a classmethod that builds the record repository, the secret reader, the GitHub App client, the sanitiser, the route selector, the masker and the retrier from the configuration.
- Async `submit(submission: IntakeSubmission) -> IntakeReceipt`.

Behaviour to test (TICKET.md acceptance criteria 1 to 6):
- **Bug** (`test_bug_reports.py`):
  - One feature issue is filed with the label USER only. Then one ticket is filed with exactly USER-REPORTED-BUG and needs-maintainer-approval. Then the ticket is linked as a sub-issue of the feature (the ticket id posted to the feature's `sub_issues`).
  - No title or body sent to GitHub holds a value of the request's company or reporter records, an email, a phone number, an IBAN or an amount.
  - The body carries the submission id as reference, which links the ticket to its reporter through the stored record.
  - The screenshot is never sent to GitHub, and the stored record holds the masked one (pixels of its regions black).
  - The receipt has reference = submission id and status received.
  - The whole call completes within 5 s against the stand-in.
- **Feature** (`test_feature_requests.py`): the same with USER-FEATURE-REQUEST, and the sanitised examples appear in the ticket body.
- **Private routes** (`test_private_routes.py`):
  - A security-flagged report, and a report matching a security term (`Anyone can read other companies' invoices with this link`), make one POST to `security-advisories/reports` and none to `/issues`. The advisory id is saved and the receipt is received.
  - A company with sector SC09 and `hds_certified_model_path` False makes no GitHub request at all (not even a token). It is saved with route person and filed, and the receipt is received.
- **Failed sends** (`test_failed_sends.py`):
  - When GitHub answers 503, each call is tried 4 times (1 plus 3 retries), then `SEIntakeSendFailedError` (from `erp_devops.service.intake.exceptions`, base `SEIntakeError`) is raised, and the stored record still holds the text.
  - When GitHub answers 422, `SEIntakeRefusedError` is raised with no retry.
  - A resend of the same submission after GitHub answers again files exactly one feature and one ticket, resuming from the first step not done.
  - A resend of a filed submission makes no GitHub request and returns the same receipt.

Fixtures (`conftest.py`):
- A real `StandInServer` of `erp_testing` (read `backend/shared/testing/src/erp_testing/stand_in/stand_in_server.py`), with the routes of the installation token, issues, sub-issues and advisory reports, answering the `erp_devops.models.github` models.
- An RSA key generated with `cryptography` and written as the secret file in `tmp_path`.
- `IntakeConfig` with `records_dir` and `secrets_dir` in `tmp_path`, `retry_base_wait_ms=1` and the real catalogue paths of `backend/services/devops/conf/catalogs/` found from `Path(__file__)`.
- `GithubAppConfig` with `api_url` = the stand-in URL, app_id 1 and installation_id 1.

`helpers.py` holds the submission builders. No mocks. Follow AGENT.md 'Tests' (a folder named after the source file, one class per file).

### <a id="k08"></a>K08: Tests: intake HTTP API end to end

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K20](#k20) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/tests/api/http/intake_router/conftest.py`
- `backend/services/devops/tests/api/http/intake_router/helpers.py`
- `backend/services/devops/tests/api/http/intake_router/test_intake_router.py`
- `backend/services/devops/tests/api/http/intake_router/test_intake_router_failures.py`

**Done when:** The four files exist and `uv run ruff check` and `uv run ruff format --check` pass on them. `uv run --package devops pytest backend/services/devops/tests/api/http/intake_router -n 2` passes once K20 is integrated.

**Brief:**

Write the API tests of the intake endpoint, which K20 builds as `IntakeRouter` in `backend/services/devops/src/erp_devops/api/http/intake_router.py`. T1.06's application builder mounts it under `/v1`. Context: service `backend/services/devops` (uv package `devops`, Python package `erp_devops`). Read T1.06's application builder, problem handler, `conf/catalogs/error_codes.yaml` and its own API tests (`backend/services/devops/tests/api/`) first, to build the app and to send a request with the company context its middleware needs. Specifications: [UC-F25-01](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md), [UC-F25-02](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md), [UC-F25-03](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md), [BR-F25-02](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md), [BR-F25-09](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), [BR-F25-12](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md), [BR-F25-13](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), [D433](docs/specs/06-decisions/f25-devops-agents/d433-user-family-and-labels.md), [D388](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md), [Performance](docs/specs/05-non-functional/performance.md) (reports within 5 seconds), [Security](docs/specs/05-non-functional/security.md).

The contract:
- `POST /v1/intake/requests` takes an `IntakeSubmission` JSON (K01's fields: submission_id, request as T1.06's E-F25-01, examples, security, company_sectors, an optional screenshot with png_base64 and regions).
- It answers 201 with the `IntakeReceipt` JSON `{"reference": <submission_id>, "status": "received"}`.
- Failures are problem+json in T1.06's D122 pattern:
  - 503 with code `DEVOPS-INTAKE-01` when GitHub does not answer after the retries.
  - 502 with `DEVOPS-INTAKE-02` when GitHub refuses.
  - 422 with `DEVOPS-INTAKE-03` for a screenshot that does not decode.
  - 422 with T1.06's request code for an invalid body (a `submission_id` of `../x`, an unknown key).
  - No body quotes the request text.

Cover the six acceptance criteria of TICKET.md end to end:
1. A bug becomes one USER feature and one USER-REPORTED-BUG ticket with no name, amount or company data, the answer is received, and the response arrives within 5 s.
2. A feature request gets USER-FEATURE-REQUEST and the reference links it to its reporter.
3. A screenshot never reaches GitHub.
4. A possible vulnerability makes only the advisory report request.
5. An SC09 company makes no GitHub request and is answered received.
6. 503 from GitHub answers `DEVOPS-INTAKE-01`, and the same submission sent again once GitHub answers gets 201 with one feature and one ticket filed.

Fixtures:
- A real `StandInServer` of `erp_testing` for GitHub (routes answering `erp_devops.models.github` models).
- A generated RSA key in a `tmp_path` secrets folder.
- A configuration with `github.api_url` = the stand-in URL, `github.app_id` and `github.installation_id` 1, `intake.records_dir` and `intake.secrets_dir` in `tmp_path`, `intake.retry_base_wait_ms` 1, and the real catalogue paths.
- `httpx.AsyncClient` with `ASGITransport`, or FastAPI's `TestClient`.

No mocks. Follow AGENT.md 'Tests'.

### <a id="k09"></a>K09: Models: intake submission, masked screenshot, receipt, record and route

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K01](#k01) | [K15](#k15), [K17](#k17), [K18](#k18) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/src/erp_devops/models/intake/__init__.py`
- `backend/services/devops/src/erp_devops/models/intake/intake_submission.py`
- `backend/services/devops/src/erp_devops/models/intake/intake_receipt.py`
- `backend/services/devops/src/erp_devops/models/intake/intake_record.py`
- `backend/services/devops/src/erp_devops/models/intake/screenshots/`
- `backend/services/devops/src/erp_devops/models/intake/enums/`
- `backend/services/devops/src/erp_devops/models/intake/exceptions/`

**Done when:** `uv run --package devops pytest backend/services/devops/tests/models/intake -n 2` passes. `uv run ruff check backend/services/devops`, `uv run ruff format --check` on the files and `uv run mypy backend/services/devops/src` pass. `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Build the intake API's own models in `backend/services/devops/src/erp_devops/models/intake/`, exactly as K01's tests (`backend/services/devops/tests/models/intake/`) specify:
- `IntakeSubmission`, `IntakeReceipt` and `IntakeRecord` at the package root.
- `MaskRegion` and `MaskedScreenshot` in `screenshots/`.
- The `IntakeRoute` StrEnum (`@unique`) in `enums/`.
- Every exception in `exceptions/`, in sub-folders by model, all re-exported by `erp_devops.models.intake.exceptions` with a sorted `__all__`.

Read those tests first, and T1.06's E-F25-01 and E-F25-09 models, which `IntakeSubmission.request` and `IntakeReceipt.status` use. Specifications: [E-F25-01](docs/specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md), [E-F25-09](docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md), [UC-F25-01](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md), [UC-F25-02](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md), [BR-F25-09](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), [BR-F25-13](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md).

What each model must do:
- **The models only load and validate, and never log** (AGENT.md 'Pydantic models').
- Each field has `Field(description=...)` and a `validate_<field>` (`mode="before"`) raising its own `SE<Model>Invalid<Field>`. None becomes the default, bool is refused where a number is expected, and strings are stripped and refused when empty. Each model sets `extra="forbid"` and `frozen=True`.
- `PNG_BYTES_MAX` is a ClassVar. `submission_id` is restricted to letters, digits and `-` (1 to 64 characters), because it names the stored file.
- Keep at most five Python files per folder and one class per file, with Google docstrings and no `|` unions.

Report each choice that had a real alternative (TKT-14).

### <a id="k10"></a>K10: Models: GitHub labels, drafts and answers

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K02](#k02) | [K14](#k14), [K19](#k19), [K22](#k22) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/src/erp_devops/models/github/`

**Done when:** `uv run --package devops pytest backend/services/devops/tests/models/github -n 2` passes. `uv run ruff check backend/services/devops`, `uv run mypy backend/services/devops/src` and `uv run pytest tests/conventions -n 2` pass.

**Brief:**

Build the GitHub models of the intake App client in `backend/services/devops/src/erp_devops/models/github/`, exactly as K02's tests (`backend/services/devops/tests/models/github/`) specify. Read those tests first. The models are:
- The `UserLabel` StrEnum (`@unique`) in `enums/`, with members USER, USER-FEATURE-REQUEST, USER-REPORTED-BUG and needs-maintainer-approval.
- `GithubIssueDraft`, whose model validator refuses both component labels on one draft.
- `GithubAdvisoryDraft`.
- The answer models `GithubIssue`, `GithubAdvisory` and `GithubInstallationToken`, each with defaults on every field so that `erp_testing`'s `StandInServer` can answer their empty value.
- The exceptions, in `exceptions/` by model, re-exported by `erp_devops.models.github.exceptions`.

The bounds `TITLE_MAX`, `BODY_MAX`, `SUMMARY_MAX` and `DESCRIPTION_MAX` are ClassVars. Specifications: [D433](docs/specs/06-decisions/f25-devops-agents/d433-user-family-and-labels.md), [BR-F25-02](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md), [E-F25-02](docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md), [E-F25-03](docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md), [BR-F25-12](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md), [Development process](docs/technical/delivery/development-process.md) (the labels), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md).

Follow AGENT.md 'Pydantic models', 'Exceptions' and 'File shape': `extra="forbid"`, `frozen=True`, one validator per field with its own exception, no logging in models, at most five Python files per folder, no `|` unions. `GithubInstallationToken.token` holds a secret: no `__repr__` or message quotes it. Report each choice that had a real alternative (TKT-14).

### <a id="k11"></a>K11: Models and conf: intake and GitHub App configuration, sanitiser and security-term catalogues

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K03](#k03) | [K14](#k14), [K16](#k16), [K17](#k17) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/src/erp_devops/models/config/intake/`
- `backend/services/devops/src/erp_devops/models/sanitising/`
- `backend/services/devops/src/erp_devops/models/routing/`
- `backend/services/devops/src/erp_devops/models/config/devops_config.py`
- `backend/services/devops/conf/app.yaml`
- `backend/services/devops/conf/catalogs/sanitiser_patterns.yaml`
- `backend/services/devops/conf/catalogs/security_terms.yaml`

**Done when:** `uv run --package devops pytest backend/services/devops/tests/models/config backend/services/devops/tests/models/sanitising backend/services/devops/tests/models/routing backend/services/devops/tests/conf -n 2` passes, T1.06's existing configuration tests included. `uv run ruff check backend/services/devops`, `uv run mypy backend/services/devops/src` and `uv run pytest tests/conventions -n 2` pass.

**Brief:**

Build the configuration and catalogues of the intake, as K03's tests specify. Read the tests first, and also `backend/services/devops/tests/models/config/intake/`, `tests/models/sanitising/`, `tests/models/routing/` and `tests/conf/test_intake_sections.py`. What to build:
- `IntakeConfig` and `GithubAppConfig` in `erp_devops/models/config/intake/`, with their exceptions in `exceptions/`.
- `SanitiserCatalog` in `erp_devops/models/sanitising/` and `SecurityTermCatalog` in `erp_devops/models/routing/`, each subclassing `erp_models.catalogs.yaml_catalog.YamlCatalog` with its UNREADABLE exception.
- Add `intake: IntakeConfig` and `github: GithubAppConfig` sections, with default factories, to T1.06's root configuration model, assumed to be `erp_devops/models/config/devops_config.py`.
- Write both sections with every default into `backend/services/devops/conf/app.yaml`. `app_id` and `installation_id` are written as null: the deployment sets them through the `ERP_` environment overrides that T1.06's factory reads.
- Write the two catalogues as data, not Python (AGENT.md 'Data and enums'):
  - `conf/catalogs/sanitiser_patterns.yaml` holds regular expressions for emails, phone numbers (international and French), IBANs, amounts with a currency sign or code or a decimal separator, SIREN and SIRET numbers, and any run of 6 or more digits, with `replacement: "[removed]"`.
  - `conf/catalogs/security_terms.yaml` holds lower-case English and French terms of a possible vulnerability, such as vulnerability, security, exploit, injection, xss, csrf, password, leak, bypass, privilege, other companies, another company, unauthorised access, faille, sécurité, mot de passe, fuite and autre société. It must match the BR-F25-12 example and miss a display bug.

Specifications: [BR-F25-12](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md), [BR-F25-13](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), [D435](docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md), [BR-F3-32](docs/specs/02-functional/f03-assistant/business-rules/br-f03-32-retry-before-an-error.md), [Privacy and GDPR](docs/specs/05-non-functional/privacy-gdpr.md), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md).

Rules (AGENT.md):
- Bounds are `<FIELD>_MIN` and `<FIELD>_MAX` ClassVars.
- A field ending in `_key` names a secret entry and never holds a secret.
- Each field has its validator and its own exception, with no logging in models.
- Keep at most five Python files per folder.

If T1.06's root configuration file has another name, change that file instead and report the difference (TKT-19). Report each choice that had a real alternative (TKT-14).

### <a id="k12"></a>K12: Dependencies: httpx, PyJWT with cryptography, Pillow for the devops service

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K04](#k04), [K06](#k06) | [K14](#k14), [K18](#k18), [K22](#k22) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/pyproject.toml`
- `uv.lock`

**Done when:** `uv lock --check` passes. `uv run --package devops python -c "import httpx, jwt, PIL, cryptography"` exits 0. T1.06's existing tests under `backend/services/devops/tests` still pass with `uv run --package devops pytest backend/services/devops/tests -n 2 --ignore=backend/services/devops/tests/storage --ignore=backend/services/devops/tests/service --ignore=backend/services/devops/tests/api/http/intake_router --ignore=backend/services/devops/tests/models/intake --ignore=backend/services/devops/tests/models/github` or the T1.06 subset.

**Brief:**

Add the runtime dependencies that the intake needs to `backend/services/devops/pyproject.toml` (T1.06's uv package `devops`), then lock them in the workspace's `uv.lock` with `uv lock`. The dependencies are:
- `httpx` (>=0.27) for the GitHub App client. Move it from the dev group to the runtime dependencies if T1.06 put it there.
- `pyjwt[crypto]` (>=2.8), which brings `cryptography`, for the App's RS256 JWT.
- `pillow` (>=11) for re-masking the screenshot.

The tests that need them are K04's (`backend/services/devops/tests/storage/github/`, `tests/storage/secrets/`) and K06's (`tests/service/screenshots/`). Specifications: [UC-F25-01](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md) (masked screenshot), [UC-F25-03](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md) (filed through the intake App), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md) (one lock for every Python package at the workspace root), [D388](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) (the closed service adds no AGPL source: these are third-party libraries under permissive licences).

Change nothing else in the file: no console script, as AGENT.md 'Layout' says. Check that T1.06's boundary check, which refuses copied AGPL sources, still passes. Report each choice that had a real alternative (TKT-14).

### <a id="k13"></a>K13: Service: call retrier (BR-F3-32)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K06](#k06) | [K19](#k19) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/src/erp_devops/service/retries/`

**Done when:** `uv run --package devops pytest backend/services/devops/tests/service/retries -n 2` passes. `uv run ruff check backend/services/devops`, `uv run mypy backend/services/devops/src` and `uv run pytest tests/conventions -n 2` pass.

**Brief:**

Build `CallRetrier` in `backend/services/devops/src/erp_devops/service/retries/call_retrier.py`, as `backend/services/devops/tests/service/retries/test_call_retrier.py` (K06) specifies:
- The constructor is `CallRetrier(base_wait_ms: int, logger: Optional[Logger] = None)`, with `RETRIES: ClassVar[int] = 3`.
- Async `call[T](self, operation: Callable[[], Awaitable[T]], retryable: Tuple[Type[Exception], ...]) -> T`.
- On a retryable error it waits base, then 2 times base, then 4 times base ms (`asyncio.sleep`) and calls again. After the third retry fails it re-raises the last error.
- Any other exception, a refusal, propagates at once with no retry.

Specifications: [BR-F3-32](docs/specs/02-functional/f03-assistant/business-rules/br-f03-32-retry-before-an-error.md) (up to 3 retries, 1, 2 and 4 s, a refusal never retried), [UC-F25-01](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md) and [UC-F25-02](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md) error flows (send fails: retried).

It stays generic: it imports no storage, so that K19 passes the storage's not-answering exception as `retryable`. It logs a WARNING for each retry, with the attempt and the wait, and an ERROR, with the exception type only, just before giving up (AGENT.md 'Logging', lazy arguments). Give it a Google docstring with Notes on why refusals are not retried. Report each choice that had a real alternative (TKT-14).

### <a id="k14"></a>K14: Storage: GitHub App client and secret file reader

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K04](#k04), [K10](#k10), [K11](#k11), [K12](#k12), [K22](#k22) | [K19](#k19) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/src/erp_devops/storage/github/`
- `backend/services/devops/src/erp_devops/storage/secrets/`

**Done when:** `uv run --package devops pytest backend/services/devops/tests/storage/github backend/services/devops/tests/storage/secrets -n 2` passes. `uv run ruff check backend/services/devops`, `uv run mypy backend/services/devops/src` and `uv run pytest tests/conventions -n 2` pass.

**Brief:**

Build the intake GitHub App client and the secret reader, exactly as K04's tests specify. Read those tests first (`backend/services/devops/tests/storage/github/github_app_client/`, `backend/services/devops/tests/storage/secrets/`).

The secret reader:
- `SecretFileReader` in `erp_devops/storage/secrets/secret_file_reader.py`.
- Its exceptions `SESecretError` and `SESecretUnreadableError` go in `storage/secrets/exceptions/`.
- It reads `<secrets_dir>/<key>`, refuses a key that is not a plain file name, and never logs or quotes the value.

The GitHub App client:
- `GithubAppClient` in `erp_devops/storage/github/github_app_client.py`.
- Its exceptions `SEGithubError`, `SEGithubNotAnsweringError` and `SEGithubRefusedError` go in `storage/github/exceptions/`.
- It mints an RS256 App JWT (PyJWT), exchanges it for an installation token at `/app/installations/{id}/access_tokens`, then calls the API:
  - `POST /repos/{owner}/{repository}/issues`
  - `POST /repos/{owner}/{repository}/issues/{n}/sub_issues`
  - `POST /repos/{owner}/{repository}/security-advisories/reports`
- Every call sends the `Accept` and `X-GitHub-Api-Version: 2022-11-28` headers and uses `httpx.AsyncClient` with `timeout_s`.
- It maps connection failures, timeouts, 5xx and 429 to not-answering, and every other non-2xx answer, or a missing `app_id` or `installation_id`, to refused.
- It parses answers into `erp_devops.models.github` models, keeping only the models' fields from GitHub's larger answers.
- It does no retry: the service layer retries.

Specifications: [UC-F25-03](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md), [BR-F25-02](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md), [BR-F25-12](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md), [D433](docs/specs/06-decisions/f25-devops-agents/d433-user-family-and-labels.md), [D435](docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md), [D388](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) (the closed service reaches GitHub and SimpleERP only through public APIs), [Security](docs/specs/05-non-functional/security.md).

AGENT.md rules:
- The storage layer only reads and writes. It imports `models` and nothing above it.
- The logger is the last constructor argument.
- Logging uses lazy arguments: an INFO for what was filed (the number only, never a title or body), a DEBUG for each step, and an ERROR, with the exception type and the HTTP status only, just before raising.
- **Never log the JWT, the token, the key or the request text.**
- No class has `start` or `stop`: open the `httpx.AsyncClient` per call with `async with`.
- Keep at most five Python files per folder.

Report each choice that had a real alternative (TKT-14).

### <a id="k15"></a>K15: Storage: intake record repository

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K05](#k05), [K09](#k09) | [K19](#k19) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/src/erp_devops/storage/intake/`

**Done when:** `uv run --package devops pytest backend/services/devops/tests/storage/intake -n 2` passes. `uv run ruff check backend/services/devops`, `uv run mypy backend/services/devops/src` and `uv run pytest tests/conventions -n 2` pass.

**Brief:**

Build `IntakeRecordRepository` in `backend/services/devops/src/erp_devops/storage/intake/intake_record_repository.py`, with its exceptions `SEIntakeRecordStorageError`, `SEIntakeRecordUnreadableError` and `SEIntakeRecordUnwritableError` in `storage/intake/exceptions/`, exactly as `backend/services/devops/tests/storage/intake/test_intake_record_repository.py` (K05) specifies:
- It keeps one JSON file per submission, `<records_dir>/<submission_id>.json`, in UTF-8.
- The write is atomic: a temporary file in the same folder, then `os.replace`. The folder is created when it is missing.
- `load` returns None for an absent record and raises the unreadable error on a corrupt one.

The record is K09's `IntakeRecord` (`erp_devops.models.intake.intake_record`). Specifications: [UC-F25-01](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md) and [UC-F25-02](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md) error flows (what was typed stays), [BR-F25-02](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md) (a resend resumes and never files twice), [E-F25-01](docs/specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md), [Privacy and GDPR](docs/specs/05-non-functional/privacy-gdpr.md).

AGENT.md rules:
- Files are opened with `encoding="utf-8"`.
- Logging uses lazy arguments: an INFO with the submission id on save, a DEBUG on load, and an ERROR, with the exception type only, before raising.
- **Never log the request text, the company or the reporter.**
- Keep the cause with `raise ... from error`.

The Notes of the docstring say that this file store keeps what was typed until the closed service has its database (an assumption of this ticket). Report each choice that had a real alternative (TKT-14).

### <a id="k16"></a>K16: Service: summary sanitiser

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K06](#k06), [K11](#k11) | [K19](#k19) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/src/erp_devops/service/sanitising/`

**Done when:** `uv run --package devops pytest backend/services/devops/tests/service/sanitising -n 2` passes. `uv run ruff check backend/services/devops`, `uv run mypy backend/services/devops/src` and `uv run pytest tests/conventions -n 2` pass.

**Brief:**

Build `SummarySanitiser` in `backend/services/devops/src/erp_devops/service/sanitising/summary_sanitiser.py`, as `backend/services/devops/tests/service/sanitising/test_summary_sanitiser.py` (K06) specifies:
- The constructor is `SummarySanitiser(catalog: SanitiserCatalog, logger=None)`.
- `sanitise(text, known_values)` replaces every known value (case-insensitive, escaped as literal text) and every catalogue pattern match with `catalog.replacement`, then collapses runs of whitespace.
- `title(text, known_values)` returns the sanitised first sentence, cut at `TITLE_LENGTH_MAX: ClassVar[int] = 120`.
- Compile the patterns once, in the constructor.

The catalogue is K11's `SanitiserCatalog` (`erp_devops.models.sanitising.sanitiser_catalog`), loaded from `backend/services/devops/conf/catalogs/sanitiser_patterns.yaml`. Specifications: [BR-F25-02](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md) (the ticket is written from the request), [UC-F25-03](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md), [Privacy and GDPR](docs/specs/05-non-functional/privacy-gdpr.md) (TICKET.md: the ticket holds no name, amount or company data), [D435](docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md).

It is deterministic, with no AI call. It logs a DEBUG with the number of replacements only, never the text (AGENT.md 'Logging'). Write a Google docstring with Notes on why the known values are replaced before the patterns. Report each choice that had a real alternative (TKT-14).

### <a id="k17"></a>K17: Service: route selector (health data to a person, vulnerabilities private)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K06](#k06), [K09](#k09), [K11](#k11) | [K19](#k19) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/src/erp_devops/service/routing/`

**Done when:** `uv run --package devops pytest backend/services/devops/tests/service/routing -n 2` passes. `uv run ruff check backend/services/devops`, `uv run mypy backend/services/devops/src` and `uv run pytest tests/conventions -n 2` pass.

**Brief:**

Build `RouteSelector` in `backend/services/devops/src/erp_devops/service/routing/route_selector.py`, as `backend/services/devops/tests/service/routing/test_route_selector.py` (K06) specifies:
- The constructor is `RouteSelector(config: IntakeConfig, terms: SecurityTermCatalog, logger=None)`.
- `select(submission: IntakeSubmission) -> IntakeRoute` checks in this order:
  1. `IntakeRoute.PERSON` when a company sector is in `config.health_sectors` and `config.hds_certified_model_path` is False.
  2. Otherwise `PRIVATE_ADVISORY` when `submission.security` is True, or when a catalogue term appears, case-insensitive, in the request text or an example.
  3. Otherwise `PUBLIC_ISSUE`.
- Use `match`/`case` where it branches on an enum.

The models are K09's (`erp_devops.models.intake`) and K11's (`erp_devops.models.config.intake.intake_config`, `erp_devops.models.routing.security_term_catalog`). Specifications: [BR-F25-13](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md) (a company holding health data goes to a person, with no agent run on its data, unless the hosting and the whole model path are HDS-certified), [BR-F25-12](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md) (a possible vulnerability never becomes a public USER issue), [UC-F25-01](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md) (4a security), [UC-F25-03](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md) (2a), [D435](docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md), [Security](docs/specs/05-non-functional/security.md).

It logs an INFO with the route chosen and the reason (health sector, reporter flag or term matched), never the text. The Notes of the docstring say, in bold, that health is checked first so that no health data leaves for GitHub, and that a match errs on the private side. Report each choice that had a real alternative (TKT-14).

### <a id="k18"></a>K18: Service: screenshot masker

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K06](#k06), [K09](#k09), [K12](#k12) | [K19](#k19) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/src/erp_devops/service/screenshots/`

**Done when:** `uv run --package devops pytest backend/services/devops/tests/service/screenshots -n 2` passes. `uv run ruff check backend/services/devops`, `uv run mypy backend/services/devops/src` and `uv run pytest tests/conventions -n 2` pass.

**Brief:**

Build `ScreenshotMasker` in `backend/services/devops/src/erp_devops/service/screenshots/screenshot_masker.py`, with `SEScreenshotError` and `SEScreenshotUnreadableError` in `service/screenshots/exceptions/`, as `backend/services/devops/tests/service/screenshots/test_screenshot_masker.py` (K06) specifies:
- `mask(screenshot: MaskedScreenshot) -> MaskedScreenshot` opens the PNG with Pillow.
- It fills every `MaskRegion` with opaque black, clipped to the image.
- It saves a fresh PNG without any metadata (no text chunks, no EXIF, no ICC profile).
- It returns a new `MaskedScreenshot` with the masked image and the same regions.
- Bytes that do not decode raise `SEScreenshotUnreadableError`, logged at ERROR with the exception type only.

The models are K09's (`erp_devops.models.intake.screenshots`). Specifications: [UC-F25-01](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md) (main flow step 3 and acceptance criterion 3: a screenshot added is masked), [Privacy and GDPR](docs/specs/05-non-functional/privacy-gdpr.md), [D435](docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md) (masked, never secrets).

It logs an INFO with the number of regions masked and the image size in px. The Notes of the docstring say that the client finds the regions (T1.09) and that the service applies them again so that an unmasked image is never kept. Report each choice that had a real alternative (TKT-14).

### <a id="k19"></a>K19: Service: intake service (one USER feature, one ticket, private routes, retries)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 5 | [K07](#k07), [K10](#k10), [K13](#k13), [K14](#k14), [K15](#k15), [K16](#k16), [K17](#k17), [K18](#k18) | [K20](#k20) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/src/erp_devops/service/intake/`

**Done when:** `uv run --package devops pytest backend/services/devops/tests/service -n 2` passes. `uv run ruff check backend/services/devops`, `uv run mypy backend/services/devops/src` and `uv run pytest tests/conventions -n 2` pass.

**Brief:**

Build `IntakeService` in `backend/services/devops/src/erp_devops/service/intake/intake_service.py`, with `SEIntakeError`, `SEIntakeSendFailedError` and `SEIntakeRefusedError` in `service/intake/exceptions/`, exactly as K07's tests (`backend/services/devops/tests/service/intake/intake_service/`) specify. Read them first.

The interface:
- `from_config(intake: IntakeConfig, github: GithubAppConfig, logger=None)` is a classmethod under the public banner. It builds `IntakeRecordRepository`, `SecretFileReader`, `GithubAppClient`, `SummarySanitiser` (catalogue loaded from `intake.sanitiser_catalog_path`), `RouteSelector` (terms from `intake.security_terms_path`), `ScreenshotMasker` and `CallRetrier(intake.retry_base_wait_ms)`. The api layer then imports only `service`.
- `__init__` takes those collaborators.

Async `submit(submission) -> IntakeReceipt` works in this order:
1. A filed record returns the same receipt with no call.
2. Otherwise it masks the screenshot, selects the route and saves the record, all before any outside call.
3. Route PERSON: it saves the record filed and calls nothing.
4. Route PRIVATE_ADVISORY: `report_vulnerability` with a sanitised summary (the title) and description, then saves `advisory_id`.
5. Route PUBLIC_ISSUE:
   - The feature issue, labelled `UserLabel.USER`.
   - Then the ticket, with exactly one component label (USER_REPORTED_BUG for a bug, USER_FEATURE_REQUEST for a feature, from T1.06's E-F25-01 kind) plus NEEDS_MAINTAINER_APPROVAL.
   - Then `add_sub_issue(feature_number, ticket_id)`.
   - It saves after each step and skips the steps already saved, so a resend resumes.
6. It returns `IntakeReceipt(reference=submission_id, status=received)`, the received member of T1.06's E-F25-09 status enum.

Content sent to GitHub:
- The known values are every string value of the request's company and reporter records.
- The body carries the sanitised text, the sanitised examples, `Reference: <submission_id>` and `Reporters: 1`, plus a line saying a masked screenshot is kept by the intake service when one exists.
- The screenshot itself is never sent.

Errors:
- Every GitHub call goes through `CallRetrier` with `SEGithubNotAnsweringError` as retryable.
- After the last retry it raises `SEIntakeSendFailedError` from the error. A `SEGithubRefusedError` becomes `SEIntakeRefusedError` with no retry. In both cases the saved record stays.
- A screenshot that does not decode lets `SEScreenshotUnreadableError` through.

Specifications: [FL-F25-01](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-01-intake.md), [UC-F25-01](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md), [UC-F25-02](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md), [UC-F25-03](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md), [BR-F25-02](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md), [BR-F25-09](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), [BR-F25-12](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md), [BR-F25-13](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), [E-F25-01](docs/specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md), [E-F25-02](docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md), [E-F25-03](docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md), [E-F25-09](docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md), [D433](docs/specs/06-decisions/f25-devops-agents/d433-user-family-and-labels.md), [D435](docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md), [BR-F3-32](docs/specs/02-functional/f03-assistant/business-rules/br-f03-32-retry-before-an-error.md), [Performance](docs/specs/05-non-functional/performance.md), [Privacy and GDPR](docs/specs/05-non-functional/privacy-gdpr.md).

AGENT.md rules:
- `service` imports `storage` and `models`, never `api`.
- Use `match`/`case` on the route.
- Logging uses lazy arguments: an INFO for each thing filed (numbers and route only), a DEBUG for skipped steps, a WARNING when a resend resumes, and an ERROR before raising.
- **Never log the text, the company or the reporter.**
- If the class grows past one concern, split helpers into their own files of `service/intake/`, keeping at most five per folder.

Report each choice that had a real alternative (TKT-14).

### <a id="k20"></a>K20: API: POST /v1/intake/requests, its problem codes and its wiring

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 6 | [K08](#k08), [K19](#k19) | [K21](#k21) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/src/erp_devops/api/http/intake_router.py`
- `backend/services/devops/src/erp_devops/api/http/app_builder.py`
- `backend/services/devops/src/erp_devops/api/http/problem_handler.py`
- `backend/services/devops/conf/catalogs/error_codes.yaml`
- `backend/services/devops/openapi.json`

**Done when:** `uv run --package devops pytest backend/services/devops/tests -n 2` passes, with every test of T1.06 and T1.08. `uv run ruff check backend/services/devops`, `uv run mypy backend/services/devops/src` and `uv run pytest tests/conventions -n 2` pass. From `backend/services/devops/`, `uv run --package devops uvicorn --factory erp_devops.api.app_factory:AppFactory.create --port 8000` serves `/openapi.json` listing `POST /v1/intake/requests`.

**Brief:**

Expose the intake on T1.06's FastAPI application, exactly as K08's tests (`backend/services/devops/tests/api/http/intake_router/`) specify. Read them first, along with T1.06's application builder, problem handler and error catalogue.

What to build:
- `IntakeRouter(service: IntakeService, logger=None)` in `erp_devops/api/http/intake_router.py`. Its `router` (an `APIRouter`) declares `POST /intake/requests`: it takes an `IntakeSubmission` body, awaits `service.submit` and answers 201 with the `IntakeReceipt`. It holds no business rule.
- In T1.06's `api/http/app_builder.py`, build `IntakeService.from_config(config.intake, config.github, logger)` and include the router under the `/v1` prefix, behind the company middleware (not a public path).
- In `api/http/problem_handler.py`, map the errors to problem+json in the D122 pattern:
  - `SEIntakeSendFailedError` to 503 with code `DEVOPS-INTAKE-01`.
  - `SEIntakeRefusedError` to 502 with `DEVOPS-INTAKE-02`.
  - `SEScreenshotUnreadableError` to 422 with `DEVOPS-INTAKE-03`.
  - No message of an exception reaches a body or a log, only `type(error).__name__`.
- Add the three codes to `conf/catalogs/error_codes.yaml` with their title, why and action keys and their reference.
- If T1.06 commits `backend/services/devops/openapi.json` with a test comparing it to `app.openapi()`, regenerate it with the `.github/scripts/` script T1.06 uses. Otherwise leave it absent.

Specifications: [UC-F25-01](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md) (API exposure through T5 with the caller's rights, error flows), [UC-F25-02](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md), [UC-F25-03](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md), [BR-F25-09](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), [BR-F25-12](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md), [BR-F25-13](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), [D388](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md), [Performance](docs/specs/05-non-functional/performance.md), [Security](docs/specs/05-non-functional/security.md).

AGENT.md rules:
- `api` imports `service` and `models`, never `storage`.
- There is no command line and no module-level application.
- Logging uses lazy arguments, with an INFO for each request received (reference only).
- Keep at most five Python files in `api/http/`.

If T1.06's builder, handler or catalogue have other names, change those files instead and report the difference (TKT-19). Report each choice that had a real alternative (TKT-14).

### <a id="k21"></a>K21: READMEs: devops service, services and backend (TKT-29)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 7 | [K20](#k20) | [K23](#k23) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/README.md`
- `backend/services/devops/.graphify/`
- `backend/services/README.md`
- `backend/services/.graphify/`
- `backend/README.md`
- `backend/.graphify/`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/services/devops`, `python3 .claude/scripts/docs/readmes.py check --folder backend/services` and `python3 .claude/scripts/docs/readmes.py check --folder backend` print nothing.

**Brief:**

Update the README of `backend/services/devops` (written by T1.06) for the intake, in the shape of the `readme` skill (`.claude/skills/readme/`, TKT-29, AGENT.md 'READMEs'). Then update the lines about the devops service in `backend/services/README.md` and `backend/README.md`, and redraw the graphify graphs of the three folders with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>`.

The devops README sections:
- **🔭 Overview:** the closed intake API.
- **💼 Business logic:** one USER feature with exactly one ticket labelled `USER-FEATURE-REQUEST` or `USER-REPORTED-BUG` ([BR-F25-02](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md), [D433](docs/specs/06-decisions/f25-devops-agents/d433-user-family-and-labels.md)), and status received in plain words ([BR-F25-09](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md)). A possible vulnerability goes to a private advisory ([BR-F25-12](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md)), and health data goes to a person with no agent ([BR-F25-13](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md)). Summaries are sanitised, screenshots masked, and retries follow [BR-F3-32](docs/specs/02-functional/f03-assistant/business-rules/br-f03-32-retry-before-an-error.md), with why a company needs each rule, from [UC-F25-01](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md), [UC-F25-02](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md), [UC-F25-03](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md) and [FL-F25-01](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-01-intake.md).
- **⚙️ How it works:** the steps of `IntakeService.submit`, each linked to its file under `src/erp_devops/` (router, intake service, route selector, sanitiser, masker, retrier, record repository, GitHub App client, secret reader), with a Mermaid diagram of submission → saved record → route → person, private advisory, or USER feature plus ticket.
- **🕸️ Code graph:** the refreshed graph.
- **📁 Structure:** the tree with one comment per entry.
- **Configuration:** the `intake` and `github` sections of `conf/app.yaml` and the two catalogues.
- **Testing:** the test commands.
- **Related documentation:** [DevOps](docs/technical/operations/devops.md), [Repository layout](docs/technical/architecture/repository-layout.md), [D388](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md).

Invent nothing (TKT-8): the screens are T1.09, triage targets T1.11, duplicates and triage T1.16, the vulnerability case T1.28, and the status follow-up T1.26, each said to come in its ticket. Use British English and no em dashes. Change no code and no specification.

### <a id="k22"></a>K22: Models: GitHub models in entity sub-folders, and Pillow

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K10](#k10), [K12](#k12) | [K14](#k14), [K23](#k23) |

**Files** (only this task may change them in its wave):

- `backend/services/devops/src/erp_devops/models/github/`
- `backend/services/devops/tests/models/github/`
- `backend/services/devops/tests/api/http/intake_router/conftest.py`
- `backend/services/devops/tests/service/intake/intake_service/conftest.py`
- `backend/services/devops/tests/storage/github/github_app_client/helpers.py`
- `backend/services/devops/pyproject.toml`
- `uv.lock`

**Done when:** tests/conventions has no failure in models/github (folder size, exceptions and enums re-exports), tests/models/github passes, and pillow is in pyproject.toml and uv.lock

**Brief:**

Added by the person's approval on 2026-11-28 (TKT-11): `src/erp_devops/models/github/` and `tests/models/github/` each hold 7 Python files, over the limit of five (AGENT.md 'File shape'), and no task of the plan owned both the models and the tests that import them.
- Move `github_issue.py` and `github_issue_draft.py` into `models/github/issues/`, and `github_advisory.py` and `github_advisory_draft.py` into `models/github/advisories/`, each with an empty `__init__.py`. Keep `github_installation_token.py`, `user_feature.py` and `user_ticket.py` where they are.
- Mirror it in `tests/models/github/issues/` and `tests/models/github/advisories/` (no `__init__.py` in tests).
- Update every import of the moved modules (`erp_devops.models.github.github_issue` becomes `erp_devops.models.github.issues.github_issue`, and so on) in the files of this task. Do not leave a re-export shim at the old path.
- Make `models/github/exceptions/__init__.py` and `models/github/enums/__init__.py` re-export everything under them in a sorted `__all__`, the new exception packages and `UserLabel` included (AGENT.md 'File shape').
- Add `pillow` to the runtime dependencies of `backend/services/devops/pyproject.toml` and update `uv.lock` with `uv lock` (K18's screenshot masker needs it).
- Done when `uv run --all-packages pytest tests/conventions -n 2` reports no failure in these folders and the tests of `tests/models/github` pass.

### <a id="k23"></a>K23: Tests: the devops service's own stand-in server, no AGPL code (D388)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 8 | [K21](#k21), [K22](#k22) | none |

**Files** (only this task may change them in its wave):

- `backend/services/devops/tests/support/`
- `backend/services/devops/tests/api/http/intake_router/conftest.py`
- `backend/services/devops/tests/api/http/intake_router/helpers.py`
- `backend/services/devops/tests/api/http/intake_router/test_intake_router.py`
- `backend/services/devops/tests/api/http/intake_router/test_intake_router_failures.py`
- `backend/services/devops/tests/service/intake/intake_service/conftest.py`
- `backend/services/devops/tests/service/intake/intake_service/helpers.py`
- `backend/services/devops/tests/service/intake/intake_service/test_bug_reports.py`
- `backend/services/devops/tests/service/intake/intake_service/test_failed_sends.py`
- `backend/services/devops/tests/service/intake/intake_service/test_feature_requests.py`
- `backend/services/devops/tests/service/intake/intake_service/test_private_routes.py`
- `backend/services/devops/tests/storage/github/github_app_client/conftest.py`
- `backend/services/devops/tests/storage/github/github_app_client/helpers.py`
- `backend/services/devops/tests/storage/github/github_app_client/test_advisories.py`
- `backend/services/devops/tests/storage/github/github_app_client/test_failures.py`
- `backend/services/devops/tests/storage/github/github_app_client/test_installation_tokens.py`
- `backend/services/devops/tests/storage/github/github_app_client/test_issues.py`
- `backend/services/devops/tests/storage/secrets/test_secret_file_reader.py`
- `backend/services/devops/pyproject.toml`
- `uv.lock`
- `backend/services/devops/src/erp_devops/models/sanitising/yaml_catalog.py`
- `backend/services/devops/README.md`

**Done when:** tests/boundary passes (no AGPL import, dependency or copy), every devops test passes, tests/conventions and mypy pass

**Brief:**

Added by the person's approval on 2026-11-28 (TKT-11). T1.06's boundary check (`backend/services/devops/tests/boundary/`, D388: the closed service never links or copies AGPL code, tests included) fails on this ticket: the 17 test files of this task import the AGPL package `erp_testing` (its stand-in HTTP server), `pyproject.toml` lists `erp-testing` in its dev group, and `src/erp_devops/models/sanitising/yaml_catalog.py` copies 20 consecutive lines of `backend/models/src/erp_models/catalogs/yaml_catalog.py`.
- Write the service's own small stand-in HTTP server in `backend/services/devops/tests/support/` (one class per file, at most five files per folder, AGENT.md 'File shape'), with only what these tests use: start and stop, answer a method and path with a status and a JSON body, and record the requests. Write it from what the tests need, in your own words: do not read or copy `backend/shared/testing/`.
- Move the 17 test files onto it and remove every `erp_testing` import. Remove `erp-testing` from `pyproject.toml` (dev group and `[tool.uv.sources]`) and run `uv lock`.
- Rewrite `yaml_catalog.py` so that it does what it does today without copying the AGPL `YamlCatalog`: the boundary check fails on 20 identical consecutive lines.
- `README.md`: it says `conf/app.yaml` holds an empty mapping; the file now writes out the `intake` and `github` sections. Correct that sentence only.
- Done when, from `backend/services/devops`, `uv run --package devops pytest tests -n 2` passes, the boundary check included, and `uv run --all-packages pytest tests/conventions -n 2` and mypy pass from the repository root.

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Tests: intake models (submission, screenshot, receipt, record, route)",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/services/devops/tests/models/intake/test_intake_submission.py",
      "backend/services/devops/tests/models/intake/test_intake_receipt.py",
      "backend/services/devops/tests/models/intake/test_intake_record.py",
      "backend/services/devops/tests/models/intake/screenshots/test_mask_region.py",
      "backend/services/devops/tests/models/intake/screenshots/test_masked_screenshot.py",
      "backend/services/devops/tests/models/intake/enums/test_intake_route.py"
    ],
    "brief": "Write the tests of the intake API's own models, which K09 builds in `backend/services/devops/src/erp_devops/models/intake/`. Context: the closed `devops` service is `backend/services/devops` (uv package `devops`, Python package `erp_devops`), whose skeleton and E-F25 models come from prerequisite ticket T1.06. Read T1.06's `src/erp_devops/models/` first and import its E-F25-01 and E-F25-09 models by their real paths. Specifications: [E-F25-01](docs/specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md), [E-F25-09](docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md), [UC-F25-01](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md) (masked screenshot, step 4a security, error flow: what was typed stays), [UC-F25-02](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md) (examples), [BR-F25-09](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), [BR-F25-13](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nThe models (every one `extra=\"forbid\"`, `frozen=True`):\n- `IntakeSubmission` in `erp_devops.models.intake.intake_submission`:\n  - `submission_id`: str, stripped, 1 to 64 characters of letters, digits and `-` only. It is the idempotency key the hosted SimpleERP sends again on a retry, and the record's file name, so `../x`, `a/b`, an empty text and a non-text are refused.\n  - `request`: T1.06's E-F25-01 model (company, reporter, kind bug or feature, text), required.\n  - `examples`: List[str], default [], each stripped and non-empty.\n  - `security`: bool, default False (the reporter flags a security problem). A non-bool is refused.\n  - `company_sectors`: List[str], default [], each a sector code `SC` plus two digits, such as `SC09`.\n  - `screenshot`: Optional[MaskedScreenshot], default None.\n- `MaskRegion` in `erp_devops.models.intake.screenshots.mask_region`: `x_px` and `y_px` are int >= 0, `width_px` and `height_px` are int >= 1. A bool is refused.\n- `MaskedScreenshot` in `erp_devops.models.intake.screenshots.masked_screenshot`:\n  - `png_base64`: str of valid base64 whose bytes start with the PNG signature and are at most `PNG_BYTES_MAX` = 5242880 bytes.\n  - `regions`: List[MaskRegion], default [].\n  - `png_bytes` property: the decoded bytes. Build test PNGs with the standard library (struct, zlib) or a fixed literal.\n- `IntakeReceipt` in `erp_devops.models.intake.intake_receipt`: `reference` is a non-empty str (the submission id), and `status` is T1.06's E-F25-09 status enum. Any status but received is refused (BR-F25-09).\n- `IntakeRecord` in `erp_devops.models.intake.intake_record`:\n  - `submission`: IntakeSubmission.\n  - `route`: IntakeRoute.\n  - `feature_number`, `ticket_number`, `ticket_id`: Optional[int] >= 1, default None.\n  - `sub_issue_linked`: bool, default False.\n  - `advisory_id`: Optional[str], default None.\n  - `filed`: bool, default False.\n- `IntakeRoute` StrEnum in `erp_devops.models.intake.enums`: PUBLIC_ISSUE `public_issue`, PRIVATE_ADVISORY `private_advisory`, PERSON `person`. Test its members and values.\n\nExceptions are imported from `erp_devops.models.intake.exceptions` and named as AGENT.md 'Exceptions' says: the model base is `SEInvalid<Model>Exception` and each field has `SE<Model>Invalid<Field>`, for example `SEInvalidIntakeSubmissionException`, `SEIntakeSubmissionInvalidSubmissionId`, `SEMaskRegionInvalidWidthPx`, `SEMaskedScreenshotInvalidPngBase64`, `SEIntakeReceiptInvalidStatus`. Each field exception subclasses its model base.\n\nEvery model gets the six tests of AGENT.md 'Tests': defaults, full valid construction, None becomes the default, bad values rejected with their own exception, unknown keys rejected, round trip. Follow AGENT.md 'Tests': no `__init__.py`, one `Test<Subject>` class per file, sentence names, parametrize, no mocks.",
    "done_when": "The six files exist and `uv run ruff check` and `uv run ruff format --check` pass on them. `uv run --package devops pytest backend/services/devops/tests/models/intake -n 2` passes once K09 is integrated.",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Tests: GitHub models (labels, drafts, answers)",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/services/devops/tests/models/github/test_github_issue.py",
      "backend/services/devops/tests/models/github/test_github_issue_draft.py",
      "backend/services/devops/tests/models/github/test_github_advisory.py",
      "backend/services/devops/tests/models/github/test_github_advisory_draft.py",
      "backend/services/devops/tests/models/github/test_github_installation_token.py",
      "backend/services/devops/tests/models/github/enums/test_user_label.py"
    ],
    "brief": "Write the tests of the GitHub models of the intake App client, which K10 builds in `backend/services/devops/src/erp_devops/models/github/`. Context: service `backend/services/devops` (uv package `devops`, Python package `erp_devops`), with its skeleton from T1.06. Specifications: [D433](docs/specs/06-decisions/f25-devops-agents/d433-user-family-and-labels.md) (a USER feature holds exactly one ticket carrying exactly one of the component labels), [BR-F25-02](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md), [E-F25-02](docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md) (issue, label USER, ticket), [E-F25-03](docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md), [BR-F25-12](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md), the labels of [Development process](docs/technical/delivery/development-process.md).\n\nThe models (every one `extra=\"forbid\"`, `frozen=True`):\n- `UserLabel` StrEnum in `erp_devops.models.github.enums`: USER `USER`, USER_FEATURE_REQUEST `USER-FEATURE-REQUEST`, USER_REPORTED_BUG `USER-REPORTED-BUG`, NEEDS_MAINTAINER_APPROVAL `needs-maintainer-approval`.\n- `GithubIssueDraft` in `erp_devops.models.github.github_issue_draft`:\n  - `title`: stripped, non-empty, at most `TITLE_MAX` = 256 characters.\n  - `body`: stripped, non-empty, at most `BODY_MAX` = 65536 characters.\n  - `labels`: non-empty List[UserLabel] with no duplicate.\n  - A model validator refuses a draft that carries both USER-FEATURE-REQUEST and USER-REPORTED-BUG (D433).\n- `GithubAdvisoryDraft` in `erp_devops.models.github.github_advisory_draft`: `summary` is non-empty and at most `SUMMARY_MAX` = 1024 characters, and `description` is non-empty and at most `DESCRIPTION_MAX` = 65536 characters.\n- These answer models give every field a default, so that `erp_testing`'s `StandInServer` can answer their empty value. A value that is given is validated: an int >= 0 and not a bool, or a str.\n  - `GithubIssue` in `erp_devops.models.github.github_issue`: `id` int default 0, `number` int default 0, `html_url` str default ''.\n  - `GithubAdvisory` in `erp_devops.models.github.github_advisory`: `ghsa_id` default '', `html_url` default ''.\n  - `GithubInstallationToken` in `erp_devops.models.github.github_installation_token`: `token` default '', `expires_at` default ''.\n\nExceptions come from `erp_devops.models.github.exceptions`, named `SEInvalid<Model>Exception` and `SE<Model>Invalid<Field>` (AGENT.md 'Exceptions'), for example `SEGithubIssueDraftInvalidLabels`. Each model gets the six tests of AGENT.md 'Tests'. Follow AGENT.md 'Tests': no `__init__.py`, one class per file, sentence names, no mocks.",
    "done_when": "The six files exist and `uv run ruff check` and `uv run ruff format --check` pass on them. `uv run --package devops pytest backend/services/devops/tests/models/github -n 2` passes once K10 is integrated.",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Tests: intake and GitHub App configuration, sanitiser and security-term catalogues",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/services/devops/tests/models/config/intake/test_intake_config.py",
      "backend/services/devops/tests/models/config/intake/test_github_app_config.py",
      "backend/services/devops/tests/models/sanitising/test_sanitiser_catalog.py",
      "backend/services/devops/tests/models/routing/test_security_term_catalog.py",
      "backend/services/devops/tests/conf/test_intake_sections.py"
    ],
    "brief": "Write the tests of the intake configuration and of its catalogues, which K11 builds. Context: service `backend/services/devops` (uv package `devops`, Python package `erp_devops`). T1.06 delivers its root configuration model and `conf/app.yaml`: read them first. Specifications: [BR-F25-13](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md) (SC09 health data, HDS-certified path), [BR-F25-12](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md) (examples table), [UC-F25-01](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md) error flows and [BR-F3-32](docs/specs/02-functional/f03-assistant/business-rules/br-f03-32-retry-before-an-error.md) (1, 2 and 4 s retries), the [Privacy and GDPR](docs/specs/05-non-functional/privacy-gdpr.md) budget (no name, amount or company data), [D435](docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nConfiguration sections (`extra=\"forbid\"`, `validate_default=True`):\n- `IntakeConfig` in `erp_devops.models.config.intake.intake_config`:\n  - `records_dir`: default `data/intake`.\n  - `secrets_dir`: default `/run/secrets`.\n  - `retry_base_wait_ms`: int, default 1000, bounds `RETRY_BASE_WAIT_MS_MIN` = 1 and `RETRY_BASE_WAIT_MS_MAX` = 60000, bool refused.\n  - `health_sectors`: List[str], default ['SC09'], each `SC` plus two digits.\n  - `hds_certified_model_path`: bool, default False.\n  - `sanitiser_catalog_path`: default `conf/catalogs/sanitiser_patterns.yaml`.\n  - `security_terms_path`: default `conf/catalogs/security_terms.yaml`.\n- `GithubAppConfig` in `erp_devops.models.config.intake.github_app_config`:\n  - `api_url`: default `https://api.github.com`, an http or https URL with its trailing slash stripped.\n  - `owner`: default `gpbcom`. `repository`: default `SimpleERP`.\n  - `app_id` and `installation_id`: Optional[int] >= 1, default None.\n  - `private_key_key`: default `devops-intake-app-private-key`, the name of a secret entry and never a key.\n  - `timeout_s`: float, default 10.0, bounds `TIMEOUT_S_MIN` = 0.1 and `TIMEOUT_S_MAX` = 60.\n- Exceptions come from `erp_devops.models.config.intake.exceptions` (`SEInvalidIntakeConfigException`, `SEIntakeConfigInvalidRetryBaseWaitMs`, ...).\n\nCatalogues, subclasses of `erp_models.catalogs.yaml_catalog.YamlCatalog` (read it), whose `load(path)` raises the model's UNREADABLE exception on a missing or invalid file:\n- `SanitiserCatalog` in `erp_devops.models.sanitising.sanitiser_catalog`: `patterns` is a non-empty List[str], each a valid regular expression, and `replacement` is a non-empty str, default `[removed]`. Exceptions come from `erp_devops.models.sanitising.exceptions`.\n- `SecurityTermCatalog` in `erp_devops.models.routing.security_term_catalog`: `terms` is a non-empty List[str], each stripped and lower-cased. Exceptions come from `erp_devops.models.routing.exceptions`.\n\nEach model gets the six tests of AGENT.md 'Tests'. The catalogue tests also load the real files of `backend/services/devops/conf/catalogs/`, found from `Path(__file__)`:\n- The patterns of `sanitiser_patterns.yaml` catch an email (`jean.dupont@acme.fr`), phone numbers (`+33 6 12 34 56 78`, `06 12 34 56 78`), an IBAN (`FR76 3000 6000 0112 3456 7890 189`), amounts (`1 234,56 €`, `€1,234.56`, `250 EUR`) and a SIRET (`73282932000074`).\n- A term of `security_terms.yaml` matches `Anyone can read other companies' invoices with this link`, and none matches `The total is shown in the wrong colour` (BR-F25-12 examples).\n\n`tests/conf/test_intake_sections.py` checks that `backend/services/devops/conf/app.yaml` holds an `intake` and a `github` section with every field written out at its model default, and that the whole file loads into T1.06's root configuration. Follow AGENT.md 'Tests'.",
    "done_when": "The five files exist and `uv run ruff check` and `uv run ruff format --check` pass on them. `uv run --package devops pytest backend/services/devops/tests/models/config/intake backend/services/devops/tests/models/sanitising backend/services/devops/tests/models/routing backend/services/devops/tests/conf/test_intake_sections.py -n 2` passes once K11 is integrated.",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "Tests: GitHub App client and secret file reader (storage)",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/services/devops/tests/storage/github/github_app_client/conftest.py",
      "backend/services/devops/tests/storage/github/github_app_client/helpers.py",
      "backend/services/devops/tests/storage/github/github_app_client/test_installation_tokens.py",
      "backend/services/devops/tests/storage/github/github_app_client/test_issues.py",
      "backend/services/devops/tests/storage/github/github_app_client/test_advisories.py",
      "backend/services/devops/tests/storage/github/github_app_client/test_failures.py",
      "backend/services/devops/tests/storage/secrets/test_secret_file_reader.py"
    ],
    "brief": "Write the tests of the intake GitHub App client and of the secret reader, which K14 builds in `backend/services/devops/src/erp_devops/storage/`. Context: service `backend/services/devops` (uv package `devops`, Python package `erp_devops`). The intake service files issues through its own GitHub App (T1.02). Specifications: [BR-F25-02](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md), [D433](docs/specs/06-decisions/f25-devops-agents/d433-user-family-and-labels.md), [BR-F25-12](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md) (a private advisory, seen by maintainers only, never a public issue), [UC-F25-03](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md), [Security](docs/specs/05-non-functional/security.md), [D388](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md).\n\nSecret reader:\n- `SecretFileReader(secrets_dir: Path, logger=None)` in `erp_devops.storage.secrets.secret_file_reader`.\n- `read(key: str) -> str` returns the stripped UTF-8 content of `<secrets_dir>/<key>`.\n- It raises `SESecretUnreadableError` (from `erp_devops.storage.secrets.exceptions`, base `SESecretError`) when the file is missing or empty, or when the key is not a plain file name (it holds `/` or is `..`).\n- The value never appears in an exception message or a log. Assert it with `erp_testing`'s log capture.\n\nGitHub App client:\n- `GithubAppClient(config: GithubAppConfig, secrets: SecretFileReader, logger=None)` in `erp_devops.storage.github.github_app_client`. `GithubAppConfig` comes from `erp_devops.models.config.intake.github_app_config`, and the drafts and answers from `erp_devops.models.github` (K03 and K02 give their fields).\n- It has three async methods:\n  - `create_issue(draft: GithubIssueDraft) -> GithubIssue`\n  - `add_sub_issue(parent_number: int, child_id: int) -> None`\n  - `report_vulnerability(draft: GithubAdvisoryDraft) -> GithubAdvisory`\n- Each call follows the same steps:\n  1. It mints an App JWT with RS256: `iss` is the app_id, `iat` is at most now, and `exp` is at most `iat` plus 600 s. The private key comes from `secrets.read(config.private_key_key)`.\n  2. It exchanges the JWT at `POST /app/installations/{installation_id}/access_tokens`, with the header `Authorization: Bearer <jwt>`.\n  3. It calls the API under `config.api_url` with `Authorization: Bearer <installation token>`, `Accept: application/vnd.github+json` and `X-GitHub-Api-Version: 2022-11-28`.\n- The API calls:\n  - `create_issue` posts to `/repos/{owner}/{repository}/issues` with JSON {title, body, labels: the label values}.\n  - `add_sub_issue` posts to `/repos/{owner}/{repository}/issues/{parent_number}/sub_issues` with JSON {sub_issue_id: child_id}.\n  - `report_vulnerability` posts to `/repos/{owner}/{repository}/security-advisories/reports` with JSON {summary, description}, and never touches the issues endpoint.\n- Errors come from `erp_devops.storage.github.exceptions`, with base `SEGithubError`:\n  - `SEGithubNotAnsweringError` for a refused connection, a timeout of `timeout_s`, a 5xx or a 429.\n  - `SEGithubRefusedError` for any other non-2xx answer, and when `app_id` or `installation_id` is None, in which case no request is sent.\n- The client never retries by itself and never logs the JWT, the token or the key.\n\nTest with a real `StandInServer` of `erp_testing` (read `backend/shared/testing/src/erp_testing/stand_in/stand_in_server.py` and its `StandInRoute` and `StandInAnswer` models):\n- The routes answer `GithubInstallationToken`, `GithubIssue` and `GithubAdvisory`.\n- Generate an RSA key in `tmp_path` with `cryptography` and write it as the secret file.\n- Verify the JWT the token route received with PyJWT and the public key.\n- Assert paths, headers and JSON bodies from `server.requests`.\n- Cover failures with answers of status 503, 429, 422 and 404, and with a closed port.\n\nPut the shared fixtures in `conftest.py` and the shared functions in `helpers.py` (AGENT.md 'Tests'), with one test class per file and no mocks.",
    "done_when": "The seven files exist and `uv run ruff check` and `uv run ruff format --check` pass on them. `uv run --package devops pytest backend/services/devops/tests/storage/github backend/services/devops/tests/storage/secrets -n 2` passes once K14 is integrated.",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "Tests: intake record repository (storage)",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/services/devops/tests/storage/intake/test_intake_record_repository.py"
    ],
    "brief": "Write the tests of the store that keeps each submission before any outside call, so that what was typed is kept when a send fails. K15 builds it in `backend/services/devops/src/erp_devops/storage/intake/`. Context: service `backend/services/devops` (uv package `devops`, Python package `erp_devops`). Specifications: [UC-F25-01](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md) and [UC-F25-02](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md) error flows (send fails: retried, and what was typed stays), [E-F25-01](docs/specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md), [BR-F25-02](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md) (a resend never files twice).\n\nThe repository:\n- `IntakeRecordRepository(records_dir: Path, logger=None)` in `erp_devops.storage.intake.intake_record_repository`.\n- `save(record: IntakeRecord) -> None` writes `<records_dir>/<submission_id>.json` in UTF-8 from `model_dump_json`. The write is atomic (a temporary file in the same folder, then `os.replace`), and the folder is created when it is missing.\n- `load(submission_id: str) -> Optional[IntakeRecord]` returns None when there is no record.\n- Errors come from `erp_devops.storage.intake.exceptions`, with base `SEIntakeRecordStorageError`:\n  - `SEIntakeRecordUnreadableError` for a file that is not JSON or does not validate.\n  - `SEIntakeRecordUnwritableError` when the folder cannot be written, for example when `records_dir` is a file.\n\n`IntakeRecord` and `IntakeSubmission` (K09, `erp_devops.models.intake`) are described in K01: the submission holds T1.06's E-F25-01 request, the examples, the security flag, the company sectors and an optional masked screenshot. The record adds the route, the feature and ticket numbers, the ticket id, `sub_issue_linked`, `advisory_id` and `filed`.\n\nCases to test:\n- A round trip keeps the text, the examples and the screenshot bytes exactly.\n- A second save replaces the first.\n- No temporary file is left behind.\n- A second repository on the same folder reads what the first saved, as after a restart.\n- An absent record gives None.\n- A corrupt file and an unwritable folder raise their own exceptions.\n\nUse real files in `tmp_path`, with no mocks, and follow AGENT.md 'Tests'.",
    "done_when": "The file exists and `uv run ruff check` and `uv run ruff format --check` pass on it. `uv run --package devops pytest backend/services/devops/tests/storage/intake -n 2` passes once K15 is integrated.",
    "wave": 1
  },
  {
    "id": "K06",
    "title": "Tests: sanitiser, route selector, screenshot masker and call retrier (service units)",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/services/devops/tests/service/sanitising/test_summary_sanitiser.py",
      "backend/services/devops/tests/service/routing/test_route_selector.py",
      "backend/services/devops/tests/service/screenshots/test_screenshot_masker.py",
      "backend/services/devops/tests/service/retries/test_call_retrier.py"
    ],
    "brief": "Write the tests of four small business-rule classes of the intake service, in `backend/services/devops/src/erp_devops/service/`. K16, K17, K18 and K13 build them. Context: service `backend/services/devops` (uv package `devops`, Python package `erp_devops`). The models are those of K01 (intake) and K03 (configuration and catalogues): read those briefs' field lists in this plan. Specifications: [BR-F25-12](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md), [BR-F25-13](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), [D435](docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md), [UC-F25-01](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md) (masked screenshot, retries), [UC-F25-02](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md), [BR-F3-32](docs/specs/02-functional/f03-assistant/business-rules/br-f03-32-retry-before-an-error.md), [Privacy and GDPR](docs/specs/05-non-functional/privacy-gdpr.md).\n\n1. `SummarySanitiser(catalog: SanitiserCatalog, logger=None)` in `erp_devops.service.sanitising.summary_sanitiser`:\n   - `sanitise(text: str, known_values: List[str]) -> str` replaces each known value (case-insensitive) and every catalogue pattern match with `catalog.replacement`, then collapses runs of whitespace.\n   - `title(text: str, known_values: List[str]) -> str` returns the sanitised first sentence (up to the first `.`, `!`, `?` or line break), cut at `TITLE_LENGTH_MAX` = 120 characters.\n   - Use the real `backend/services/devops/conf/catalogs/sanitiser_patterns.yaml`. With known values ['Acme SARL', 'Jean Dupont'], the text `Acme SARL invoices fail for Jean Dupont, jean.dupont@acme.fr, +33 6 12 34 56 78, 1 234,56 €, IBAN FR76 3000 6000 0112 3456 7890 189` keeps none of those values but keeps `invoices fail`. A text without such data is unchanged.\n2. `RouteSelector(config: IntakeConfig, terms: SecurityTermCatalog, logger=None)` in `erp_devops.service.routing.route_selector`. `select(submission: IntakeSubmission) -> IntakeRoute` checks in this order:\n   - PERSON when one of the company sectors is in `config.health_sectors` and `hds_certified_model_path` is False. This is checked first, even when the report is also a security one.\n   - Otherwise PRIVATE_ADVISORY when `submission.security` is True, or when a catalogue term appears, case-insensitive, in the request text or the examples.\n   - Otherwise PUBLIC_ISSUE.\n   - Cover the example tables of BR-F25-12 and BR-F25-13: a medical practice SC09 goes to a person, and the same with an HDS-certified path follows the usual routes.\n3. `ScreenshotMasker(logger=None)` in `erp_devops.service.screenshots.screenshot_masker`:\n   - `mask(screenshot: MaskedScreenshot) -> MaskedScreenshot` decodes the PNG with Pillow and fills every region with opaque black, clipped to the image.\n   - It writes a new PNG with no metadata (no text chunk, no EXIF) and returns it with the same regions.\n   - It raises `SEScreenshotUnreadableError` (from `erp_devops.service.screenshots.exceptions`, base `SEScreenshotError`) on bytes that carry the PNG signature but do not decode.\n   - Assert that every pixel inside a region is (0, 0, 0) and that a pixel outside is unchanged. A region past the edge is clipped without error. A tEXt chunk `Author: Jean Dupont` in the input is gone from the output.\n4. `CallRetrier(base_wait_ms: int, logger=None)` in `erp_devops.service.retries.call_retrier`, with `RETRIES: ClassVar[int] = 3`:\n   - Async `call(operation: Callable[[], Awaitable[T]], retryable: Tuple[Type[Exception], ...]) -> T`.\n   - On a retryable error it waits base, then 2 times base, then 4 times base ms (1, 2 and 4 s by default, BR-F3-32) and calls again. After the third retry it re-raises the last error.\n   - Any other exception (a refusal) propagates at once, with no retry.\n   - Count calls with a small async callable class defined in the test file: 1 call on success, 3 calls for two failures then a success, 4 calls then the error when it always fails, and 1 call for a refusal. With a base of 20 ms, the total wait is at least 140 ms (`time.monotonic`).\n\nNo mocks. Follow AGENT.md 'Tests' (one class per file, sentence names, parametrize).",
    "done_when": "The four files exist and `uv run ruff check` and `uv run ruff format --check` pass on them. `uv run --package devops pytest backend/services/devops/tests/service/sanitising backend/services/devops/tests/service/routing backend/services/devops/tests/service/screenshots backend/services/devops/tests/service/retries -n 2` passes once K13, K16, K17 and K18 are integrated.",
    "wave": 1
  },
  {
    "id": "K07",
    "title": "Tests: intake service (filing, private routes, failed sends)",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/services/devops/tests/service/intake/intake_service/conftest.py",
      "backend/services/devops/tests/service/intake/intake_service/helpers.py",
      "backend/services/devops/tests/service/intake/intake_service/test_bug_reports.py",
      "backend/services/devops/tests/service/intake/intake_service/test_feature_requests.py",
      "backend/services/devops/tests/service/intake/intake_service/test_private_routes.py",
      "backend/services/devops/tests/service/intake/intake_service/test_failed_sends.py"
    ],
    "brief": "Write the behaviour tests of the intake service, which K19 builds in `backend/services/devops/src/erp_devops/service/intake/intake_service.py`. Context: service `backend/services/devops` (uv package `devops`, Python package `erp_devops`), with T1.06's E-F25-01 and E-F25-09 models. The models and collaborators are described in K01 to K06 of this plan. Specifications: [FL-F25-01](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-01-intake.md), [UC-F25-01](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md), [UC-F25-02](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md), [UC-F25-03](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md), [BR-F25-02](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md), [BR-F25-09](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), [BR-F25-12](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md), [BR-F25-13](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), [E-F25-02](docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md), [E-F25-03](docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md), [E-F25-09](docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md), [D433](docs/specs/06-decisions/f25-devops-agents/d433-user-family-and-labels.md), [BR-F3-32](docs/specs/02-functional/f03-assistant/business-rules/br-f03-32-retry-before-an-error.md), [Performance](docs/specs/05-non-functional/performance.md), [Privacy and GDPR](docs/specs/05-non-functional/privacy-gdpr.md).\n\nThe interface:\n- `IntakeService.from_config(intake: IntakeConfig, github: GithubAppConfig, logger=None) -> IntakeService` is a classmethod that builds the record repository, the secret reader, the GitHub App client, the sanitiser, the route selector, the masker and the retrier from the configuration.\n- Async `submit(submission: IntakeSubmission) -> IntakeReceipt`.\n\nBehaviour to test (TICKET.md acceptance criteria 1 to 6):\n- **Bug** (`test_bug_reports.py`):\n  - One feature issue is filed with the label USER only. Then one ticket is filed with exactly USER-REPORTED-BUG and needs-maintainer-approval. Then the ticket is linked as a sub-issue of the feature (the ticket id posted to the feature's `sub_issues`).\n  - No title or body sent to GitHub holds a value of the request's company or reporter records, an email, a phone number, an IBAN or an amount.\n  - The body carries the submission id as reference, which links the ticket to its reporter through the stored record.\n  - The screenshot is never sent to GitHub, and the stored record holds the masked one (pixels of its regions black).\n  - The receipt has reference = submission id and status received.\n  - The whole call completes within 5 s against the stand-in.\n- **Feature** (`test_feature_requests.py`): the same with USER-FEATURE-REQUEST, and the sanitised examples appear in the ticket body.\n- **Private routes** (`test_private_routes.py`):\n  - A security-flagged report, and a report matching a security term (`Anyone can read other companies' invoices with this link`), make one POST to `security-advisories/reports` and none to `/issues`. The advisory id is saved and the receipt is received.\n  - A company with sector SC09 and `hds_certified_model_path` False makes no GitHub request at all (not even a token). It is saved with route person and filed, and the receipt is received.\n- **Failed sends** (`test_failed_sends.py`):\n  - When GitHub answers 503, each call is tried 4 times (1 plus 3 retries), then `SEIntakeSendFailedError` (from `erp_devops.service.intake.exceptions`, base `SEIntakeError`) is raised, and the stored record still holds the text.\n  - When GitHub answers 422, `SEIntakeRefusedError` is raised with no retry.\n  - A resend of the same submission after GitHub answers again files exactly one feature and one ticket, resuming from the first step not done.\n  - A resend of a filed submission makes no GitHub request and returns the same receipt.\n\nFixtures (`conftest.py`):\n- A real `StandInServer` of `erp_testing` (read `backend/shared/testing/src/erp_testing/stand_in/stand_in_server.py`), with the routes of the installation token, issues, sub-issues and advisory reports, answering the `erp_devops.models.github` models.\n- An RSA key generated with `cryptography` and written as the secret file in `tmp_path`.\n- `IntakeConfig` with `records_dir` and `secrets_dir` in `tmp_path`, `retry_base_wait_ms=1` and the real catalogue paths of `backend/services/devops/conf/catalogs/` found from `Path(__file__)`.\n- `GithubAppConfig` with `api_url` = the stand-in URL, app_id 1 and installation_id 1.\n\n`helpers.py` holds the submission builders. No mocks. Follow AGENT.md 'Tests' (a folder named after the source file, one class per file).",
    "done_when": "The six files exist and `uv run ruff check` and `uv run ruff format --check` pass on them. `uv run --package devops pytest backend/services/devops/tests/service/intake -n 2` passes once K19 is integrated.",
    "wave": 1
  },
  {
    "id": "K08",
    "title": "Tests: intake HTTP API end to end",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/services/devops/tests/api/http/intake_router/conftest.py",
      "backend/services/devops/tests/api/http/intake_router/helpers.py",
      "backend/services/devops/tests/api/http/intake_router/test_intake_router.py",
      "backend/services/devops/tests/api/http/intake_router/test_intake_router_failures.py"
    ],
    "brief": "Write the API tests of the intake endpoint, which K20 builds as `IntakeRouter` in `backend/services/devops/src/erp_devops/api/http/intake_router.py`. T1.06's application builder mounts it under `/v1`. Context: service `backend/services/devops` (uv package `devops`, Python package `erp_devops`). Read T1.06's application builder, problem handler, `conf/catalogs/error_codes.yaml` and its own API tests (`backend/services/devops/tests/api/`) first, to build the app and to send a request with the company context its middleware needs. Specifications: [UC-F25-01](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md), [UC-F25-02](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md), [UC-F25-03](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md), [BR-F25-02](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md), [BR-F25-09](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), [BR-F25-12](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md), [BR-F25-13](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), [D433](docs/specs/06-decisions/f25-devops-agents/d433-user-family-and-labels.md), [D388](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md), [Performance](docs/specs/05-non-functional/performance.md) (reports within 5 seconds), [Security](docs/specs/05-non-functional/security.md).\n\nThe contract:\n- `POST /v1/intake/requests` takes an `IntakeSubmission` JSON (K01's fields: submission_id, request as T1.06's E-F25-01, examples, security, company_sectors, an optional screenshot with png_base64 and regions).\n- It answers 201 with the `IntakeReceipt` JSON `{\"reference\": <submission_id>, \"status\": \"received\"}`.\n- Failures are problem+json in T1.06's D122 pattern:\n  - 503 with code `DEVOPS-INTAKE-01` when GitHub does not answer after the retries.\n  - 502 with `DEVOPS-INTAKE-02` when GitHub refuses.\n  - 422 with `DEVOPS-INTAKE-03` for a screenshot that does not decode.\n  - 422 with T1.06's request code for an invalid body (a `submission_id` of `../x`, an unknown key).\n  - No body quotes the request text.\n\nCover the six acceptance criteria of TICKET.md end to end:\n1. A bug becomes one USER feature and one USER-REPORTED-BUG ticket with no name, amount or company data, the answer is received, and the response arrives within 5 s.\n2. A feature request gets USER-FEATURE-REQUEST and the reference links it to its reporter.\n3. A screenshot never reaches GitHub.\n4. A possible vulnerability makes only the advisory report request.\n5. An SC09 company makes no GitHub request and is answered received.\n6. 503 from GitHub answers `DEVOPS-INTAKE-01`, and the same submission sent again once GitHub answers gets 201 with one feature and one ticket filed.\n\nFixtures:\n- A real `StandInServer` of `erp_testing` for GitHub (routes answering `erp_devops.models.github` models).\n- A generated RSA key in a `tmp_path` secrets folder.\n- A configuration with `github.api_url` = the stand-in URL, `github.app_id` and `github.installation_id` 1, `intake.records_dir` and `intake.secrets_dir` in `tmp_path`, `intake.retry_base_wait_ms` 1, and the real catalogue paths.\n- `httpx.AsyncClient` with `ASGITransport`, or FastAPI's `TestClient`.\n\nNo mocks. Follow AGENT.md 'Tests'.",
    "done_when": "The four files exist and `uv run ruff check` and `uv run ruff format --check` pass on them. `uv run --package devops pytest backend/services/devops/tests/api/http/intake_router -n 2` passes once K20 is integrated.",
    "wave": 1
  },
  {
    "id": "K09",
    "title": "Models: intake submission, masked screenshot, receipt, record and route",
    "agent": "implementer",
    "depends_on": [
      "K01"
    ],
    "files": [
      "backend/services/devops/src/erp_devops/models/intake/__init__.py",
      "backend/services/devops/src/erp_devops/models/intake/intake_submission.py",
      "backend/services/devops/src/erp_devops/models/intake/intake_receipt.py",
      "backend/services/devops/src/erp_devops/models/intake/intake_record.py",
      "backend/services/devops/src/erp_devops/models/intake/screenshots/",
      "backend/services/devops/src/erp_devops/models/intake/enums/",
      "backend/services/devops/src/erp_devops/models/intake/exceptions/"
    ],
    "brief": "Build the intake API's own models in `backend/services/devops/src/erp_devops/models/intake/`, exactly as K01's tests (`backend/services/devops/tests/models/intake/`) specify:\n- `IntakeSubmission`, `IntakeReceipt` and `IntakeRecord` at the package root.\n- `MaskRegion` and `MaskedScreenshot` in `screenshots/`.\n- The `IntakeRoute` StrEnum (`@unique`) in `enums/`.\n- Every exception in `exceptions/`, in sub-folders by model, all re-exported by `erp_devops.models.intake.exceptions` with a sorted `__all__`.\n\nRead those tests first, and T1.06's E-F25-01 and E-F25-09 models, which `IntakeSubmission.request` and `IntakeReceipt.status` use. Specifications: [E-F25-01](docs/specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md), [E-F25-09](docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md), [UC-F25-01](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md), [UC-F25-02](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md), [BR-F25-09](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), [BR-F25-13](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nWhat each model must do:\n- **The models only load and validate, and never log** (AGENT.md 'Pydantic models').\n- Each field has `Field(description=...)` and a `validate_<field>` (`mode=\"before\"`) raising its own `SE<Model>Invalid<Field>`. None becomes the default, bool is refused where a number is expected, and strings are stripped and refused when empty. Each model sets `extra=\"forbid\"` and `frozen=True`.\n- `PNG_BYTES_MAX` is a ClassVar. `submission_id` is restricted to letters, digits and `-` (1 to 64 characters), because it names the stored file.\n- Keep at most five Python files per folder and one class per file, with Google docstrings and no `|` unions.\n\nReport each choice that had a real alternative (TKT-14).",
    "done_when": "`uv run --package devops pytest backend/services/devops/tests/models/intake -n 2` passes. `uv run ruff check backend/services/devops`, `uv run ruff format --check` on the files and `uv run mypy backend/services/devops/src` pass. `uv run pytest tests/conventions -n 2` passes.",
    "wave": 2
  },
  {
    "id": "K10",
    "title": "Models: GitHub labels, drafts and answers",
    "agent": "implementer",
    "depends_on": [
      "K02"
    ],
    "files": [
      "backend/services/devops/src/erp_devops/models/github/"
    ],
    "brief": "Build the GitHub models of the intake App client in `backend/services/devops/src/erp_devops/models/github/`, exactly as K02's tests (`backend/services/devops/tests/models/github/`) specify. Read those tests first. The models are:\n- The `UserLabel` StrEnum (`@unique`) in `enums/`, with members USER, USER-FEATURE-REQUEST, USER-REPORTED-BUG and needs-maintainer-approval.\n- `GithubIssueDraft`, whose model validator refuses both component labels on one draft.\n- `GithubAdvisoryDraft`.\n- The answer models `GithubIssue`, `GithubAdvisory` and `GithubInstallationToken`, each with defaults on every field so that `erp_testing`'s `StandInServer` can answer their empty value.\n- The exceptions, in `exceptions/` by model, re-exported by `erp_devops.models.github.exceptions`.\n\nThe bounds `TITLE_MAX`, `BODY_MAX`, `SUMMARY_MAX` and `DESCRIPTION_MAX` are ClassVars. Specifications: [D433](docs/specs/06-decisions/f25-devops-agents/d433-user-family-and-labels.md), [BR-F25-02](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md), [E-F25-02](docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md), [E-F25-03](docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md), [BR-F25-12](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md), [Development process](docs/technical/delivery/development-process.md) (the labels), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nFollow AGENT.md 'Pydantic models', 'Exceptions' and 'File shape': `extra=\"forbid\"`, `frozen=True`, one validator per field with its own exception, no logging in models, at most five Python files per folder, no `|` unions. `GithubInstallationToken.token` holds a secret: no `__repr__` or message quotes it. Report each choice that had a real alternative (TKT-14).",
    "done_when": "`uv run --package devops pytest backend/services/devops/tests/models/github -n 2` passes. `uv run ruff check backend/services/devops`, `uv run mypy backend/services/devops/src` and `uv run pytest tests/conventions -n 2` pass.",
    "wave": 2
  },
  {
    "id": "K11",
    "title": "Models and conf: intake and GitHub App configuration, sanitiser and security-term catalogues",
    "agent": "implementer",
    "depends_on": [
      "K03"
    ],
    "files": [
      "backend/services/devops/src/erp_devops/models/config/intake/",
      "backend/services/devops/src/erp_devops/models/sanitising/",
      "backend/services/devops/src/erp_devops/models/routing/",
      "backend/services/devops/src/erp_devops/models/config/devops_config.py",
      "backend/services/devops/conf/app.yaml",
      "backend/services/devops/conf/catalogs/sanitiser_patterns.yaml",
      "backend/services/devops/conf/catalogs/security_terms.yaml"
    ],
    "brief": "Build the configuration and catalogues of the intake, as K03's tests specify. Read the tests first, and also `backend/services/devops/tests/models/config/intake/`, `tests/models/sanitising/`, `tests/models/routing/` and `tests/conf/test_intake_sections.py`. What to build:\n- `IntakeConfig` and `GithubAppConfig` in `erp_devops/models/config/intake/`, with their exceptions in `exceptions/`.\n- `SanitiserCatalog` in `erp_devops/models/sanitising/` and `SecurityTermCatalog` in `erp_devops/models/routing/`, each subclassing `erp_models.catalogs.yaml_catalog.YamlCatalog` with its UNREADABLE exception.\n- Add `intake: IntakeConfig` and `github: GithubAppConfig` sections, with default factories, to T1.06's root configuration model, assumed to be `erp_devops/models/config/devops_config.py`.\n- Write both sections with every default into `backend/services/devops/conf/app.yaml`. `app_id` and `installation_id` are written as null: the deployment sets them through the `ERP_` environment overrides that T1.06's factory reads.\n- Write the two catalogues as data, not Python (AGENT.md 'Data and enums'):\n  - `conf/catalogs/sanitiser_patterns.yaml` holds regular expressions for emails, phone numbers (international and French), IBANs, amounts with a currency sign or code or a decimal separator, SIREN and SIRET numbers, and any run of 6 or more digits, with `replacement: \"[removed]\"`.\n  - `conf/catalogs/security_terms.yaml` holds lower-case English and French terms of a possible vulnerability, such as vulnerability, security, exploit, injection, xss, csrf, password, leak, bypass, privilege, other companies, another company, unauthorised access, faille, sécurité, mot de passe, fuite and autre société. It must match the BR-F25-12 example and miss a display bug.\n\nSpecifications: [BR-F25-12](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md), [BR-F25-13](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), [D435](docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md), [BR-F3-32](docs/specs/02-functional/f03-assistant/business-rules/br-f03-32-retry-before-an-error.md), [Privacy and GDPR](docs/specs/05-non-functional/privacy-gdpr.md), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nRules (AGENT.md):\n- Bounds are `<FIELD>_MIN` and `<FIELD>_MAX` ClassVars.\n- A field ending in `_key` names a secret entry and never holds a secret.\n- Each field has its validator and its own exception, with no logging in models.\n- Keep at most five Python files per folder.\n\nIf T1.06's root configuration file has another name, change that file instead and report the difference (TKT-19). Report each choice that had a real alternative (TKT-14).",
    "done_when": "`uv run --package devops pytest backend/services/devops/tests/models/config backend/services/devops/tests/models/sanitising backend/services/devops/tests/models/routing backend/services/devops/tests/conf -n 2` passes, T1.06's existing configuration tests included. `uv run ruff check backend/services/devops`, `uv run mypy backend/services/devops/src` and `uv run pytest tests/conventions -n 2` pass.",
    "wave": 2
  },
  {
    "id": "K12",
    "title": "Dependencies: httpx, PyJWT with cryptography, Pillow for the devops service",
    "agent": "implementer",
    "depends_on": [
      "K04",
      "K06"
    ],
    "files": [
      "backend/services/devops/pyproject.toml",
      "uv.lock"
    ],
    "brief": "Add the runtime dependencies that the intake needs to `backend/services/devops/pyproject.toml` (T1.06's uv package `devops`), then lock them in the workspace's `uv.lock` with `uv lock`. The dependencies are:\n- `httpx` (>=0.27) for the GitHub App client. Move it from the dev group to the runtime dependencies if T1.06 put it there.\n- `pyjwt[crypto]` (>=2.8), which brings `cryptography`, for the App's RS256 JWT.\n- `pillow` (>=11) for re-masking the screenshot.\n\nThe tests that need them are K04's (`backend/services/devops/tests/storage/github/`, `tests/storage/secrets/`) and K06's (`tests/service/screenshots/`). Specifications: [UC-F25-01](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md) (masked screenshot), [UC-F25-03](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md) (filed through the intake App), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md) (one lock for every Python package at the workspace root), [D388](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) (the closed service adds no AGPL source: these are third-party libraries under permissive licences).\n\nChange nothing else in the file: no console script, as AGENT.md 'Layout' says. Check that T1.06's boundary check, which refuses copied AGPL sources, still passes. Report each choice that had a real alternative (TKT-14).",
    "done_when": "`uv lock --check` passes. `uv run --package devops python -c \"import httpx, jwt, PIL, cryptography\"` exits 0. T1.06's existing tests under `backend/services/devops/tests` still pass with `uv run --package devops pytest backend/services/devops/tests -n 2 --ignore=backend/services/devops/tests/storage --ignore=backend/services/devops/tests/service --ignore=backend/services/devops/tests/api/http/intake_router --ignore=backend/services/devops/tests/models/intake --ignore=backend/services/devops/tests/models/github` or the T1.06 subset.",
    "wave": 2
  },
  {
    "id": "K13",
    "title": "Service: call retrier (BR-F3-32)",
    "agent": "implementer",
    "depends_on": [
      "K06"
    ],
    "files": [
      "backend/services/devops/src/erp_devops/service/retries/"
    ],
    "brief": "Build `CallRetrier` in `backend/services/devops/src/erp_devops/service/retries/call_retrier.py`, as `backend/services/devops/tests/service/retries/test_call_retrier.py` (K06) specifies:\n- The constructor is `CallRetrier(base_wait_ms: int, logger: Optional[Logger] = None)`, with `RETRIES: ClassVar[int] = 3`.\n- Async `call[T](self, operation: Callable[[], Awaitable[T]], retryable: Tuple[Type[Exception], ...]) -> T`.\n- On a retryable error it waits base, then 2 times base, then 4 times base ms (`asyncio.sleep`) and calls again. After the third retry fails it re-raises the last error.\n- Any other exception, a refusal, propagates at once with no retry.\n\nSpecifications: [BR-F3-32](docs/specs/02-functional/f03-assistant/business-rules/br-f03-32-retry-before-an-error.md) (up to 3 retries, 1, 2 and 4 s, a refusal never retried), [UC-F25-01](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md) and [UC-F25-02](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md) error flows (send fails: retried).\n\nIt stays generic: it imports no storage, so that K19 passes the storage's not-answering exception as `retryable`. It logs a WARNING for each retry, with the attempt and the wait, and an ERROR, with the exception type only, just before giving up (AGENT.md 'Logging', lazy arguments). Give it a Google docstring with Notes on why refusals are not retried. Report each choice that had a real alternative (TKT-14).",
    "done_when": "`uv run --package devops pytest backend/services/devops/tests/service/retries -n 2` passes. `uv run ruff check backend/services/devops`, `uv run mypy backend/services/devops/src` and `uv run pytest tests/conventions -n 2` pass.",
    "wave": 2
  },
  {
    "id": "K14",
    "title": "Storage: GitHub App client and secret file reader",
    "agent": "implementer",
    "depends_on": [
      "K04",
      "K10",
      "K11",
      "K12",
      "K22"
    ],
    "files": [
      "backend/services/devops/src/erp_devops/storage/github/",
      "backend/services/devops/src/erp_devops/storage/secrets/"
    ],
    "brief": "Build the intake GitHub App client and the secret reader, exactly as K04's tests specify. Read those tests first (`backend/services/devops/tests/storage/github/github_app_client/`, `backend/services/devops/tests/storage/secrets/`).\n\nThe secret reader:\n- `SecretFileReader` in `erp_devops/storage/secrets/secret_file_reader.py`.\n- Its exceptions `SESecretError` and `SESecretUnreadableError` go in `storage/secrets/exceptions/`.\n- It reads `<secrets_dir>/<key>`, refuses a key that is not a plain file name, and never logs or quotes the value.\n\nThe GitHub App client:\n- `GithubAppClient` in `erp_devops/storage/github/github_app_client.py`.\n- Its exceptions `SEGithubError`, `SEGithubNotAnsweringError` and `SEGithubRefusedError` go in `storage/github/exceptions/`.\n- It mints an RS256 App JWT (PyJWT), exchanges it for an installation token at `/app/installations/{id}/access_tokens`, then calls the API:\n  - `POST /repos/{owner}/{repository}/issues`\n  - `POST /repos/{owner}/{repository}/issues/{n}/sub_issues`\n  - `POST /repos/{owner}/{repository}/security-advisories/reports`\n- Every call sends the `Accept` and `X-GitHub-Api-Version: 2022-11-28` headers and uses `httpx.AsyncClient` with `timeout_s`.\n- It maps connection failures, timeouts, 5xx and 429 to not-answering, and every other non-2xx answer, or a missing `app_id` or `installation_id`, to refused.\n- It parses answers into `erp_devops.models.github` models, keeping only the models' fields from GitHub's larger answers.\n- It does no retry: the service layer retries.\n\nSpecifications: [UC-F25-03](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md), [BR-F25-02](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md), [BR-F25-12](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md), [D433](docs/specs/06-decisions/f25-devops-agents/d433-user-family-and-labels.md), [D435](docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md), [D388](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) (the closed service reaches GitHub and SimpleERP only through public APIs), [Security](docs/specs/05-non-functional/security.md).\n\nAGENT.md rules:\n- The storage layer only reads and writes. It imports `models` and nothing above it.\n- The logger is the last constructor argument.\n- Logging uses lazy arguments: an INFO for what was filed (the number only, never a title or body), a DEBUG for each step, and an ERROR, with the exception type and the HTTP status only, just before raising.\n- **Never log the JWT, the token, the key or the request text.**\n- No class has `start` or `stop`: open the `httpx.AsyncClient` per call with `async with`.\n- Keep at most five Python files per folder.\n\nReport each choice that had a real alternative (TKT-14).",
    "done_when": "`uv run --package devops pytest backend/services/devops/tests/storage/github backend/services/devops/tests/storage/secrets -n 2` passes. `uv run ruff check backend/services/devops`, `uv run mypy backend/services/devops/src` and `uv run pytest tests/conventions -n 2` pass.",
    "wave": 4
  },
  {
    "id": "K15",
    "title": "Storage: intake record repository",
    "agent": "implementer",
    "depends_on": [
      "K05",
      "K09"
    ],
    "files": [
      "backend/services/devops/src/erp_devops/storage/intake/"
    ],
    "brief": "Build `IntakeRecordRepository` in `backend/services/devops/src/erp_devops/storage/intake/intake_record_repository.py`, with its exceptions `SEIntakeRecordStorageError`, `SEIntakeRecordUnreadableError` and `SEIntakeRecordUnwritableError` in `storage/intake/exceptions/`, exactly as `backend/services/devops/tests/storage/intake/test_intake_record_repository.py` (K05) specifies:\n- It keeps one JSON file per submission, `<records_dir>/<submission_id>.json`, in UTF-8.\n- The write is atomic: a temporary file in the same folder, then `os.replace`. The folder is created when it is missing.\n- `load` returns None for an absent record and raises the unreadable error on a corrupt one.\n\nThe record is K09's `IntakeRecord` (`erp_devops.models.intake.intake_record`). Specifications: [UC-F25-01](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md) and [UC-F25-02](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md) error flows (what was typed stays), [BR-F25-02](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md) (a resend resumes and never files twice), [E-F25-01](docs/specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md), [Privacy and GDPR](docs/specs/05-non-functional/privacy-gdpr.md).\n\nAGENT.md rules:\n- Files are opened with `encoding=\"utf-8\"`.\n- Logging uses lazy arguments: an INFO with the submission id on save, a DEBUG on load, and an ERROR, with the exception type only, before raising.\n- **Never log the request text, the company or the reporter.**\n- Keep the cause with `raise ... from error`.\n\nThe Notes of the docstring say that this file store keeps what was typed until the closed service has its database (an assumption of this ticket). Report each choice that had a real alternative (TKT-14).",
    "done_when": "`uv run --package devops pytest backend/services/devops/tests/storage/intake -n 2` passes. `uv run ruff check backend/services/devops`, `uv run mypy backend/services/devops/src` and `uv run pytest tests/conventions -n 2` pass.",
    "wave": 3
  },
  {
    "id": "K16",
    "title": "Service: summary sanitiser",
    "agent": "implementer",
    "depends_on": [
      "K06",
      "K11"
    ],
    "files": [
      "backend/services/devops/src/erp_devops/service/sanitising/"
    ],
    "brief": "Build `SummarySanitiser` in `backend/services/devops/src/erp_devops/service/sanitising/summary_sanitiser.py`, as `backend/services/devops/tests/service/sanitising/test_summary_sanitiser.py` (K06) specifies:\n- The constructor is `SummarySanitiser(catalog: SanitiserCatalog, logger=None)`.\n- `sanitise(text, known_values)` replaces every known value (case-insensitive, escaped as literal text) and every catalogue pattern match with `catalog.replacement`, then collapses runs of whitespace.\n- `title(text, known_values)` returns the sanitised first sentence, cut at `TITLE_LENGTH_MAX: ClassVar[int] = 120`.\n- Compile the patterns once, in the constructor.\n\nThe catalogue is K11's `SanitiserCatalog` (`erp_devops.models.sanitising.sanitiser_catalog`), loaded from `backend/services/devops/conf/catalogs/sanitiser_patterns.yaml`. Specifications: [BR-F25-02](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md) (the ticket is written from the request), [UC-F25-03](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md), [Privacy and GDPR](docs/specs/05-non-functional/privacy-gdpr.md) (TICKET.md: the ticket holds no name, amount or company data), [D435](docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md).\n\nIt is deterministic, with no AI call. It logs a DEBUG with the number of replacements only, never the text (AGENT.md 'Logging'). Write a Google docstring with Notes on why the known values are replaced before the patterns. Report each choice that had a real alternative (TKT-14).",
    "done_when": "`uv run --package devops pytest backend/services/devops/tests/service/sanitising -n 2` passes. `uv run ruff check backend/services/devops`, `uv run mypy backend/services/devops/src` and `uv run pytest tests/conventions -n 2` pass.",
    "wave": 3
  },
  {
    "id": "K17",
    "title": "Service: route selector (health data to a person, vulnerabilities private)",
    "agent": "implementer",
    "depends_on": [
      "K06",
      "K09",
      "K11"
    ],
    "files": [
      "backend/services/devops/src/erp_devops/service/routing/"
    ],
    "brief": "Build `RouteSelector` in `backend/services/devops/src/erp_devops/service/routing/route_selector.py`, as `backend/services/devops/tests/service/routing/test_route_selector.py` (K06) specifies:\n- The constructor is `RouteSelector(config: IntakeConfig, terms: SecurityTermCatalog, logger=None)`.\n- `select(submission: IntakeSubmission) -> IntakeRoute` checks in this order:\n  1. `IntakeRoute.PERSON` when a company sector is in `config.health_sectors` and `config.hds_certified_model_path` is False.\n  2. Otherwise `PRIVATE_ADVISORY` when `submission.security` is True, or when a catalogue term appears, case-insensitive, in the request text or an example.\n  3. Otherwise `PUBLIC_ISSUE`.\n- Use `match`/`case` where it branches on an enum.\n\nThe models are K09's (`erp_devops.models.intake`) and K11's (`erp_devops.models.config.intake.intake_config`, `erp_devops.models.routing.security_term_catalog`). Specifications: [BR-F25-13](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md) (a company holding health data goes to a person, with no agent run on its data, unless the hosting and the whole model path are HDS-certified), [BR-F25-12](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md) (a possible vulnerability never becomes a public USER issue), [UC-F25-01](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md) (4a security), [UC-F25-03](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md) (2a), [D435](docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md), [Security](docs/specs/05-non-functional/security.md).\n\nIt logs an INFO with the route chosen and the reason (health sector, reporter flag or term matched), never the text. The Notes of the docstring say, in bold, that health is checked first so that no health data leaves for GitHub, and that a match errs on the private side. Report each choice that had a real alternative (TKT-14).",
    "done_when": "`uv run --package devops pytest backend/services/devops/tests/service/routing -n 2` passes. `uv run ruff check backend/services/devops`, `uv run mypy backend/services/devops/src` and `uv run pytest tests/conventions -n 2` pass.",
    "wave": 3
  },
  {
    "id": "K18",
    "title": "Service: screenshot masker",
    "agent": "implementer",
    "depends_on": [
      "K06",
      "K09",
      "K12"
    ],
    "files": [
      "backend/services/devops/src/erp_devops/service/screenshots/"
    ],
    "brief": "Build `ScreenshotMasker` in `backend/services/devops/src/erp_devops/service/screenshots/screenshot_masker.py`, with `SEScreenshotError` and `SEScreenshotUnreadableError` in `service/screenshots/exceptions/`, as `backend/services/devops/tests/service/screenshots/test_screenshot_masker.py` (K06) specifies:\n- `mask(screenshot: MaskedScreenshot) -> MaskedScreenshot` opens the PNG with Pillow.\n- It fills every `MaskRegion` with opaque black, clipped to the image.\n- It saves a fresh PNG without any metadata (no text chunks, no EXIF, no ICC profile).\n- It returns a new `MaskedScreenshot` with the masked image and the same regions.\n- Bytes that do not decode raise `SEScreenshotUnreadableError`, logged at ERROR with the exception type only.\n\nThe models are K09's (`erp_devops.models.intake.screenshots`). Specifications: [UC-F25-01](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md) (main flow step 3 and acceptance criterion 3: a screenshot added is masked), [Privacy and GDPR](docs/specs/05-non-functional/privacy-gdpr.md), [D435](docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md) (masked, never secrets).\n\nIt logs an INFO with the number of regions masked and the image size in px. The Notes of the docstring say that the client finds the regions (T1.09) and that the service applies them again so that an unmasked image is never kept. Report each choice that had a real alternative (TKT-14).",
    "done_when": "`uv run --package devops pytest backend/services/devops/tests/service/screenshots -n 2` passes. `uv run ruff check backend/services/devops`, `uv run mypy backend/services/devops/src` and `uv run pytest tests/conventions -n 2` pass.",
    "wave": 3
  },
  {
    "id": "K19",
    "title": "Service: intake service (one USER feature, one ticket, private routes, retries)",
    "agent": "implementer",
    "depends_on": [
      "K07",
      "K10",
      "K13",
      "K14",
      "K15",
      "K16",
      "K17",
      "K18"
    ],
    "files": [
      "backend/services/devops/src/erp_devops/service/intake/"
    ],
    "brief": "Build `IntakeService` in `backend/services/devops/src/erp_devops/service/intake/intake_service.py`, with `SEIntakeError`, `SEIntakeSendFailedError` and `SEIntakeRefusedError` in `service/intake/exceptions/`, exactly as K07's tests (`backend/services/devops/tests/service/intake/intake_service/`) specify. Read them first.\n\nThe interface:\n- `from_config(intake: IntakeConfig, github: GithubAppConfig, logger=None)` is a classmethod under the public banner. It builds `IntakeRecordRepository`, `SecretFileReader`, `GithubAppClient`, `SummarySanitiser` (catalogue loaded from `intake.sanitiser_catalog_path`), `RouteSelector` (terms from `intake.security_terms_path`), `ScreenshotMasker` and `CallRetrier(intake.retry_base_wait_ms)`. The api layer then imports only `service`.\n- `__init__` takes those collaborators.\n\nAsync `submit(submission) -> IntakeReceipt` works in this order:\n1. A filed record returns the same receipt with no call.\n2. Otherwise it masks the screenshot, selects the route and saves the record, all before any outside call.\n3. Route PERSON: it saves the record filed and calls nothing.\n4. Route PRIVATE_ADVISORY: `report_vulnerability` with a sanitised summary (the title) and description, then saves `advisory_id`.\n5. Route PUBLIC_ISSUE:\n   - The feature issue, labelled `UserLabel.USER`.\n   - Then the ticket, with exactly one component label (USER_REPORTED_BUG for a bug, USER_FEATURE_REQUEST for a feature, from T1.06's E-F25-01 kind) plus NEEDS_MAINTAINER_APPROVAL.\n   - Then `add_sub_issue(feature_number, ticket_id)`.\n   - It saves after each step and skips the steps already saved, so a resend resumes.\n6. It returns `IntakeReceipt(reference=submission_id, status=received)`, the received member of T1.06's E-F25-09 status enum.\n\nContent sent to GitHub:\n- The known values are every string value of the request's company and reporter records.\n- The body carries the sanitised text, the sanitised examples, `Reference: <submission_id>` and `Reporters: 1`, plus a line saying a masked screenshot is kept by the intake service when one exists.\n- The screenshot itself is never sent.\n\nErrors:\n- Every GitHub call goes through `CallRetrier` with `SEGithubNotAnsweringError` as retryable.\n- After the last retry it raises `SEIntakeSendFailedError` from the error. A `SEGithubRefusedError` becomes `SEIntakeRefusedError` with no retry. In both cases the saved record stays.\n- A screenshot that does not decode lets `SEScreenshotUnreadableError` through.\n\nSpecifications: [FL-F25-01](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-01-intake.md), [UC-F25-01](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md), [UC-F25-02](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md), [UC-F25-03](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md), [BR-F25-02](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md), [BR-F25-09](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), [BR-F25-12](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md), [BR-F25-13](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), [E-F25-01](docs/specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md), [E-F25-02](docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md), [E-F25-03](docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md), [E-F25-09](docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md), [D433](docs/specs/06-decisions/f25-devops-agents/d433-user-family-and-labels.md), [D435](docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md), [BR-F3-32](docs/specs/02-functional/f03-assistant/business-rules/br-f03-32-retry-before-an-error.md), [Performance](docs/specs/05-non-functional/performance.md), [Privacy and GDPR](docs/specs/05-non-functional/privacy-gdpr.md).\n\nAGENT.md rules:\n- `service` imports `storage` and `models`, never `api`.\n- Use `match`/`case` on the route.\n- Logging uses lazy arguments: an INFO for each thing filed (numbers and route only), a DEBUG for skipped steps, a WARNING when a resend resumes, and an ERROR before raising.\n- **Never log the text, the company or the reporter.**\n- If the class grows past one concern, split helpers into their own files of `service/intake/`, keeping at most five per folder.\n\nReport each choice that had a real alternative (TKT-14).",
    "done_when": "`uv run --package devops pytest backend/services/devops/tests/service -n 2` passes. `uv run ruff check backend/services/devops`, `uv run mypy backend/services/devops/src` and `uv run pytest tests/conventions -n 2` pass.",
    "wave": 5
  },
  {
    "id": "K20",
    "title": "API: POST /v1/intake/requests, its problem codes and its wiring",
    "agent": "implementer",
    "depends_on": [
      "K08",
      "K19"
    ],
    "files": [
      "backend/services/devops/src/erp_devops/api/http/intake_router.py",
      "backend/services/devops/src/erp_devops/api/http/app_builder.py",
      "backend/services/devops/src/erp_devops/api/http/problem_handler.py",
      "backend/services/devops/conf/catalogs/error_codes.yaml",
      "backend/services/devops/openapi.json"
    ],
    "brief": "Expose the intake on T1.06's FastAPI application, exactly as K08's tests (`backend/services/devops/tests/api/http/intake_router/`) specify. Read them first, along with T1.06's application builder, problem handler and error catalogue.\n\nWhat to build:\n- `IntakeRouter(service: IntakeService, logger=None)` in `erp_devops/api/http/intake_router.py`. Its `router` (an `APIRouter`) declares `POST /intake/requests`: it takes an `IntakeSubmission` body, awaits `service.submit` and answers 201 with the `IntakeReceipt`. It holds no business rule.\n- In T1.06's `api/http/app_builder.py`, build `IntakeService.from_config(config.intake, config.github, logger)` and include the router under the `/v1` prefix, behind the company middleware (not a public path).\n- In `api/http/problem_handler.py`, map the errors to problem+json in the D122 pattern:\n  - `SEIntakeSendFailedError` to 503 with code `DEVOPS-INTAKE-01`.\n  - `SEIntakeRefusedError` to 502 with `DEVOPS-INTAKE-02`.\n  - `SEScreenshotUnreadableError` to 422 with `DEVOPS-INTAKE-03`.\n  - No message of an exception reaches a body or a log, only `type(error).__name__`.\n- Add the three codes to `conf/catalogs/error_codes.yaml` with their title, why and action keys and their reference.\n- If T1.06 commits `backend/services/devops/openapi.json` with a test comparing it to `app.openapi()`, regenerate it with the `.github/scripts/` script T1.06 uses. Otherwise leave it absent.\n\nSpecifications: [UC-F25-01](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md) (API exposure through T5 with the caller's rights, error flows), [UC-F25-02](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md), [UC-F25-03](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md), [BR-F25-09](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), [BR-F25-12](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md), [BR-F25-13](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), [D388](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md), [Performance](docs/specs/05-non-functional/performance.md), [Security](docs/specs/05-non-functional/security.md).\n\nAGENT.md rules:\n- `api` imports `service` and `models`, never `storage`.\n- There is no command line and no module-level application.\n- Logging uses lazy arguments, with an INFO for each request received (reference only).\n- Keep at most five Python files in `api/http/`.\n\nIf T1.06's builder, handler or catalogue have other names, change those files instead and report the difference (TKT-19). Report each choice that had a real alternative (TKT-14).",
    "done_when": "`uv run --package devops pytest backend/services/devops/tests -n 2` passes, with every test of T1.06 and T1.08. `uv run ruff check backend/services/devops`, `uv run mypy backend/services/devops/src` and `uv run pytest tests/conventions -n 2` pass. From `backend/services/devops/`, `uv run --package devops uvicorn --factory erp_devops.api.app_factory:AppFactory.create --port 8000` serves `/openapi.json` listing `POST /v1/intake/requests`.",
    "wave": 6
  },
  {
    "id": "K21",
    "title": "READMEs: devops service, services and backend (TKT-29)",
    "agent": "doc-writer",
    "depends_on": [
      "K20"
    ],
    "files": [
      "backend/services/devops/README.md",
      "backend/services/devops/.graphify/",
      "backend/services/README.md",
      "backend/services/.graphify/",
      "backend/README.md",
      "backend/.graphify/"
    ],
    "brief": "Update the README of `backend/services/devops` (written by T1.06) for the intake, in the shape of the `readme` skill (`.claude/skills/readme/`, TKT-29, AGENT.md 'READMEs'). Then update the lines about the devops service in `backend/services/README.md` and `backend/README.md`, and redraw the graphify graphs of the three folders with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>`.\n\nThe devops README sections:\n- **🔭 Overview:** the closed intake API.\n- **💼 Business logic:** one USER feature with exactly one ticket labelled `USER-FEATURE-REQUEST` or `USER-REPORTED-BUG` ([BR-F25-02](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md), [D433](docs/specs/06-decisions/f25-devops-agents/d433-user-family-and-labels.md)), and status received in plain words ([BR-F25-09](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md)). A possible vulnerability goes to a private advisory ([BR-F25-12](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md)), and health data goes to a person with no agent ([BR-F25-13](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md)). Summaries are sanitised, screenshots masked, and retries follow [BR-F3-32](docs/specs/02-functional/f03-assistant/business-rules/br-f03-32-retry-before-an-error.md), with why a company needs each rule, from [UC-F25-01](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md), [UC-F25-02](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md), [UC-F25-03](docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md) and [FL-F25-01](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-01-intake.md).\n- **⚙️ How it works:** the steps of `IntakeService.submit`, each linked to its file under `src/erp_devops/` (router, intake service, route selector, sanitiser, masker, retrier, record repository, GitHub App client, secret reader), with a Mermaid diagram of submission → saved record → route → person, private advisory, or USER feature plus ticket.\n- **🕸️ Code graph:** the refreshed graph.\n- **📁 Structure:** the tree with one comment per entry.\n- **Configuration:** the `intake` and `github` sections of `conf/app.yaml` and the two catalogues.\n- **Testing:** the test commands.\n- **Related documentation:** [DevOps](docs/technical/operations/devops.md), [Repository layout](docs/technical/architecture/repository-layout.md), [D388](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nInvent nothing (TKT-8): the screens are T1.09, triage targets T1.11, duplicates and triage T1.16, the vulnerability case T1.28, and the status follow-up T1.26, each said to come in its ticket. Use British English and no em dashes. Change no code and no specification.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/services/devops`, `python3 .claude/scripts/docs/readmes.py check --folder backend/services` and `python3 .claude/scripts/docs/readmes.py check --folder backend` print nothing.",
    "wave": 7
  },
  {
    "id": "K22",
    "title": "Models: GitHub models in entity sub-folders, and Pillow",
    "agent": "implementer",
    "depends_on": [
      "K10",
      "K12"
    ],
    "files": [
      "backend/services/devops/src/erp_devops/models/github/",
      "backend/services/devops/tests/models/github/",
      "backend/services/devops/tests/api/http/intake_router/conftest.py",
      "backend/services/devops/tests/service/intake/intake_service/conftest.py",
      "backend/services/devops/tests/storage/github/github_app_client/helpers.py",
      "backend/services/devops/pyproject.toml",
      "uv.lock"
    ],
    "brief": "Added by the person's approval on 2026-11-28 (TKT-11): `src/erp_devops/models/github/` and `tests/models/github/` each hold 7 Python files, over the limit of five (AGENT.md 'File shape'), and no task of the plan owned both the models and the tests that import them.\n- Move `github_issue.py` and `github_issue_draft.py` into `models/github/issues/`, and `github_advisory.py` and `github_advisory_draft.py` into `models/github/advisories/`, each with an empty `__init__.py`. Keep `github_installation_token.py`, `user_feature.py` and `user_ticket.py` where they are.\n- Mirror it in `tests/models/github/issues/` and `tests/models/github/advisories/` (no `__init__.py` in tests).\n- Update every import of the moved modules (`erp_devops.models.github.github_issue` becomes `erp_devops.models.github.issues.github_issue`, and so on) in the files of this task. Do not leave a re-export shim at the old path.\n- Make `models/github/exceptions/__init__.py` and `models/github/enums/__init__.py` re-export everything under them in a sorted `__all__`, the new exception packages and `UserLabel` included (AGENT.md 'File shape').\n- Add `pillow` to the runtime dependencies of `backend/services/devops/pyproject.toml` and update `uv.lock` with `uv lock` (K18's screenshot masker needs it).\n- Done when `uv run --all-packages pytest tests/conventions -n 2` reports no failure in these folders and the tests of `tests/models/github` pass.",
    "done_when": "tests/conventions has no failure in models/github (folder size, exceptions and enums re-exports), tests/models/github passes, and pillow is in pyproject.toml and uv.lock",
    "wave": 3
  },
  {
    "id": "K23",
    "title": "Tests: the devops service's own stand-in server, no AGPL code (D388)",
    "agent": "implementer",
    "depends_on": [
      "K21",
      "K22"
    ],
    "files": [
      "backend/services/devops/tests/support/",
      "backend/services/devops/tests/api/http/intake_router/conftest.py",
      "backend/services/devops/tests/api/http/intake_router/helpers.py",
      "backend/services/devops/tests/api/http/intake_router/test_intake_router.py",
      "backend/services/devops/tests/api/http/intake_router/test_intake_router_failures.py",
      "backend/services/devops/tests/service/intake/intake_service/conftest.py",
      "backend/services/devops/tests/service/intake/intake_service/helpers.py",
      "backend/services/devops/tests/service/intake/intake_service/test_bug_reports.py",
      "backend/services/devops/tests/service/intake/intake_service/test_failed_sends.py",
      "backend/services/devops/tests/service/intake/intake_service/test_feature_requests.py",
      "backend/services/devops/tests/service/intake/intake_service/test_private_routes.py",
      "backend/services/devops/tests/storage/github/github_app_client/conftest.py",
      "backend/services/devops/tests/storage/github/github_app_client/helpers.py",
      "backend/services/devops/tests/storage/github/github_app_client/test_advisories.py",
      "backend/services/devops/tests/storage/github/github_app_client/test_failures.py",
      "backend/services/devops/tests/storage/github/github_app_client/test_installation_tokens.py",
      "backend/services/devops/tests/storage/github/github_app_client/test_issues.py",
      "backend/services/devops/tests/storage/secrets/test_secret_file_reader.py",
      "backend/services/devops/pyproject.toml",
      "uv.lock",
      "backend/services/devops/src/erp_devops/models/sanitising/yaml_catalog.py",
      "backend/services/devops/README.md"
    ],
    "brief": "Added by the person's approval on 2026-11-28 (TKT-11). T1.06's boundary check (`backend/services/devops/tests/boundary/`, D388: the closed service never links or copies AGPL code, tests included) fails on this ticket: the 17 test files of this task import the AGPL package `erp_testing` (its stand-in HTTP server), `pyproject.toml` lists `erp-testing` in its dev group, and `src/erp_devops/models/sanitising/yaml_catalog.py` copies 20 consecutive lines of `backend/models/src/erp_models/catalogs/yaml_catalog.py`.\n- Write the service's own small stand-in HTTP server in `backend/services/devops/tests/support/` (one class per file, at most five files per folder, AGENT.md 'File shape'), with only what these tests use: start and stop, answer a method and path with a status and a JSON body, and record the requests. Write it from what the tests need, in your own words: do not read or copy `backend/shared/testing/`.\n- Move the 17 test files onto it and remove every `erp_testing` import. Remove `erp-testing` from `pyproject.toml` (dev group and `[tool.uv.sources]`) and run `uv lock`.\n- Rewrite `yaml_catalog.py` so that it does what it does today without copying the AGPL `YamlCatalog`: the boundary check fails on 20 identical consecutive lines.\n- `README.md`: it says `conf/app.yaml` holds an empty mapping; the file now writes out the `intake` and `github` sections. Correct that sentence only.\n- Done when, from `backend/services/devops`, `uv run --package devops pytest tests -n 2` passes, the boundary check included, and `uv run --all-packages pytest tests/conventions -n 2` and mypy pass from the repository root.",
    "done_when": "tests/boundary passes (no AGPL import, dependency or copy), every devops test passes, tests/conventions and mypy pass",
    "wave": 8
  }
]
```

</details>
