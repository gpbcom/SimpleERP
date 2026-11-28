"""Write the committed OpenAPI document of a service (REQ-T05-01, D406, D419).

Usage:
    uv run --package <service> python .github/scripts/api/export_openapi.py <service folder>

A service has no command line: its FastAPI application serves its OpenAPI, and this script writes the committed copy.
It finds the one package of ``<service folder>/src/``, changes the working folder to the service folder, imports
``<package>.api.app_factory``, calls ``AppFactory.create()`` and writes ``app.openapi()`` to
``<service folder>/openapi.json``, indented, unescaped, in UTF-8 and ending with a newline.

It prints ``Wrote <service folder>/openapi.json.`` and exits 0. It exits 2 with one line on stderr for a missing
argument, a folder without exactly one package, or a failed import or factory. It never prints the document.
The work is ``ExportOpenapiCommand`` of ``erp_ci.api``.
"""

from __future__ import annotations

# Standard library imports
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from erp_ci.api.commands.export_openapi_command import ExportOpenapiCommand

    sys.exit(ExportOpenapiCommand().main(sys.argv[1:]))
