from __future__ import annotations

# Standard library imports
import os
import re
import socket
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional, Tuple

# First-party imports
from erp_harness.checks.kinds.code_check import CodeCheck
from erp_harness.checks.kinds.infra.e2e.e2e_lock import E2eLock
from erp_harness.checks.kinds.infra.e2e.playwright_runs import PlaywrightRuns
from erp_harness.checks.kinds.infra.image_folders import ImageFolders
from erp_harness.checks.ticket_checks import TicketChecks
from erp_harness.checks.trees.clean_trees import CleanTrees
from erp_harness.layout.ci_selection import CiSelection


class E2eChecks(CodeCheck):
    """The end-to-end checks: the stack of ``compose.e2e.yaml`` started from the clean tree, and Playwright against it.

    Attributes:
        E2E_COMPOSE (str): The Compose file of the stack.
        E2E_TAG (str): The tag of every image the stack builds.
        E2E_APPS (Tuple[str, ...]): The ``e2e/`` folders of the front ends, as ``.github/scripts/playwright.sh``.
        COMPOSE_PORT (re.Pattern[str]): A published port of ``compose.e2e.yaml`` that a variable may move
            (``${ERP_PLATFORM_PORT:-8000}``).
        PLAYWRIGHT_CONFIG (str): The configuration of a front end's Playwright tests, from the front end's folder.
        folders (ImageFolders): Finds the image folders a change reaches.
        ci (CiSelection): CI's selection, which says whether CI runs Playwright for a change.
        lock (E2eLock): The machine-wide lock the whole step runs under.
        runs (PlaywrightRuns): Runs a front end's Playwright tests, with their serial retry.
        logger (Logger): Logger instance.

    Notes:
        - **It runs when CI runs Playwright for the change, and only then** (TKT-6): CI's selection
          (``detect_changes.py``, its ``e2e`` line) runs it when a front-end image is built, that is when a front end,
          a shared front-end package or a service's OpenAPI document changed, or a shared path such as
          ``compose.e2e.yaml``. A back-end change that leaves the API as it was no longer holds a ticket for the
          stack and Playwright, as it no longer holds a pull request; ``ci.yml`` runs them on every push to
          ``develop``. When CI's selection cannot run, the older, wider rule applies: an image folder,
          ``compose.e2e.yaml`` or a front end changed.
        - CI's images job starts the real images with ``compose.e2e.yaml`` and runs every front end's Playwright tests
          against them; the local checks did neither, so a broken stack or screen was found only after the push
          (LV-P0-11).
        - The images are built from the clean tree (``compose up --build``), named after this process
          (``erp-checks-<pid>-<name>:e2e``), and the stack runs under its own project name on free ports; the stack,
          its volumes and the images it built are removed whatever happened (TKT-27).
        - Each front end with an ``e2e/`` folder runs ``playwright test`` with ``ERP_E2E_BASE_URL`` set to its own
          published port (``ERP_<APP>_PORT``). Without ``docker``, or without ``compose.e2e.yaml`` in the tree, the
          check is not applicable; without ``pnpm``, the Playwright part is.
        - **One end-to-end step at a time on the machine** (T1.40): the whole step, from ``compose up`` to the removal
          of the images, runs under ``E2eLock``, ``<git common dir>/erp/locks/e2e.lock``, so that two tickets' checks
          run theirs one after the other. Playwright runs on ``PlaywrightRuns.WORKERS`` workers, and its failed tests
          once more serially; a test that passes then is flaky, not failed, and tests that ran out of time twice on an
          overloaded machine are the environment's fault (TKT-6, TKT-16).
    """

    E2E_COMPOSE: ClassVar[str] = "compose.e2e.yaml"
    E2E_TAG: ClassVar[str] = "e2e"
    E2E_APPS: ClassVar[Tuple[str, ...]] = ("frontend/*/e2e", "frontend/portals/*/e2e")
    COMPOSE_PORT: ClassVar[re.Pattern[str]] = re.compile(r"\$\{(ERP_[A-Z0-9_]+_PORT):-(\d+)\}")
    PLAYWRIGHT_CONFIG: ClassVar[str] = "e2e/playwright.config.ts"

    def __init__(
        self,
        folders: Optional[ImageFolders] = None,
        lock: Optional[E2eLock] = None,
        runs: Optional[PlaywrightRuns] = None,
        ci: Optional[CiSelection] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Create the end-to-end checks.

        Args:
            folders (Optional[ImageFolders]): Finds the image folders. Defaults to a new one.
            lock (Optional[E2eLock]): The machine-wide lock of the step. Defaults to the repository's.
            runs (Optional[PlaywrightRuns]): Runs the Playwright tests. Defaults to new ones.
            ci (Optional[CiSelection]): CI's selection. Defaults to the one of the tree checked.
            logger (Optional[Logger]): Logger instance.
        """
        self.folders = folders if folders else ImageFolders()
        self.lock = lock if lock else E2eLock()
        self.runs = runs if runs else PlaywrightRuns()
        self.logger = logger if logger else getLogger(__name__)
        self.ci = ci if ci else CiSelection(logger=self.logger)

    ############################
    # Internal Helpers Methods #
    ############################

    def _playwright(self, checks: TicketChecks, env: Dict[str, str], ports: Dict[str, str]) -> None:
        """Install the dependencies, then run each front end's Playwright tests against the stack started.

        Args:
            checks (TicketChecks): The checks of the ticket.
            env (Dict[str, str]): The variables of the stack.
            ports (Dict[str, str]): The free port of each published port of the stack.
        """
        root = checks.root
        apps = self.e2e_apps(root)
        if not apps:
            self.logger.debug("No front end has an e2e/ folder: Playwright is skipped.")
            checks.skip("playwright", "no front end has an e2e/ folder")
            return
        if checks.runner.which("pnpm") is None:
            self.logger.warning("pnpm is not installed on the PATH: Playwright is skipped.")
            checks.skip("playwright", "pnpm is not installed on the PATH")
            return
        if "pnpm install" not in checks.passed and not checks.check(
            "pnpm install", ["pnpm", "install", "--frozen-lockfile"], "pnpm-lock.yaml"
        ):
            self.logger.info("The dependencies are not installed: Playwright is not run.")
            return
        for app in apps:
            port = ports.get(f"ERP_{Path(app).name.upper().replace('-', '_')}_PORT")
            app_env = {**env, "ERP_E2E_BASE_URL": f"http://localhost:{port}"} if port else env
            config = ["--config", self.PLAYWRIGHT_CONFIG] if (root / app / self.PLAYWRIGHT_CONFIG).is_file() else []
            playwright = ["pnpm", "--dir", app, "exec", "playwright"]
            if checks.check(
                f"playwright install {app}", [*playwright, "install", "chromium"], f"{app}/e2e", env=app_env
            ):
                self.runs.test_app(checks, f"playwright {app}", [*playwright, "test", *config], f"{app}/e2e", app_env)
        self.logger.info("Ran the Playwright tests of %d front ends.", len(apps))

    ############################
    # Publicly Exposed Methods #
    ############################

    def e2e_changed(self, changed: List[str], root: Path) -> bool:
        """Tell whether a change reaches the end-to-end tests, as CI's selection decides.

        Args:
            changed (List[str]): The files the ticket changed.
            root (Path): The tree the checks run in.

        Returns:
            bool: CI's ``e2e`` answer; without one, True when an image folder, ``compose.e2e.yaml`` or a front end
            changed.
        """
        selected = self.ci.e2e(root, changed)
        if selected is not None:
            self.logger.debug("CI's selection runs Playwright for this change: %s.", selected)
            return selected
        return bool(self.folders.image_folders(changed, root)) or any(
            name == self.E2E_COMPOSE or name.startswith("frontend/") for name in changed
        )

    def free_port(self) -> int:
        """Return a TCP port of this machine that nothing listens on now.

        Returns:
            int: The port.
        """
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as probe:
            probe.bind(("127.0.0.1", 0))
            return int(probe.getsockname()[1])

    def e2e_ports(self, root: Path) -> Dict[str, str]:
        """Return a free port for each published port of ``compose.e2e.yaml`` that a variable may move.

        Args:
            root (Path): The tree the checks run in.

        Returns:
            Dict[str, str]: The free port of each variable, by name.

        Notes:
            A stack started on the default ports would clash with a service the person runs on the laptop, or with the
            stack of another ticket's checks.
        """
        text = (root / self.E2E_COMPOSE).read_text(encoding="utf-8")
        ports = {name: str(self.free_port()) for name in sorted({name for name, _ in self.COMPOSE_PORT.findall(text)})}
        self.logger.debug("Found %d free ports for the e2e stack.", len(ports))
        return ports

    def e2e_apps(self, root: Path) -> List[str]:
        """Return the front ends that have Playwright tests (an ``e2e/`` folder), as ``.github/scripts/playwright.sh``.

        Args:
            root (Path): The tree the checks run in.

        Returns:
            List[str]: The front-end folders, sorted.
        """
        return sorted(
            str(path.parent.relative_to(root))
            for pattern in self.E2E_APPS
            for path in root.glob(pattern)
            if path.is_dir()
        )

    def apply(self, checks: TicketChecks, changed: List[str]) -> None:
        """Start the stack of ``compose.e2e.yaml`` and run Playwright against it, as CI's e2e job does.

        Args:
            checks (TicketChecks): The checks of the ticket.
            changed (List[str]): The files the ticket changed.
        """
        name = "e2e"
        root = checks.root
        if not self.e2e_changed(changed, root):
            checks.skip(name, "CI runs no Playwright for this change: no front end, OpenAPI document or stack changed")
            return
        if not (root / self.E2E_COMPOSE).is_file():
            checks.skip(name, f"no {self.E2E_COMPOSE} in the tree yet")
            return
        if checks.runner.which("docker") is None:
            checks.skip(name, "docker not installed on the PATH")
            return
        prefix = f"{CleanTrees.TREE_PREFIX}{os.getpid()}"
        ports = self.e2e_ports(root)
        env = {"ERP_IMAGE_PREFIX": prefix, "ERP_IMAGE_TAG": self.E2E_TAG, **ports}
        compose = ["docker", "compose", "-p", f"{prefix}-e2e", "-f", self.E2E_COMPOSE]
        with self.lock.held(checks.repository, checks.ticket):
            try:
                if checks.check(
                    "compose up", [*compose, "up", "--build", "--detach", "--wait"], self.E2E_COMPOSE, env=env
                ):
                    self._playwright(checks, env, ports)
            finally:
                _, images = checks.runner.run([*compose, "config", "--images"], root, env)
                checks.runner.run([*compose, "down", "--volumes", "--remove-orphans"], root, env)
                for image in sorted({line.strip() for line in images.splitlines() if line.strip().startswith(prefix)}):
                    checks.runner.run(["docker", "image", "rm", "--force", image], root)
                self.logger.debug("Removed the end-to-end stack %s.", prefix)
