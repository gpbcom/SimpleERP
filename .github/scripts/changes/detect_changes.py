"""Select what CI checks from the paths a push or a pull request changes (layout D438).

Usage:
    git diff --name-only <base> <head> | python3 .github/scripts/changes/detect_changes.py [--root <repo root>]
    python3 .github/scripts/changes/detect_changes.py --all [--root <repo root>]

It prints seven ``key=value`` lines for ``$GITHUB_OUTPUT``, in this order:

- ``services``: a compact JSON list of the ``backend/services/<service>`` folders to check;
- ``packages``: a compact JSON list of the shared Python packages to check (``backend/models``,
  ``backend/shared/<lib>``, ``plugins/<plugin>``, ``sdk``);
- ``typescript``: a compact JSON list of the front-end projects to check (``frontend/<app>``,
  ``frontend/portals/<portal>``, ``frontend/packages/<package>``), each with a ``package.json``;
- ``repository``: ``true`` when the repository tests must run (``tests/``, ``.claude/``, ``.githooks/``, ``.github/``);
- ``images``: a compact JSON list of ``{"folder": ..., "name": ...}`` objects, one per folder with a ``Dockerfile`` that
  the change touches. The image is ``ghcr.io/<owner>/<repo>-<name>``;
- ``terraform``: a compact JSON list of the ``infra/terraform/`` folders, at any depth, that hold a ``*.tf`` file
  directly (hidden folders, ``_`` folders and ``tests`` folders are skipped). Any changed path under
  ``infra/terraform/`` selects all of them, because the modules are shared, and sets ``repository``;
- ``helm``: ``true`` when ``infra/helm/Chart.yaml`` exists and a changed path is under ``infra/helm/`` or everything is
  selected. A change under ``infra/helm/`` also sets ``repository``, because the chart tests live in
  ``tests/infra/helm/``, but only once the umbrella chart exists.

A changed committed OpenAPI document of a service (``backend/services/<service>/openapi.json``) selects, besides the
service and its image, what a change under ``frontend/packages/`` selects: every front-end project with a
``package.json`` and every front-end image, so that the api-client's stale check runs on a regenerated document.

A changed path under ``bruno/<name>/`` (the Bruno collections) selects ``backend/services/<name>`` when that service
exists, and sets ``repository``, because the credential scan and the collections' freshness check run with the
repository tests. ``bruno/`` alone, or a collection with no service, sets only ``repository``. No image is selected.

A shared path (the root lock files and manifests, ``backend/models/``, ``backend/shared/``, ``compose.e2e.yaml``,
``.dockerignore``, ``.github/scripts/`` and the reusable workflows, ``terraform.yml`` and ``helm.yml`` included)
selects everything that exists. ``--all`` does the same without reading stdin. A folder that does not exist yet is
never listed, so every list is empty on a repository with no service and no front end.
The work is ``DetectChangesCommand`` of ``erp_ci.changes``.
"""

from __future__ import annotations

# Standard library imports
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from erp_ci.changes.commands.detect_changes_command import DetectChangesCommand

    sys.exit(DetectChangesCommand().main(sys.argv[1:]))
