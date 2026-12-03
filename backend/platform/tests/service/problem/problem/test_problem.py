from __future__ import annotations

import logging
from pathlib import Path
from re import fullmatch
from typing import Dict

import pytest
from pydantic import JsonValue

from erp_models.errors.error_catalogs.error_catalog import ErrorCatalog
from erp_models.errors.error_code_entries.error_code_entry import ErrorCodeEntry
from erp_models.schema.problems.problem_details import ProblemDetails
from erp_platform.service.problem.exceptions import SEProblemError, SEProblemUnknownCodeError
from erp_platform.service.problem.problem import ProblemService
from erp_platform.storage.error_codes.exceptions import SEErrorCodeCatalogUnreadableError
from erp_platform.storage.problem.problem import ProblemRepository


class TestProblemService:
    CASES = [
        ("PLATFORM-ROUTE-01", 404),
        ("PLATFORM-METHOD-01", 405),
        ("PLATFORM-REQUEST-01", 422),
        ("PLATFORM-INTERNAL-01", 500),
    ]

    def real_path(self) -> Path:
        return Path(__file__).resolve().parents[4] / "conf" / "catalogs" / "error_codes.yaml"

    def test_the_constructor_reads_no_file(self, tmp_path: Path) -> None:
        service = ProblemService(tmp_path / "missing.yaml")

        assert service.catalog is None

    def test_the_default_repository_is_a_problem_repository(self) -> None:
        assert isinstance(ProblemService(self.real_path()).problems, ProblemRepository)

    def test_a_given_repository_is_kept(self) -> None:
        repository = ProblemRepository(self.real_path())

        assert ProblemService(self.real_path(), repository).problems is repository

    def test_a_given_logger_is_kept(self) -> None:
        logger = logging.getLogger("tests.problem_service")

        assert ProblemService(self.real_path(), logger=logger).logger is logger

    @pytest.mark.parametrize(("code", "status"), CASES)
    async def test_a_code_gives_a_problem_with_its_keys_and_status(self, code: str, status: int) -> None:
        entry = ErrorCatalog.load(self.real_path()).resolve(code)

        problem = await ProblemService(self.real_path()).problem(code, status)

        assert isinstance(problem, ProblemDetails)
        assert problem.title == entry.title
        assert problem.detail == entry.why
        assert problem.code == code
        assert problem.status == status

    async def test_an_unknown_code_is_refused(self) -> None:
        with pytest.raises(SEProblemUnknownCodeError):
            await ProblemService(self.real_path()).problem("PLATFORM-NOPE-99", 500)

    async def test_an_unknown_code_error_is_a_problem_error(self) -> None:
        with pytest.raises(SEProblemError):
            await ProblemService(self.real_path()).problem("PLATFORM-NOPE-99", 500)

    async def test_an_unknown_code_writes_an_error_log_line(self, caplog: pytest.LogCaptureFixture) -> None:
        service = ProblemService(self.real_path())

        with caplog.at_level(logging.DEBUG), pytest.raises(SEProblemUnknownCodeError):
            await service.problem("PLATFORM-NOPE-99", 500)

        assert [record for record in caplog.records if record.levelno == logging.ERROR]

    async def test_the_first_problem_on_a_missing_file_raises(self, tmp_path: Path) -> None:
        service = ProblemService(tmp_path / "missing.yaml")

        with pytest.raises(SEErrorCodeCatalogUnreadableError):
            await service.problem("PLATFORM-ROUTE-01", 404)

    async def test_the_catalogue_is_read_once_and_kept(self) -> None:
        service = ProblemService(self.real_path())

        await service.problem("PLATFORM-ROUTE-01", 404)
        first = service.catalog
        await service.problem("PLATFORM-METHOD-01", 405)

        assert isinstance(first, ErrorCatalog)
        assert service.catalog is first

    @pytest.mark.parametrize(("code", "status"), CASES)
    async def test_the_serialised_body_holds_only_keys_the_code_and_the_status(self, code: str, status: int) -> None:
        problem = await ProblemService(self.real_path()).problem(code, status)
        body: Dict[str, JsonValue] = problem.model_dump(mode="json")

        assert set(body) == {"title", "detail", "code", "status"}
        assert body["code"] == code
        assert body["status"] == status
        for member in ("title", "detail"):
            value = body[member]
            assert isinstance(value, str)
            assert fullmatch(ErrorCodeEntry.MESSAGE_KEY_PATTERN, value) is not None
