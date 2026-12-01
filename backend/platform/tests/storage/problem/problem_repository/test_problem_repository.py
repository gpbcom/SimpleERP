from __future__ import annotations

import inspect
import logging
from logging import Logger
from pathlib import Path
from typing import Optional

import pytest

from erp_models.errors.catalogs.error_catalog import ErrorCatalog
from erp_platform.storage.problem.exceptions import SEErrorCodeCatalogUnreadableError, SEErrorCodeStorageError
from erp_platform.storage.problem.problem_repository import ProblemRepository


class TestProblemRepository:
    CODES = ["PLATFORM-ROUTE-01", "PLATFORM-METHOD-01", "PLATFORM-REQUEST-01", "PLATFORM-INTERNAL-01"]

    def real_path(self) -> Path:
        return Path(__file__).resolve().parents[4] / "conf" / "catalogs" / "error_codes.yaml"

    def test_read_is_a_coroutine_function(self) -> None:
        assert inspect.iscoroutinefunction(ProblemRepository.read)

    def test_the_path_is_kept(self, tmp_path: Path) -> None:
        assert ProblemRepository(tmp_path / "x.yaml").path == tmp_path / "x.yaml"

    def test_the_last_constructor_parameter_is_the_optional_logger(self) -> None:
        parameter = list(inspect.signature(ProblemRepository.__init__).parameters.values())[-1]

        assert parameter.name == "logger"
        assert parameter.default is None
        assert inspect.get_annotations(ProblemRepository.__init__, eval_str=True)["logger"] == Optional[Logger]

    def test_a_given_logger_is_kept(self, tmp_path: Path) -> None:
        logger = logging.getLogger("tests.problem_repository")

        assert ProblemRepository(tmp_path / "x.yaml", logger).logger is logger

    async def test_the_real_catalogue_loads_as_the_error_catalogue_model(self) -> None:
        catalog = await ProblemRepository(self.real_path()).read(None)

        assert isinstance(catalog, ErrorCatalog)

    async def test_the_real_catalogue_holds_the_four_platform_codes_at_least(self) -> None:
        catalog = await ProblemRepository(self.real_path()).read(None)

        assert catalog is not None
        assert set(self.CODES) <= set(catalog.codes)

    @pytest.mark.parametrize("code", CODES)
    async def test_each_platform_code_has_its_keys_and_reference(self, code: str) -> None:
        catalog = await ProblemRepository(self.real_path()).read(None)

        assert catalog is not None
        entry = catalog.resolve(code)
        assert entry.title
        assert entry.why
        assert entry.action
        assert entry.reference

    async def test_a_missing_file_is_refused(self, tmp_path: Path) -> None:
        with pytest.raises(SEErrorCodeCatalogUnreadableError):
            await ProblemRepository(tmp_path / "missing.yaml").read(None)

    @pytest.mark.parametrize(
        "content",
        ["codes: [unclosed", "- just\n- a list\n", "", "codes: {}\n", "codes:\n  not a code:\n    title: x\n"],
    )
    async def test_an_unreadable_file_is_refused(self, tmp_path: Path, content: str) -> None:
        path = tmp_path / "error_codes.yaml"
        path.write_text(content, encoding="utf-8")

        with pytest.raises(SEErrorCodeCatalogUnreadableError):
            await ProblemRepository(path).read(None)

    async def test_the_unreadable_error_is_a_storage_error(self, tmp_path: Path) -> None:
        with pytest.raises(SEErrorCodeStorageError):
            await ProblemRepository(tmp_path / "missing.yaml").read(None)

    async def test_the_unreadable_error_keeps_its_cause(self, tmp_path: Path) -> None:
        with pytest.raises(SEErrorCodeCatalogUnreadableError) as raised:
            await ProblemRepository(tmp_path / "missing.yaml").read(None)

        assert raised.value.__cause__ is not None

    async def test_a_refusal_writes_an_error_log_line(self, tmp_path: Path, caplog: pytest.LogCaptureFixture) -> None:
        with caplog.at_level(logging.DEBUG), pytest.raises(SEErrorCodeCatalogUnreadableError):
            await ProblemRepository(tmp_path / "missing.yaml").read(None)

        assert [record for record in caplog.records if record.levelno == logging.ERROR]

    async def test_a_given_logger_receives_the_error_line(
        self, tmp_path: Path, caplog: pytest.LogCaptureFixture
    ) -> None:
        logger = logging.getLogger("tests.problem_repository")

        with caplog.at_level(logging.DEBUG), pytest.raises(SEErrorCodeCatalogUnreadableError):
            await ProblemRepository(tmp_path / "missing.yaml", logger).read(None)

        assert any(record.name == "tests.problem_repository" for record in caplog.records)
