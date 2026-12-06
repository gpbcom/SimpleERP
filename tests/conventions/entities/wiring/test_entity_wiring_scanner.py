from __future__ import annotations

from pathlib import Path
from typing import Callable, ClassVar, Dict, List, Optional

import pytest

from tests.conventions.entities.wiring.entity_wiring_scanner import EntityWiringScanner


class TestEntityWiringScanner:
    RULES: ClassVar[List[str]] = [
        "constructors_without_logger",
        "repositories_not_injected",
        "notes_missing_operations",
        "missing_unsupported_tests",
    ]
    SERVICE_FILE: ClassVar[str] = "backend/sales/src/erp_sales/service/customer/customer.py"
    REPOSITORY_FILE: ClassVar[str] = "backend/sales/src/erp_sales/storage/customer/customer.py"
    BASE_FILE: ClassVar[str] = "backend/shared/entities/src/erp_entities/service/base_service.py"
    BASE_REPOSITORY_FILE: ClassVar[str] = "backend/shared/entities/src/erp_entities/storage/base_repository.py"
    SERVICE_TESTS: ClassVar[str] = "backend/sales/tests/service/customer/test_unsupported_operations.py"
    REPOSITORY_TESTS: ClassVar[str] = "backend/sales/tests/storage/customer/test_unsupported_operations.py"
    REPOSITORY_PARAM: ClassVar[str] = "customer_repository: Optional[CustomerRepository] = None"
    LOGGER_PARAM: ClassVar[str] = "logger: Optional[Logger] = None"
    GOOD_FALLBACK: ClassVar[str] = (
        "self.customer_repository = customer_repository if customer_repository else CustomerRepository(logger=logger)"
    )
    GOOD_TEST: ClassVar[str] = (
        "import pytest\n\nfrom erp_models.exceptions import SEOperationNotSupportedError\n\n\n"
        "class TestUnsupportedOperations:\n"
        '    @pytest.mark.parametrize("name", ["delete"])\n'
        "    def test_the_operation_is_refused(self, name: str) -> None:\n"
        "        with pytest.raises(SEOperationNotSupportedError):\n"
        "            raise SEOperationNotSupportedError(name)\n"
    )
    BASE_WITH_INIT: ClassVar[str] = "class {name}:\n    def __init__(self) -> None: ...\n"

    def write(self, root: Path, files: Dict[str, Optional[str]]) -> Path:
        for name, text in files.items():
            if text is None:
                continue
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            (root / name).write_text(text, encoding="utf-8")
        return root

    def service_text(
        self,
        params: str = f"{REPOSITORY_PARAM}, {LOGGER_PARAM}",
        body: str = GOOD_FALLBACK,
        unsupported: str = "``delete``",
        commands: str = "``archive``",
        init: bool = True,
        extra: str = "    def archive(self) -> None: ...\n",
        notes: bool = True,
        delete: str = '    def delete(self) -> None:\n        raise self._unsupported("delete")\n',
    ) -> str:
        docstring = '    """A customer service."""\n\n'
        if notes:
            docstring = (
                '    """A customer service.\n\n    Notes:\n'
                f"        - Unsupported: {unsupported}.\n        - Commands: {commands}.\n"
                '    """\n\n'
            )
        constructor = f"    def __init__(self, {params}) -> None:\n        {body}\n\n" if init else ""
        return (
            "class CustomerService(BaseService[str]):\n"
            + docstring
            + constructor
            + "    def create(self) -> None: ...\n"
            + "    def get(self) -> None: ...\n"
            + "    def update(self) -> None: ...\n"
            + delete
            + "    def list(self) -> None: ...\n"
            + extra
        )

    def repository_text(self, params: str = LOGGER_PARAM, unsupported: str = "``update``", init: bool = True) -> str:
        constructor = f"    def __init__(self, {params}) -> None:\n        self.logger = logger\n\n" if init else ""
        return (
            "class CustomerRepository(BaseRepository[str]):\n"
            f'    """A customer repository.\n\n    Notes:\n        - Unsupported: {unsupported}.\n    """\n\n'
            + constructor
            + "    def create(self) -> None: ...\n"
            + "    def read(self) -> None: ...\n"
            + '    def update(self) -> None:\n        raise self._unsupported("update")\n'
            + "    def delete(self) -> None: ...\n"
            + "    def list(self) -> None: ...\n"
        )

    def files(self, changes: Optional[Dict[str, Optional[str]]] = None) -> Dict[str, Optional[str]]:
        files: Dict[str, Optional[str]] = {
            "backend/sales/Dockerfile": "FROM scratch\n",
            "backend/sales/pyproject.toml": '[project]\nname = "sales"\n',
            "backend/shared/entities/pyproject.toml": '[project]\nname = "erp-entities"\n',
            self.SERVICE_FILE: self.service_text(),
            self.REPOSITORY_FILE: self.repository_text(),
            self.BASE_FILE: "class BaseService:\n    pass\n",
            self.BASE_REPOSITORY_FILE: "class BaseRepository:\n    pass\n",
            self.SERVICE_TESTS: self.GOOD_TEST,
            self.REPOSITORY_TESTS: self.GOOD_TEST.replace('"delete"', '"update"'),
        }
        files.update(changes or {})
        return files

    def broken(self) -> Dict[str, Dict[str, Optional[str]]]:
        service_params = f"{self.REPOSITORY_PARAM}, {self.LOGGER_PARAM}"
        return {
            "service-without-init": {self.SERVICE_FILE: self.service_text(init=False)},
            "service-logger-not-last": {
                self.SERVICE_FILE: self.service_text(params=f"{self.LOGGER_PARAM}, {self.REPOSITORY_PARAM}")
            },
            "service-logger-without-default": {
                self.SERVICE_FILE: self.service_text(params=f"{self.REPOSITORY_PARAM}, logger: Optional[Logger]")
            },
            "service-logger-wrong-annotation": {
                self.SERVICE_FILE: self.service_text(params=f"{self.REPOSITORY_PARAM}, logger: Optional[str] = None")
            },
            "repository-without-init": {self.REPOSITORY_FILE: self.repository_text(init=False)},
            "repository-logger-not-last": {
                self.REPOSITORY_FILE: self.repository_text(params=f"{self.LOGGER_PARAM}, size: int = 1")
            },
            "base-service-with-init": {self.BASE_FILE: self.BASE_WITH_INIT.format(name="BaseService")},
            "base-repository-with-init": {self.BASE_REPOSITORY_FILE: self.BASE_WITH_INIT.format(name="BaseRepository")},
            "repository-not-injectable": {
                self.SERVICE_FILE: self.service_text(
                    params=self.LOGGER_PARAM, body="self.customer_repository = CustomerRepository()"
                )
            },
            "repository-built-outside-the-fallback": {
                self.SERVICE_FILE: self.service_text(
                    extra="    def archive(self) -> None:\n        CustomerRepository()\n"
                )
            },
            "repository-parameter-not-optional": {
                self.SERVICE_FILE: self.service_text(
                    params=f"customer_repository: CustomerRepository = None, {self.LOGGER_PARAM}"
                )
            },
            "attribute-named-repository": {
                self.SERVICE_FILE: self.service_text(
                    params=service_params,
                    body=self.GOOD_FALLBACK.replace("self.customer_repository", "self.repository"),
                )
            },
            "notes-without-the-unsupported-operation": {self.SERVICE_FILE: self.service_text(unsupported="")},
            "notes-without-the-command": {self.SERVICE_FILE: self.service_text(commands="")},
            "notes-with-plain-names": {self.SERVICE_FILE: self.service_text(unsupported="delete", commands="archive")},
            "no-notes-section": {self.SERVICE_FILE: self.service_text(notes=False)},
            "repository-notes-without-the-operation": {self.REPOSITORY_FILE: self.repository_text(unsupported="")},
            "service-tests-absent": {self.SERVICE_TESTS: None},
            "repository-tests-absent": {self.REPOSITORY_TESTS: None},
            "tests-without-parametrize": {
                self.SERVICE_TESTS: self.GOOD_TEST.replace("pytest.mark.parametrize", "pytest.mark.skipif")
            },
            "tests-without-the-exception": {
                self.SERVICE_TESTS: self.GOOD_TEST.replace("SEOperationNotSupportedError", "ValueError")
            },
            "tests-in-the-wrong-folder": {
                self.SERVICE_TESTS: None,
                "backend/sales/tests/storage/other/test_unsupported_operations.py": self.GOOD_TEST,
            },
        }

    def scan(self, root: Path, rule: str) -> List[str]:
        method: Callable[[], List[str]] = getattr(EntityWiringScanner(root), rule)
        return method()

    def test_the_conforming_service_passes_all_four_rules(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, self.files())
        assert {rule: self.scan(root, rule) for rule in self.RULES} == {rule: [] for rule in self.RULES}

    def test_the_constants_name_the_operations_and_the_conventions(self) -> None:
        assert EntityWiringScanner.SERVICE_OPERATIONS == ("create", "get", "update", "delete", "list")
        assert EntityWiringScanner.REPOSITORY_OPERATIONS == ("create", "read", "update", "delete", "list")
        assert EntityWiringScanner.LOGGER_PARAMETER == "logger"
        assert EntityWiringScanner.LOGGER_ANNOTATION == "Optional[Logger]"
        assert EntityWiringScanner.FORBIDDEN_ATTRIBUTE == "repository"
        assert EntityWiringScanner.REPOSITORY_SUFFIX == "Repository"
        assert EntityWiringScanner.UNSUPPORTED_TESTS == "test_unsupported_operations.py"

    @pytest.mark.parametrize(
        ("rule", "case", "path"),
        [
            ("constructors_without_logger", "service-without-init", SERVICE_FILE),
            ("constructors_without_logger", "service-logger-not-last", SERVICE_FILE),
            ("constructors_without_logger", "service-logger-without-default", SERVICE_FILE),
            ("constructors_without_logger", "service-logger-wrong-annotation", SERVICE_FILE),
            ("constructors_without_logger", "repository-without-init", REPOSITORY_FILE),
            ("constructors_without_logger", "repository-logger-not-last", REPOSITORY_FILE),
            ("constructors_without_logger", "base-service-with-init", BASE_FILE),
            ("constructors_without_logger", "base-repository-with-init", BASE_REPOSITORY_FILE),
            ("repositories_not_injected", "repository-not-injectable", SERVICE_FILE),
            ("repositories_not_injected", "repository-built-outside-the-fallback", SERVICE_FILE),
            ("repositories_not_injected", "repository-parameter-not-optional", SERVICE_FILE),
            ("repositories_not_injected", "attribute-named-repository", SERVICE_FILE),
            ("notes_missing_operations", "notes-without-the-unsupported-operation", SERVICE_FILE),
            ("notes_missing_operations", "notes-without-the-command", SERVICE_FILE),
            ("notes_missing_operations", "notes-with-plain-names", SERVICE_FILE),
            ("notes_missing_operations", "no-notes-section", SERVICE_FILE),
            ("notes_missing_operations", "repository-notes-without-the-operation", REPOSITORY_FILE),
            ("missing_unsupported_tests", "service-tests-absent", SERVICE_FILE),
            ("missing_unsupported_tests", "repository-tests-absent", REPOSITORY_FILE),
            ("missing_unsupported_tests", "tests-without-parametrize", SERVICE_FILE),
            ("missing_unsupported_tests", "tests-without-the-exception", SERVICE_FILE),
            ("missing_unsupported_tests", "tests-in-the-wrong-folder", SERVICE_FILE),
        ],
    )
    def test_each_breach_fails_its_rule_with_the_path_of_the_file(
        self, tmp_path: Path, rule: str, case: str, path: str
    ) -> None:
        root = self.write(tmp_path, self.files(self.broken()[case]))
        offenders = self.scan(root, rule)
        assert len(offenders) == 1
        assert offenders[0].startswith(f"{path}:")

    def test_the_offenders_are_sorted(self, tmp_path: Path) -> None:
        changes = {**self.broken()["service-without-init"], **self.broken()["repository-without-init"]}
        offenders = self.scan(self.write(tmp_path, self.files(changes)), "constructors_without_logger")
        assert len(offenders) == 2
        assert offenders == sorted(offenders)

    def test_other_parameters_before_the_logger_are_accepted(self, tmp_path: Path) -> None:
        params = f"name: str, {self.REPOSITORY_PARAM}, {self.LOGGER_PARAM}"
        root = self.write(tmp_path, self.files({self.SERVICE_FILE: self.service_text(params=params)}))
        assert self.scan(root, "constructors_without_logger") == []

    def test_a_class_that_supports_all_five_operations_needs_no_unsupported_tests(self, tmp_path: Path) -> None:
        service = self.service_text(unsupported="", commands="", extra="", delete="    def delete(self) -> None: ...\n")
        root = self.write(tmp_path, self.files({self.SERVICE_FILE: service, self.SERVICE_TESTS: None}))
        assert self.scan(root, "missing_unsupported_tests") == []

    def test_an_unsupported_tests_file_in_a_sub_folder_is_accepted(self, tmp_path: Path) -> None:
        changes = {
            self.SERVICE_TESTS: None,
            "backend/sales/tests/service/customer/refused/test_unsupported_operations.py": self.GOOD_TEST,
        }
        root = self.write(tmp_path, self.files(changes))
        assert self.scan(root, "missing_unsupported_tests") == []

    def test_the_tests_of_a_domain_tree_entity_are_found_below_its_domain_folder(self, tmp_path: Path) -> None:
        changes = {
            self.REPOSITORY_FILE: None,
            "backend/sales/src/erp_sales/storage/github/user/ticket/ticket.py": self.repository_text().replace(
                "CustomerRepository", "UserTicketRepository"
            ),
            self.REPOSITORY_TESTS: None,
            "backend/sales/tests/storage/github/user/ticket/ticket/unsupported/test_operations.py": self.GOOD_TEST,
        }
        root = self.write(tmp_path, self.files(changes))
        assert self.scan(root, "missing_unsupported_tests") == []

    def test_a_domain_tree_entity_without_its_refusal_tests_is_reported(self, tmp_path: Path) -> None:
        changes = {
            self.REPOSITORY_FILE: None,
            "backend/sales/src/erp_sales/storage/github/user/ticket/ticket.py": self.repository_text().replace(
                "CustomerRepository", "UserTicketRepository"
            ),
            self.REPOSITORY_TESTS: None,
        }
        root = self.write(tmp_path, self.files(changes))
        offenders = self.scan(root, "missing_unsupported_tests")
        assert len(offenders) == 1
        assert offenders[0].startswith("backend/sales/src/erp_sales/storage/github/user/ticket/ticket.py")

    def test_a_tree_without_services_has_no_offender(self, tmp_path: Path) -> None:
        assert {rule: self.scan(tmp_path, rule) for rule in self.RULES} == {rule: [] for rule in self.RULES}
