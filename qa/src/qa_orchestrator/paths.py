from __future__ import annotations

import os
from pathlib import Path
from typing import ClassVar, Optional


class QaRoot:
    """Find the QA root: the ``qa/`` folder that holds the design document and the fleet's ``pyproject.toml``.

    Attributes:
        MARKER (str): The file that marks the root.
        ENVIRONMENT (str): The variable that names the root explicitly.
    """

    MARKER: ClassVar[str] = "docs/SIMPLEERP-QA-FLEET.md"
    ENVIRONMENT: ClassVar[str] = "QA_ROOT"

    def find(self, start: Optional[Path] = None) -> Path:
        """Return the QA root.

        Args:
            start (Optional[Path]): Where to start looking up; the working directory by default.

        Returns:
            Path: ``$QA_ROOT`` when set, else the first folder from ``start`` up that holds ``MARKER``, else the
                folder this package is installed from.

        Raises:
            FileNotFoundError: When no folder holds the design document.
        """
        explicit = os.environ.get(self.ENVIRONMENT)
        candidates = [Path(explicit)] if explicit else []
        here = (start if start else Path.cwd()).resolve()
        candidates += [here, *here.parents, Path(__file__).resolve().parents[2]]
        for folder in candidates:
            if (folder / self.MARKER).is_file():
                return folder
        raise FileNotFoundError(f"No QA root: no folder above {here} holds {self.MARKER}. Set {self.ENVIRONMENT}.")
