"""Generate the Bruno collection of a service from its committed OpenAPI document, and check it is fresh (D406).

Usage:
    python3 .github/scripts/api/bruno_collection.py generate --service backend/services/<name> [--root <repo root>]
    python3 .github/scripts/api/bruno_collection.py check --service backend/services/<name> [--root <repo root>]

The collection of a service lives in ``bruno/<name>/``. The generator owns only ``bruno.json``, ``collection.bru``
and ``requests/``: the hand-written tests, the environments and the ``.gitignore`` are never written, compared or
removed. One request file is written per operation of ``<service>/openapi.json``, in the folder of its first tag
(``default`` without a tag). A request holds the method, the URL, ``auth: none``, the parameters as disabled empty
entries and an empty JSON body: no example, default value or security scheme of the document is ever copied, so
that no credential reaches the collection (TEST-1, D426).

The output is deterministic: operations are sorted by path then method, with no timestamp and LF line endings.

``generate`` writes the files and removes the request files that are no longer generated. ``check`` compares in
memory and lists the missing, changed and unexpected files, then exits 1; with no collection it says there is
nothing to check and exits 0. Exit codes: 0 fresh or generated, 1 stale or an unreadable document, 2 bad arguments.
The work is ``BrunoCollectionCommand`` of ``erp_ci.api``.
"""

from __future__ import annotations

# Standard library imports
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from erp_ci.api.commands.bruno_collection_command import BrunoCollectionCommand

    sys.exit(BrunoCollectionCommand().main(sys.argv[1:]))
