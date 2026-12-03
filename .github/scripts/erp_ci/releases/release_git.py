from __future__ import annotations

# Standard library imports
import re
import subprocess
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional

# First-party imports
from erp_ci.releases.models.change import Change
from erp_ci.releases.models.delivered_ticket import DeliveredTicket
from erp_ci.releases.models.exceptions import SEReleaseGitFailed, SEReleaseVersionInvalid


class ReleaseGit:
    """What a release reads from git: its version, the release before it, the changes and the tickets since (TKT-26).

    Attributes:
        VERSION (re.Pattern[str]): A release version or tag, ``x.y.z`` or ``vx.y.z``.
        TICKET (re.Pattern[str]): The start of the subject of a ticket's commit.
        PULL_REQUEST (re.Pattern[str]): The ``(#12)`` that ends the subject of a squashed or merged pull request.
        SPEC_LINK (re.Pattern[str]): A link of a ``TICKET.md`` to a feature, use case, business rule or requirement.
        MERGE_PREFIX (re.Pattern[str]): The subject of a merge of a branch into ``develop``.
        KIND_OF_PREFIX (Dict[str, str]): The group of a commit, by the word its subject or its merge starts with.
        REMOTE_MASTER (str): The branch the first release starts after when no tag exists yet.
        FIRST_VERSION (str): The version of the first release.
        root (Path): The repository read.
        logger (Logger): Logger instance.

    Notes:
        A git command that fails raises ``SEReleaseGitFailed``, a ``RuntimeError``, so that it is never reported as
        a clean exit: only ``previous_release`` recovers from one.
    """

    VERSION: ClassVar[re.Pattern[str]] = re.compile(r"^v?(\d+)\.(\d+)\.(\d+)$")
    TICKET: ClassVar[re.Pattern[str]] = re.compile(r"^(T\d{1,2}\.\d{2}|\[GH-\d+\])[: ]")
    PULL_REQUEST: ClassVar[re.Pattern[str]] = re.compile(r"\(#(\d+)\)\s*$")
    SPEC_LINK: ClassVar[re.Pattern[str]] = re.compile(
        r"\[((?:[^\w\s\[\]]+\s)?(?:F\d+|(?:UC|BR)-(?:F\d+|SC\d{2})-\d{2}|REQ-T\d{2}-\d{2}): [^\]]+)\]"
    )
    MERGE_PREFIX: ClassVar[re.Pattern[str]] = re.compile(r"^(?P<kind>[^:]+): merge (?P<branch>\S+) into develop")
    KIND_OF_PREFIX: ClassVar[Dict[str, str]] = {
        "harness": "harness",
        "board": "harness",
        "specs": "specs",
        "ci": "ci",
        "fix": "ci",
        "release": "ci",
    }
    REMOTE_MASTER: ClassVar[str] = "origin/master"
    FIRST_VERSION: ClassVar[str] = "0.1.0"

    def __init__(self, root: Path, logger: Optional[Logger] = None) -> None:
        """Create the reader of one repository.

        Args:
            root (Path): The repository.
            logger (Optional[Logger]): Logger instance.
        """
        self.root = root
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _kind_of(self, subject: str, merge_kind: str) -> str:
        """Return the group of a commit, from its subject or the prefix of its merge.

        Args:
            subject (str): The subject of the commit.
            merge_kind (str): The prefix of the merge that brought the commit, possibly empty.

        Returns:
            str: The group of the commit: ``ticket``, one of the known prefixes, or ``other``.
        """
        self.logger.debug("Classifying a change of kind %s.", merge_kind)
        if self.TICKET.match(subject) or self.TICKET.match(merge_kind + " "):
            return "ticket"
        for word in (subject.split(":", 1)[0], merge_kind):
            found = self.KIND_OF_PREFIX.get(word.strip().lower())
            if found:
                return found
        return "other"

    ############################
    # Publicly Exposed Methods #
    ############################

    def git(self, *args: str) -> str:
        """Run git in the repository and return its output.

        Args:
            *args (str): The arguments of git.

        Returns:
            str: The standard output, without its trailing white space.

        Raises:
            SEReleaseGitFailed: Git exited with an error.
        """
        result = subprocess.run(["git", *args], cwd=self.root, capture_output=True, text=True, check=False)
        if result.returncode != 0:
            self.logger.error("git %s ended with exit code %d.", args[0] if args else "", result.returncode)
            raise SEReleaseGitFailed(f"git {' '.join(args)} failed: {result.stderr.strip()}")
        return result.stdout.strip()

    def tags(self) -> List[str]:
        """Return the release tags, newest version first.

        Returns:
            List[str]: The release tags, newest version first.
        """
        self.logger.debug("Listing the release tags.")
        listed = self.git("tag", "--list", "v*", "--sort=-v:refname").splitlines()
        return [tag for tag in listed if self.VERSION.match(tag)]

    def next_version(self, requested: str) -> str:
        """Return the version to release: the requested one, or the next minor after the last tag.

        Args:
            requested (str): The version asked for, empty to take the next minor one.

        Returns:
            str: The version, ``x.y.z``.

        Raises:
            SEReleaseVersionInvalid: The requested version is not ``x.y.z``.
        """
        if requested:
            match = self.VERSION.match(requested.strip())
            if not match:
                self.logger.error("The requested version is not x.y.z.")
                raise SEReleaseVersionInvalid(f"Invalid version: {requested!r}. Must be x.y.z.")
            return ".".join(match.groups())
        existing = self.tags()
        if not existing:
            return self.FIRST_VERSION
        last = self.VERSION.match(existing[0])
        assert last is not None
        major, minor, _ = (int(part) for part in last.groups())
        return f"{major}.{minor + 1}.0"

    def previous_release(self) -> Optional[str]:
        """Return the commit the release starts after: the last tag, else ``origin/master``, else none.

        Returns:
            Optional[str]: The last tag, else the commit of ``origin/master``, else None.
        """
        existing = self.tags()
        if existing:
            return existing[0]
        try:
            return self.git("rev-parse", "--verify", "--quiet", self.REMOTE_MASTER)
        except SEReleaseGitFailed:
            self.logger.info("There is no release before this one.")
            return None

    def changes(self, since: Optional[str]) -> List[Change]:
        """Return every commit merged into ``HEAD`` since ``since``, through its pull request when it had one.

        Args:
            since (Optional[str]): The previous release, or ``None`` for the whole history.

        Returns:
            List[Change]: The changes, oldest merge last as ``git log`` lists them.
        """
        span = f"{since}..HEAD" if since else "HEAD"
        found: List[Change] = []
        for line in self.git("log", "--first-parent", "--format=%H %P%x09%s", span).splitlines():
            hashes, subject = line.split("\t", 1)
            commit, *parents = hashes.split()
            number = self.PULL_REQUEST.search(subject)
            pull_request = int(number.group(1)) if number else None
            merge = self.MERGE_PREFIX.match(subject)
            if len(parents) < 2:
                found.append(Change(subject, self._kind_of(subject, ""), pull_request))
                continue
            merge_kind = merge.group("kind") if merge else ""
            inner = self.git("log", "--no-merges", "--reverse", "--format=%s", f"{parents[0]}..{commit}").splitlines()
            for text in inner or [subject]:
                found.append(Change(text, self._kind_of(text, merge_kind), pull_request))
        self.logger.debug("Read %d changes since %s.", len(found), since or "the first commit")
        return found

    def delivered_tickets(self, since: Optional[str]) -> List[DeliveredTicket]:
        """Return the tickets whose ``EXPLAIN.md`` arrived since ``since``.

        Args:
            since (Optional[str]): The previous release, or ``None`` for the whole history.

        Returns:
            List[DeliveredTicket]: Each ticket with its title and the specification pages it links.
        """
        self.logger.debug("Listing the tickets delivered since %s.", since or "the first commit")
        now = set(self.git("ls-tree", "-r", "--name-only", "HEAD", "docs/tickets").splitlines())
        before = set(self.git("ls-tree", "-r", "--name-only", since, "docs/tickets").splitlines()) if since else set()
        found: List[DeliveredTicket] = []
        for name in sorted(now - before):
            parts = name.split("/")
            if len(parts) != 4 or parts[3] != "EXPLAIN.md":
                continue
            ticket = parts[2]
            text = (self.root / "docs" / "tickets" / ticket / "TICKET.md").read_text(encoding="utf-8")
            title = next(
                (line[2:].split(":", 1)[-1].strip() for line in text.splitlines() if line.startswith("# ")), ""
            )
            found.append(DeliveredTicket(ticket, title, list(dict.fromkeys(self.SPEC_LINK.findall(text)))))
        return found
