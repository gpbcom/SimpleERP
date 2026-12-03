from __future__ import annotations

# Standard library imports
import argparse
import json
import sys
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional, Tuple

# First-party imports
from erp_ci.api.bruno_collection_files import BrunoCollectionFiles
from erp_ci.api.bruno_renderer import BrunoRenderer
from erp_ci.changes.change_discovery import ChangeDiscovery
from erp_ci.commands.ci_command import CiCommand
from erp_ci.models.json_types import JsonTypes


class BrunoCollectionCommand(CiCommand):
    """The command ``bruno_collection.py``: generate the Bruno collection of a service, or check it is fresh (D406).

    Attributes:
        OPENAPI (str): The committed OpenAPI document of a service.
        COLLECTIONS (str): The folder of the Bruno collections.
        COMMANDS (Tuple[str, ...]): The sub-commands.
        USAGE (str): What the command prints to stderr when its arguments are wrong.
        logger (Logger): Logger instance.

    Notes:
        Usage:
            python3 .github/scripts/api/bruno_collection.py generate --service backend/<name> [--root <repo root>]
            python3 .github/scripts/api/bruno_collection.py check --service backend/<name> [--root <repo root>]

        The service folder is ``backend/<name>``:
        only its last part names the collection.

        The collection of a service lives in ``bruno/<name>/``. The generator owns only ``bruno.json``,
        ``collection.bru`` and ``requests/``: the hand-written tests, the environments and the ``.gitignore`` are
        never written, compared or removed. One request file is written per operation of ``<service>/openapi.json``,
        in the folder of its first tag (``default`` without a tag). A request holds the method, the URL, ``auth:
        none``, the parameters as disabled empty entries and an empty JSON body: no example, default value or security
        scheme of the document is ever copied, so that no credential reaches the collection (TEST-1, D426).

        The output is deterministic: operations are sorted by path then method, with no timestamp and LF line endings.

        ``generate`` writes the files and removes the request files that are no longer generated. ``check`` compares in
        memory and lists the missing, changed and unexpected files, then exits 1; with no collection it says there is
        nothing to check and exits 0. Exit codes: 0 fresh or generated, 1 stale or an unreadable document, 2 bad
        arguments.


        Exit codes: 0 fresh or generated, 1 stale or an unreadable document, 2 bad arguments. With no collection,
        ``check`` says there is nothing to check and exits 0.
    """

    OPENAPI: ClassVar[str] = "openapi.json"
    COLLECTIONS: ClassVar[str] = "bruno"
    COMMANDS: ClassVar[Tuple[str, ...]] = ("generate", "check")
    USAGE: ClassVar[str] = "usage: bruno_collection.py {generate,check} --service backend/<name> [--root <repo root>]"

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the command.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger if logger else getLogger(__name__))

    ############################
    # Internal Helpers Methods #
    ############################

    def _parse_args(self, argv: List[str]) -> Optional[argparse.Namespace]:
        """Read the command, the service and the root, or None when the arguments are bad.

        Args:
            argv (List[str]): The command-line arguments, without the program name.

        Returns:
            Optional[argparse.Namespace]: The parsed arguments, or None when they are bad.
        """
        self.logger.debug("Reading the arguments of the Bruno collection command.")
        parser = argparse.ArgumentParser(add_help=False, allow_abbrev=False, exit_on_error=False)
        parser.add_argument("command")
        parser.add_argument("--service")
        parser.add_argument("--root", type=Path, default=self.REPOSITORY)
        try:
            args, unknown = parser.parse_known_args(argv)
        except (argparse.ArgumentError, SystemExit):
            self.logger.warning("The arguments of the command are not valid.")
            return None
        if unknown or args.command not in self.COMMANDS or not args.service:
            self.logger.warning("The arguments of the command are not valid.")
            return None
        parts = args.service.strip("/").split("/")
        if len(parts) != 2 or parts[0] != ChangeDiscovery.BACKEND or parts[1] in ChangeDiscovery.BACKEND_LIBRARIES:
            self.logger.warning("The arguments of the command are not valid.")
            return None
        return args

    def _read_document(self, path: Path) -> Optional[JsonTypes.Object]:
        """Read the OpenAPI document, or None when it is missing or is not a JSON object.

        Args:
            path (Path): The OpenAPI document file.

        Returns:
            Optional[JsonTypes.Object]: The document, or None.
        """
        try:
            self.logger.debug("Reading the OpenAPI document %s.", path.name)
            document = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            self.logger.warning("The OpenAPI document cannot be read.")
            return None
        return document if isinstance(document, dict) else None

    def _generate(self, files: BrunoCollectionFiles, rendered: Dict[str, str]) -> int:
        """Write the generated files and say how many.

        Args:
            files (BrunoCollectionFiles): The collection files of the service.
            rendered (Dict[str, str]): The generated files, by relative path.

        Returns:
            int: The exit code, 0.
        """
        self.logger.debug("Generating the collection of %s.", files.collection.name)
        files.write(rendered)
        print(f"Generated {len(rendered)} files in {files.collection}.")
        return 0

    def _check(self, files: BrunoCollectionFiles, rendered: Dict[str, str], command: str) -> int:
        """Compare the collection with the generated files in memory, and list what differs.

        Args:
            files (BrunoCollectionFiles): The collection files of the service.
            rendered (Dict[str, str]): The generated files, by relative path.
            command (str): The command that regenerates the collection.

        Returns:
            int: The exit code: 0 when the collection is fresh, else 1.
        """
        self.logger.debug("Checking the collection of %s.", files.collection.name)
        missing, changed, unexpected = files.differences(rendered)
        if not (missing or changed or unexpected):
            print("The Bruno collection is fresh.")
            return 0
        for title, names in (("Missing", missing), ("Changed", changed), ("Unexpected", unexpected)):
            for relative in names:
                print(f"{title}: {(files.collection / relative).as_posix()}")
        print(f"The Bruno collection is stale. Run: {command}")
        return 1

    ############################
    # Publicly Exposed Methods #
    ############################

    def handle(self, argv: List[str]) -> int:
        """Run ``generate`` or ``check`` for one service and return the exit code.

        Args:
            argv (List[str]): ``generate`` or ``check``, ``--service <service folder>`` and ``--root``.

        Returns:
            int: 0 fresh or generated, 1 stale or an unreadable document, 2 bad arguments.
        """
        parsed = self._parse_args(argv)
        if parsed is None:
            self.logger.info("The arguments are wrong.")
            print(self.USAGE, file=sys.stderr)
            return 2
        service: str = parsed.service.strip("/")
        root: Path = parsed.root
        name = service.rsplit("/", 1)[-1]
        collection = root / self.COLLECTIONS / name
        command = f"{BrunoRenderer.COMMAND} {service}"
        if parsed.command == "check" and not collection.is_dir():
            print(f"There is no collection in {self.COLLECTIONS}/{name}: nothing to check.")
            return 0
        document = self._read_document(root / service / self.OPENAPI)
        if document is None:
            self.logger.info("The OpenAPI document of %s cannot be read.", name)
            print(f"Cannot read {service}/{self.OPENAPI}: it is missing or is not a JSON object.", file=sys.stderr)
            return 1
        rendered = BrunoRenderer().render(name, service, document)
        files = BrunoCollectionFiles(collection)
        if parsed.command == "generate":
            return self._generate(files, rendered)
        return self._check(files, rendered, command)
