from __future__ import annotations

import copy
import json
import types
from pathlib import Path
from typing import Dict, List, Optional, Set, Type, Union, get_args, get_origin

import pytest
from pydantic import BaseModel, JsonValue, ValidationError

from qa_orchestrator.contracts.registry import ContractRegistry

NAMES = [contract.name for contract in ContractRegistry.CONTRACTS]


def example(qa_root: Path, name: str) -> Dict[str, JsonValue]:
    loaded: Dict[str, JsonValue] = json.loads(
        (qa_root / "contracts" / "examples" / f"{name}.example.json").read_text(encoding="utf-8")
    )
    return loaded


def nested_models(annotation: object) -> List[Type[BaseModel]]:
    """Return the models an annotation holds, through Optional, Union, List and Dict."""
    if isinstance(annotation, type) and issubclass(annotation, BaseModel):
        return [annotation]
    found: List[Type[BaseModel]] = []
    if get_origin(annotation) in (Union, types.UnionType, list, dict) or get_args(annotation):
        for argument in get_args(annotation):
            found.extend(nested_models(argument))
    return found


def compare(schema: Dict[str, JsonValue], model: Type[BaseModel], where: str, problems: List[str]) -> None:
    """Compare an object schema's properties and required keys with a model's fields, recursively."""
    properties = schema.get("properties", {})
    assert isinstance(properties, dict)
    fields = {(field.alias if field.alias else name): field for name, field in model.model_fields.items()}
    if set(properties) != set(fields):
        problems.append(f"{where}: schema {sorted(properties)} != model {sorted(fields)}")
    required: Set[str] = set(schema.get("required", []))  # type: ignore[arg-type]
    model_required = {name for name, field in fields.items() if field.is_required()}
    if required != model_required:
        problems.append(f"{where}: required {sorted(required)} != model {sorted(model_required)}")
    forbids = schema.get("additionalProperties") is False
    if forbids != (model.model_config.get("extra") == "forbid"):
        problems.append(f"{where}: additionalProperties and the model's extra disagree")
    for name, sub in properties.items():
        if name not in fields or not isinstance(sub, dict):
            continue
        target: Optional[Dict[str, JsonValue]] = None
        if sub.get("type") == "object" and "properties" in sub:
            target = sub
        elif sub.get("type") == "array" and isinstance(sub.get("items"), dict):
            items = sub["items"]
            assert isinstance(items, dict)
            target = items if items.get("type") == "object" else None
        elif isinstance(sub.get("oneOf"), list):
            target = next(
                (item for item in sub["oneOf"] if isinstance(item, dict) and item.get("type") == "object"),  # type: ignore[union-attr]
                None,
            )
        models = nested_models(fields[name].annotation)
        if target is not None:
            if not models:
                problems.append(f"{where}.{name}: the schema has an object, the model none")
                continue
            compare(target, models[0], f"{where}.{name}", problems)


class TestContracts:
    @pytest.mark.parametrize("name", NAMES)
    def test_every_example_is_valid_against_its_schema(self, qa_root: Path, name: str) -> None:
        validator = ContractRegistry(qa_root).validator(name)
        assert [error.message for error in validator.iter_errors(example(qa_root, name))] == []

    @pytest.mark.parametrize("name", NAMES)
    def test_every_example_loads_into_its_model_and_back(self, qa_root: Path, name: str) -> None:
        registry = ContractRegistry(qa_root)
        model = registry.get(name).model
        loaded = model.model_validate(example(qa_root, name))
        dumped = loaded.model_dump(mode="json", by_alias=True, exclude_unset=True)
        assert registry.validator(name).is_valid(dumped)
        assert model.model_validate(dumped) == loaded

    @pytest.mark.parametrize("name", NAMES)
    def test_every_model_has_the_fields_of_its_schema(self, qa_root: Path, name: str) -> None:
        registry = ContractRegistry(qa_root)
        problems: List[str] = []
        compare(dict(registry.schema(name)), registry.get(name).model, name, problems)
        assert problems == []

    @pytest.mark.parametrize(
        ("name", "change", "fragment"),
        [
            ("finding", {"kind": "bug", "steps_to_reproduce": None}, "steps_to_reproduce"),
            ("finding", {"refs": {"rules": ["R-COM-NUM-001"]}}, "spec item or decision record"),
            ("scenario", {"then": ["Posting is refused"]}, "must cite"),
            ("scenario", {"oracle": "judge"}, "judge oracle"),
            ("scenario", {"rule_refs": []}, "at least one rule"),
            ("feature-request", {"type": "sequencing"}, "sequencing"),
            ("milestone-event", {"milestone": "P13"}, "pattern"),
            ("milestone-verdict", {"status": "green"}, "status"),
            ("release-manifest", {"build": {"image_digest": "sha256:short", "version": "1"}}, "pattern"),
        ],
    )
    def test_the_models_refuse_what_the_schemas_refuse(
        self, qa_root: Path, name: str, change: Dict[str, JsonValue], fragment: str
    ) -> None:
        registry = ContractRegistry(qa_root)
        document = {**example(qa_root, name), **change}
        document = {key: value for key, value in document.items() if value is not None}
        assert not registry.validator(name).is_valid(document)
        with pytest.raises(ValidationError, match=fragment):
            registry.get(name).model.model_validate(document)

    def test_a_mandatory_need_must_be_a_regulation(self, qa_root: Path) -> None:
        registry = ContractRegistry(qa_root)
        document = copy.deepcopy(example(qa_root, "persona-dossier"))
        needs = document["needs"]
        assert isinstance(needs, list)
        first = needs[0]
        assert isinstance(first, dict)
        first["mandatory"] = True
        assert not registry.validator("persona-dossier").is_valid(document)
        with pytest.raises(ValidationError, match="Only a need of kind regulation"):
            registry.get("persona-dossier").model.model_validate(document)

    def test_an_unknown_contract_is_refused(self, qa_root: Path) -> None:
        with pytest.raises(KeyError, match="Unknown contract: 'ticket'"):
            ContractRegistry(qa_root).get("ticket")
