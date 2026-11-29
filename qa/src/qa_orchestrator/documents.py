from __future__ import annotations

import json
from pathlib import Path
from typing import ClassVar, List, Tuple, Union

import yaml
from pydantic import JsonValue


class PlainYamlLoader(yaml.SafeLoader):
    """A safe YAML loader that keeps dates and times as the strings they are written as.

    Notes:
        The schemas of ``contracts/`` describe dates as strings with a ``format``, as JSON has them. PyYAML's safe
        loader would turn ``2026-12-15T09:12:00Z`` into a ``datetime``, which the schema then refuses as no string.
    """


PlainYamlLoader.yaml_implicit_resolvers = {
    first: [(tag, regexp) for tag, regexp in resolvers if tag != "tag:yaml.org,2002:timestamp"]
    for first, resolvers in yaml.SafeLoader.yaml_implicit_resolvers.items()
}


class DocumentReader:
    """Read the JSON, JSON Lines and YAML documents the fleet validates.

    Attributes:
        JSON_SUFFIXES (Tuple[str, ...]): The suffixes read as JSON.
        YAML_SUFFIXES (Tuple[str, ...]): The suffixes read as YAML.
        LINES_SUFFIXES (Tuple[str, ...]): The suffixes read as JSON Lines, one document per line.
    """

    JSON_SUFFIXES: ClassVar[Tuple[str, ...]] = (".json",)
    YAML_SUFFIXES: ClassVar[Tuple[str, ...]] = (".yaml", ".yml")
    LINES_SUFFIXES: ClassVar[Tuple[str, ...]] = (".jsonl",)

    def read(self, path: Path) -> Union[JsonValue, List[JsonValue]]:
        """Read one document, or every document of a JSON Lines file.

        Args:
            path (Path): The file.

        Returns:
            Union[JsonValue, List[JsonValue]]: The document, or the list of documents of a JSON Lines file.

        Raises:
            ValueError: When the suffix is none of the known ones, or the file does not parse.
        """
        text = path.read_text(encoding="utf-8")
        try:
            if path.suffix in self.JSON_SUFFIXES:
                loaded: JsonValue = json.loads(text)
                return loaded
            if path.suffix in self.YAML_SUFFIXES:
                document: JsonValue = yaml.load(text, Loader=PlainYamlLoader)
                return document
            if path.suffix in self.LINES_SUFFIXES:
                return [json.loads(line) for line in text.splitlines() if line.strip()]
        except (json.JSONDecodeError, yaml.YAMLError) as error:
            raise ValueError(f"{path.name} does not parse: {error}") from error
        raise ValueError(f"Unknown document type: {path.suffix!r}. Use .json, .jsonl, .yaml or .yml.")
