from __future__ import annotations

# Standard library imports
import sys
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional

# First-party imports
from erp_ci.api.models.exceptions import SEOpenapiError
from erp_ci.api.openapi_exporter import OpenapiExporter
from erp_ci.commands.ci_command import CiCommand


class ExportOpenapiCommand(CiCommand):
    """The command ``export_openapi.py``: write or check the committed OpenAPI document of a service (REQ-T05-01).

    Attributes:
        USAGE (str): What the command prints to stderr when its arguments are wrong.
        logger (Logger): Logger instance.

    Notes:
        Usage:
            uv run --package <service> python .github/scripts/api/export_openapi.py [--check] <service folder>

        A service has no command line: its FastAPI application serves its OpenAPI, and this script writes the committed
        copy. It finds the one package of ``<service folder>/src/``, changes the working folder to the service folder,
        imports ``<package>.api.app_factory``, calls ``AppFactory.create()`` and writes ``app.openapi()`` to ``<service
        folder>/openapi.json``, indented, unescaped, in UTF-8 and ending with a newline.

        It prints ``Wrote <service folder>/openapi.json.`` and exits 0. It exits 2 with one line on stderr for a
        missing argument, a folder without exactly one package, or a failed import or factory. It never prints the
        document.

        With ``--check`` it writes nothing: it exits 0 when the committed document is, byte for byte, what it would
        write, and 1 with the command that regenerates it otherwise. CI runs it under two hash seeds (``python.yml``),
        so that a document that is not deterministic fails as surely as a stale one.
    """

    USAGE: ClassVar[str] = "Usage: export_openapi.py [--check] <service folder>"

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the command.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger if logger else getLogger(__name__))

    ############################
    # Publicly Exposed Methods #
    ############################

    def handle(self, argv: List[str]) -> int:
        """Export, or check, the OpenAPI document of the service named on the command line.

        Args:
            argv (List[str]): ``--check`` or not, then the service folder.

        Returns:
            int: 0 once the document is written or found current, 1 when ``--check`` finds it is not, 2 otherwise.
        """
        check = argv[:1] == ["--check"]
        names = argv[1:] if check else argv
        if len(names) != 1 or names[0].startswith("-"):
            self.logger.info("Refused the arguments of export_openapi.py.")
            print(self.USAGE, file=sys.stderr)
            return 2
        argument = names[0].rstrip("/") or names[0]
        self.logger.debug("Exporting the OpenAPI document of %s.", argument)
        exporter = OpenapiExporter(self.logger)
        try:
            if not check:
                exporter.export(Path(argument).resolve(), argument)
                print(f"Wrote {argument}/openapi.json.")
                return 0
            current = exporter.is_current(Path(argument).resolve(), argument)
        except SEOpenapiError as error:
            self.logger.debug("Refused to export %s: %s.", argument, type(error).__name__)
            return 2
        if current:
            print(f"{argument}/openapi.json is the exported document.")
            return 0
        print(
            f"{argument}/openapi.json is not, byte for byte, the exported document. "  # noqa: E501
            f"Regenerate it with: uv run --package {Path(argument).name} python "
            f".github/scripts/api/export_openapi.py {argument}",
            file=sys.stderr,
        )
        return 1
