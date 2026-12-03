from __future__ import annotations

# Standard library imports
import argparse
import json
import sys
from logging import Logger
from pathlib import Path, PurePosixPath
from typing import ClassVar, List, Optional, Tuple

# First-party imports
from erp_ci.commands.ci_command import CiCommand
from erp_ci.models.json_types import JsonTypes


class StudyNoteCommand(CiCommand):
    """The command ``study_note.py``: the commands of the study note script.

    Attributes:
        USAGE (str): The usage text printed by ``--help``.
        MARKER (str): The comment that opens a rendered note, so that a later step finds it.
        OUTCOMES (Tuple[str, ...]): The outcomes a note may have.
        MET_BY_KINDS (Tuple[str, ...]): The kinds of thing that may already meet a need.
        KEYS (Tuple[str, ...]): The keys a note may hold.
        SPECS_FOLDER (str): The folder every specification page is under.
        problems (List[str]): The problems found by the last command.

    Notes:
        The feature study workflow writes a JSON study note before it answers. The steps of the workflow run this
        script, so that the note exists, cites the pages and files it read, and is valid before any answer goes out
        (BR-F25-06, E-F25-04, UC-F25-05, FL-F25-02 E1).

        Usage:
            study_note.py check --note <file> --issue <number> --root <folder>
            study_note.py outcome --note <file>
            study_note.py render --note <file> --repo <owner/name> --ref <ref>
            study_note.py answer --note <file> --repo <owner/name> --ref <ref>

        ``check`` prints one problem per line on stderr and exits 1 when the note is invalid. ``render`` and ``answer``
        exit 1 and print nothing when the note has no such part.
    """

    USAGE: ClassVar[str] = (
        "The command ``study_note.py``: the commands of the study note script.\n"
        "\n"
        "    The feature study workflow writes a JSON study note before it answers. "
        "The steps of the workflow run this script, so\n"
        "    that the note exists, cites the pages and files it read, and is valid before any answer goes out "
        "(BR-F25-06,\n"
        "    E-F25-04, UC-F25-05, FL-F25-02 E1).\n"
        "\n"
        "    Usage:\n"
        "        study_note.py check --note <file> --issue <number> --root <folder>\n"
        "        study_note.py outcome --note <file>\n"
        "        study_note.py render --note <file> --repo <owner/name> --ref <ref>\n"
        "        study_note.py answer --note <file> --repo <owner/name> --ref <ref>\n"
        "\n"
        "    ``check`` prints one problem per line on stderr and exits 1 when the note is invalid. "
        "``render`` and ``answer``\n"
        "    exit 1 and print nothing when the note has no such part.\n"
        "\n"
        "    Attributes:\n"
        "        USAGE (str): The usage text printed by ``--help``.\n"
        "        MARKER (str): The comment that opens a rendered note, so that a later step finds it.\n"
        "        OUTCOMES (Tuple[str, ...]): The outcomes a note may have.\n"
        "        MET_BY_KINDS (Tuple[str, ...]): The kinds of thing that may already meet a need.\n"
        "        KEYS (Tuple[str, ...]): The keys a note may hold.\n"
        "        SPECS_FOLDER (str): The folder every specification page is under.\n"
        "        problems (List[str]): The problems found by the last command.\n"
        "    "
    )
    MARKER: ClassVar[str] = "<!-- study-note -->"
    OUTCOMES: ClassVar[Tuple[str, ...]] = ("new-need", "already-met", "unknown-area")
    MET_BY_KINDS: ClassVar[Tuple[str, ...]] = ("setting", "plugin")
    KEYS: ClassVar[Tuple[str, ...]] = (
        "request",
        "specs_read",
        "code_read",
        "summary",
        "outcome",
        "met_by",
        "answer",
    )
    SPECS_FOLDER: ClassVar[str] = "docs/specs/"

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Start with no problem.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger)
        self.problems: List[str] = []

    ############################
    # Internal Helpers Methods #
    ############################

    def _load(self, note_path: str) -> Optional[JsonTypes.Object]:
        """Read a note file, recording a problem when it is not a JSON object.

        Args:
            note_path (str): The path of the note file.

        Returns:
            Optional[JsonTypes.Object]: The note, or ``None`` when it cannot be read.
        """
        try:
            self.logger.debug("Reading the note %s.", note_path)
            text = Path(note_path).read_text(encoding="utf-8")
        except OSError as error:
            self.problems.append(f"Unreadable note: {note_path!r} ({type(error).__name__}).")
            return None
        try:
            data = json.loads(text)
        except ValueError:
            self.problems.append(f"Invalid note: {note_path!r}. Must be JSON.")
            return None
        if not isinstance(data, dict):
            self.problems.append(f"Invalid note: {note_path!r}. Must be a JSON object.")
            return None
        return data

    def _check_path(self, field: str, value: JsonTypes.Value, root: Path, specs: bool) -> None:
        """Record the problems of one cited path.

        Args:
            field (str): The field the path comes from.
            value (JsonTypes.Value): The path as written in the note.
            root (Path): The repository root the path must exist under.
            specs (bool): Whether it must be a specification page rather than code.
        """
        if not isinstance(value, str) or not value.strip():
            self.problems.append(f"Invalid {field}: {value!r}. Must be a path.")
            return
        self.logger.debug("Checking the path of %s.", field)
        pure = PurePosixPath(value)
        if pure.is_absolute() or ".." in pure.parts or "\\" in value:
            self.problems.append(f"Invalid {field}: {value!r}. Must be relative, with no '..'.")
            return
        in_specs = value.startswith(self.SPECS_FOLDER)
        if specs and not (in_specs and value.endswith(".md")):
            self.problems.append(f"Invalid {field}: {value!r}. Must be a page under {self.SPECS_FOLDER} ending .md.")
        elif not specs and (value.startswith("docs/") or value == "docs"):
            self.problems.append(f"Invalid {field}: {value!r}. Must be outside docs/.")
        elif not (root / value).is_file():
            self.problems.append(f"Invalid {field}: {value!r}. Must exist under the root.")

    def _check_reads(self, note: JsonTypes.Object, field: str, root: Path, specs: bool) -> List[str]:
        """Record the problems of one list of reads and return its paths.

        Args:
            note (JsonTypes.Object): The note.
            field (str): ``specs_read`` or ``code_read``.
            root (Path): The repository root.
            specs (bool): Whether the list holds specification pages.

        Returns:
            List[str]: The paths of the well-formed entries.
        """
        entries = note.get(field)
        self.logger.debug("Checking the reads of %s.", field)
        paths: List[str] = []
        if not isinstance(entries, list) or not entries:
            self.problems.append(f"Invalid {field}: {entries!r}. Must be a non-empty list.")
            return paths
        allowed = {"path", "id"} if specs else {"path"}
        for entry in entries:
            if not isinstance(entry, dict):
                self.problems.append(f"Invalid {field}: {entry!r}. Must be an object.")
                continue
            for key in sorted(set(entry) - allowed):
                self.problems.append(f"Invalid {field}: unknown key {key!r}.")
            identifier = entry.get("id")
            if "id" in entry and (not isinstance(identifier, str) or not identifier.strip()):
                self.problems.append(f"Invalid {field}: {identifier!r}. Must be a non-empty id.")
            self._check_path(field, entry.get("path"), root, specs)
            if isinstance(entry.get("path"), str):
                paths.append(str(entry["path"]))
        return paths

    def _check_met_by(self, note: JsonTypes.Object, read: List[str]) -> None:
        """Record the problems of ``met_by`` and ``answer`` of an already-met note.

        Args:
            note (JsonTypes.Object): The note.
            read (List[str]): Every path the note says it read.
        """
        self.logger.debug("Checking the met_by and the answer of the note.")
        met_by = note.get("met_by")
        if not isinstance(met_by, dict):
            self.problems.append(f"Invalid met_by: {met_by!r}. Must be an object with a kind and a path.")
        else:
            for key in sorted(set(met_by) - {"kind", "path"}):
                self.problems.append(f"Invalid met_by: unknown key {key!r}.")
            if met_by.get("kind") not in self.MET_BY_KINDS:
                self.problems.append(
                    f"Invalid met_by kind: {met_by.get('kind')!r}. Must be one of {self.MET_BY_KINDS}."
                )
            if met_by.get("path") not in read:
                self.problems.append(f"Invalid met_by path: {met_by.get('path')!r}. Must be a path the note read.")
        answer = note.get("answer")
        if not isinstance(answer, str) or not answer.strip():
            self.problems.append(f"Invalid answer: {answer!r}. Must be a non-empty text.")

    def _check_note(self, note: JsonTypes.Object, issue: int, root: Path) -> None:
        """Record every problem of a note.

        Args:
            note (JsonTypes.Object): The note.
            issue (int): The issue the note must answer.
            root (Path): The repository root.
        """
        for key in sorted(set(note) - set(self.KEYS)):
            self.problems.append(f"Invalid key: {key!r}. Must be one of the note keys.")
        self.logger.debug("Checking the note of the issue #%d.", issue)
        request = note.get("request")
        if isinstance(request, bool) or not isinstance(request, int) or request != issue:
            self.problems.append(f"Invalid request: {request!r}. Must be {issue}.")
        outcome = note.get("outcome")
        if outcome not in self.OUTCOMES:
            self.problems.append(f"Invalid outcome: {outcome!r}. Must be one of {self.OUTCOMES}.")
            return
        if outcome == "unknown-area":
            for key in ("met_by", "answer"):
                if key in note:
                    self.problems.append(f"Invalid {key}: only an already-met note has one.")
            return
        read: List[str] = []
        read += self._check_reads(note, "specs_read", root, True)
        read += self._check_reads(note, "code_read", root, False)
        summary = note.get("summary")
        if not isinstance(summary, str) or not summary.strip():
            self.problems.append(f"Invalid summary: {summary!r}. Must be a non-empty text.")
        if outcome == "already-met":
            self._check_met_by(note, read)
            return
        for key in ("met_by", "answer"):
            if key in note:
                self.problems.append(f"Invalid {key}: only an already-met note has one.")

    def _link(self, repo: str, ref: str, path: str) -> str:
        """Return the URL of a file at a ref.

        Args:
            repo (str): The repository, ``owner/name``.
            ref (str): The commit or branch.
            path (str): The path of the file.

        Returns:
            str: The URL.
        """
        return f"https://github.com/{repo}/blob/{ref}/{path}"

    def _entries(self, note: JsonTypes.Object, field: str) -> List[JsonTypes.Object]:
        """Return the entries of a list field of a note.

        Args:
            note (JsonTypes.Object): The note.
            field (str): ``specs_read`` or ``code_read``.

        Returns:
            List[JsonTypes.Object]: The entries that are objects.
        """
        self.logger.debug("Listing the entries of %s.", field)
        value = note.get(field)
        if not isinstance(value, list):
            return []
        return [entry for entry in value if isinstance(entry, dict)]

    def _bullets(self, note: JsonTypes.Object, field: str, repo: str, ref: str) -> List[str]:
        """Return the Markdown bullets linking each file of a list field.

        Args:
            note (JsonTypes.Object): The note.
            field (str): ``specs_read`` or ``code_read``.
            repo (str): The repository.
            ref (str): The commit or branch.

        Returns:
            List[str]: One bullet per entry.
        """
        self.logger.debug("Linking the files of %s.", field)
        lines: List[str] = []
        for entry in self._entries(note, field):
            path = str(entry.get("path"))
            text = str(entry.get("id") or path)
            lines.append(f"- [{text}]({self._link(repo, ref, path)})")
        return lines

    def _fail(self, message: str) -> int:
        """Print a message on stderr.

        Args:
            message (str): The message.

        Returns:
            int: The exit code, 1.
        """
        self.logger.warning("The command failed.")
        sys.stderr.write(f"{message}\n")
        return 1

    def _read_valid(self, note_path: str) -> Optional[JsonTypes.Object]:
        """Read a note and return it only when its outcome is known.

        Args:
            note_path (str): The path of the note file.

        Returns:
            Optional[JsonTypes.Object]: The note, or ``None``, with the problem recorded.
        """
        self.logger.debug("Reading a note with a known outcome.")
        note = self._load(note_path)
        if note is None:
            return None
        if note.get("outcome") not in self.OUTCOMES:
            self.problems.append(f"Invalid outcome: {note.get('outcome')!r}. Must be one of {self.OUTCOMES}.")
            return None
        return note

    def _command_check(self, arguments: argparse.Namespace) -> int:
        """Run ``check``.

        Args:
            arguments (argparse.Namespace): The parsed arguments.

        Returns:
            int: The exit code.
        """
        note = self._load(arguments.note)
        if note is not None:
            self._check_note(note, arguments.issue, Path(arguments.root))
        if self.problems:
            self.logger.warning("The note has %d problems.", len(self.problems))
            sys.stderr.write("\n".join(self.problems) + "\n")
            return 1
        self.logger.info("The note is valid.")
        return 0

    def _command_outcome(self, arguments: argparse.Namespace) -> int:
        """Run ``outcome``.

        Args:
            arguments (argparse.Namespace): The parsed arguments.

        Returns:
            int: The exit code.
        """
        self.logger.debug("Printing the outcome of the note.")
        note = self._read_valid(arguments.note)
        if note is None:
            return self._fail("\n".join(self.problems))
        sys.stdout.write(f"{note['outcome']}\n")
        return 0

    def _command_render(self, arguments: argparse.Namespace) -> int:
        """Run ``render``.

        Args:
            arguments (argparse.Namespace): The parsed arguments.

        Returns:
            int: The exit code.
        """
        self.logger.debug("Rendering the note.")
        note = self._read_valid(arguments.note)
        if note is None:
            return self._fail("\n".join(self.problems))
        if note["outcome"] == "unknown-area":
            return self._fail("An unknown-area note has nothing to render.")
        repo, ref = arguments.repo, arguments.ref
        lines = [self.MARKER, "", "## Study note", "", f"**Request:** #{note.get('request')}", ""]
        lines += ["### Specs read", "", *self._bullets(note, "specs_read", repo, ref), ""]
        lines += ["### Code read", "", *self._bullets(note, "code_read", repo, ref), ""]
        lines += ["### Summary", "", str(note.get("summary", "")).strip(), ""]
        lines += ["### Outcome", "", f"`{note['outcome']}`"]
        sys.stdout.write("\n".join(lines) + "\n")
        return 0

    def _command_answer(self, arguments: argparse.Namespace) -> int:
        """Run ``answer``.

        Args:
            arguments (argparse.Namespace): The parsed arguments.

        Returns:
            int: The exit code.
        """
        self.logger.debug("Answering from the note.")
        note = self._read_valid(arguments.note)
        if note is None:
            return self._fail("\n".join(self.problems))
        met_by = note.get("met_by")
        answer = note.get("answer")
        if note["outcome"] != "already-met" or not isinstance(met_by, dict) or not isinstance(answer, str):
            return self._fail("Only an already-met note has an answer.")
        path = str(met_by.get("path"))
        link = f"[{path}]({self._link(arguments.repo, arguments.ref, path)})"
        sys.stdout.write(f"{answer.strip()}\n\n{link}\n")
        return 0

    def _parser(self) -> argparse.ArgumentParser:
        """Build the argument parser.

        Returns:
            argparse.ArgumentParser: The parser, with one sub-command per command.
        """
        self.logger.debug("Building the parser of the study note command.")
        parser = argparse.ArgumentParser(
            prog="study_note.py", description=self.USAGE, formatter_class=argparse.RawDescriptionHelpFormatter
        )
        commands = parser.add_subparsers(dest="command", required=True)
        check = commands.add_parser("check", help="Print the problems of a note.")
        check.add_argument("--note", required=True)
        check.add_argument("--issue", required=True, type=int)
        check.add_argument("--root", required=True)
        outcome = commands.add_parser("outcome", help="Print the outcome of a note.")
        outcome.add_argument("--note", required=True)
        for name, text in (("render", "Print the note as Markdown."), ("answer", "Print the answer and its link.")):
            sub = commands.add_parser(name, help=text)
            sub.add_argument("--note", required=True)
            sub.add_argument("--repo", required=True)
            sub.add_argument("--ref", required=True)
        return parser

    ############################
    # Publicly Exposed Methods #
    ############################

    def handle(self, argv: List[str]) -> int:
        """Run the command named in ``argv``.

        Args:
            argv (List[str]): The command line, without the program name.

        Returns:
            int: The exit code, 0 on success and 1 on any problem.
        """
        arguments = self._parser().parse_args(argv)
        self.problems = []
        self.logger.debug("Running the %s command.", arguments.command)
        match arguments.command:
            case "check":
                return self._command_check(arguments)
            case "outcome":
                return self._command_outcome(arguments)
            case "render":
                return self._command_render(arguments)
            case _:
                return self._command_answer(arguments)
