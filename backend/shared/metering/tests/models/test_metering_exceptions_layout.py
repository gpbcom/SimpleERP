from __future__ import annotations

import ast
import importlib
from pathlib import Path

import pytest

from erp_models.exceptions import SEError, SEInvalidModelException

PACKAGES = [
    "erp_metering.models.calls.exceptions",
    "erp_metering.models.events.exceptions",
    "erp_metering.models.metering.exceptions",
]

FILES = [
    ("erp_metering.models.calls.exceptions", "budget_check_exceptions"),
    ("erp_metering.models.calls.exceptions", "paid_call_exceptions"),
    ("erp_metering.models.calls.exceptions", "reservation_exceptions"),
    ("erp_metering.models.calls.exceptions", "settlement_exceptions"),
    ("erp_metering.models.events.exceptions", "usage_event_exceptions"),
    ("erp_metering.models.metering.exceptions", "metering_errors"),
]

CLASSES = [
    (
        "erp_metering.models.calls.exceptions",
        "budget_check_exceptions",
        "SEInvalidBudgetCheckException",
        SEInvalidModelException,
    ),
    (
        "erp_metering.models.calls.exceptions",
        "budget_check_exceptions",
        "SEBudgetCheckInvalidWithinBudget",
        SEInvalidModelException,
    ),
    (
        "erp_metering.models.calls.exceptions",
        "paid_call_exceptions",
        "SEInvalidPaidCallException",
        SEInvalidModelException,
    ),
    (
        "erp_metering.models.calls.exceptions",
        "paid_call_exceptions",
        "SEPaidCallInvalidCompanyId",
        SEInvalidModelException,
    ),
    (
        "erp_metering.models.calls.exceptions",
        "paid_call_exceptions",
        "SEPaidCallInvalidConnector",
        SEInvalidModelException,
    ),
    (
        "erp_metering.models.calls.exceptions",
        "paid_call_exceptions",
        "SEPaidCallInvalidEstimatedCost",
        SEInvalidModelException,
    ),
    (
        "erp_metering.models.calls.exceptions",
        "paid_call_exceptions",
        "SEPaidCallInvalidFeature",
        SEInvalidModelException,
    ),
    (
        "erp_metering.models.calls.exceptions",
        "paid_call_exceptions",
        "SEPaidCallInvalidLegalDuty",
        SEInvalidModelException,
    ),
    (
        "erp_metering.models.calls.exceptions",
        "paid_call_exceptions",
        "SEPaidCallInvalidModule",
        SEInvalidModelException,
    ),
    (
        "erp_metering.models.calls.exceptions",
        "paid_call_exceptions",
        "SEPaidCallInvalidUserId",
        SEInvalidModelException,
    ),
    (
        "erp_metering.models.calls.exceptions",
        "reservation_exceptions",
        "SEInvalidReservationException",
        SEInvalidModelException,
    ),
    (
        "erp_metering.models.calls.exceptions",
        "reservation_exceptions",
        "SEReservationInvalidReservationId",
        SEInvalidModelException,
    ),
    (
        "erp_metering.models.calls.exceptions",
        "settlement_exceptions",
        "SEInvalidSettlementException",
        SEInvalidModelException,
    ),
    (
        "erp_metering.models.calls.exceptions",
        "settlement_exceptions",
        "SESettlementInvalidActualCost",
        SEInvalidModelException,
    ),
    (
        "erp_metering.models.calls.exceptions",
        "settlement_exceptions",
        "SESettlementInvalidReservationId",
        SEInvalidModelException,
    ),
    (
        "erp_metering.models.events.exceptions",
        "usage_event_exceptions",
        "SEInvalidUsageEventException",
        SEInvalidModelException,
    ),
    (
        "erp_metering.models.events.exceptions",
        "usage_event_exceptions",
        "SEUsageEventInvalidActualCost",
        SEInvalidModelException,
    ),
    (
        "erp_metering.models.events.exceptions",
        "usage_event_exceptions",
        "SEUsageEventInvalidCall",
        SEInvalidModelException,
    ),
    (
        "erp_metering.models.events.exceptions",
        "usage_event_exceptions",
        "SEUsageEventInvalidOverBudget",
        SEInvalidModelException,
    ),
    (
        "erp_metering.models.events.exceptions",
        "usage_event_exceptions",
        "SEUsageEventInvalidReservationId",
        SEInvalidModelException,
    ),
    (
        "erp_metering.models.events.exceptions",
        "usage_event_exceptions",
        "SEUsageEventInvalidSettledAt",
        SEInvalidModelException,
    ),
    ("erp_metering.models.metering.exceptions", "metering_errors", "SEMeteringError", SEError),
    ("erp_metering.models.metering.exceptions", "metering_errors", "SEMeteringBudgetExhaustedError", SEError),
    ("erp_metering.models.metering.exceptions", "metering_errors", "SEMeteringReservationRefusedError", SEError),
    ("erp_metering.models.metering.exceptions", "metering_errors", "SEMeteringServerUnavailableError", SEError),
    ("erp_metering.models.metering.exceptions", "metering_errors", "SEMeteringUsageEventNotWrittenError", SEError),
]


class TestMeteringExceptionsLayout:
    @pytest.mark.parametrize(("package", "module", "name", "root"), CLASSES)
    def test_each_exception_is_importable_from_its_package_and_defined_in_its_grouped_module(
        self, package: str, module: str, name: str, root: type
    ) -> None:
        exception = getattr(importlib.import_module(package), name)

        assert exception.__module__ == f"{package}.{module}"

    @pytest.mark.parametrize(("package", "module", "name", "root"), CLASSES)
    def test_each_exception_keeps_its_root_base(self, package: str, module: str, name: str, root: type) -> None:
        exception = getattr(importlib.import_module(package), name)

        assert issubclass(exception, root)

    @pytest.mark.parametrize("package", PACKAGES)
    def test_the_package_exports_its_exceptions_through_a_sorted_all(self, package: str) -> None:
        expected = {name for pkg, _, name, _ in CLASSES if pkg == package}

        exported = importlib.import_module(package).__all__

        assert exported == sorted(exported)
        assert set(exported) == expected

    @pytest.mark.parametrize("package", PACKAGES)
    def test_the_exceptions_folder_holds_only_its_grouped_files(self, package: str) -> None:
        folder = Path(str(importlib.import_module(package).__file__)).parent
        modules = {module for pkg, module, _, _ in CLASSES if pkg == package}

        entries = {entry.name for entry in folder.iterdir() if entry.name != "__pycache__"}

        assert entries == {"__init__.py", *(f"{module}.py" for module in modules)}

    @pytest.mark.parametrize(("package", "module"), FILES)
    def test_a_grouped_file_declares_its_base_first_and_each_class_after_its_base(
        self, package: str, module: str
    ) -> None:
        names = [name for pkg, mod, name, _ in CLASSES if pkg == package and mod == module]
        folder = Path(str(importlib.import_module(package).__file__)).parent
        tree = ast.parse((folder / f"{module}.py").read_text(encoding="utf-8"))
        classes = [node for node in tree.body if isinstance(node, ast.ClassDef)]
        declared = [node.name for node in classes]

        assert declared == names
        for node in classes:
            bases = [base.id for base in node.bases if isinstance(base, ast.Name) and base.id in declared]
            assert all(declared.index(base) < declared.index(node.name) for base in bases)
