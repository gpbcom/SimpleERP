from __future__ import annotations

# Standard library imports
import json
from logging import Logger, getLogger
from typing import ClassVar, List, Optional, Tuple

# First-party imports
from erp_harness.layout.paths.merges.version_merge import VersionMerge
from erp_harness.models.json_types import JsonTypes


class JsonDocumentMerge(VersionMerge):
    """The merge of two versions of a JSON document written with sorted keys, key by key.

    Attributes:
        INDENT (int): The spaces of one level, as the document is written.
        logger (Logger): Logger instance.

    Notes:
        - A key one version added, changed or removed is taken from it. A key both changed is merged in turn when it
          holds an object in the three versions, and is left to a person otherwise.
        - **The OpenAPI snapshot is merged, never written again from the code**: it is the contract the ticket's test
          compares the code to, so writing it from the code would also accept a change nobody meant.
        - A version not written with sorted keys and this indent is left to a person, since the result would change
          lines neither ticket touched.
    """

    INDENT: ClassVar[int] = 2

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the merge.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _text(self, document: JsonTypes.Object) -> str:
        """Return a document as it is committed, without its last line break.

        Args:
            document (JsonTypes.Object): The document.

        Returns:
            str: Its text.
        """
        self.logger.debug("Writing a document of %d keys.", len(document))
        return json.dumps(document, indent=self.INDENT, sort_keys=True)

    def _read(self, content: bytes) -> Optional[JsonTypes.Object]:
        """Read one version of the document.

        Args:
            content (bytes): The version.

        Returns:
            Optional[JsonTypes.Object]: The document, or ``None`` when it is no object, or is written another way.
        """
        try:
            text = content.decode("utf-8")
            document = json.loads(text)
        except ValueError as error:
            self.logger.warning("A version of the document is no JSON (%s).", type(error).__name__)
            return None
        if not isinstance(document, dict) or self._text(document) != text.rstrip("\n"):
            self.logger.debug("A version of the document is not an object written with sorted keys.")
            return None
        return document

    def _both(
        self, base: JsonTypes.Object, ours: JsonTypes.Object, theirs: JsonTypes.Object
    ) -> Tuple[JsonTypes.Object, List[str]]:
        """Merge two versions of an object, key by key.

        Args:
            base (JsonTypes.Object): The version both started from.
            ours (JsonTypes.Object): The ticket's version.
            theirs (JsonTypes.Object): The version of ``develop``.

        Returns:
            Tuple[JsonTypes.Object, List[str]]: The merged object, and the keys both changed in different ways.
        """
        merged: JsonTypes.Object = {}
        conflicts: List[str] = []
        for key in sorted({*base, *ours, *theirs}):
            before, mine, other = ([side[key]] if key in side else [] for side in (base, ours, theirs))
            if mine in (other, before):
                kept = other
            elif other == before:
                kept = mine
            else:
                objects = [value for side in (before, mine, other) for value in side if isinstance(value, dict)]
                if len(objects) != 3:
                    conflicts.append(key)
                    continue
                inner, inside = self._both(*objects)
                conflicts += [f"{key}/{name}" for name in inside]
                kept = [inner]
            if kept:
                merged[key] = kept[0]
        self.logger.debug("Merged %d keys, %d conflict.", len(merged), len(conflicts))
        return merged, conflicts

    ############################
    # Publicly Exposed Methods #
    ############################

    def merged(self, base: bytes, ours: bytes, theirs: bytes) -> Optional[bytes]:
        """Merge the ticket's version of a document with the version of ``develop``.

        Args:
            base (bytes): The version both started from.
            ours (bytes): The ticket's version.
            theirs (bytes): The version of ``develop``.

        Returns:
            Optional[bytes]: The merged document, ending as the version of ``develop`` does, or ``None`` when both
            changed one value, or a version cannot be read.
        """
        documents = [document for document in map(self._read, (base, ours, theirs)) if document is not None]
        if len(documents) != 3:
            return None
        document, conflicts = self._both(*documents)
        if conflicts:
            self.logger.info("Both versions changed %d values of the document: a person merges it.", len(conflicts))
            return None
        return (self._text(document) + "\n" * theirs.endswith(b"\n")).encode("utf-8")
