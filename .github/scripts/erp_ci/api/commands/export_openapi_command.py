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
    """The command ``export_openapi.py``: write the committed OpenAPI document of a service (REQ-T05-01, D406).

    Write the committed OpenAPI document of a service (REQ-T05-01, D406, D419).

    Usage:
        uv run --package <service> python .github/scripts/api/export_openapi.py <service folder>

    A service has no command line: its FastAPI application serves its OpenAPI, and this script writes the committed
    copy. It finds the one package of ``<service folder>/src/``, changes the working folder to the service folder,
    imports ``<package>.api.app_factory``, calls ``AppFactory.create()`` and writes ``app.openapi()`` to ``<service
    folder>/openapi.json``, indented, unescaped, in UTF-8 and ending with a newline.

    It prints ``Wrote <service folder>/openapi.json.`` and exits 0. It exits 2 with one line on stderr for a missing
    argument, a folder without exactly one package, or a failed import or factory. It never prints the document.

    Attributes:
        USAGE (str): What the command prints to stderr when its arguments are wrong.
        logger (Logger): Logger instance.

    Notes:
        It prints ``Wrote <service folder>/openapi.json.`` and exits 0. It exits 2 with one line on stderr for a
        missing argument, a folder without exactly one package, or a failed import or factory. It never prints the
        document.
    """

    USAGE: ClassVar[str] = "Usage: export_openapi.py <service folder>"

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
        """Export the OpenAPI document of the service named on the command line.

        Args:
            argv (List[str]): The service folder.

        Returns:
            int: 0 once the document is written, 2 otherwise.
        """
        if len(argv) != 1:
            print(self.USAGE, file=sys.stderr)
            return 2
        argument = argv[0].rstrip("/") or argv[0]
        try:
            OpenapiExporter().export(Path(argument).resolve(), argument)
        except SEOpenapiError as error:
            print(str(error), file=sys.stderr)
            return 2
        print(f"Wrote {argument}/openapi.json.")
        return 0
