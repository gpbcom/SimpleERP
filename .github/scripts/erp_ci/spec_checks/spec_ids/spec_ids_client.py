from __future__ import annotations

# Standard library imports
import json
import sys
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional, Union, cast

# First-party imports
from erp_ci.commands.ci_command import CiCommand
from erp_ci.models.json_types import JsonTypes
from erp_ci.pulls.process_runner import ProcessRunner
from erp_ci.spec_checks.spec_ids.models.exceptions import SESpecIdsFailed
from erp_ci.spec_checks.spec_ids.models.spec_id_citation import SpecIdCitation
from erp_ci.spec_checks.spec_ids.models.spec_id_file import SpecIdFile


class SpecIdsClient:
    """The specification IDs of a repository, asked of the harness command ``spec_ids.py`` run as a child process.

    Attributes:
        SCRIPT (Path): The harness command, relative to the root of the checkout that holds ``.claude/``.
        root (Path): The repository under check, whose ``docs/specs/`` is read.
        script (Path): The harness command this instance runs.
        runner (ProcessRunner): Runs the child process.
        logger (Logger): Logger instance.

    Notes:
        - **``erp_ci`` never imports the harness package** (``tests/conventions/``): the pattern of an ID, its
          normalisation and the page it resolves to belong to the harness, so nothing of them is copied here.
        - A child that fails or prints anything but its JSON object ends with ``SESpecIdsFailed``: an ID that cannot be
          resolved is never guessed.
    """

    SCRIPT: ClassVar[Path] = Path(".claude") / "skills" / "ticket" / "scripts" / "spec_ids.py"

    def __init__(
        self,
        root: Path,
        harness: Optional[Path] = None,
        runner: Optional[ProcessRunner] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Create the client of the resolver of one repository.

        Args:
            root (Path): The repository under check.
            harness (Optional[Path]): The checkout that holds ``.claude/``. Defaults to this repository.
            runner (Optional[ProcessRunner]): Runs the child process. Defaults to a new one.
            logger (Optional[Logger]): Logger instance.
        """
        self.root = root.resolve()
        self.script = (harness if harness else CiCommand.REPOSITORY) / self.SCRIPT
        self.runner = runner if runner else ProcessRunner()
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _ask(self, options: List[str], arguments: List[str]) -> JsonTypes.Object:
        """Run ``spec_ids.py`` and return the JSON object it printed.

        Args:
            options (List[str]): The options placed before the arguments.
            arguments (List[str]): The IDs or the paths.

        Returns:
            JsonTypes.Object: The object.

        Raises:
            SESpecIdsFailed: When the command exits with an error or prints anything but a JSON object.
        """
        command = [sys.executable, str(self.script), "--root", str(self.root), *options, *arguments]
        code, out, _ = self.runner.call(command)
        if code != 0:
            self.logger.error("spec_ids.py ended with exit code %d.", code)
            raise SESpecIdsFailed(f"spec_ids.py failed with exit code {code}.")
        try:
            value: JsonTypes.Value = json.loads(out)
        except json.JSONDecodeError as error:
            self.logger.error("spec_ids.py printed no JSON.")
            raise SESpecIdsFailed("spec_ids.py printed no JSON.") from error
        if not isinstance(value, dict):
            self.logger.error("spec_ids.py printed JSON that is not an object.")
            raise SESpecIdsFailed("spec_ids.py printed JSON that is not an object.")
        self.logger.debug("spec_ids.py answered in %d characters.", len(out))
        return {str(key): item for key, item in value.items()}

    def _optional(self, value: JsonTypes.Value) -> Optional[str]:
        """Return a text or None.

        Args:
            value (JsonTypes.Value): A JSON string or null.

        Returns:
            Optional[str]: The text, or None.
        """
        return None if value is None else str(value)

    def _citation(self, item: JsonTypes.Value) -> SpecIdCitation:
        """Return one citation of the scan as a data holder.

        Args:
            item (JsonTypes.Value): The citation object.

        Returns:
            SpecIdCitation: The citation.

        Raises:
            TypeError: When the item is not an object.
            KeyError: When a key is missing.
            ValueError: When a number is not one.
        """
        if not isinstance(item, dict):
            self.logger.error("A citation of the scan is not an object.")
            raise TypeError("citation")
        self.logger.debug("Read one citation of the scan.")
        return SpecIdCitation(
            int(cast(Union[int, str], item["line"])),
            int(cast(Union[int, str], item["column"])),
            str(item["text"]),
            str(item["id"]),
            self._optional(item["page"]),
        )

    def _file(self, entry: JsonTypes.Value) -> SpecIdFile:
        """Return one entry of the scan as a data holder.

        Args:
            entry (JsonTypes.Value): The entry of ``files``.

        Returns:
            SpecIdFile: The file and its citations.

        Raises:
            SESpecIdsFailed: When the entry does not have the pinned shape.
        """
        try:
            if not isinstance(entry, dict):
                self.logger.error("An entry of the scan is not an object.")
                raise TypeError("entry")
            citations = [self._citation(item) for item in cast(List[JsonTypes.Value], entry["citations"])]
            return SpecIdFile(str(entry["path"]), self._optional(entry["id"]), citations)
        except (KeyError, TypeError, ValueError) as error:
            self.logger.error("spec_ids.py printed a file entry of an unexpected shape.")
            raise SESpecIdsFailed("spec_ids.py printed a file entry of an unexpected shape.") from error

    ############################
    # Publicly Exposed Methods #
    ############################

    def resolve_ids(self, spec_ids: List[str]) -> Dict[str, Optional[str]]:
        """Return the page of each ID, or None when it is unknown.

        Args:
            spec_ids (List[str]): The IDs, as written.

        Returns:
            Dict[str, Optional[str]]: The page relative to the root in POSIX form, by ID.

        Raises:
            SESpecIdsFailed: When ``spec_ids.py`` fails or prints anything but its JSON object.
        """
        if not spec_ids:
            self.logger.debug("No ID to resolve.")
            return {}
        answer = self._ask(["--json"], spec_ids)
        self.logger.debug("Resolved %d IDs.", len(answer))
        return {key: self._optional(page) for key, page in answer.items()}

    def citations(self, paths: List[str]) -> Dict[str, SpecIdFile]:
        """Return the IDs each file cites.

        Args:
            paths (List[str]): The files, relative to the root.

        Returns:
            Dict[str, SpecIdFile]: Each file by its path.

        Raises:
            SESpecIdsFailed: When ``spec_ids.py`` fails or prints anything but its JSON object.
        """
        if not paths:
            return {}
        files = self._ask(["--scan"], paths).get("files")
        if not isinstance(files, list):
            self.logger.error("spec_ids.py printed no list of files.")
            raise SESpecIdsFailed("spec_ids.py printed no list of files.")
        found = [self._file(entry) for entry in files]
        return {entry.path: entry for entry in found}
