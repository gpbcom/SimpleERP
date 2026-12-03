from __future__ import annotations

# Standard library imports
import json
import re
from logging import Logger, getLogger
from typing import ClassVar, Dict, List, Optional, Set, Tuple

# First-party imports
from erp_ci.models.json_types import JsonTypes


class BrunoRenderer:
    """Render the Bruno collection of a service from its OpenAPI document, in memory (D406, TEST-1).

    Attributes:
        REQUESTS (str): The folder of the generated requests, inside the collection.
        DEFAULT_FOLDER (str): The folder of a request whose operation has no tag.
        METHODS (Tuple[str, ...]): The HTTP methods an OpenAPI path item can hold.
        COMMAND (str): The command that regenerates a collection, written into its ``collection.bru``.
        PATH_PARAMETER (re.Pattern[str]): A ``{name}`` of a path.
        NOT_WORD (re.Pattern[str]): What a file name replaces with an underscore.
        SPACES (re.Pattern[str]): A run of white space.
        logger (Logger): Logger instance.

    Notes:
        - The generator owns only ``bruno.json``, ``collection.bru`` and ``requests/``.
        - **No example, default value or security scheme of the document is ever copied**, so that no credential
          reaches the collection (TEST-1, D426). A request holds the method, the URL, ``auth: none``, the parameters
          as disabled empty entries and an empty JSON body.
        - The output is deterministic: operations are sorted by path then method, with no timestamp and LF line
          endings.
    """

    REQUESTS: ClassVar[str] = "requests"
    DEFAULT_FOLDER: ClassVar[str] = "default"
    METHODS: ClassVar[Tuple[str, ...]] = ("get", "put", "post", "delete", "options", "head", "patch", "trace")
    COMMAND: ClassVar[str] = "python3 .github/scripts/api/bruno_collection.py generate --service"
    PATH_PARAMETER: ClassVar[re.Pattern[str]] = re.compile(r"\{([^{}]+)\}")
    NOT_WORD: ClassVar[re.Pattern[str]] = re.compile(r"[^a-z0-9]+")
    SPACES: ClassVar[re.Pattern[str]] = re.compile(r"\s+")

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the renderer.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _slug(self, text: str) -> str:
        """Turn ``text`` into a lower-case file name made of letters, digits and underscores.

        Args:
            text (str): The text to turn into a file name.

        Returns:
            str: The file name.
        """
        return self.NOT_WORD.sub("_", text.lower()).strip("_")

    def _bruno_json(self, name: str) -> str:
        """Write ``bruno.json``, which names the collection.

        Args:
            name (str): The name.

        Returns:
            str: The text of the file.
        """
        self.logger.debug("Writing bruno.json of %s.", name)
        document = {"version": "1", "name": name, "type": "collection", "ignore": ["node_modules", ".git"]}
        return json.dumps(document, indent=2) + "\n"

    def _collection_bru(self, service: str) -> str:
        """Write ``collection.bru``, whose docs say the collection is generated and how to regenerate it.

        Args:
            service (str): The service folder, such as ``backend/<service>``.

        Returns:
            str: The text of the file.
        """
        return (
            "docs {\n"
            "  This collection is generated from the OpenAPI document of the service. Do not edit the requests.\n"
            f"  Regenerate it with: {self.COMMAND} {service}\n"
            "}\n"
        )

    def _request_name(self, operation: JsonTypes.Object, method: str, path: str) -> str:
        """Name a request after its summary, else its operation ID, else its method and path.

        Args:
            operation (JsonTypes.Object): The OpenAPI operation object.
            method (str): The HTTP method of the operation.
            path (str): The path of the operation.

        Returns:
            str: The name of the request.
        """
        self.logger.debug("Naming the request %s %s.", method, path)
        for key in ("summary", "operationId"):
            value = operation.get(key)
            if isinstance(value, str) and value.strip():
                return self.SPACES.sub(" ", value).strip()
        return f"{method.upper()} {path}"

    def _request_file(self, operation: JsonTypes.Object, method: str, path: str) -> str:
        """Name a request file after its operation ID, else its method and path.

        Args:
            operation (JsonTypes.Object): The OpenAPI operation object.
            method (str): The HTTP method of the operation.
            path (str): The path of the operation.

        Returns:
            str: The file name of the request.
        """
        self.logger.debug("Naming the request file of %s %s.", method, path)
        value = operation.get("operationId")
        base = self._slug(value) if isinstance(value, str) else ""
        return f"{base or self._slug(f'{method} {path}')}.bru"

    def _request_folder(self, operation: JsonTypes.Object) -> str:
        """Pick the folder of a request: its first tag, else ``default``.

        Args:
            operation (JsonTypes.Object): The OpenAPI operation object.

        Returns:
            str: The name of the folder.
        """
        self.logger.debug("Picking the folder of a request.")
        tags = operation.get("tags")
        if isinstance(tags, list) and tags and isinstance(tags[0], str):
            return self._slug(tags[0]) or self.DEFAULT_FOLDER
        return self.DEFAULT_FOLDER

    def _parameters_of(self, operation: JsonTypes.Object, location: str) -> List[str]:
        """List the sorted names of the parameters of ``operation`` that sit in ``location``.

        Args:
            operation (JsonTypes.Object): The OpenAPI operation object.
            location (str): Where the parameters sit: ``path`` or ``query``.

        Returns:
            List[str]: The parameter names.
        """
        self.logger.debug("Listing the %s parameters.", location)
        names: Set[str] = set()
        parameters = operation.get("parameters")
        if isinstance(parameters, list):
            for parameter in parameters:
                if isinstance(parameter, dict) and parameter.get("in") == location:
                    name = parameter.get("name")
                    if isinstance(name, str) and name:
                        names.add(name)
        return sorted(names)

    def _has_json_body(self, operation: JsonTypes.Object) -> bool:
        """Tell whether ``operation`` takes a JSON request body.

        Args:
            operation (JsonTypes.Object): The OpenAPI operation object.

        Returns:
            bool: Whether it takes a JSON body.
        """
        self.logger.debug("Looking for a JSON body.")
        body = operation.get("requestBody")
        if not isinstance(body, dict):
            return False
        content = body.get("content")
        return isinstance(content, dict) and any(
            isinstance(kind, str) and (kind == "application/json" or kind.endswith("+json")) for kind in content
        )

    def _request_bru(self, operation: JsonTypes.Object, method: str, path: str, seq: int) -> str:
        """Write one request file, with no example, default value or security scheme of the operation.

        Args:
            operation (JsonTypes.Object): The OpenAPI operation object.
            method (str): The HTTP method of the operation.
            path (str): The path of the operation.
            seq (int): The position of the request in its folder.

        Returns:
            str: The text of the request file.
        """
        self.logger.debug("Writing the request %s %s.", method, path)
        url = "{{baseUrl}}" + self.PATH_PARAMETER.sub(r"{{\1}}", path)
        json_body = self._has_json_body(operation)
        lines = [
            "meta {",
            f"  name: {self._request_name(operation, method, path)}",
            "  type: http",
            f"  seq: {seq}",
            "}",
            "",
            f"{method} {{",
            f"  url: {url}",
            f"  body: {'json' if json_body else 'none'}",
            "  auth: none",
            "}",
        ]
        for location in ("path", "query"):
            names = self._parameters_of(operation, location)
            if names:
                prefix = "" if location == "path" else "~"
                lines += ["", f"params:{location} {{", *[f"  {prefix}{name}: " for name in names], "}"]
        if json_body:
            lines += ["", "body:json {", "  {}", "}"]
        return "\n".join(lines) + "\n"

    def _operations_of(self, document: JsonTypes.Object) -> List[Tuple[str, str, JsonTypes.Object]]:
        """List the operations of the document as (path, method, operation), sorted by path then method.

        Args:
            document (JsonTypes.Object): The OpenAPI document.

        Returns:
            List[Tuple[str, str, JsonTypes.Object]]: The operations, sorted.
        """
        self.logger.debug("Listing the operations of the document.")
        found: List[Tuple[str, str, JsonTypes.Object]] = []
        paths = document.get("paths")
        if not isinstance(paths, dict):
            return found
        for path, item in paths.items():
            if not isinstance(item, dict):
                continue
            for method in self.METHODS:
                operation = item.get(method)
                if isinstance(operation, dict):
                    found.append((str(path), method, operation))
        return sorted(found, key=lambda entry: (entry[0], entry[1]))

    ############################
    # Publicly Exposed Methods #
    ############################

    def render(self, name: str, service: str, document: JsonTypes.Object) -> Dict[str, str]:
        """Build every generated file of the collection, as a relative path to its content.

        Args:
            name (str): The name of the collection, that of the service folder.
            service (str): The service folder, ``backend/<name>``.
            document (JsonTypes.Object): The OpenAPI document of the service.

        Returns:
            Dict[str, str]: The content of each generated file, by its path relative to the collection.

        Notes:
            The ``seq`` of a request counts the methods of one path within its folder, so a path always starts at 1.
        """
        files = {"bruno.json": self._bruno_json(name), "collection.bru": self._collection_bru(service)}
        counters: Dict[Tuple[str, str], int] = {}
        for path, method, operation in self._operations_of(document):
            folder = self._request_folder(operation)
            counters[(folder, path)] = counters.get((folder, path), 0) + 1
            target = f"{self.REQUESTS}/{folder}/{self._request_file(operation, method, path)}"
            if target in files:
                target = target.removesuffix(".bru") + f"_{method}.bru"
            files[target] = self._request_bru(operation, method, path, counters[(folder, path)])
        self.logger.debug("Rendered %d files for %s.", len(files), name)
        return files
