from __future__ import annotations

import os
from pathlib import Path
from typing import Dict, Tuple

from tests.harness.ticket_tree.helpers import SHARED_BRANCH, TICKET_TITLE, environment, git, make_repo
from tests.harness.tidy_staged.helpers import fake_uvx

GRAPH = "backend/.graphify/graph.svg"
REPORT = "backend/.graphify/GRAPH_REPORT.md"
PROJECT_GRAPH = "backend/svc/.graphify/graph.svg"
BASE_CODE = "backend/svc/src/erp_svc/base.py"
MINE = "backend/svc/src/erp_svc/mine.py"
NOTES = "notes.txt"
AUTHOR = "Ada <ada@example.org>"
BODY = "Tasks: K01.\n\nSigned-off-by: Ada <ada@example.org>\nCo-Authored-By: Claude <noreply@anthropic.com>"
BACKEND: Dict[str, str] = {
    "backend/README.md": "# Back end\n",
    "backend/svc/README.md": "# Service\n",
    BASE_CODE: "BASE = 1\n",
    GRAPH: "<svg>the first graph</svg>\n",
    REPORT: "# the first report\n",
    PROJECT_GRAPH: "<svg>the service's first graph</svg>\n",
    NOTES: "one\ntwo\nthree\n",
}


def write(root: Path, files: Dict[str, str]) -> None:
    for name, text in files.items():
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        (root / name).write_text(text, encoding="utf-8")


def with_uvx(tmp_path: Path) -> Dict[str, str]:
    """Return the environment that finds the stand-in ``uvx``, which draws a graph, first on the PATH."""
    return {**environment(), "PATH": f"{fake_uvx(tmp_path)}{os.pathsep}{os.environ['PATH']}"}


def develop_moves(tmp_path: Path, files: Dict[str, str]) -> str:
    """Commit ``files`` on develop in another clone, push it, and return the new develop commit."""
    other = tmp_path / "other"
    if not other.exists():
        git(tmp_path, "clone", "-q", "-b", "develop", str(tmp_path / "remote.git"), str(other))
    write(other, files)
    git(other, "add", "-A")
    git(other, "commit", "-q", "-m", "a pull request merged on develop")
    git(other, "push", "-q", "origin", "develop")
    return git(other, "rev-parse", "HEAD")


def published(tmp_path: Path, mine: Dict[str, str]) -> Tuple[Path, Path]:
    """Return a main checkout whose ticket commit, holding ``mine``, is pushed on the shared branch, and the remote."""
    main = make_repo(tmp_path)
    write(main, BACKEND)
    git(main, "add", "-A", "--", "backend", NOTES)
    git(main, "commit", "-q", "-m", "the back end")
    remote = tmp_path / "remote.git"
    git(tmp_path, "init", "-q", "--bare", "-b", "develop", str(remote))
    git(main, "remote", "add", "origin", str(remote))
    git(main, "push", "-q", "origin", "develop")
    git(main, "checkout", "-q", "-b", SHARED_BRANCH)
    write(main, mine)
    git(main, "add", "-A")
    git(main, "commit", "-q", "--author", AUTHOR, "-m", TICKET_TITLE, "-m", BODY)
    git(main, "push", "-q", "origin", SHARED_BRANCH)
    return main, remote


def other_tickets_work(main: Path) -> Dict[str, str]:
    """Write another running ticket's uncommitted work in the main checkout, and return it."""
    work = {"a.txt": "a\nb\nc\nanother ticket's line\n", "theirs.txt": "another ticket's new file\n"}
    write(main, work)
    return work


def checkout_state(main: Path) -> Tuple[str, str, Dict[str, str]]:
    """Return the branch's commit, the status and the files of the main checkout that are not in the git folder."""
    files = {
        path.relative_to(main).as_posix(): path.read_text(encoding="utf-8")
        for path in sorted(main.rglob("*"))
        if path.is_file() and ".git" not in path.relative_to(main).parts
    }
    return git(main, "rev-parse", SHARED_BRANCH), git(main, "status", "--porcelain"), files
