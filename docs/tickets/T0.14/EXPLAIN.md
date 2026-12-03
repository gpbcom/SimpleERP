# T0.14: Platform service skeleton and image

**Status:** ✅ Done · **Ticket:** [TICKET.md](TICKET.md) · **Choices and trade-offs:** [IMPLEMENTATION.md](IMPLEMENTATION.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🔭 What it does

- A new `platform` service, a regular FastAPI application that uvicorn serves from an application factory, with no command line.
- `GET /v1/health` answers `{"status": "ok"}` and is the only path served without a company.
- Every other request without a company is refused by the company-context middleware of T0.09.
- The service's own failures (unknown path, wrong method, invalid request, unexpected error) answer `application/problem+json` with a D122 code, and no exception text reaches the body.
- A two-stage image, built from the repository root, runs the service as a non-root user with a health check.

## ⚙️ How it works

1. **Start:** uvicorn calls `AppFactory.create` through `--factory`, in [`backend/platform/Dockerfile:30`](../../../backend/platform/Dockerfile#L30).
2. **Logging and configuration:** the factory configures logging from [`conf/logger.yaml`](../../../backend/platform/conf/logger.yaml), applies the `ERP_` environment overrides and validates `conf/app.yaml` into a `PlatformConfig`, in [`backend/platform/src/erp_platform/api/app_factory.py:56-59`](../../../backend/platform/src/erp_platform/api/app_factory.py#L56-L59). The defaults are in [`backend/platform/conf/app.yaml`](../../../backend/platform/conf/app.yaml).
3. **Build the application:** `AppBuilder.build` creates the `FastAPI` object and mounts the health router under `/v1`, in [`backend/platform/src/erp_platform/api/http/app_builder.py:82-84`](../../../backend/platform/src/erp_platform/api/http/app_builder.py#L82-L84).
4. **Problem handlers:** the builder loads the error catalogue through `ProblemService` and registers the handlers, in [`backend/platform/src/erp_platform/api/http/app_builder.py:85-86`](../../../backend/platform/src/erp_platform/api/http/app_builder.py#L85-L86). `ProblemHandler.register` covers HTTP errors, validation errors and any exception, in [`backend/platform/src/erp_platform/api/http/problem_handler.py:85-87`](../../../backend/platform/src/erp_platform/api/http/problem_handler.py#L85-L87).
5. **Company middleware:** the builder finds the refusal catalogue ([`app_builder.py:59-70`](../../../backend/platform/src/erp_platform/api/http/app_builder.py#L59-L70)), then adds `CompanyContextMiddleware` with `public_paths` from the configuration, in [`backend/platform/src/erp_platform/api/http/app_builder.py:87-94`](../../../backend/platform/src/erp_platform/api/http/app_builder.py#L87-L94). The middleware sits outside the exception handlers, so an unknown path without a company gets the context refusal, not a 404.
6. **A health call:** the route runs `HealthRouter.get_health`, which asks `HealthService.check`, in [`backend/platform/src/erp_platform/api/http/health_router.py:53-61`](../../../backend/platform/src/erp_platform/api/http/health_router.py#L53-L61) and [`backend/platform/src/erp_platform/service/health/health.py:31-38`](../../../backend/platform/src/erp_platform/service/health/health.py#L31-L38).
7. **A failure:** the handler picks a code (404 and 405 have their own, others `PLATFORM-INTERNAL-01`) and builds the body from the catalogue, in [`backend/platform/src/erp_platform/api/http/problem_handler.py:100-103`](../../../backend/platform/src/erp_platform/api/http/problem_handler.py#L100-L103). `ProblemService.problem` resolves the code and fills title, detail, status and code from the catalogue keys only, in [`backend/platform/src/erp_platform/service/problems/problem_service.py:55-64`](../../../backend/platform/src/erp_platform/service/problems/problem_service.py#L55-L64). An unexpected exception logs only its type, in [`backend/platform/src/erp_platform/api/http/problem_handler.py:128`](../../../backend/platform/src/erp_platform/api/http/problem_handler.py#L128).
8. **The catalogue file:** `ErrorCodeRepository.load` reads `conf/catalogs/error_codes.yaml` and raises its own error when it is unreadable, in [`backend/platform/src/erp_platform/storage/catalogs/error_code_repository.py:53-62`](../../../backend/platform/src/erp_platform/storage/catalogs/error_code_repository.py#L53-L62).
9. **The image:** the build stage runs `uv sync --locked --package platform --no-editable` ([`Dockerfile:15`](../../../backend/platform/Dockerfile#L15)); the runtime stage copies the venv, the service `conf/` and the shared refusal catalogue ([`Dockerfile:21-24`](../../../backend/platform/Dockerfile#L21-L24)), runs as user `simpleerp` and has a `HEALTHCHECK` on `/v1/health` ([`Dockerfile:26-29`](../../../backend/platform/Dockerfile#L26-L29)).

## 🧱 Files and lines changed

<!-- changes -->
| File | Change | Lines in the new version | Added | Removed |
| --- | --- | --- | --- | --- |
| [`backend/platform/Dockerfile`](../../../backend/platform/Dockerfile) | Added | [1-30](../../../backend/platform/Dockerfile#L1) | +30 | −0 |
| [`backend/platform/README.md`](../../../backend/platform/README.md) | Added | [1-120](../../../backend/platform/README.md#L1) | +120 | −0 |
| [`backend/platform/conf/app.yaml`](../../../backend/platform/conf/app.yaml) | Added | [1-3](../../../backend/platform/conf/app.yaml#L1) | +3 | −0 |
| [`backend/platform/conf/catalogs/error_codes.yaml`](../../../backend/platform/conf/catalogs/error_codes.yaml) | Added | [1-23](../../../backend/platform/conf/catalogs/error_codes.yaml#L1) | +23 | −0 |
| [`backend/platform/conf/logger.yaml`](../../../backend/platform/conf/logger.yaml) | Added | [1-72](../../../backend/platform/conf/logger.yaml#L1) | +72 | −0 |
| [`backend/platform/pyproject.toml`](../../../backend/platform/pyproject.toml) | Added | [1-38](../../../backend/platform/pyproject.toml#L1) | +38 | −0 |
| [`backend/platform/src/erp_platform/__init__.py`](../../../backend/platform/src/erp_platform/__init__.py) | Added | [1](../../../backend/platform/src/erp_platform/__init__.py#L1) | +1 | −0 |
| [`backend/platform/src/erp_platform/api/__init__.py`](../../../backend/platform/src/erp_platform/api/__init__.py) | Added | [1](../../../backend/platform/src/erp_platform/api/__init__.py#L1) | +1 | −0 |
| [`backend/platform/src/erp_platform/api/app_factory.py`](../../../backend/platform/src/erp_platform/api/app_factory.py) | Added | [1-61](../../../backend/platform/src/erp_platform/api/app_factory.py#L1) | +61 | −0 |
| [`backend/platform/src/erp_platform/api/http/__init__.py`](../../../backend/platform/src/erp_platform/api/http/__init__.py) | Added | [1](../../../backend/platform/src/erp_platform/api/http/__init__.py#L1) | +1 | −0 |
| [`backend/platform/src/erp_platform/api/http/app_builder.py`](../../../backend/platform/src/erp_platform/api/http/app_builder.py) | Added | [1-96](../../../backend/platform/src/erp_platform/api/http/app_builder.py#L1) | +96 | −0 |
| [`backend/platform/src/erp_platform/api/http/health_router.py`](../../../backend/platform/src/erp_platform/api/http/health_router.py) | Added | [1-61](../../../backend/platform/src/erp_platform/api/http/health_router.py#L1) | +61 | −0 |
| [`backend/platform/src/erp_platform/api/http/problem_handler.py`](../../../backend/platform/src/erp_platform/api/http/problem_handler.py) | Added | [1-129](../../../backend/platform/src/erp_platform/api/http/problem_handler.py#L1) | +129 | −0 |
| [`backend/platform/src/erp_platform/models/__init__.py`](../../../backend/platform/src/erp_platform/models/__init__.py) | Added | [1](../../../backend/platform/src/erp_platform/models/__init__.py#L1) | +1 | −0 |
| [`backend/models/src/erp_models/catalogs/countries/__init__.py`](../../../backend/models/src/erp_models/catalogs/countries/__init__.py) | Added | ➖ | +0 | −0 |
| [`backend/platform/src/erp_platform/models/config/exceptions/__init__.py`](../../../backend/platform/src/erp_platform/models/config/exceptions/__init__.py) | Added | [1-13](../../../backend/platform/src/erp_platform/models/config/exceptions/__init__.py#L1) | +13 | −0 |
| [`backend/models/src/erp_models/configuration/platform_configs/exceptions/platform_config_exceptions.py`](../../../backend/models/src/erp_models/configuration/platform_configs/exceptions/platform_config_exceptions.py) | Added | [1-11](../../../backend/models/src/erp_models/configuration/platform_configs/exceptions/platform_config_exceptions.py#L1) | +11 | −0 |
| [`backend/platform/src/erp_platform/models/config/exceptions/se_platform_config_invalid_error_codes_path.py`](../../../backend/platform/src/erp_platform/models/config/exceptions/se_platform_config_invalid_error_codes_path.py) | Added | [1-7](../../../backend/platform/src/erp_platform/models/config/exceptions/se_platform_config_invalid_error_codes_path.py#L1) | +7 | −0 |
| [`backend/platform/src/erp_platform/models/config/exceptions/se_platform_config_invalid_public_paths.py`](../../../backend/platform/src/erp_platform/models/config/exceptions/se_platform_config_invalid_public_paths.py) | Added | [1-7](../../../backend/platform/src/erp_platform/models/config/exceptions/se_platform_config_invalid_public_paths.py#L1) | +7 | −0 |
| [`backend/models/src/erp_models/configuration/platform_configs/platform_config.py`](../../../backend/models/src/erp_models/configuration/platform_configs/platform_config.py) | Added | [1-87](../../../backend/models/src/erp_models/configuration/platform_configs/platform_config.py#L1) | +87 | −0 |
| [`backend/models/src/erp_models/configuration/__init__.py`](../../../backend/models/src/erp_models/configuration/__init__.py) | Added | ➖ | +0 | −0 |
| [`backend/platform/src/erp_platform/models/health/enums/__init__.py`](../../../backend/platform/src/erp_platform/models/health/enums/__init__.py) | Added | [1-3](../../../backend/platform/src/erp_platform/models/health/enums/__init__.py#L1) | +3 | −0 |
| [`backend/models/src/erp_models/schema/health_status/enums.py`](../../../backend/models/src/erp_models/schema/health_status/enums.py) | Added | [1-15](../../../backend/models/src/erp_models/schema/health_status/enums.py#L1) | +15 | −0 |
| [`backend/models/src/erp_models/schema/health_status/exceptions/__init__.py`](../../../backend/models/src/erp_models/schema/health_status/exceptions/__init__.py) | Added | [1-4](../../../backend/models/src/erp_models/schema/health_status/exceptions/__init__.py#L1) | +4 | −0 |
| [`backend/platform/src/erp_platform/models/health/exceptions/se_health_status_invalid_status.py`](../../../backend/platform/src/erp_platform/models/health/exceptions/se_health_status_invalid_status.py) | Added | [1-7](../../../backend/platform/src/erp_platform/models/health/exceptions/se_health_status_invalid_status.py#L1) | +7 | −0 |
| [`backend/models/src/erp_models/schema/health_status/exceptions/health_status_exceptions.py`](../../../backend/models/src/erp_models/schema/health_status/exceptions/health_status_exceptions.py) | Added | [1-11](../../../backend/models/src/erp_models/schema/health_status/exceptions/health_status_exceptions.py#L1) | +11 | −0 |
| [`backend/models/src/erp_models/schema/health_status/health_status.py`](../../../backend/models/src/erp_models/schema/health_status/health_status.py) | Added | [1-42](../../../backend/models/src/erp_models/schema/health_status/health_status.py#L1) | +42 | −0 |
| [`backend/models/src/erp_models/context/__init__.py`](../../../backend/models/src/erp_models/context/__init__.py) | Added | ➖ | +0 | −0 |
| [`backend/platform/src/erp_platform/models/problems/exceptions/__init__.py`](../../../backend/platform/src/erp_platform/models/problems/exceptions/__init__.py) | Added | [1-15](../../../backend/platform/src/erp_platform/models/problems/exceptions/__init__.py#L1) | +15 | −0 |
| [`backend/platform/src/erp_platform/models/problems/exceptions/se_invalid_problem_details_exception.py`](../../../backend/platform/src/erp_platform/models/problems/exceptions/se_invalid_problem_details_exception.py) | Added | [1-11](../../../backend/platform/src/erp_platform/models/problems/exceptions/se_invalid_problem_details_exception.py#L1) | +11 | −0 |
| [`backend/platform/src/erp_platform/models/problems/exceptions/se_problem_details_invalid_code.py`](../../../backend/platform/src/erp_platform/models/problems/exceptions/se_problem_details_invalid_code.py) | Added | [1-9](../../../backend/platform/src/erp_platform/models/problems/exceptions/se_problem_details_invalid_code.py#L1) | +9 | −0 |
| [`backend/platform/src/erp_platform/models/problems/exceptions/se_problem_details_invalid_detail.py`](../../../backend/platform/src/erp_platform/models/problems/exceptions/se_problem_details_invalid_detail.py) | Added | [1-9](../../../backend/platform/src/erp_platform/models/problems/exceptions/se_problem_details_invalid_detail.py#L1) | +9 | −0 |
| [`backend/platform/src/erp_platform/models/problems/exceptions/se_problem_details_invalid_status.py`](../../../backend/platform/src/erp_platform/models/problems/exceptions/se_problem_details_invalid_status.py) | Added | [1-9](../../../backend/platform/src/erp_platform/models/problems/exceptions/se_problem_details_invalid_status.py#L1) | +9 | −0 |
| [`backend/platform/src/erp_platform/models/problems/exceptions/se_problem_details_invalid_title.py`](../../../backend/platform/src/erp_platform/models/problems/exceptions/se_problem_details_invalid_title.py) | Added | [1-9](../../../backend/platform/src/erp_platform/models/problems/exceptions/se_problem_details_invalid_title.py#L1) | +9 | −0 |
| [`backend/models/src/erp_models/schema/problems/problem_details.py`](../../../backend/models/src/erp_models/schema/problems/problem_details.py) | Added | [1-122](../../../backend/models/src/erp_models/schema/problems/problem_details.py#L1) | +122 | −0 |
| [`backend/platform/src/erp_platform/service/__init__.py`](../../../backend/platform/src/erp_platform/service/__init__.py) | Added | [1](../../../backend/platform/src/erp_platform/service/__init__.py#L1) | +1 | −0 |
| [`backend/platform/src/erp_platform/service/health/__init__.py`](../../../backend/platform/src/erp_platform/service/health/__init__.py) | Added | ➖ | +0 | −0 |
| [`backend/platform/src/erp_platform/service/health/health.py`](../../../backend/platform/src/erp_platform/service/health/health.py) | Added | [1-38](../../../backend/platform/src/erp_platform/service/health/health.py#L1) | +38 | −0 |
| [`backend/platform/src/erp_platform/service/problem/__init__.py`](../../../backend/platform/src/erp_platform/service/problem/__init__.py) | Added | [1](../../../backend/platform/src/erp_platform/service/problem/__init__.py#L1) | +1 | −0 |
| [`backend/platform/src/erp_platform/service/problems/exceptions/__init__.py`](../../../backend/platform/src/erp_platform/service/problems/exceptions/__init__.py) | Added | [1-4](../../../backend/platform/src/erp_platform/service/problems/exceptions/__init__.py#L1) | +4 | −0 |
| [`backend/platform/src/erp_platform/service/problems/exceptions/se_problem_error.py`](../../../backend/platform/src/erp_platform/service/problems/exceptions/se_problem_error.py) | Added | [1-5](../../../backend/platform/src/erp_platform/service/problems/exceptions/se_problem_error.py#L1) | +5 | −0 |
| [`backend/platform/src/erp_platform/service/problem/exceptions/problem_errors.py`](../../../backend/platform/src/erp_platform/service/problem/exceptions/problem_errors.py) | Added | [1-7](../../../backend/platform/src/erp_platform/service/problem/exceptions/problem_errors.py#L1) | +7 | −0 |
| [`backend/platform/src/erp_platform/service/problems/problem_service.py`](../../../backend/platform/src/erp_platform/service/problems/problem_service.py) | Added | [1-64](../../../backend/platform/src/erp_platform/service/problems/problem_service.py#L1) | +64 | −0 |
| [`backend/platform/src/erp_platform/storage/__init__.py`](../../../backend/platform/src/erp_platform/storage/__init__.py) | Added | [1](../../../backend/platform/src/erp_platform/storage/__init__.py#L1) | +1 | −0 |
| [`backend/platform/src/erp_platform/storage/contract/__init__.py`](../../../backend/platform/src/erp_platform/storage/contract/__init__.py) | Added | ➖ | +0 | −0 |
| [`backend/platform/src/erp_platform/storage/catalogs/error_code_repository.py`](../../../backend/platform/src/erp_platform/storage/catalogs/error_code_repository.py) | Added | [1-63](../../../backend/platform/src/erp_platform/storage/catalogs/error_code_repository.py#L1) | +63 | −0 |
| [`backend/platform/src/erp_platform/storage/error_codes/exceptions/__init__.py`](../../../backend/platform/src/erp_platform/storage/error_codes/exceptions/__init__.py) | Added | [1-6](../../../backend/platform/src/erp_platform/storage/error_codes/exceptions/__init__.py#L1) | +6 | −0 |
| [`backend/platform/src/erp_platform/storage/error_codes/exceptions/error_code_storage_errors.py`](../../../backend/platform/src/erp_platform/storage/error_codes/exceptions/error_code_storage_errors.py) | Added | [1-7](../../../backend/platform/src/erp_platform/storage/error_codes/exceptions/error_code_storage_errors.py#L1) | +7 | −0 |
| [`backend/platform/src/erp_platform/storage/catalogs/exceptions/se_error_code_storage_error.py`](../../../backend/platform/src/erp_platform/storage/catalogs/exceptions/se_error_code_storage_error.py) | Added | [1-5](../../../backend/platform/src/erp_platform/storage/catalogs/exceptions/se_error_code_storage_error.py#L1) | +5 | −0 |
| [`backend/platform/tests/api/http/test_app_builder.py`](../../../backend/platform/tests/api/http/test_app_builder.py) | Added | [1-73](../../../backend/platform/tests/api/http/test_app_builder.py#L1) | +73 | −0 |
| [`backend/platform/tests/api/http/test_health_router.py`](../../../backend/platform/tests/api/http/test_health_router.py) | Added | [1-29](../../../backend/platform/tests/api/http/test_health_router.py#L1) | +29 | −0 |
| [`backend/platform/tests/api/http/test_problem_handler.py`](../../../backend/platform/tests/api/http/test_problem_handler.py) | Added | [1-89](../../../backend/platform/tests/api/http/test_problem_handler.py#L1) | +89 | −0 |
| [`backend/platform/tests/api/test_app_factory.py`](../../../backend/platform/tests/api/test_app_factory.py) | Added | [1-98](../../../backend/platform/tests/api/test_app_factory.py#L1) | +98 | −0 |
| [`backend/platform/tests/conf/test_app_yaml.py`](../../../backend/platform/tests/conf/test_app_yaml.py) | Added | [1-40](../../../backend/platform/tests/conf/test_app_yaml.py#L1) | +40 | −0 |
| [`backend/platform/tests/image/test_image.py`](../../../backend/platform/tests/image/test_image.py) | Added | [1-95](../../../backend/platform/tests/image/test_image.py#L1) | +95 | −0 |
| [`backend/models/tests/configuration/platform_configs/test_platform_config.py`](../../../backend/models/tests/configuration/platform_configs/test_platform_config.py) | Added | [1-72](../../../backend/models/tests/configuration/platform_configs/test_platform_config.py#L1) | +72 | −0 |
| [`backend/models/tests/schema/health_status/test_enums.py`](../../../backend/models/tests/schema/health_status/test_enums.py) | Added | [1-19](../../../backend/models/tests/schema/health_status/test_enums.py#L1) | +19 | −0 |
| [`backend/models/tests/schema/health_status/test_health_status.py`](../../../backend/models/tests/schema/health_status/test_health_status.py) | Added | [1-48](../../../backend/models/tests/schema/health_status/test_health_status.py#L1) | +48 | −0 |
| [`backend/models/tests/schema/problems/test_problem_details.py`](../../../backend/models/tests/schema/problems/test_problem_details.py) | Added | [1-121](../../../backend/models/tests/schema/problems/test_problem_details.py#L1) | +121 | −0 |
| [`backend/platform/tests/service/health/test_health_service.py`](../../../backend/platform/tests/service/health/test_health_service.py) | Added | [1-28](../../../backend/platform/tests/service/health/test_health_service.py#L1) | +28 | −0 |
| [`backend/platform/tests/service/problems/test_problem_service.py`](../../../backend/platform/tests/service/problems/test_problem_service.py) | Added | [1-70](../../../backend/platform/tests/service/problems/test_problem_service.py#L1) | +70 | −0 |
| [`backend/platform/tests/storage/catalogs/test_error_code_repository.py`](../../../backend/platform/tests/storage/catalogs/test_error_code_repository.py) | Added | [1-74](../../../backend/platform/tests/storage/catalogs/test_error_code_repository.py#L1) | +74 | −0 |
| [`uv.lock`](../../../uv.lock) | Modified | [15](../../../uv.lock#L15), [103-111](../../../uv.lock#L103), [431-463](../../../uv.lock#L431), [706-718](../../../uv.lock#L706) | +56 | −0 |
| **63 files** | | | **+2142** | **−0** |
<!-- /changes -->

- [`backend/platform/Dockerfile`](../../../backend/platform/Dockerfile), lines [`3-30`](../../../backend/platform/Dockerfile#L3-L30): the two-stage image, with the extra `COPY` of line 24 (decision K20).
- [`backend/platform/pyproject.toml`](../../../backend/platform/pyproject.toml) and [`uv.lock`](../../../uv.lock): the `platform` workspace member and its `fastapi` and `uvicorn` dependencies.
- [`backend/platform/conf/app.yaml`](../../../backend/platform/conf/app.yaml), [`backend/platform/conf/logger.yaml`](../../../backend/platform/conf/logger.yaml), [`backend/platform/conf/catalogs/error_codes.yaml`](../../../backend/platform/conf/catalogs/error_codes.yaml): configuration with every default written, logging, and the four D122 codes (route, method, request, internal).
- [`backend/platform/src/erp_platform/api/`](../../../backend/platform/src/erp_platform/api/app_factory.py): the application factory, the builder, the health router and the problem handler (steps 1 to 7).
- [`backend/platform/src/erp_platform/service/`](../../../backend/platform/src/erp_platform/service/problems/problem_service.py): `HealthService`, `ProblemService` and their exceptions.
- [`backend/platform/src/erp_platform/storage/catalogs/error_code_repository.py`](../../../backend/platform/src/erp_platform/storage/catalogs/error_code_repository.py): the catalogue repository and its exceptions.
- [`backend/platform/src/erp_platform/models/`](../../../backend/models/src/erp_models/configuration/platform_configs/platform_config.py): `PlatformConfig`, `HealthStatus`, `HealthState` and `ProblemDetails`, each with its validators and exceptions.
- [`backend/platform/tests/`](../../../backend/platform/tests/image/test_image.py): one test class per source file, mirroring `src/`, plus the image test that builds and starts the container.
- [`backend/platform/README.md`](../../../backend/platform/README.md): how to serve and build the service.

## 🧪 How to test it

```bash
uv run --package platform pytest backend/platform/tests -n 2
uv run pytest tests/conventions -n 2
uv run ruff check backend
uv run mypy backend/*/src
```

The first command includes the image test, which needs Docker and builds the image from the repository root.

## 🔗 Evidence

- [Platform tests](tests-evidences/pytest-backend-services-platform.txt): the service's tests, the image test included.
- [Repository tests](tests-evidences/pytest.txt): `tests/conventions/` passes with no change.
- [ruff check](tests-evidences/ruff-check.txt), [ruff format](tests-evidences/ruff-format.txt) and [mypy](tests-evidences/mypy.txt): lint, format and types.
- [Shared libraries](tests-evidences/pytest-backend-shared-context.txt): context tests; others in the same folder for [config](tests-evidences/pytest-backend-shared-config.txt), [logging](tests-evidences/pytest-backend-shared-logging.txt), [lifecycle](tests-evidences/pytest-backend-shared-lifecycle.txt), [outbox](tests-evidences/pytest-backend-shared-outbox.txt), [country rules](tests-evidences/pytest-backend-shared-country-rules.txt) and [models](tests-evidences/pytest-backend-models.txt).
- [Ticket references](tests-evidences/ticket-refs.txt) and [plan view](tests-evidences/plan-view.txt).

## 📝 Assumptions accepted

- The context middleware is the one of T0.09 (`erp_context`): the only one in the repository, and it implements REQ-T01-02 criterion 1.
- The package is named `erp_platform`, because `platform` would shadow the standard-library module. The uv package name stays `platform`.
- The health endpoint is `GET /v1/health` and answers `{"status": "ok"}`: the specifications name no path, so the most conservative choice.
- No budget is touched: `docs/specs/05-non-functional` sets no measure for a service skeleton.
- The roadmap's "factories" are the `AppFactory` of D406: the skeleton has no runnable, and AGENT.md requires factories only for runnables.
- K20, the `COPY` of `refusal_codes.yaml` into the image's `conf/catalogs/`: sound for this ticket, it changes only the Dockerfile and no lock, and the image test proves it.

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| [`problem_service.py:64`](../../../backend/platform/src/erp_platform/service/problems/problem_service.py#L64), [`problem_details.py`](../../../backend/models/src/erp_models/schema/problems/problem_details.py), [`test_problem_service.py`](../../../backend/platform/tests/service/problems/test_problem_service.py), [`test_problem_details.py`](../../../backend/models/tests/schema/problems/test_problem_details.py) | `ProblemDetails` is built from title and why only, so the catalogue's `action` and `reference` are dropped, while the refusals of `erp_context` return them. Add both to `ProblemDetails`, fill them from the entry and test them. AC3 is met, since the D122 code is in the body. |
| [`problem_handler.py:101`](../../../backend/platform/src/erp_platform/api/http/problem_handler.py#L101), [`test_problem_handler.py`](../../../backend/platform/tests/api/http/test_problem_handler.py) | Every status other than 404 and 405 (400, 401, 403, 409...) maps to `PLATFORM-INTERNAL-01` with its 4xx status, which mislabels a client error. No route raises one yet. Add a generic client-error code, or one per status, with the first route that needs it. |
| [`problem_handler.py:32`](../../../backend/platform/src/erp_platform/api/http/problem_handler.py#L32) | The note says no exception message reaches a log. Under uvicorn, Starlette re-raises after the 500 handler, so uvicorn's log holds the traceback with its message. The body is clean (AC4 holds). Fix the claim, or keep uvicorn from logging the message, with a test under real uvicorn. |
| [`app_builder.py:70`](../../../backend/platform/src/erp_platform/api/http/app_builder.py#L70), [`backend/shared/context/pyproject.toml`](../../../backend/shared/context/pyproject.toml) | The fallback path exists only in the source tree, and the image works through the extra Dockerfile `COPY`. Ship `refusal_codes.yaml` as package data of `erp_context`, or give it a config key. |
| [`problem_handler.py:34`](../../../backend/platform/src/erp_platform/api/http/problem_handler.py#L34) | The note says a `RefusalHandler` is registered. None is: middleware refusals answer directly, and a `RightsGuard` refusal would reach the 500 handler. Register it with the first guarded route, or correct the note. |
| [`platform_config.py`](../../../backend/models/src/erp_models/configuration/platform_configs/platform_config.py) (lines 22 and 30) | `public_paths` is described as served without a bearer token. It means served without a company. Reword. |
| [`test_app_builder.py`](../../../backend/platform/tests/api/http/test_app_builder.py) (lines 14 to 19) | Move the module-level constants into `TestAppBuilder` as `ClassVar`s, as `test_problem_handler.py` does. |
| [`test_image.py:46`](../../../backend/platform/tests/image/test_image.py#L46) | The class-scoped container fixture is an instance method, which triggers `PytestRemovedIn10Warning`. Make it a `@classmethod` fixture. |
| [`error_code_repository.py`](../../../backend/platform/src/erp_platform/storage/catalogs/error_code_repository.py), [`platform_config.py`](../../../backend/models/src/erp_models/configuration/platform_configs/platform_config.py), [`health_status.py`](../../../backend/models/src/erp_models/schema/health_status/health_status.py), [`problem_details.py`](../../../backend/models/src/erp_models/schema/problems/problem_details.py) | The import-group comments do not match the imports. Group them as standard library, third party (pydantic, `erp_*` libraries), then first party (`erp_platform`), as `app_builder.py` does. |
