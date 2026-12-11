from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional, Tuple

# Third-party imports
from pydantic import JsonValue

# First-party imports
from erp_entities.service.base import BaseService
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOpenApiDocumentUnreadableError
from erp_models.outputs.contract.change import ContractChange
from erp_models.outputs.contract.document import OpenApiDocument
from erp_models.outputs.contract.enums import ContractChangeKind
from erp_models.outputs.contract.report import ContractReport
from erp_models.paging.cursor_page import CursorPage
from erp_platform.storage.contract.contract import ContractRepository


class ContractService(BaseService[ContractReport, None, NoPayload, NoPayload, NoPayload]):
    """Check the committed OpenAPI document against the live one (REQ-T05-05).

    Attributes:
        PATHS (str): The key of the paths section.
        COMPONENTS (str): The key of the components section.
        SCHEMAS (str): The key of the schemas of the components.
        PROPERTIES (str): The key of the properties of a schema.
        ITEMS (str): The key of the items of an array schema.
        PARAMETERS (str): The key of the parameters of an operation.
        TYPE_KEYWORDS (Tuple[str, ...]): The keywords whose change breaks a schema or a property.
        HTTP_METHODS (Tuple[str, ...]): The keys of a path that are operations.
        contracts (ContractRepository): Where the documents are read.
        logger (Logger): Logger instance.

    Notes:
        - **There is no ``export``**: ``.github/scripts/api/export_openapi.py`` writes the committed document.
        - A document is stale when it differs from the live one by JSON equality, so formatting never matters.
        - **Unsupported operations**: ``create``, ``get``, ``update``, ``delete`` and ``list``.
        - ``check`` is a command beyond the five operations.
        - **Additions pass**, because a client written for the committed document still works with more of it
          (REQ-T05-05 criterion 2). Only what the baseline has and the live document lacks, or has changed, is reported.
        - A missing section counts as empty, and the inputs are never mutated, so the rules stay pure functions over
          data (D406).
        - A location is a JSON pointer, so ``~`` is written ``~0`` and ``/`` is written ``~1``.
        - Comparison is pure CPU on dictionaries, so it stays sync: only the file reads are async.
    """

    PATHS: ClassVar[str] = "paths"
    COMPONENTS: ClassVar[str] = "components"
    SCHEMAS: ClassVar[str] = "schemas"
    PROPERTIES: ClassVar[str] = "properties"
    ITEMS: ClassVar[str] = "items"
    PARAMETERS: ClassVar[str] = "parameters"
    TYPE_KEYWORDS: ClassVar[Tuple[str, ...]] = ("type", "$ref")
    HTTP_METHODS: ClassVar[Tuple[str, ...]] = ("get", "put", "post", "delete", "options", "head", "patch", "trace")

    def __init__(self, contracts: Optional[ContractRepository] = None, logger: Optional[Logger] = None) -> None:
        """Create the service.

        Args:
            contracts (Optional[ContractRepository]): Where the documents are read, a default one when omitted.
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)
        self.contracts = contracts if contracts else ContractRepository(self.logger)

    ############################
    # Internal Helpers Methods #
    ############################

    def _dict_of(self, value: JsonValue) -> Dict[str, JsonValue]:
        """Read a value as an object.

        Args:
            value (JsonValue): Any JSON value, or ``None`` for a missing one.

        Returns:
            Dict[str, JsonValue]: The object, or an empty one when the value is not an object.
        """
        return value if isinstance(value, dict) else {}

    def _child(self, node: Dict[str, JsonValue], key: str) -> Dict[str, JsonValue]:
        """Read one child of a node as an object.

        Args:
            node (Dict[str, JsonValue]): The parent.
            key (str): The key of the child.

        Returns:
            Dict[str, JsonValue]: The child, empty when missing.
        """
        return self._dict_of(node.get(key))

    def _pointer(self, parent: str, key: str) -> str:
        """Append one escaped key to a JSON pointer.

        Args:
            parent (str): The pointer of the parent.
            key (str): The raw key.

        Returns:
            str: The pointer of the child.
        """
        return f"{parent}/{key.replace('~', '~0').replace('/', '~1')}"

    def _parameters_of(self, operation: Dict[str, JsonValue]) -> Dict[str, Dict[str, JsonValue]]:
        """Index the parameters of an operation by place and name.

        Args:
            operation (Dict[str, JsonValue]): The operation.

        Returns:
            Dict[str, Dict[str, JsonValue]]: The parameters, keyed ``<in>/<name>`` with each part escaped.
        """
        raw = operation.get(self.PARAMETERS)
        indexed: Dict[str, Dict[str, JsonValue]] = {}
        for item in raw if isinstance(raw, list) else []:
            parameter = self._dict_of(item)
            place, name = parameter.get("in"), parameter.get("name")
            if isinstance(place, str) and isinstance(name, str):
                indexed[self._pointer(self._pointer("", place), name)[1:]] = parameter
        self.logger.debug("Indexed %d parameters.", len(indexed))
        return indexed

    def _compare_operation(
        self, before: Dict[str, JsonValue], after: Dict[str, JsonValue], location: str, found: List[ContractChange]
    ) -> None:
        """Compare the parameters of an operation present on both sides.

        Args:
            before (Dict[str, JsonValue]): The operation of the committed document.
            after (Dict[str, JsonValue]): The operation of the live document.
            location (str): The pointer of the operation.
            found (List[ContractChange]): Where the changes are added.
        """
        new_parameters = self._parameters_of(after)
        for key in self._parameters_of(before):
            if key not in new_parameters:
                self.logger.debug("A parameter was removed at %s.", location)
                found.append(
                    ContractChange(
                        kind=ContractChangeKind.PARAMETER_REMOVED,
                        location=f"{location}/{self.PARAMETERS}/{key}",
                    )
                )

    def _compare_path_item(
        self, before: Dict[str, JsonValue], after: Dict[str, JsonValue], location: str, found: List[ContractChange]
    ) -> None:
        """Compare the operations of a path present on both sides.

        Args:
            before (Dict[str, JsonValue]): The path item of the committed document.
            after (Dict[str, JsonValue]): The path item of the live document.
            location (str): The pointer of the path.
            found (List[ContractChange]): Where the changes are added.
        """
        for method in self.HTTP_METHODS:
            if method not in before:
                continue
            operation = self._pointer(location, method)
            if method in after:
                self._compare_operation(self._dict_of(before[method]), self._dict_of(after[method]), operation, found)
            else:
                found.append(ContractChange(kind=ContractChangeKind.OPERATION_REMOVED, location=operation))

    def _compare_paths(
        self, baseline: Dict[str, JsonValue], current: Dict[str, JsonValue], found: List[ContractChange]
    ) -> None:
        """Compare the paths, their operations and their parameters.

        Args:
            baseline (Dict[str, JsonValue]): The committed document.
            current (Dict[str, JsonValue]): The live document.
            found (List[ContractChange]): Where the changes are added.
        """
        before, after = self._child(baseline, self.PATHS), self._child(current, self.PATHS)
        root = self._pointer("#", self.PATHS)
        self.logger.debug("Compared %d committed paths.", len(before))
        for path, item in before.items():
            location = self._pointer(root, path)
            if path in after:
                self._compare_path_item(self._dict_of(item), self._dict_of(after[path]), location, found)
            else:
                found.append(ContractChange(kind=ContractChangeKind.PATH_REMOVED, location=location))

    def _compare_node(
        self, before: Dict[str, JsonValue], after: Dict[str, JsonValue], location: str, found: List[ContractChange]
    ) -> None:
        """Compare a schema or a property present on both sides, then recurse.

        Args:
            before (Dict[str, JsonValue]): The node of the committed document.
            after (Dict[str, JsonValue]): The node of the live document.
            location (str): The pointer of the node.
            found (List[ContractChange]): Where the changes are added.
        """
        self.logger.debug("Compared the node at %s.", location)
        if any(before.get(keyword) != after.get(keyword) for keyword in self.TYPE_KEYWORDS):
            found.append(ContractChange(kind=ContractChangeKind.TYPE_CHANGED, location=location))
        new_properties = self._child(after, self.PROPERTIES)
        for name, node in self._child(before, self.PROPERTIES).items():
            where = self._pointer(self._pointer(location, self.PROPERTIES), name)
            if name in new_properties:
                self._compare_node(self._dict_of(node), self._dict_of(new_properties[name]), where, found)
            else:
                found.append(ContractChange(kind=ContractChangeKind.PROPERTY_REMOVED, location=where))
        if self.ITEMS in before and self.ITEMS in after:
            self._compare_node(
                self._child(before, self.ITEMS),
                self._child(after, self.ITEMS),
                self._pointer(location, self.ITEMS),
                found,
            )

    def _compare_schemas(
        self, baseline: Dict[str, JsonValue], current: Dict[str, JsonValue], found: List[ContractChange]
    ) -> None:
        """Compare the component schemas.

        Args:
            baseline (Dict[str, JsonValue]): The committed document.
            current (Dict[str, JsonValue]): The live document.
            found (List[ContractChange]): Where the changes are added.
        """
        before = self._child(self._child(baseline, self.COMPONENTS), self.SCHEMAS)
        after = self._child(self._child(current, self.COMPONENTS), self.SCHEMAS)
        root = self._pointer(self._pointer("#", self.COMPONENTS), self.SCHEMAS)
        self.logger.debug("Compared %d committed schemas.", len(before))
        for name, schema in before.items():
            location = self._pointer(root, name)
            if name in after:
                self._compare_node(self._dict_of(schema), self._dict_of(after[name]), location, found)
            else:
                found.append(ContractChange(kind=ContractChangeKind.SCHEMA_REMOVED, location=location))

    def _compare(self, baseline: Dict[str, JsonValue], current: Dict[str, JsonValue]) -> List[ContractChange]:
        """Find the breaking changes of the live document against the committed one.

        Args:
            baseline (Dict[str, JsonValue]): The committed OpenAPI document.
            current (Dict[str, JsonValue]): The live OpenAPI document.

        Returns:
            List[ContractChange]: The breaking changes, sorted by location.
        """
        found: List[ContractChange] = []
        self._compare_paths(baseline, current, found)
        self._compare_schemas(baseline, current, found)
        found.sort(key=lambda change: (change.location, change.kind.value))
        self.logger.debug("Compared two contracts and found %d breaking changes.", len(found))
        return found

    ############################
    # Publicly Exposed Methods #
    ############################

    async def create(self, payload: NoPayload) -> ContractReport:
        """Create one record.

        Args:
            payload (NoPayload): Nothing.

        Returns:
            ContractReport: Never returned.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start %s of the contract report.", "create")
        raise self._unsupported("create")

    async def get(self, key: None) -> Optional[ContractReport]:
        """Get one record.

        Args:
            key (None): Unused.

        Returns:
            Optional[ContractReport]: Never returned.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start %s of the contract report.", "get")
        raise self._unsupported("get")

    async def update(self, key: None, change: NoPayload) -> ContractReport:
        """Update one record.

        Args:
            key (None): Unused.
            change (NoPayload): Nothing.

        Returns:
            ContractReport: Never returned.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start %s of the contract report.", "update")
        raise self._unsupported("update")

    async def list(self, query: NoPayload) -> CursorPage[ContractReport]:
        """List the records.

        Args:
            query (NoPayload): Nothing.

        Returns:
            CursorPage[ContractReport]: Never returned.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start %s of the contract report.", "list")
        raise self._unsupported("list")

    async def delete(self, key: None) -> None:
        """Delete one record.

        Args:
            key (None): Unused.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start %s of the contract report.", "delete")
        raise self._unsupported("delete")

    async def check(
        self,
        generated: OpenApiDocument,
        document_path: Path,
        baseline_path: Optional[Path],
    ) -> ContractReport:
        """Check the committed document against the live one and the baseline.

        Args:
            generated (OpenApiDocument): The document the application generates now.
            document_path (Path): The committed document.
            baseline_path (Optional[Path]): The baseline to look for breaking changes against, if any.

        Returns:
            ContractReport: Whether the document is stale, and the breaking changes found.

        Raises:
            SEOpenApiDocumentUnreadableError: When the committed document or the baseline cannot be read.
        """
        self.logger.info(
            "Start check of the committed OpenAPI document %s, with baseline %s.", document_path, baseline_path
        )
        committed = await self.contracts.read(document_path)
        if committed is None:
            self.logger.error("The committed OpenAPI document %s could not be read.", document_path)
            raise SEOpenApiDocumentUnreadableError(
                f"Unreadable OpenAPI document: {document_path}. "  # noqa: E501
                "The repository returned nothing."
            )
        stale = committed != generated
        breaking_changes: List[ContractChange] = []
        if baseline_path is None:
            self.logger.debug("No baseline given, so no breaking change is looked for.")
        else:
            baseline = await self.contracts.read(baseline_path)
            if baseline is None or committed is None:
                self.logger.error("An OpenAPI document could not be read.")
                raise SEOpenApiDocumentUnreadableError(
                    "Unreadable OpenAPI document. "  # noqa: E501
                    "The repository returned nothing."
                )
            breaking_changes = self._compare(baseline.root, committed.root)
        if stale:
            self.logger.warning("The committed OpenAPI document %s is stale.", document_path)
        if breaking_changes:
            self.logger.warning("Found %d breaking changes against the baseline.", len(breaking_changes))
        self.logger.info(
            "Contract check: the document is %s, with %d breaking changes.",
            "stale" if stale else "up to date",
            len(breaking_changes),
        )
        return ContractReport(stale=stale, breaking_changes=breaking_changes)
