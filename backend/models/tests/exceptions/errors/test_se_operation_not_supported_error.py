from __future__ import annotations

import re
from pathlib import Path

import pytest

import erp_models.exceptions as exceptions
from erp_models.errors.error_catalogs.error_catalog import ErrorCatalog
from erp_models.exceptions import SEError
from erp_models.exceptions.errors import SEOperationNotSupportedError


class TestSEOperationNotSupportedError:
    PATH = Path(__file__).resolve().parents[3] / "conf" / "catalogs" / "error_codes.yaml"

    def test_it_is_a_layer_error(self) -> None:
        assert issubclass(SEOperationNotSupportedError, SEError)

    def test_the_code_is_the_one_of_the_standard(self) -> None:
        assert SEOperationNotSupportedError.CODE == "OPERATION-NOT-SUPPORTED-01"

    def test_the_code_matches_the_pattern_of_a_code(self) -> None:
        assert re.fullmatch(ErrorCatalog.CODE_PATTERN, SEOperationNotSupportedError.CODE) is not None

    def test_the_message_is_kept(self) -> None:
        assert str(SEOperationNotSupportedError("Not supported.")) == "Not supported."

    def test_it_is_caught_as_a_layer_error(self) -> None:
        with pytest.raises(SEError):
            raise SEOperationNotSupportedError("Not supported.")

    def test_it_is_exported_by_the_package(self) -> None:
        assert "SEOperationNotSupportedError" in exceptions.__all__

    def test_the_catalogue_resolves_its_code(self) -> None:
        entry = ErrorCatalog.load(self.PATH).resolve(SEOperationNotSupportedError.CODE)
        assert entry.reference == SEOperationNotSupportedError.CODE
