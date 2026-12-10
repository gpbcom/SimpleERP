from __future__ import annotations

# Standard library imports
import argparse
import json
import sys
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional, Union

# First-party imports
from erp_ci.changes.change_discovery import ChangeDiscovery
from erp_ci.changes.change_selector import ChangeSelector
from erp_ci.commands.ci_command import CiCommand


class DetectChangesCommand(CiCommand):
    """The command ``detect_changes.py``: print what CI checks, from the changed paths on stdin (layout D576).

    Attributes:
        USAGE (str): What the command prints to stderr when its arguments are wrong.
        logger (Logger): Logger instance.

    Notes:
        The services are the ``backend/<service>/`` folders holding a ``Dockerfile``.

        Usage:
            git diff --name-only <base> <head> | python3 .github/scripts/changes/detect_changes.py [--root <repo root>]
            python3 .github/scripts/changes/detect_changes.py --all [--root <repo root>]

        It prints eight ``key=value`` lines for ``$GITHUB_OUTPUT``, in this order:

        - ``services``: a compact JSON list of the service folders to check;
        - ``packages``: a compact JSON list of the shared Python packages to check (``backend/models``,
          ``backend/shared/<lib>``, ``plugins/<plugin>``, ``sdk``);
        - ``typescript``: a compact JSON list of the front-end projects to check (``frontend/<app>``,
          ``frontend/portals/<portal>``, ``frontend/packages/<package>``), each with a ``package.json``;
        - ``repository``: ``true`` when the repository tests must run (``tests/``, ``.claude/``, ``.githooks/``,
          ``.github/``, ``qa/``, the data model and the entity pages of ``docs/specs/``);
        - ``images``: a compact JSON list of ``{"folder": ..., "name": ...}`` objects, one per folder with a
          ``Dockerfile`` that the change touches. The image is ``ghcr.io/<owner>/<repo>-<name>``;
        - ``terraform``: a compact JSON list of the ``infra/terraform/`` folders, at any depth, that hold a ``*.tf``
          file directly (hidden folders, ``_`` folders and ``tests`` folders are skipped). Any changed path under
          ``infra/terraform/`` selects all of them, because the modules are shared, and sets ``repository``;
        - ``helm``: ``true`` when ``infra/helm/Chart.yaml`` exists and a changed path is under ``infra/helm/`` or
          everything is selected. A change under ``infra/helm/`` also sets ``repository``, because the chart tests
          live in ``tests/infra/helm/``, but only once the umbrella chart exists;
        - ``e2e``: ``true`` when Playwright runs against the real images: a front-end image is selected (a change to
          a front end, a shared front-end package or a service's OpenAPI document), or everything is.

        A changed committed OpenAPI document of a service (``<service>/openapi.json``) selects, besides the service
        and its image, what a change under ``frontend/packages/`` selects: every front-end project with a
        ``package.json`` and every front-end image, so that the api-client's stale check runs on a regenerated
        document.

        A changed path under ``bruno/<name>/`` (the Bruno collections) selects the service ``<name>`` when it exists,
        and sets ``repository``, because the credential scan and the collections' freshness check run with the
        repository tests. ``bruno/`` alone, or a collection with no service, sets only ``repository``. No image is
        selected.

        A changed module of ``erp_models`` (``backend/models/src/erp_models/<module>``, or a test of
        ``backend/models/tests/`` that mirrors it) selects ``backend/models``, the packages that import the module, read
        from the imports of the tree given by ``--root``, every package that depends on them, and the images of the
        services among them. A module every package imports (``__init__.py``, ``base/``, the files of the top-level
        ``exceptions/``, ``catalogs/yaml_catalog.py``, ``catalogs/exceptions/``), a module the tree does not hold, and
        any other path under ``backend/models/`` select everything.

        A back-end catalogue that a front-end project's tests read (the error and refusal codes, which
        ``frontend/packages/i18n`` mirrors) also selects that project, when it exists.

        A shared path (the root lock files and manifests, ``backend/shared/``, ``compose.e2e.yaml``, ``.dockerignore``,
        ``.github/scripts/`` and the reusable workflows, ``terraform.yml`` and ``helm.yml`` included) selects everything
        that exists. ``--all`` does the same without reading stdin. A folder that does not exist yet is never listed, so
        every list is empty on a repository with no service and no front end.

        The eight ``key=value`` lines are written for ``$GITHUB_OUTPUT``, in this order: ``services``, ``packages``,
        ``typescript``, ``repository``, ``images`` (a list of ``{"folder": ..., "name": ...}``), ``terraform``,
        ``helm`` and ``e2e``. ``--all`` selects everything that exists without reading stdin.
    """

    USAGE: ClassVar[str] = "usage: detect_changes.py [--root <repo root>] [--all]"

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
        """Read the arguments: the root and the ``--all`` flag, or None when they are bad.

        Args:
            argv (List[str]): The command-line arguments, without the program name.

        Returns:
            Optional[argparse.Namespace]: The parsed arguments, or None when they are bad.
        """
        self.logger.debug("Reading the arguments of the change detection.")
        parser = argparse.ArgumentParser(add_help=False, allow_abbrev=False, exit_on_error=False)
        parser.add_argument("--root", type=Path, default=self.REPOSITORY)
        parser.add_argument("--all", action="store_true", dest="everything")
        try:
            args, unknown = parser.parse_known_args(argv)
        except argparse.ArgumentError:
            self.logger.warning("The arguments of the change detection are not valid.")
            return None
        self.logger.debug("Found %d unknown arguments.", len(unknown))
        return None if unknown else args

    def _read_paths(self, text: str) -> List[str]:
        """Split stdin into paths, ignoring blank lines and surrounding spaces.

        Args:
            text (str): The text read from standard input.

        Returns:
            List[str]: The paths.
        """
        return [line.strip() for line in text.splitlines() if line.strip()]

    def _compact(self, value: Union[List[str], List[Dict[str, str]]]) -> str:
        """Write ``value`` as compact JSON, on one line.

        Args:
            value (Union[List[str], List[Dict[str, str]]]): The list to write.

        Returns:
            str: The JSON text.
        """
        return json.dumps(value, separators=(",", ":"))

    ############################
    # Publicly Exposed Methods #
    ############################

    def handle(self, argv: List[str]) -> int:
        """Print the eight output lines for the changed paths on stdin.

        Args:
            argv (List[str]): ``[--root <repo root>] [--all]``.

        Returns:
            int: 0, or 2 when the arguments are wrong.
        """
        parsed = self._parse_args(argv)
        if parsed is None:
            self.logger.info("The arguments are wrong.")
            print(self.USAGE, file=sys.stderr)
            return 2
        discovery = ChangeDiscovery(parsed.root)
        paths = [] if parsed.everything else self._read_paths(sys.stdin.read())
        selection = ChangeSelector(discovery).select(paths, parsed.everything)
        print(f"services={self._compact(selection.services)}")
        print(f"packages={self._compact(selection.packages)}")
        print(f"typescript={self._compact(selection.typescript)}")
        print(f"repository={str(selection.repository).lower()}")
        images = [{"folder": folder, "name": discovery.image_name(folder)} for folder in selection.images]
        print(f"images={self._compact(images)}")
        print(f"terraform={self._compact(selection.terraform)}")
        print(f"helm={str(selection.helm).lower()}")
        print(f"e2e={str(selection.e2e).lower()}")
        return 0
