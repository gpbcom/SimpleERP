from __future__ import annotations

# Standard library imports
import os
import re
import time
from logging import Logger, getLogger
from typing import ClassVar, List, Optional, Tuple

# First-party imports
from erp_harness.checks.kinds.code_check import CodeCheck
from erp_harness.checks.kinds.infra.image_folders import ImageFolders
from erp_harness.checks.ticket_checks import TicketChecks
from erp_harness.checks.trees.clean_trees import CleanTrees


class TrivyChecks(CodeCheck):
    """The scan of each changed image with Trivy, built from the clean tree as CI's images job builds it (TKT-6).

    Attributes:
        IMAGE_TAG (str): The tag of every image built for a scan.
        TRIVY_SCAN (Tuple[str, ...]): The scan of CI's images job (``.github/workflows/images.yml``), word for word:
            a fixed HIGH or CRITICAL vulnerability fails it.
        SLUG (re.Pattern[str]): The characters of a folder's name that its image's name leaves out.
        REFRESH_ARG (str): The build argument that each Dockerfile declares just before its OS package upgrade.
        folders (ImageFolders): Finds the image folders a change reaches.
        logger (Logger): Logger instance.

    Notes:
        - CI's images job scans every image it builds with Trivy, and the local checks did not: a vulnerable image was
          found only in CI (#894).
        - Each image is tagged after this process (``erp-checks-<pid>-<folder>:scan``) and removed whatever the build
          and the scan gave (TKT-27). A failure of either goes to the folder's ``Dockerfile``.
        - **Each build passes ``OS_PACKAGES_REFRESH``, new on every build, as CI's images job does.** Without it,
          Docker reused the cached layer of the OS package upgrade, and the scan of T1.46 failed on an openssl that
          Debian had already fixed (2026-12-04, L-68).
        - Without ``docker`` or ``trivy`` on the ``PATH``, the scan is not applicable: a missing tool is never a
          failure.
    """

    IMAGE_TAG: ClassVar[str] = "scan"
    TRIVY_SCAN: ClassVar[Tuple[str, ...]] = (
        "trivy",
        "image",
        "--severity",
        "HIGH,CRITICAL",
        "--ignore-unfixed",
        "--exit-code",
        "1",
    )
    SLUG: ClassVar[re.Pattern[str]] = re.compile(r"[^a-z0-9]+")
    REFRESH_ARG: ClassVar[str] = "OS_PACKAGES_REFRESH"

    def __init__(self, folders: Optional[ImageFolders] = None, logger: Optional[Logger] = None) -> None:
        """Create the scan.

        Args:
            folders (Optional[ImageFolders]): Finds the image folders. Defaults to a new one.
            logger (Optional[Logger]): Logger instance.
        """
        self.folders = folders if folders else ImageFolders()
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    def apply(self, checks: TicketChecks, changed: List[str]) -> None:
        """Build the image of each changed image folder from the clean tree, scan it as CI does, then remove it.

        Args:
            checks (TicketChecks): The checks of the ticket.
            changed (List[str]): The files the ticket changed.
        """
        folders = self.folders.image_folders(changed, checks.root)
        if not folders:
            checks.skip("trivy", "no image folder changed (a folder with a Dockerfile)")
            return
        missing = [tool for tool in ("docker", "trivy") if checks.runner.which(tool) is None]
        if missing:
            checks.skip("trivy", f"{' and '.join(missing)} not installed on the PATH")
            return
        for folder in folders:
            dockerfile = f"{folder}/Dockerfile"
            slug = self.SLUG.sub("-", folder.lower()).strip("-")
            image = f"{CleanTrees.TREE_PREFIX}{os.getpid()}-{slug}:{self.IMAGE_TAG}"
            try:
                refresh = f"{self.REFRESH_ARG}={os.getpid()}-{time.time_ns()}"
                build = ["docker", "build", "--build-arg", refresh, "-f", dockerfile, "-t", image, "."]
                if checks.check(f"docker build {folder}", build, dockerfile, route=False):
                    checks.check(f"trivy {folder}", [*self.TRIVY_SCAN, image], dockerfile, route=False)
            finally:
                checks.runner.run(["docker", "image", "rm", "--force", image], cwd=checks.root)
        self.logger.debug("Scanned %d images.", len(folders))
