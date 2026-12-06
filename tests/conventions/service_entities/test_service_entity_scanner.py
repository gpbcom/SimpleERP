from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict, FrozenSet, List, Tuple

import pytest

from tests.conventions.helpers import DOMAIN_AREAS
from tests.conventions.service_entities import service_entity_scanner as scanner_module
from tests.conventions.service_entities.service_entity_scanner import ServiceEntityScanner

SRC = "backend/sales/src/erp_sales"
DEVOPS = "backend/devops/src/erp_devops"


class TestServiceEntityScanner:
    MARKERS: ClassVar[Dict[str, Dict[str, str]]] = {
        "backend/sales": {
            "Dockerfile": "FROM scratch\n",
            "pyproject.toml": '[project]\nname = "sales"\n',
            "src/erp_sales/__init__.py": "",
        },
        "backend/models": {"pyproject.toml": '[project]\nname = "erp-models"\n', "src/erp_models/__init__.py": ""},
        "backend/shared/entities": {
            "pyproject.toml": '[project]\nname = "erp-entities"\n',
            "src/erp_entities/__init__.py": "",
        },
    }
    TWINS: ClassVar[List[Tuple[str, str, str]]] = [
        ("cost", "costs", "cost/ and costs/"),
        ("category", "categories", "categories/ and category/"),
        ("address", "addresses", "address/ and addresses/"),
        ("copy", "copy_read", "copy/ and copy_read/"),
        ("devops_agent_rights", "devops_agent_run", "devops_agent_rights/ and devops_agent_run/"),
        ("devops_agent_run", "devops_agent_run_step", "devops_agent_run/ and devops_agent_run_step/"),
    ]
    DISTINCT: ClassVar[List[Tuple[str, str]]] = [
        ("user_feature", "user_ticket"),
        ("customer", "order"),
        ("copy", "copier"),
        ("status", "state"),
    ]
    OUTSIDE: ClassVar[List[Tuple[str, str, str]]] = [
        (f"{SRC}/api/v1/budget.py", "\n\nclass BudgetServices: ...\n", f"{SRC}/api/v1/budget.py:3 BudgetServices"),
        (f"{SRC}/api/budget.py", "class BudgetService: ...\n", f"{SRC}/api/budget.py:1 BudgetService"),
        (
            f"{SRC}/storage/budgets/budget.py",
            "class BudgetRepository(BaseService): ...\n",
            f"{SRC}/storage/budgets/budget.py:1 BudgetRepository",
        ),
        (f"{SRC}/utils/audit.py", "import x\nclass Audit(AuditingService): ...\n", f"{SRC}/utils/audit.py:2 Audit"),
        (f"{SRC}/utils/dotted.py", "class Dotted(base.BaseService): ...\n", f"{SRC}/utils/dotted.py:1 Dotted"),
        (f"{SRC}/utils/generic.py", "class Generic(BaseService[Budget]): ...\n", f"{SRC}/utils/generic.py:1 Generic"),
        (f"{SRC}/utils/other.py", "class Other(CustomerService): ...\n", f"{SRC}/utils/other.py:1 Other"),
    ]

    @pytest.fixture
    def listed(self, monkeypatch: pytest.MonkeyPatch) -> Dict[str, str]:
        own: Dict[str, str] = {}
        monkeypatch.setattr(scanner_module, "NO_ENTITY_FOLDERS", own)
        return own

    def build(self, tmp_path: Path, files: Dict[str, str]) -> Path:
        for folder, markers in self.MARKERS.items():
            for name, text in markers.items():
                (tmp_path / folder / name).parent.mkdir(parents=True, exist_ok=True)
                (tmp_path / folder / name).write_text(text, encoding="utf-8")
        for name, text in files.items():
            (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
            (tmp_path / name).write_text(text, encoding="utf-8")
        return tmp_path

    def entity(self, layer: str, folder: str) -> Dict[str, str]:
        suffix = "Service" if layer == "service" else "Repository"
        name = "".join(word.title() for word in folder.split("_")) + suffix
        return {f"{SRC}/{layer}/{folder}/{folder}.py": f"class {name}: ...\n"}

    def entities(self, layer: str, folders: List[str]) -> Dict[str, str]:
        files: Dict[str, str] = {}
        for folder in folders:
            files.update(self.entity(layer, folder))
        return files

    @pytest.mark.parametrize("layer", ["service", "storage"])
    @pytest.mark.parametrize(("first", "second", "text"), TWINS)
    def test_two_folders_of_one_entity_are_reported(
        self, tmp_path: Path, layer: str, first: str, second: str, text: str
    ) -> None:
        root = self.build(tmp_path, self.entities(layer, [first, second]))
        assert ServiceEntityScanner(root).twin_entity_folders() == [f"{SRC}/{layer}: {text}"]

    @pytest.mark.parametrize(("first", "second"), DISTINCT)
    def test_two_folders_of_two_entities_pass(self, tmp_path: Path, first: str, second: str) -> None:
        root = self.build(tmp_path, self.entities("service", [first, second]))
        assert ServiceEntityScanner(root).twin_entity_folders() == []

    def test_the_same_name_in_two_layers_is_no_twin(self, tmp_path: Path) -> None:
        files = {**self.entities("service", ["cost"]), **self.entities("storage", ["cost"])}
        root = self.build(tmp_path, files)
        assert ServiceEntityScanner(root).twin_entity_folders() == []

    def test_twins_are_sorted(self, tmp_path: Path) -> None:
        files = {
            **self.entities("storage", ["cost", "costs"]),
            **self.entities("service", ["zed", "zeds", "ant", "ants"]),
        }
        found = ServiceEntityScanner(self.build(tmp_path, files)).twin_entity_folders()
        assert len(found) == 3
        assert found == sorted(found)

    def test_a_service_without_its_class_is_reported(self, tmp_path: Path) -> None:
        root = self.build(tmp_path, {f"{SRC}/service/budgets/budget.py": "class Budget: ...\n"})
        assert ServiceEntityScanner(root).entity_class_counts() == [f"{SRC}/service/budgets: 0 Service classes"]

    def test_a_folder_with_two_services_is_reported(self, tmp_path: Path) -> None:
        files = {
            f"{SRC}/service/budgets/budget.py": "class BudgetService: ...\n",
            f"{SRC}/service/budgets/budget_extra.py": "class BudgetExtraService: ...\n",
        }
        root = self.build(tmp_path, files)
        assert ServiceEntityScanner(root).entity_class_counts() == [f"{SRC}/service/budgets: 2 Service classes"]

    def test_a_repository_is_counted_at_any_depth(self, tmp_path: Path) -> None:
        files = {
            f"{SRC}/storage/budgets/repositories/budget.py": "class BudgetRepository: ...\n",
            f"{SRC}/storage/budgets/budget_extra.py": "class BudgetExtraRepository: ...\n",
        }
        root = self.build(tmp_path, files)
        assert ServiceEntityScanner(root).entity_class_counts() == [f"{SRC}/storage/budgets: 2 Repository classes"]

    def test_a_folder_with_one_service_passes(self, tmp_path: Path) -> None:
        files = {
            **self.entity("service", "budgets"),
            f"{SRC}/service/budgets/budget_line.py": "class BudgetLine: ...\n",
        }
        root = self.build(tmp_path, files)
        assert ServiceEntityScanner(root).entity_class_counts() == []

    def test_a_storage_folder_is_judged_on_repository_and_a_service_folder_on_service(self, tmp_path: Path) -> None:
        files = {
            f"{SRC}/service/budgets/budget.py": "class BudgetRepository: ...\n",
            f"{SRC}/storage/budgets/budget.py": "class BudgetService: ...\n",
        }
        root = self.build(tmp_path, files)
        assert ServiceEntityScanner(root).entity_class_counts() == [
            f"{SRC}/service/budgets: 0 Service classes",
            f"{SRC}/storage/budgets: 0 Repository classes",
        ]

    def test_classes_under_exceptions_are_not_counted(self, tmp_path: Path) -> None:
        files = {
            **self.entity("service", "budgets"),
            f"{SRC}/service/budgets/exceptions/budget_errors.py": "class SEBudgetService: ...\n",
        }
        root = self.build(tmp_path, files)
        assert ServiceEntityScanner(root).entity_class_counts() == []

    def test_a_nested_class_is_not_counted(self, tmp_path: Path) -> None:
        files = {f"{SRC}/service/budgets/budget.py": "class BudgetService:\n    class InnerService: ...\n"}
        root = self.build(tmp_path, files)
        assert ServiceEntityScanner(root).entity_class_counts() == []

    def test_the_exceptions_folder_is_no_entity_folder(self, tmp_path: Path) -> None:
        files = {
            **self.entity("service", "budgets"),
            f"{SRC}/service/exceptions/budget_errors.py": "class SEError: ...\n",
        }
        root = self.build(tmp_path, files)
        assert ServiceEntityScanner(root).entity_class_counts() == []

    def test_a_folder_about_no_entity_is_skipped_once_listed(self, tmp_path: Path, listed: Dict[str, str]) -> None:
        root = self.build(tmp_path, {f"{SRC}/service/factories/job_factory.py": "class JobFactory: ...\n"})
        assert ServiceEntityScanner(root).entity_class_counts() == [f"{SRC}/service/factories: 0 Service classes"]
        listed[f"{SRC}/service/factories"] = "Factories are about no entity."
        assert ServiceEntityScanner(root).entity_class_counts() == []

    def test_a_listed_folder_is_left_out_of_the_twin_check(self, tmp_path: Path, listed: Dict[str, str]) -> None:
        listed[f"{SRC}/service/costs"] = "Costs are about no entity."
        root = self.build(tmp_path, self.entities("service", ["cost", "costs"]))
        assert ServiceEntityScanner(root).twin_entity_folders() == []

    def areas(self, layer: str) -> Dict[str, FrozenSet[str]]:
        return {f"{SRC}/{layer}": frozenset({"github", "request", "agent", "spend", "copy"})}

    def test_a_domain_folder_beside_its_triage_twin_is_reported(self, tmp_path: Path) -> None:
        files = {
            f"{SRC}/service/request/request.py": "class RequestService: ...\n",
            f"{SRC}/service/request_triage/request_triage.py": "class RequestTriageService: ...\n",
        }
        scanner = ServiceEntityScanner(self.build(tmp_path, files), self.areas("service"))
        assert scanner.twin_entity_folders() == [f"{SRC}/service: request/ and request_triage/"]

    def test_a_folder_beside_a_file_of_the_same_entity_is_reported(self, tmp_path: Path) -> None:
        files = {
            f"{SRC}/service/github/user/ticket/ticket.py": "class TicketService: ...\n",
            f"{SRC}/service/github/user/ticket.py": "class TicketService: ...\n",
        }
        scanner = ServiceEntityScanner(self.build(tmp_path, files), self.areas("service"))
        assert scanner.twin_entity_folders() == [f"{SRC}/service/github/user: ticket.py and ticket/"]

    def test_the_decided_service_tree_passes(self, tmp_path: Path) -> None:
        files = {
            f"{SRC}/service/github/user/ticket/ticket.py": "class TicketService: ...\n",
            f"{SRC}/service/github/user/feature.py": "class FeatureService: ...\n",
            f"{SRC}/service/spend/budget.py": "class BudgetService: ...\n",
            f"{SRC}/service/spend/cost.py": "class CostService: ...\n",
            f"{SRC}/service/agent/devops_agent.py": "class DevopsAgentService: ...\n",
            f"{SRC}/service/agent/quality.py": "class QualityService: ...\n",
            f"{SRC}/service/health_data_guard/utils/guard.py": "class Guard: ...\n",
            f"{SRC}/service/health_data_guard/__init__.py": "",
            f"{SRC}/service/request/request.py": "class RequestService: ...\n",
        }
        areas = {f"{SRC}/service": frozenset({"github", "request", "agent", "spend", "health_data_guard"})}
        scanner = ServiceEntityScanner(self.build(tmp_path, files), areas)
        assert scanner.twin_entity_folders() == []
        assert scanner.entity_class_counts() == []

    def test_the_decided_storage_tree_passes(self, tmp_path: Path) -> None:
        files = {
            f"{SRC}/storage/copy/copy.py": "class CopyRepository: ...\n",
            f"{SRC}/storage/copy/company_source.py": "class CompanySourceRepository: ...\n",
        }
        scanner = ServiceEntityScanner(self.build(tmp_path, files), self.areas("storage"))
        assert scanner.twin_entity_folders() == []
        assert scanner.entity_class_counts() == []

    def test_a_domain_folder_holding_several_services_and_helpers_passes(self, tmp_path: Path) -> None:
        files = {
            f"{SRC}/service/agent/devops_agent.py": "class DevopsAgentService: ...\n",
            f"{SRC}/service/agent/quality.py": "class QualityService: ...\n",
            f"{SRC}/service/agent/kpi_calculator.py": "class KpiCalculator: ...\n",
            f"{SRC}/service/copy/masker.py": "class Masker: ...\n",
            f"{SRC}/service/copy/copy.py": "class CopyService: ...\n",
        }
        scanner = ServiceEntityScanner(self.build(tmp_path, files), self.areas("service"))
        assert scanner.entity_class_counts() == []

    def test_a_file_defining_two_services_inside_an_area_is_reported(self, tmp_path: Path) -> None:
        files = {
            f"{SRC}/service/agent/agents.py": "class AgentService: ...\nclass QualityService: ...\n",
            f"{SRC}/service/agent/exceptions/errors.py": "class AService: ...\nclass BService: ...\n",
        }
        scanner = ServiceEntityScanner(self.build(tmp_path, files), self.areas("service"))
        assert scanner.entity_class_counts() == [f"{SRC}/service/agent/agents.py: 2 Service classes"]

    def test_a_file_defining_two_repositories_inside_an_area_is_reported(self, tmp_path: Path) -> None:
        files = {f"{SRC}/storage/copy/copy.py": "class ARepository: ...\nclass BRepository: ...\n"}
        scanner = ServiceEntityScanner(self.build(tmp_path, files), self.areas("storage"))
        assert scanner.entity_class_counts() == [f"{SRC}/storage/copy/copy.py: 2 Repository classes"]

    def test_a_folder_outside_the_areas_keeps_the_d580_rules(self, tmp_path: Path) -> None:
        files = {
            f"{SRC}/service/budgets/budget.py": "class BudgetService: ...\n",
            f"{SRC}/service/budgets/extra.py": "class ExtraService: ...\n",
            f"{SRC}/service/cost/cost.py": "class CostService: ...\n",
            f"{SRC}/service/costs/costs.py": "class CostsService: ...\n",
        }
        scanner = ServiceEntityScanner(self.build(tmp_path, files), self.areas("storage"))
        assert scanner.twin_entity_folders() == [f"{SRC}/service: cost/ and costs/"]
        assert scanner.entity_class_counts() == [f"{SRC}/service/budgets: 2 Service classes"]

    def test_the_default_areas_are_the_domain_areas(self, tmp_path: Path) -> None:
        files = {
            f"{DEVOPS}/service/request/request.py": "class RequestService: ...\n",
            f"{DEVOPS}/service/request_triage/request_triage.py": "class RequestTriageService: ...\n",
            f"{DEVOPS}/service/agent/agents.py": "class AService: ...\nclass BService: ...\n",
            "backend/devops/Dockerfile": "FROM scratch\n",
            f"{DEVOPS}/__init__.py": "",
        }
        scanner = ServiceEntityScanner(self.build(tmp_path, files))
        assert "backend/devops/src/erp_devops/service" in DOMAIN_AREAS
        assert scanner.twin_entity_folders() == [f"{DEVOPS}/service: request/ and request_triage/"]
        assert scanner.entity_class_counts() == [f"{DEVOPS}/service/agent/agents.py: 2 Service classes"]

    def test_a_package_holding_only_an_init_file_is_reported(self, tmp_path: Path) -> None:
        files = {**self.entity("service", "budgets"), f"{SRC}/service/budgets/helpers/__init__.py": ""}
        root = self.build(tmp_path, files)
        assert ServiceEntityScanner(root).init_only_packages() == [f"{SRC}/service/budgets/helpers"]

    def test_a_pycache_folder_does_not_save_an_init_only_package(self, tmp_path: Path) -> None:
        files = {f"{SRC}/storage/budgets/__init__.py": "", f"{SRC}/storage/budgets/__pycache__/x.pyc": ""}
        root = self.build(tmp_path, files)
        assert ServiceEntityScanner(root).init_only_packages() == [f"{SRC}/storage/budgets"]

    def test_a_package_with_a_module_or_a_sub_folder_passes(self, tmp_path: Path) -> None:
        files = {
            **self.entity("service", "budgets"),
            f"{SRC}/service/budgets/__init__.py": "",
            f"{SRC}/storage/lines/__init__.py": "",
            f"{SRC}/storage/lines/repositories/line.py": "class LineRepository: ...\n",
        }
        root = self.build(tmp_path, files)
        assert ServiceEntityScanner(root).init_only_packages() == []

    @pytest.mark.parametrize(("path", "text", "expected"), OUTSIDE)
    def test_a_service_outside_the_service_layer_is_reported(
        self, tmp_path: Path, path: str, text: str, expected: str
    ) -> None:
        root = self.build(tmp_path, {path: text})
        assert ServiceEntityScanner(root).services_outside_service_layer() == [expected]

    def test_a_service_in_the_service_layer_is_not_reported(self, tmp_path: Path) -> None:
        files = {f"{SRC}/service/health/health.py": "class HealthService(BaseService): ...\n"}
        root = self.build(tmp_path, files)
        assert ServiceEntityScanner(root).services_outside_service_layer() == []

    def test_a_class_that_is_no_service_passes_outside_the_service_layer(self, tmp_path: Path) -> None:
        files = {f"{SRC}/api/budget.py": "class Budget(BaseModel): ...\nclass Serviceable: ...\n"}
        root = self.build(tmp_path, files)
        assert ServiceEntityScanner(root).services_outside_service_layer() == []

    def test_shared_libraries_and_models_are_not_judged(self, tmp_path: Path) -> None:
        files = {
            "backend/shared/entities/src/erp_entities/service/costs/x.py": "class Y: ...\n",
            "backend/shared/entities/src/erp_entities/service/cost/x.py": "class Y: ...\n",
            "backend/shared/entities/src/erp_entities/base/base_service.py": "class BaseService: ...\n",
            "backend/shared/entities/src/erp_entities/service/empty/__init__.py": "",
            "backend/models/src/erp_models/storage/thing/__init__.py": "",
            "backend/models/src/erp_models/api/thing.py": "class ThingService: ...\n",
        }
        scanner = ServiceEntityScanner(self.build(tmp_path, files))
        assert scanner.twin_entity_folders() == []
        assert scanner.entity_class_counts() == []
        assert scanner.init_only_packages() == []
        assert scanner.services_outside_service_layer() == []

    def test_a_tree_without_a_service_is_clean(self, tmp_path: Path) -> None:
        scanner = ServiceEntityScanner(tmp_path)
        assert scanner.twin_entity_folders() == []
        assert scanner.entity_class_counts() == []
        assert scanner.init_only_packages() == []
        assert scanner.services_outside_service_layer() == []

    def test_every_list_is_sorted(self, tmp_path: Path) -> None:
        files = {
            f"{SRC}/service/zeds/z.py": "class Other: ...\n",
            f"{SRC}/service/ants/a.py": "class Other: ...\n",
            f"{SRC}/storage/zeds/z.py": "class Other: ...\n",
            f"{SRC}/storage/zeds/helpers/__init__.py": "",
            f"{SRC}/storage/ants/helpers/__init__.py": "",
            f"{SRC}/api/z.py": "class ZService: ...\n",
            f"{SRC}/api/a.py": "class AService: ...\n",
        }
        scanner = ServiceEntityScanner(self.build(tmp_path, files))
        for found in (
            scanner.entity_class_counts(),
            scanner.init_only_packages(),
            scanner.services_outside_service_layer(),
        ):
            assert len(found) >= 2
            assert found == sorted(found)
