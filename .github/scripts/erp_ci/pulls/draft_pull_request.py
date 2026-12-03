from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import Path
from typing import List, Optional

# First-party imports
from erp_ci.models.json_types import JsonTypes
from erp_ci.pulls.draft_body import DraftBody
from erp_ci.pulls.draft_github import DraftGithub
from erp_ci.pulls.draft_inputs import DraftInputs
from erp_ci.pulls.models.draft_options import DraftOptions
from erp_ci.pulls.models.draft_outcome import DraftOutcome
from erp_ci.pulls.process_runner import ProcessRunner


class DraftPullRequest:
    """Check a verified candidate, render its body and open or update its draft pull request.

    Attributes:
        options (DraftOptions): The parsed command line.
        reasons (List[str]): Why the pull request is refused.
        inputs (DraftInputs): Reads and checks the records, the template and the screenshots.
        github (DraftGithub): Asks GitHub for the head and the pull request, and writes the pull request.
        logger (Logger): Logger instance.

    Notes:
        - The pull request is refused unless the verification is ``Passed`` with the verdict ``PASS``, the remote
          head of the branch is the verified commit, the summary is complete and every check has an integer exit code.
        - **The body is written only to ``--body-file``, which must lie outside the checkout.**
    """

    def __init__(self, options: DraftOptions, logger: Optional[Logger] = None) -> None:
        """Build the parts of the draft from the command line.

        Args:
            options (DraftOptions): The parsed command line.
            logger (Optional[Logger]): Logger instance.
        """
        self.options = options
        self.reasons: List[str] = []
        self.logger = logger if logger else getLogger(__name__)
        runner = ProcessRunner(self.logger)
        self.inputs = DraftInputs(options, self.reasons, runner, self.logger)
        self.github = DraftGithub(options, self.reasons, runner, self.logger)

    ############################
    # Internal Helpers Methods #
    ############################

    def _refused(self) -> DraftOutcome:
        """Return the outcome of a refusal.

        Returns:
            DraftOutcome: The outcome, with the reasons and no pull request.
        """
        self.logger.info("The draft pull request is refused for %d reasons.", len(self.reasons))
        return DraftOutcome(None, self.reasons, [])

    def _find_target(self) -> Optional[int]:
        """Find the pull request to update, reading the checkpoint when one is given.

        Returns:
            Optional[int]: The pull request number to update, or ``None`` when a draft must be created or when the
                checkpoint cannot be read.
        """
        self.logger.debug("Finding the pull request to update.")
        checkpoint: Optional[JsonTypes.Object] = None
        if self.options.checkpoint_file is not None:
            checkpoint = self.inputs.read_json(self.options.checkpoint_file, "checkpoint")
            if checkpoint is None:
                return None
        return self.github.find_target(checkpoint)

    ############################
    # Publicly Exposed Methods #
    ############################

    def draft(self) -> DraftOutcome:
        """Validate, render and open or update the draft pull request.

        Returns:
            DraftOutcome: The number of the pull request when it is open, else the reasons it was refused.
        """
        options = self.options
        records = self.inputs.check()
        if records is None:
            return self._refused()
        sha = str(records.verification["candidate_commit"])
        self.inputs.check_screenshots(sha)
        self.github.check_head(sha)
        target = None if self.reasons else self._find_target()
        if self.reasons:
            return self._refused()
        body = DraftBody(options.repo, options.screenshots, self.logger).render(
            records.template, records.summary, records.verification, sha
        )
        Path(options.body_file).write_text(body, encoding="utf-8")
        title = str(records.summary["title"]).strip()
        if target is None:
            target = self.github.create(title)
        elif not self.github.update(target, title):
            target = None
        if target is None:
            return self._refused()
        self.logger.info("The draft pull request %d is open.", target)
        return DraftOutcome(target, [], self.github.warnings)
