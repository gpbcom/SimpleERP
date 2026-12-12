from __future__ import annotations

# Standard library imports
from abc import abstractmethod
from decimal import Decimal
from logging import Logger
from math import isfinite
from typing import ClassVar, Dict, List, Optional, Tuple, Union

# Third-party imports
from pydantic import JsonValue

# First-party imports
from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError, SEAdapterValueError
from common_storage_lib.adapters.base.table import TableAdapter
from common_storage_lib.columns.value import ValueColumns
from common_storage_lib.tables.base.enums import ValueKind
from common_storage_lib.tables.base.table import TableBase


class DocumentAdapter[ModelT, RowT: TableBase](TableAdapter[ModelT, RowT]):
    """The adapter of a free-form document, kept as one typed row per leaf in a table with ``ValueColumns``.

    Attributes:
        SEPARATOR (ClassVar[str]): The separator of the segments of a path.
        INDEX_OPEN (ClassVar[str]): The character that opens a list index segment.
        INDEX_CLOSE (ClassVar[str]): The character that closes a list index segment.
        KEY_ESCAPE (ClassVar[str]): The character that escapes ``~`` and ``/`` in a key.
        KEY_BRACKET (ClassVar[str]): What an object key that begins with ``[`` begins with instead.
        logger (Logger): Logger instance.

    Notes:
        - **A path is a JSON Pointer (RFC 6901)** from the root, where the root itself is ``""``: ``~`` is ``~0``,
          ``/`` is ``~1``, a list index is the segment ``[n]``, and a key that begins with ``[`` begins with ``~2``.
        - An integer or a float is stored as ``Decimal(str(value))`` and read back as an ``int`` when the exponent is 0
          or more, else as a ``float``.
        - A document never yields a ``date`` row, and a ``date`` row is read back as ISO-8601 text.
    """

    SEPARATOR: ClassVar[str] = "/"
    INDEX_OPEN: ClassVar[str] = "["
    INDEX_CLOSE: ClassVar[str] = "]"
    KEY_ESCAPE: ClassVar[str] = "~"
    KEY_BRACKET: ClassVar[str] = "~2"

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Initialise the adapter of a free-form document.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger)

    ############################
    # Internal Helpers Methods #
    ############################

    @abstractmethod
    def _row(self, parent: TableBase, path: str) -> RowT:
        """Give a new value row with the parent's keys and this path.

        Args:
            parent (TableBase): The parent row.
            path (str): The path of the value.

        Returns:
            RowT: The new row.
        """

    def _columns(self, row: RowT) -> ValueColumns:
        """Give a row as its value columns.

        Args:
            row (RowT): The row.

        Returns:
            ValueColumns: The same row.

        Raises:
            SEAdapterRowsError: If the row has no value columns.
        """
        if not isinstance(row, ValueColumns):
            self.logger.error("The row of table %s has no value columns.", type(row).__name__)
            raise SEAdapterRowsError(f"The row of table {type(row).__name__} has no value columns.")
        return row

    def _escape(self, key: str) -> str:
        """Write an object key as a path segment.

        Args:
            key (str): The key.

        Returns:
            str: The segment.

        Notes:
            - Runs for every event: the outcome is logged by ``to_values``.
        """
        segment = key.replace(self.KEY_ESCAPE, "~0").replace(self.SEPARATOR, "~1")
        if segment.startswith(self.INDEX_OPEN):
            segment = self.KEY_BRACKET + segment[len(self.INDEX_OPEN) :]
        return segment

    def _unescape(self, segment: str) -> str:
        """Read an object key from a path segment.

        Args:
            segment (str): The segment, with ``~`` and ``/`` escaped.

        Returns:
            str: The key.

        Raises:
            SEAdapterRowsError: If the segment holds an unknown escape.

        Notes:
            - Runs for every event: the outcome is logged by ``to_document``.
        """
        bracket = segment.startswith(self.KEY_BRACKET)
        body = segment[len(self.KEY_BRACKET) :] if bracket else segment
        key = self.INDEX_OPEN if bracket else ""
        position = 0
        while position < len(body):
            character = body[position]
            if character != self.KEY_ESCAPE:
                key += character
                position += 1
                continue
            code = body[position + 1 : position + 2]
            match code:
                case "0":
                    self.logger.debug("Read the escape ~0 as a tilde.")
                    key += self.KEY_ESCAPE
                case "1":
                    self.logger.debug("Read the escape ~1 as a slash.")
                    key += self.SEPARATOR
                case _:
                    self.logger.debug("Found an unknown escape.")
                    self.logger.error("The segment %r holds an unknown escape.", segment)
                    raise SEAdapterRowsError(f"The segment {segment!r} holds an unknown escape.")
            position += 2
        return key

    def _segment(self, segment: str) -> Union[int, str]:
        """Read a path segment as a list index or an object key.

        Args:
            segment (str): The segment.

        Returns:
            Union[int, str]: The index, or the key.

        Raises:
            SEAdapterRowsError: If the segment begins with ``[`` but is not an index.

        Notes:
            - Runs for every event: the outcome is logged by ``to_document``.
        """
        if not segment.startswith(self.INDEX_OPEN):
            return self._unescape(segment)
        inner = segment[len(self.INDEX_OPEN) : -len(self.INDEX_CLOSE)]
        valid = segment.endswith(self.INDEX_CLOSE) and inner.isascii() and inner.isdecimal()
        if not valid or inner != str(int(inner)):
            self.logger.error("The segment %r is not a list index.", segment)
            raise SEAdapterRowsError(f"The segment {segment!r} is not a list index.")
        return int(inner)

    def _parse(self, path: str) -> Tuple[Union[int, str], ...]:
        """Read a path as its segments.

        Args:
            path (str): The path.

        Returns:
            Tuple[Union[int, str], ...]: The indexes and the keys, from the root.

        Raises:
            SEAdapterRowsError: If a non-empty path does not begin with ``/``.

        Notes:
            - Runs for every event: the outcome is logged by ``to_document``.
        """
        if path == "":
            return ()
        if not path.startswith(self.SEPARATOR):
            self.logger.error("The path %r does not begin with a slash.", path)
            raise SEAdapterRowsError(f"The path {path!r} does not begin with a slash.")
        return tuple(self._segment(segment) for segment in path[len(self.SEPARATOR) :].split(self.SEPARATOR))

    def _number(self, value: Union[int, float]) -> Decimal:
        """Give a number as the Decimal a ``number`` row stores.

        Args:
            value (Union[int, float]): The number.

        Returns:
            Decimal: ``Decimal(str(value))``.

        Raises:
            SEAdapterValueError: If the number is NaN or infinite.

        Notes:
            - Runs for every event: the outcome is logged by ``to_values``.
        """
        if isinstance(value, float) and not isfinite(value):
            self.logger.error("The number %r cannot be stored.", value)
            raise SEAdapterValueError(f"The number {value!r} cannot be stored.")
        return Decimal(str(value))

    def _leaf(self, parent: TableBase, path: str, value: JsonValue) -> RowT:
        """Give the row of one leaf.

        Args:
            parent (TableBase): The parent row.
            path (str): The path of the leaf.
            value (JsonValue): The leaf: a text, a bool, a number, ``None``, ``[]`` or ``{}``.

        Returns:
            RowT: The row, with the column of its kind set.

        Notes:
            - Runs for every event: the outcome is logged by ``to_values``.
        """
        row = self._row(parent, path)
        columns = self._columns(row)
        match value:
            case bool():
                self.logger.debug("Stored a leaf as a boolean row.")
                columns.kind = ValueKind.BOOLEAN.value
                columns.boolean_value = value
            case int() | float():
                self.logger.debug("Stored a leaf as a number row.")
                columns.kind = ValueKind.NUMBER.value
                columns.number_value = self._number(value)
            case str():
                self.logger.debug("Stored a leaf as a text row.")
                columns.kind = ValueKind.TEXT.value
                columns.text_value = value
            case None:
                self.logger.debug("Stored a leaf as a null row.")
                columns.kind = ValueKind.NULL.value
            case list():
                self.logger.debug("Stored a leaf as an empty-list row.")
                columns.kind = ValueKind.EMPTY_LIST.value
            case _:
                self.logger.debug("Stored a leaf as an empty-object row.")
                columns.kind = ValueKind.EMPTY_OBJECT.value
        return row

    def _walk(self, parent: TableBase, path: str, value: JsonValue, rows: List[RowT]) -> None:
        """Add the rows of the leaves of a value, depth first.

        Args:
            parent (TableBase): The parent row.
            path (str): The path of the value.
            value (JsonValue): The value.
            rows (List[RowT]): The rows so far, added to.

        Raises:
            SEAdapterValueError: If a key is not text.

        Notes:
            - Runs for every event: the outcome is logged by ``to_values``.
        """
        match value:
            case list() if value:
                self.logger.debug("Walking a list of %d items.", len(value))
                for index, item in enumerate(value):
                    self._walk(parent, f"{path}/{self.INDEX_OPEN}{index}{self.INDEX_CLOSE}", item, rows)
            case dict() if value:
                self.logger.debug("Walking an object of %d keys.", len(value))
                for key, item in value.items():
                    if not isinstance(key, str):
                        self.logger.error("A key of type %s is not text.", type(key).__name__)
                        raise SEAdapterValueError(f"A key of type {type(key).__name__} is not text.")
                    self._walk(parent, f"{path}/{self._escape(key)}", item, rows)
            case _:
                self.logger.debug("Reached a leaf.")
                rows.append(self._leaf(parent, path, value))

    def _read(self, row: RowT) -> JsonValue:
        """Read the leaf of one row.

        Args:
            row (RowT): The row.

        Returns:
            JsonValue: The leaf.

        Raises:
            SEAdapterRowsError: If the kind is unknown or the column of the kind is empty.

        Notes:
            - Runs for every event: the outcome is logged by ``to_document``.
        """
        columns = self._columns(row)
        try:
            kind = ValueKind(columns.kind)
        except ValueError as error:
            self.logger.error("The kind %r is unknown.", columns.kind)
            raise SEAdapterRowsError(f"The kind {columns.kind!r} is unknown.") from error
        result: JsonValue = None
        match kind:
            case ValueKind.NULL:
                self.logger.debug("Read a null row.")
                result = None
            case ValueKind.EMPTY_LIST:
                self.logger.debug("Read an empty-list row.")
                result = []
            case ValueKind.EMPTY_OBJECT:
                self.logger.debug("Read an empty-object row.")
                result = {}
            case ValueKind.TEXT if columns.text_value is not None:
                self.logger.debug("Read a text row.")
                result = columns.text_value
            case ValueKind.BOOLEAN if columns.boolean_value is not None:
                self.logger.debug("Read a boolean row.")
                result = columns.boolean_value
            case ValueKind.NUMBER if columns.number_value is not None:
                self.logger.debug("Read a number row.")
                number = columns.number_value
                exponent = number.as_tuple().exponent
                result = int(number) if isinstance(exponent, int) and exponent >= 0 else float(number)
            case ValueKind.DATE if columns.date_value is not None:
                self.logger.debug("Read a date row.")
                result = columns.date_value.isoformat()
            case _:
                self.logger.debug("Found a row with no value for its kind.")
                self.logger.error("The row at %r has no value for its kind %s.", columns.path, kind.value)
                raise SEAdapterRowsError(f"The row at {columns.path!r} has no value for its kind {kind.value}.")
        return result

    def _build(self, entries: List[Tuple[Tuple[Union[int, str], ...], JsonValue]], depth: int) -> JsonValue:
        """Build the value that the entries share from a depth on.

        Args:
            entries (List[Tuple[Tuple[Union[int, str], ...], JsonValue]]): The segments and the leaf of each row.
            depth (int): The number of segments already used.

        Returns:
            JsonValue: The list, the object or the leaf.

        Raises:
            SEAdapterRowsError: If the paths cannot be one document.

        Notes:
            - Runs for every event: the outcome is logged by ``to_document``.
        """
        leaves = [leaf for segments, leaf in entries if len(segments) == depth]
        if leaves:
            if len(entries) != 1:
                self.logger.error("A leaf shares its path with other rows.")
                raise SEAdapterRowsError("A leaf shares its path with other rows.")
            return leaves[0]
        groups: Dict[Union[int, str], List[Tuple[Tuple[Union[int, str], ...], JsonValue]]] = {}
        for entry in entries:
            groups.setdefault(entry[0][depth], []).append(entry)
        indexes = [key for key in groups if isinstance(key, int)]
        if indexes and len(indexes) != len(groups):
            self.logger.error("A container holds both list indexes and keys.")
            raise SEAdapterRowsError("A container holds both list indexes and keys.")
        if indexes:
            if sorted(indexes) != list(range(len(indexes))):
                self.logger.error("The list indexes %s are not 0 to %d.", sorted(indexes), len(indexes) - 1)
                raise SEAdapterRowsError("The list indexes are not consecutive from 0.")
            return [self._build(groups[index], depth + 1) for index in range(len(indexes))]
        return {str(key): self._build(group, depth + 1) for key, group in groups.items()}

    ############################
    # Publicly Exposed Methods #
    ############################

    def to_values(self, parent: TableBase, document: JsonValue) -> List[RowT]:
        """Give one typed row per leaf of a document.

        Args:
            parent (TableBase): The parent row.
            document (JsonValue): The document.

        Returns:
            List[RowT]: The rows.

        Raises:
            SEAdapterValueError: If a value no row can hold is given: NaN, infinity or a key that is not text.

        Notes:
            - Runs for every event: the batch is logged at INFO by the outbox store and by the masked copy
            repository, and the failures are logged where they are found.
        """
        rows: List[RowT] = []
        self._walk(parent, "", document, rows)
        self.logger.debug("Stored a document as %d value rows.", len(rows))
        return rows

    def to_document(self, rows: List[RowT]) -> JsonValue:
        """Build a document back from its typed rows, whatever their order.

        Args:
            rows (List[RowT]): The value rows.

        Returns:
            JsonValue: The document.

        Raises:
            SEAdapterRowsError: If there are no rows, two rows share a path, or the paths or the rows do not fit.

        Notes:
            - Runs for every event: the batch is logged at INFO by the outbox store and by the masked copy
            repository, and the failures are logged where they are found.
        """
        if not rows:
            self.logger.error("A document needs at least one row.")
            raise SEAdapterRowsError("A document needs at least one row.")
        entries = [(self._parse(self._columns(row).path), self._read(row)) for row in rows]
        document = self._build(entries, 0)
        self.logger.debug("Read a document from %d value rows.", len(rows))
        return document
