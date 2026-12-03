from __future__ import annotations

# Standard library imports
from pathlib import Path
from typing import ClassVar, Dict, Self, Type

# Third-party imports
import yaml
from pydantic import BaseModel, ConfigDict, JsonValue


class YamlCatalog(BaseModel):
    """The base of every catalogue of this service loaded from ``conf/catalogs/``.

    Attributes:
        UNREADABLE (Type[Exception]): The exception ``load`` raises when the file cannot be read.
        model_config (ConfigDict): Unknown keys are refused, and the catalogue does not change once built.

    Notes:
        - **It stands in for ``erp_models.catalogs.yaml_catalog.YamlCatalog``**, which this closed service may not
          link, because that package is AGPL code (D388).
        - The messages never quote the content of the file.
    """

    UNREADABLE: ClassVar[Type[Exception]] = Exception

    model_config = ConfigDict(extra="forbid", frozen=True)

    ############################
    # Internal Helpers Methods #
    ############################

    @classmethod
    def _read_mapping(cls, path: Path) -> Dict[str, JsonValue]:
        """Read a YAML file that must hold a mapping.

        Args:
            path (Path): The YAML file to read.

        Returns:
            Dict[str, JsonValue]: The mapping at the top of the file.

        Raises:
            Exception: ``UNREADABLE`` if the file cannot be opened or parsed, or holds no mapping.
        """
        try:
            text = path.read_text(encoding="utf-8")
            document = yaml.safe_load(text)
        except (OSError, yaml.YAMLError) as error:
            raise cls.UNREADABLE(
                f"Unreadable catalogue: {path}. "  # noqa: E501
                f"YAML reading failed with {type(error).__name__}."
            ) from error
        if not isinstance(document, dict):
            raise cls.UNREADABLE(
                f"Unreadable catalogue: {path}. "  # noqa: E501
                "Its top level must be a mapping."
            )
        return document

    ############################
    # Publicly Exposed Methods #
    ############################

    @classmethod
    def load(cls, path: Path) -> Self:
        """Load one catalogue from a YAML file.

        Args:
            path (Path): The YAML file to read.

        Returns:
            Self: The validated catalogue.

        Raises:
            Exception: ``UNREADABLE`` if the file cannot be read as a mapping.
        """
        return cls.model_validate(cls._read_mapping(path))
