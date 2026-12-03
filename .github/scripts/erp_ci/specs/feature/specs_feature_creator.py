from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import List, Optional

# First-party imports
from erp_ci.github.gh_client import GhClient
from erp_ci.models.json_types import JsonTypes
from erp_ci.specs.feature.feature_board import FeatureBoard
from erp_ci.specs.feature.feature_draft_reader import FeatureDraftReader
from erp_ci.specs.feature.feature_issue_writer import FeatureIssueWriter


class SpecsFeatureCreator:
    """Create the SPECS feature and its agent tickets once the spec pull request is approved (UC-F25-07).

    Attributes:
        reader (FeatureDraftReader): Reads the pull request, its approval, the draft and the existing issues.
        writer (FeatureIssueWriter): Creates the labels, the issues, the links and the comment.
        board (FeatureBoard): Puts the created cards in Backlog.
        logger (Logger): Logger instance.

    Notes:
        - **Every refusal comes before anything is created**, an empty project token included.
        - A re-run creates only what is missing, and never touches the labels or the card of an issue that exists, so
          that a maintainer's removal of the label and move of the card stand (BR-F25-07, D434).
        - **It never merges, never removes a label and never sets a card to Ready** (BR-F25-05).
    """

    def __init__(self, repo: str, project_token: str, logger: Optional[Logger] = None) -> None:
        """Create the creator.

        Args:
            repo (str): The repository, ``owner/name``.
            project_token (str): The token that can reach the project board.
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)
        self.reader = FeatureDraftReader(repo, GhClient(self.logger), self.logger)
        self.writer = FeatureIssueWriter(self.reader, self.logger)
        self.board = FeatureBoard(self.reader, project_token, self.logger)

    ############################
    # Publicly Exposed Methods #
    ############################

    def create(self, pr: int, author: str, board_path: str) -> str:
        """Create the SPECS feature and its tickets, the missing ones only.

        Args:
            pr (int): The specifications pull request.
            author (str): The login that wrote the draft comment.
            board_path (str): The board file.

        Returns:
            str: The summary line of the run.

        Raises:
            SECiError: The project token is empty.
        """
        if not self.board.project_token:
            self.logger.error("PROJECT_TOKEN is empty.")
            raise self.reader.refuse("PROJECT_TOKEN is empty, so the cards could not be put in Backlog.")
        user_feature = self.reader.user_feature(pr)
        self.reader.check_approval(pr)
        title, summary, drafts = self.reader.draft(pr, author)
        board = self.board.load(board_path)
        existing = self.reader.existing(pr)
        feature_marker = self.writer.FEATURE_MARKER.format(pr=pr)
        markers = [self.writer.TICKET_MARKER.format(pr=pr, index=i) for i in range(1, len(drafts) + 1)]
        if feature_marker not in existing or any(marker not in existing for marker in markers):
            self.writer.ensure_labels()
        created: List[JsonTypes.Object] = []
        feature = existing.get(feature_marker)
        if feature is None:
            feature = self.writer.create(title, self.writer.feature_body(pr, user_feature, summary))
            created.append(feature)
        tickets: List[JsonTypes.Object] = []
        for index, (draft, marker) in enumerate(zip(drafts, markers, strict=True), start=1):
            ticket = existing.get(marker)
            if ticket is None:
                body = self.writer.ticket_body(pr, int(str(feature["number"])), index, draft)
                ticket = self.writer.create(draft["title"], body)
                created.append(ticket)
            tickets.append(ticket)
        self.writer.link_sub_issues(feature, tickets)
        for issue in created:
            self.board.to_backlog(issue, board)
        self.writer.link_comment(pr, user_feature, int(str(feature["number"])))
        self.logger.info("SPECS feature #%s has %d tickets, %d created.", feature["number"], len(tickets), len(created))
        return f"SPECS feature #{feature['number']} with {len(tickets)} tickets, {len(created)} created."
