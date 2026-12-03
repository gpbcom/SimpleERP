from __future__ import annotations

# Standard library imports
import json
import re
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional, Tuple, cast

# First-party imports
from erp_ci.bugs.reproduction_record.models.exceptions import SEReproductionRecordInvalid
from erp_ci.models.json_types import JsonTypes


class ReproductionRecord:
    """Build, check and write the record of a reproduced bug (E-F25-07).

    Attributes:
        OUTCOMES (Tuple[str, ...]): The outcomes of the reproduce agent.
        REPRODUCED (str): The outcome of a bug that was reproduced.
        REPRODUCTION_KEYS (Tuple[str, ...]): The keys of the reproduction file.
        CAUSE_KEYS (Tuple[str, ...]): The keys of the cause file.
        LOCATION_KEYS (Tuple[str, ...]): The keys of one located cause.
        COMMIT_PATTERN (str): The pattern of a commit hash.
        root (Path): The checkout that every location and specification page is checked against.
        logger (Logger): Logger instance.

    Notes:
        - **It never prints, calls the network or writes outside the file it is given.**
        - A path of a location or a page that leaves ``root`` is refused, as a missing one is.
    """

    OUTCOMES: ClassVar[Tuple[str, ...]] = ("reproduced", "not_reproduced", "excluded_health_data")
    REPRODUCED: ClassVar[str] = "reproduced"
    REPRODUCTION_KEYS: ClassVar[Tuple[str, ...]] = ("evidence", "outcome", "steps")
    CAUSE_KEYS: ClassVar[Tuple[str, ...]] = ("causes", "specs", "status")
    LOCATION_KEYS: ClassVar[Tuple[str, ...]] = ("explanation", "line", "path")
    COMMIT_PATTERN: ClassVar[str] = r"[0-9a-f]{40}"

    def __init__(self, root: Path, logger: Optional[Logger] = None) -> None:
        """Create the record builder.

        Args:
            root (Path): The checkout to check locations and pages against.
            logger (Optional[Logger]): Logger instance.
        """
        self.root = root
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _read(self, path: Path, label: str) -> JsonTypes.Object:
        """Read a JSON object from a file.

        Args:
            path (Path): The file to read.
            label (str): What the file is, for the messages.

        Returns:
            JsonTypes.Object: The JSON object.

        Raises:
            SEReproductionRecordInvalid: When the file is unreadable, is not JSON or is not an object.
        """
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as error:
            message = f"The {label} file {path} cannot be read as JSON."
            self.logger.error("Reproduction record refused: %s", message)
            raise SEReproductionRecordInvalid(message) from error
        if not isinstance(data, dict):
            message = f"The {label} file {path} must hold a JSON object."
            self.logger.error("Reproduction record refused: %s", message)
            raise SEReproductionRecordInvalid(message)
        self.logger.debug("Read the %s file %s.", label, path)
        return data

    def _check_keys(self, data: JsonTypes.Object, keys: Tuple[str, ...], label: str) -> None:
        """Check that an object has exactly the given keys.

        Args:
            data (JsonTypes.Object): The object.
            keys (Tuple[str, ...]): The keys it must have.
            label (str): What the object is, for the messages.

        Raises:
            SEReproductionRecordInvalid: When a key is missing or unknown.
        """
        if sorted(data) != sorted(keys):
            message = f"The {label} must have exactly the keys {', '.join(keys)}."
            self.logger.error("Reproduction record refused: %s", message)
            raise SEReproductionRecordInvalid(message)

    def _strings(self, value: JsonTypes.Value, label: str) -> List[str]:
        """Check that a value is a list of non-empty strings.

        Args:
            value (JsonTypes.Value): The value.
            label (str): What the value is, for the messages.

        Returns:
            List[str]: The strings.

        Raises:
            SEReproductionRecordInvalid: When it is not a list of non-empty strings.
        """
        if not isinstance(value, list) or not all(isinstance(item, str) and item.strip() for item in value):
            message = f"The {label} must be a list of non-empty strings."
            self.logger.error("Reproduction record refused: %s", message)
            raise SEReproductionRecordInvalid(message)
        self.logger.debug("Checked %d %s.", len(value), label)
        return [str(item) for item in value]

    def _existing(self, relative: str, label: str) -> Path:
        """Find a file of the checkout.

        Args:
            relative (str): Its path relative to the root.
            label (str): What it is, for the messages.

        Returns:
            Path: The file.

        Raises:
            SEReproductionRecordInvalid: When it is not a file inside the checkout.
        """
        root = self.root.resolve()
        found = (root / relative).resolve()
        if root not in found.parents or not found.is_file():
            message = f"The {label} {relative} is not a file of the checkout."
            self.logger.error("Reproduction record refused: %s", message)
            raise SEReproductionRecordInvalid(message)
        self.logger.debug("Found the %s %s.", label, relative)
        return found

    def _check_location(self, item: JsonTypes.Value) -> None:
        """Check one located cause: its keys, its file and its line.

        Args:
            item (JsonTypes.Value): The located cause.

        Raises:
            SEReproductionRecordInvalid: When it is malformed or points at nothing.
        """
        if not isinstance(item, dict):
            message = "Every cause must be a JSON object."
            self.logger.error("Reproduction record refused: %s", message)
            raise SEReproductionRecordInvalid(message)
        self._check_keys(item, self.LOCATION_KEYS, "cause")
        path, line, explanation = item["path"], item["line"], item["explanation"]
        if not isinstance(path, str) or not path.strip():
            message = "The path of a cause must be a non-empty string."
            self.logger.error("Reproduction record refused: %s", message)
            raise SEReproductionRecordInvalid(message)
        if not isinstance(explanation, str) or not explanation.strip():
            message = f"The explanation of the cause at {path} must be a non-empty string."
            self.logger.error("Reproduction record refused: %s", message)
            raise SEReproductionRecordInvalid(message)
        if isinstance(line, bool) or not isinstance(line, int):
            message = f"The line of the cause at {path} must be an integer."
            self.logger.error("Reproduction record refused: %s", message)
            raise SEReproductionRecordInvalid(message)
        self.logger.debug("Checking the cause at %s line %d.", path, line)
        count = len(self._existing(path, "cause path").read_text(encoding="utf-8").splitlines())
        if not 1 <= line <= count:
            message = f"The line {line} of the cause at {path} is outside the file, which has {count} lines."
            self.logger.error("Reproduction record refused: %s", message)
            raise SEReproductionRecordInvalid(message)

    def _cause(self, cause: JsonTypes.Object) -> JsonTypes.Object:
        """Check the cause file of a reproduced bug.

        Args:
            cause (JsonTypes.Object): The content of the cause file.

        Returns:
            JsonTypes.Object: The cause to record.

        Raises:
            SEReproductionRecordInvalid: When the cause is malformed or cannot be located.
        """
        self._check_keys(cause, self.CAUSE_KEYS, "cause file")
        causes, specs = cause["causes"], cause["specs"]
        pages = self._strings(specs, "cited specification pages")
        if not isinstance(causes, list):
            message = "The causes must be a list."
            self.logger.error("Reproduction record refused: %s", message)
            raise SEReproductionRecordInvalid(message)
        match cause["status"]:
            case "found":
                if not causes:
                    message = "A found cause must locate at least one cause."
                    self.logger.error("Reproduction record refused: %s", message)
                    raise SEReproductionRecordInvalid(message)
                for item in causes:
                    self._check_location(item)
                for page in pages:
                    self._existing(page, "specification page")
            case "unknown":
                if causes or pages:
                    message = "An unknown cause must have no located cause and no specification page."
                    self.logger.error("Reproduction record refused: %s", message)
                    raise SEReproductionRecordInvalid(message)
            case _:
                message = "The status of the cause must be found or unknown."
                self.logger.error("Reproduction record refused: %s", message)
                raise SEReproductionRecordInvalid(message)
        self.logger.debug("Checked the cause file with the status %s.", cause["status"])
        return dict(cause)

    ############################
    # Publicly Exposed Methods #
    ############################

    def build(
        self, request: str, commit: str, reproduction: JsonTypes.Object, cause: Optional[JsonTypes.Object]
    ) -> JsonTypes.Object:
        """Check the inputs and build the record.

        Args:
            request (str): The number of the bug request.
            commit (str): The commit that was reproduced on.
            reproduction (JsonTypes.Object): The result of the reproduce agent.
            cause (Optional[JsonTypes.Object]): The result of the root-cause agent, if any.

        Returns:
            JsonTypes.Object: The record.

        Raises:
            SEReproductionRecordInvalid: When an input is invalid.
        """
        if not re.fullmatch(r"[1-9][0-9]*", request):
            message = f"The request {request!r} must be a positive integer."
            self.logger.error("Reproduction record refused: %s", message)
            raise SEReproductionRecordInvalid(message)
        if not re.fullmatch(self.COMMIT_PATTERN, commit):
            message = f"The commit {commit!r} must be a full lower-case hash."
            self.logger.error("Reproduction record refused: %s", message)
            raise SEReproductionRecordInvalid(message)
        self._check_keys(reproduction, self.REPRODUCTION_KEYS, "reproduction file")
        outcome = reproduction["outcome"]
        steps = self._strings(reproduction["steps"], "steps")
        evidence = self._strings(reproduction["evidence"], "evidence")
        if outcome not in self.OUTCOMES:
            message = f"The outcome {outcome!r} must be one of {', '.join(self.OUTCOMES)}."
            self.logger.error("Reproduction record refused: %s", message)
            raise SEReproductionRecordInvalid(message)
        recorded: Optional[JsonTypes.Object] = None
        if outcome == self.REPRODUCED:
            if not steps or not evidence:
                message = "A reproduced bug must have steps and evidence."
                self.logger.error("Reproduction record refused: %s", message)
                raise SEReproductionRecordInvalid(message)
            unknown: JsonTypes.Object = {"status": "unknown", "causes": [], "specs": []}
            recorded = self._cause(cause) if cause is not None else unknown
        else:
            if cause is not None:
                message = "A cause file is only for a reproduced bug."
                self.logger.error("Reproduction record refused: %s", message)
                raise SEReproductionRecordInvalid(message)
            if outcome == "excluded_health_data" and (steps or evidence):
                message = "A bug excluded for health data must have no step and no evidence."
                self.logger.error("Reproduction record refused: %s", message)
                raise SEReproductionRecordInvalid(message)
        self.logger.debug("Built the record of request %s.", request)
        return {
            "request": int(request),
            "commit": commit,
            "outcome": outcome,
            "steps": cast(JsonTypes.Value, steps),
            "evidence": cast(JsonTypes.Value, evidence),
            "cause": recorded,
        }

    def write(self, request: str, commit: str, reproduction: Path, cause: Optional[Path], out: Path) -> None:
        """Read the inputs, check them and write the record, or nothing.

        Args:
            request (str): The number of the bug request.
            commit (str): The commit that was reproduced on.
            reproduction (Path): The reproduction file.
            cause (Optional[Path]): The cause file, if any.
            out (Path): The record file to write.

        Raises:
            SEReproductionRecordInvalid: When an input is invalid, before anything is written.
        """
        record = self.build(
            request,
            commit,
            self._read(reproduction, "reproduction"),
            self._read(cause, "cause") if cause is not None else None,
        )
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
        self.logger.info("Wrote the reproduction record of request %s to %s.", request, out)
