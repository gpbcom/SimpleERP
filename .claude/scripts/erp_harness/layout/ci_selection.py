from __future__ import annotations

# Standard library imports
import json
import subprocess
import sys
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional

# First-party imports
from erp_harness.models.json_types import JsonTypes


class CiSelection:
    """CI's selection of what a change checks, read from ``detect_changes.py`` (TKT-6, TKT-13).

    Attributes:
        DETECT_CHANGES (str): CI's selection of the changed parts, relative to the root of a tree.
        TYPESCRIPT (str): The key of CI's selection that lists the front-end projects to check.
        E2E (str): The key of CI's selection that says whether Playwright runs against the real images.
        TIMEOUT_S (int): How long CI's selection may run.
        scripts (Optional[Path]): The tree whose ``detect_changes.py`` runs, or None for the tree checked.
        failure (Optional[str]): The name of the error that kept the last selection from running, or None.
        logger (Logger): Logger instance.

    Notes:
        - **The harness asks CI rather than copying its rules**, so that the verifier (``checks.py``), the hook of
          TKT-13 and CI select the same parts for one change: a ticket that changed only
          ``backend/models/conf/catalogs/error-codes.yaml`` passed ``checks.py`` and failed CI in
          ``frontend/packages/i18n`` (T1.39), because ``checks.py`` ran no front-end check for a back-end change.
        - A harness file imports only the standard library, ``yaml`` and its own package (``tests/conventions/``),
          so CI's selection is run as CI runs it, ``detect_changes.py --root <tree>`` with the changed paths on
          stdin, and its ``key=value`` lines are read back.
        - By default the script of the tree checked runs, so that a ticket that changes CI's selection is checked by
          its own rule; a tree without the script selects nothing.
    """

    DETECT_CHANGES: ClassVar[str] = ".github/scripts/changes/detect_changes.py"
    TYPESCRIPT: ClassVar[str] = "typescript"
    E2E: ClassVar[str] = "e2e"
    TIMEOUT_S: ClassVar[int] = 600

    def __init__(self, scripts: Optional[Path] = None, logger: Optional[Logger] = None) -> None:
        """Create the selection.

        Args:
            scripts (Optional[Path]): The tree whose ``detect_changes.py`` runs. Defaults to the tree checked.
            logger (Optional[Logger]): Logger instance.
        """
        self.scripts = scripts
        self.failure: Optional[str] = None
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    def select(self, root: Path, files: List[str]) -> JsonTypes.Object:
        """Return what CI selects for these files, each key with its JSON value.

        Args:
            root (Path): The tree checked.
            files (List[str]): The changed files, relative to the root of the tree.

        Returns:
            JsonTypes.Object: Each key CI's selection prints, with its JSON value; nothing when no file changed, the
            script is missing or it failed.
        """
        self.failure = None
        script = (self.scripts if self.scripts is not None else root) / self.DETECT_CHANGES
        if not script.is_file() or not files:
            self.logger.debug("CI's selection not run: %d files, script found %s.", len(files), script.is_file())
            return {}
        try:
            result = subprocess.run(
                [sys.executable, str(script), "--root", str(root)],
                cwd=root,
                input="\n".join(files),
                capture_output=True,
                text=True,
                timeout=self.TIMEOUT_S,
                check=False,
            )
        except (OSError, subprocess.TimeoutExpired) as error:
            self.failure = type(error).__name__
            self.logger.info("%s did not run (%s).", self.DETECT_CHANGES, self.failure)
            return {}
        if result.returncode != 0:
            self.logger.warning("%s failed with exit code %d.", self.DETECT_CHANGES, result.returncode)
            return {}
        selected: JsonTypes.Object = {}
        for line in result.stdout.splitlines():
            key, _, value = line.partition("=")
            try:
                selected[key] = json.loads(value)
            except json.JSONDecodeError:
                continue
        self.logger.debug("CI's selection read for %d files.", len(files))
        return selected

    def typescript(self, root: Path, files: List[str]) -> List[str]:
        """Return the front-end projects CI checks for these files.

        Args:
            root (Path): The tree checked.
            files (List[str]): The changed files, relative to the root of the tree.

        Returns:
            List[str]: The folders of the front-end projects, as CI lists them.
        """
        value = self.select(root, files).get(self.TYPESCRIPT)
        folders = [str(folder) for folder in value] if isinstance(value, list) else []
        self.logger.debug("CI checks %d front-end projects for %d files.", len(folders), len(files))
        return folders

    def e2e(self, root: Path, files: List[str]) -> Optional[bool]:
        """Tell whether CI runs Playwright against the real images for these files.

        Args:
            root (Path): The tree checked.
            files (List[str]): The changed files, relative to the root of the tree.

        Returns:
            Optional[bool]: CI's answer, or ``None`` when its selection did not run or has no ``e2e`` line (a tree
            older than it), for the caller to decide.
        """
        value = self.select(root, files).get(self.E2E)
        answer = value if isinstance(value, bool) else None
        self.logger.debug("CI's e2e answer for %d files is %s.", len(files), answer)
        return answer
