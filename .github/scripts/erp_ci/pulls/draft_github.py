from __future__ import annotations

# Standard library imports
import json
import re
from logging import Logger, getLogger
from typing import ClassVar, List, Optional, cast

# First-party imports
from erp_ci.models.json_types import JsonTypes
from erp_ci.pulls.models.draft_options import DraftOptions
from erp_ci.pulls.process_runner import ProcessRunner


class DraftGithub:
    """Everything a draft pull request asks of GitHub: the head of the branch, the pull request to update, its writes.

    Attributes:
        LABEL (str): The label the script removes and never adds.
        options (DraftOptions): The parsed command line.
        reasons (List[str]): Why the pull request is refused, shared with the other parts of the draft.
        warnings (List[str]): What was done that the person must know.
        labels (List[str]): The labels of the pull request to update.
        runner (ProcessRunner): Runs ``gh``.
        logger (Logger): Logger instance.

    Notes:
        **The script only creates a draft, edits a pull request and removes the ``automerge`` label**: it never
        merges, marks ready, reviews or adds a label (BR-F25-05).
    """

    LABEL: ClassVar[str] = "automerge"

    def __init__(
        self,
        options: DraftOptions,
        reasons: List[str],
        runner: Optional[ProcessRunner] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Keep the command line and the list the reasons are recorded in.

        Args:
            options (DraftOptions): The parsed command line.
            reasons (List[str]): Where every reason of a refusal is recorded.
            runner (Optional[ProcessRunner]): Runs ``gh``. A new one when ``None``.
            logger (Optional[Logger]): Logger instance.
        """
        self.options = options
        self.reasons = reasons
        self.warnings: List[str] = []
        self.labels: List[str] = []
        self.logger = logger if logger else getLogger(__name__)
        self.runner = runner if runner else ProcessRunner(self.logger)

    ############################
    # Internal Helpers Methods #
    ############################

    def _gh_json(self, command: List[str]) -> Optional[JsonTypes.Object]:
        """Run a ``gh`` call and return its JSON, or ``None`` after recording why it failed.

        Args:
            command (List[str]): The ``gh`` arguments.

        Returns:
            Optional[JsonTypes.Object]: The object, or a ``{"items": [...]}`` wrapper of a list, or ``None``.
        """
        self.logger.debug("Running gh %s.", " ".join(command[:2]))
        code, out, err = self.runner.call(["gh", *command])
        name = " ".join(command[:2])
        if code != 0:
            self.logger.warning("The call gh %s failed.", name)
            self.reasons.append(f"The call gh {name} failed: {err.strip() or 'no message'}")
            return None
        try:
            loaded = json.loads(out)
        except json.JSONDecodeError:
            self.logger.warning("The call gh %s did not answer with JSON.", name)
            self.reasons.append(f"The call gh {name} did not answer with JSON.")
            return None
        return cast(JsonTypes.Object, loaded) if isinstance(loaded, dict) else {"items": loaded}

    def _label_names(self, labels: JsonTypes.Value) -> List[str]:
        """Return the names of the labels of a pull request.

        Args:
            labels (JsonTypes.Value): The ``labels`` of a ``gh`` answer.

        Returns:
            List[str]: The names.
        """
        self.logger.debug("Reading the names of the labels.")
        if not isinstance(labels, list):
            return []
        return [str(label["name"]) for label in labels if isinstance(label, dict) and "name" in label]

    ############################
    # Publicly Exposed Methods #
    ############################

    def check_head(self, sha: str) -> None:
        """Record why the remote head is not the verified commit.

        Args:
            sha (str): The verified commit.
        """
        self.logger.debug("Checking the remote head of %s.", self.options.branch)
        options = self.options
        code, out, err = self.runner.call(
            ["gh", "api", f"repos/{options.repo}/git/ref/heads/{options.branch}", "--jq", ".object.sha"]
        )
        head = out.strip().lower()
        if code != 0:
            self.reasons.append(f"The remote head of {options.branch} cannot be read: {err.strip() or 'no message'}")
        elif head != sha:
            self.reasons.append(f"The remote head {head} of {options.branch} differs from the verified commit {sha}.")

    def find_target(self, checkpoint: Optional[JsonTypes.Object]) -> Optional[int]:
        """Find the pull request to update, or ``None`` when a draft must be created.

        Args:
            checkpoint (Optional[JsonTypes.Object]): The run checkpoint, when one is given.

        Returns:
            Optional[int]: The pull request number to update, or ``None``.
        """
        options = self.options
        number: Optional[int] = None
        if checkpoint is not None:
            recorded = checkpoint.get("draft_pull_request")
            if isinstance(recorded, int) and not isinstance(recorded, bool):
                number = recorded
        if number is not None:
            view = self._gh_json(
                ["pr", "view", str(number), "-R", options.repo, "--json", "number,state,headRefName,isDraft,labels"]
            )
            if view is None:
                return None
            if view.get("state") != "OPEN" or view.get("headRefName") != options.branch:
                self.reasons.append(
                    f"The pull request {number} of the checkpoint is {view.get('state')} on "
                    f"{view.get('headRefName')}, so no new one is opened."
                )
                return None
            self.labels = self._label_names(view.get("labels"))
            return number
        listed = self._gh_json(
            [
                *["pr", "list", "-R", options.repo, "--head", options.branch, "--state", "open"],
                *["--json", "number,isDraft,labels"],
            ]
        )
        if listed is None:
            return None
        items = listed.get("items")
        if isinstance(items, list) and items and isinstance(items[0], dict):
            first = cast(JsonTypes.Object, items[0])
            found = first.get("number")
            if isinstance(found, int):
                self.labels = self._label_names(first.get("labels"))
                self.logger.debug("Found the open pull request %d of %s.", found, options.branch)
                return found
        return None

    def create(self, title: str) -> Optional[int]:
        """Create the draft pull request.

        Args:
            title (str): The pull request title.

        Returns:
            Optional[int]: The new number, or ``None`` after recording why it failed.
        """
        options = self.options
        code, out, err = self.runner.call(
            [
                *["gh", "pr", "create", "-R", options.repo, "--draft", "--head", options.branch],
                *["--base", options.base, "--title", title, "--body-file", options.body_file],
            ]
        )
        found = re.search(r"/pull/(\d+)\s*$", out.strip())
        if code != 0 or found is None:
            self.reasons.append(f"The draft pull request cannot be created: {err.strip() or out.strip()}")
            return None
        self.logger.info("Created the draft pull request %s.", found.group(1))
        return int(found.group(1))

    def update(self, target: int, title: str) -> bool:
        """Update a pull request, and remove the ``automerge`` label when it holds it.

        Args:
            target (int): The pull request number.
            title (str): The pull request title.

        Returns:
            bool: ``True`` when it worked, ``False`` after recording why it did not.
        """
        options = self.options
        number = str(target)
        code, _, err = self.runner.call(
            ["gh", "pr", "edit", number, "-R", options.repo, "--title", title, "--body-file", options.body_file]
        )
        if code != 0:
            self.reasons.append(f"The pull request {target} cannot be updated: {err.strip()}")
            return False
        if self.LABEL not in self.labels:
            self.logger.info("Updated the pull request %d.", target)
            return True
        code, _, err = self.runner.call(["gh", "pr", "edit", number, "-R", options.repo, "--remove-label", self.LABEL])
        if code != 0:
            self.reasons.append(f"The label {self.LABEL} cannot be removed from {target}: {err.strip()}")
            return False
        self.warnings.append(f"Removed the {self.LABEL} label from pull request {target}.")
        self.logger.info("Updated the pull request %d and removed its %s label.", target, self.LABEL)
        return True
