from __future__ import annotations

# Standard library imports
import importlib
import json
import os
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional

# First-party imports
from erp_ci.api.models.exceptions import SEOpenapiExportFailedError, SEOpenapiPackageCountError


class OpenapiExporter:
    """Write the committed OpenAPI document of a service from its FastAPI application (REQ-T05-01, D406, D419).

    Attributes:
        DOCUMENT (str): The file the document is written to, in the service folder.
        logger (Logger): Logger instance.

    Notes:
        - A service has no command line: its application serves its OpenAPI, and this class writes the committed
          copy. It finds the one package of ``<service folder>/src/``, changes the working folder to the service
          folder, imports ``<package>.api.app_factory``, calls ``AppFactory.create()`` and writes ``app.openapi()``,
          indented, unescaped, in UTF-8 and ending with a newline.
        - **The package comes from the environment** (``uv run --package <service>``), not from ``sys.path``: the
          export never edits the import path of the process.
        - **The document is deterministic, and CI holds it so** (TKT-6): a change to a committed document runs
          Playwright against the real images and regenerates the api-client, so a document whose bytes moved with
          no change to the API, from a hash seed, a set or a format, would cost a 15 to 27 minute run for nothing.
          ``render`` is the one place the text is made; ``is_current`` compares the committed bytes with it, never
          the parsed JSON, and ``python.yml`` runs it under two hash seeds for every service that commits a document.
        - **Any failure of the import or of the factory is reported**, whatever its type, because the service's own
          code runs here and the CI needs one line, not a traceback. Both failures are logged at ``ERROR``
          just before they are raised, with their message, and that log line is the one line the command leaves on
          stderr: the command prints nothing more for them.
    """

    DOCUMENT: ClassVar[str] = "openapi.json"

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the exporter.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _find_packages(self, folder: Path) -> List[str]:
        """List the packages of ``<folder>/src/``.

        Args:
            folder (Path): The service folder.

        Returns:
            List[str]: The package names, sorted.
        """
        self.logger.debug("Looking for the packages of %s.", folder.name)
        source = folder / "src"
        if not source.is_dir():
            self.logger.debug("%s has no src folder.", folder.name)
            return []
        return sorted(path.name for path in source.iterdir() if path.is_dir() and not path.name.startswith((".", "_")))

    ############################
    # Publicly Exposed Methods #
    ############################

    def render(self, folder: Path, argument: str) -> str:
        """Return the text of the OpenAPI document of the service, as it is committed.

        Args:
            folder (Path): The service folder, resolved.
            argument (str): The service folder as the caller wrote it, for the messages.

        Returns:
            str: ``app.openapi()``, indented, unescaped and ending with a newline.

        Raises:
            SEOpenapiPackageCountError: ``<folder>/src`` does not hold exactly one package.
            SEOpenapiExportFailedError: The import, the factory or the document failed.
        """
        packages = self._find_packages(folder)
        if len(packages) != 1:
            message = f"Expected one package under {argument}/src, found {len(packages)}."
            self.logger.error("%s", message)
            raise SEOpenapiPackageCountError(message)
        try:
            os.chdir(folder)
            module = importlib.import_module(f"{packages[0]}.api.app_factory")
            document = module.AppFactory.create().openapi()
            text = json.dumps(document, indent=2, ensure_ascii=False) + "\n"
        except Exception as error:
            message = f"Cannot export {argument}: {type(error).__name__}: {' '.join(str(error).split())}"
            self.logger.error("%s", message)
            raise SEOpenapiExportFailedError(message) from error
        self.logger.debug("Rendered the OpenAPI document of %s.", packages[0])
        return text

    def export(self, folder: Path, argument: str) -> None:
        """Write ``<folder>/openapi.json`` from the application of the service.

        Args:
            folder (Path): The service folder, resolved.
            argument (str): The service folder as the caller wrote it, for the messages.

        Raises:
            SEOpenapiPackageCountError: ``<folder>/src`` does not hold exactly one package.
            SEOpenapiExportFailedError: The import, the factory or the document failed.
        """
        text = self.render(folder, argument)
        (folder / self.DOCUMENT).write_text(text, encoding="utf-8", newline="\n")
        self.logger.info("Wrote the OpenAPI document of %s.", argument)

    def is_current(self, folder: Path, argument: str) -> bool:
        """Tell whether ``<folder>/openapi.json`` holds, byte for byte, what ``export`` would write now.

        Args:
            folder (Path): The service folder, resolved.
            argument (str): The service folder as the caller wrote it, for the messages.

        Returns:
            bool: True when the committed document exists and is the exact text; it is never written.

        Raises:
            SEOpenapiPackageCountError: ``<folder>/src`` does not hold exactly one package.
            SEOpenapiExportFailedError: The import, the factory or the document failed.
        """
        committed = folder / self.DOCUMENT
        text = self.render(folder, argument)
        current = committed.is_file() and committed.read_bytes() == text.encode("utf-8")
        if not current:
            self.logger.warning("The committed OpenAPI document of %s is not the exported one.", argument)
        return current
