from __future__ import annotations

# Standard library imports
from dataclasses import dataclass
from pathlib import Path
from typing import List, Optional


@dataclass(frozen=True)
class DraftOptions:
    """The command line of ``draft_pull_request.py``, once parsed.

    Attributes:
        repo (str): The repository, ``owner/name``.
        branch (str): The head branch of the pull request.
        base (str): The branch the pull request targets.
        verification_file (str): The verification record, JSON.
        summary_file (str): The release engineer's summary, JSON.
        body_file (str): Where the body is written.
        checkpoint_file (Optional[str]): The run checkpoint, JSON.
        frontend (bool): Whether the ticket is a FRONTEND one.
        screenshots (List[str]): The screenshots, as paths of the repository.
        template_file (Optional[str]): The template, or ``None`` for the default.
        repository (Path): The repository that holds the script, where the default template is looked for last.
    """

    repo: str
    branch: str
    base: str
    verification_file: str
    summary_file: str
    body_file: str
    checkpoint_file: Optional[str]
    frontend: bool
    screenshots: List[str]
    template_file: Optional[str]
    repository: Path
