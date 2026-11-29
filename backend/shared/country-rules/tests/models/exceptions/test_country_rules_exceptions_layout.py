from __future__ import annotations

import ast
import importlib
from pathlib import Path

import pytest

from erp_models.exceptions import SEError, SEInvalidModelException

PACKAGES = [
    "erp_country_rules.models.exceptions",
]

FILES = [
    ("erp_country_rules.models.exceptions", "country_rules_config_exceptions"),
    ("erp_country_rules.models.exceptions", "country_rules_errors"),
    ("erp_country_rules.models.exceptions", "country_pack_exceptions"),
    ("erp_country_rules.models.exceptions", "country_rule_exceptions"),
    ("erp_country_rules.models.exceptions", "rule_version_exceptions"),
]

CLASSES = [
    (
        "erp_country_rules.models.exceptions",
        "country_rules_config_exceptions",
        "SEInvalidCountryRulesConfigException",
        SEInvalidModelException,
    ),
    (
        "erp_country_rules.models.exceptions",
        "country_rules_config_exceptions",
        "SECountryRulesConfigInvalidPacksDir",
        SEInvalidModelException,
    ),
    ("erp_country_rules.models.exceptions", "country_rules_errors", "SECountryRulesError", SEError),
    ("erp_country_rules.models.exceptions", "country_rules_errors", "SECountryPackNotFoundError", SEError),
    ("erp_country_rules.models.exceptions", "country_rules_errors", "SECountryRuleNotFoundError", SEError),
    ("erp_country_rules.models.exceptions", "country_rules_errors", "SECountryRuleNotInForceError", SEError),
    (
        "erp_country_rules.models.exceptions",
        "country_pack_exceptions",
        "SEInvalidCountryPackException",
        SEInvalidModelException,
    ),
    (
        "erp_country_rules.models.exceptions",
        "country_pack_exceptions",
        "SECountryPackInvalidCountry",
        SEInvalidModelException,
    ),
    (
        "erp_country_rules.models.exceptions",
        "country_pack_exceptions",
        "SECountryPackInvalidRules",
        SEInvalidModelException,
    ),
    (
        "erp_country_rules.models.exceptions",
        "country_pack_exceptions",
        "SECountryPackInvalidVersion",
        SEInvalidModelException,
    ),
    (
        "erp_country_rules.models.exceptions",
        "country_pack_exceptions",
        "SECountryPackUnreadable",
        SEInvalidModelException,
    ),
    (
        "erp_country_rules.models.exceptions",
        "country_rule_exceptions",
        "SEInvalidCountryRuleException",
        SEInvalidModelException,
    ),
    (
        "erp_country_rules.models.exceptions",
        "country_rule_exceptions",
        "SECountryRuleInvalidRule",
        SEInvalidModelException,
    ),
    (
        "erp_country_rules.models.exceptions",
        "country_rule_exceptions",
        "SECountryRuleInvalidVersions",
        SEInvalidModelException,
    ),
    (
        "erp_country_rules.models.exceptions",
        "country_rule_exceptions",
        "SECountryRuleOverlappingVersions",
        SEInvalidModelException,
    ),
    (
        "erp_country_rules.models.exceptions",
        "rule_version_exceptions",
        "SEInvalidRuleVersionException",
        SEInvalidModelException,
    ),
    (
        "erp_country_rules.models.exceptions",
        "rule_version_exceptions",
        "SERuleVersionEndsBeforeStart",
        SEInvalidModelException,
    ),
    (
        "erp_country_rules.models.exceptions",
        "rule_version_exceptions",
        "SERuleVersionInvalidValidFrom",
        SEInvalidModelException,
    ),
    (
        "erp_country_rules.models.exceptions",
        "rule_version_exceptions",
        "SERuleVersionInvalidValidTo",
        SEInvalidModelException,
    ),
    (
        "erp_country_rules.models.exceptions",
        "rule_version_exceptions",
        "SERuleVersionInvalidValue",
        SEInvalidModelException,
    ),
]


class TestCountryRulesExceptionsLayout:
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
