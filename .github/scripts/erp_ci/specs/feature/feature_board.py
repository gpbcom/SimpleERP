from __future__ import annotations

# Standard library imports
import json
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, Optional

# First-party imports
from erp_ci.models.json_types import JsonTypes
from erp_ci.specs.feature.feature_draft_reader import FeatureDraftReader


class FeatureBoard:
    """Put the cards of the issues a run created in the Backlog column of the project.

    Attributes:
        ADD_ITEM (str): The mutation that adds an issue to the project.
        SET_STATUS (str): The mutation that sets the status of a card.
        reader (FeatureDraftReader): The ``gh api`` plumbing.
        project_token (str): The token that can reach the project board, never ``GITHUB_TOKEN``.
        logger (Logger): Logger instance.

    Notes:
        **It only ever adds a card and sets it to Backlog**: it never moves a card to Ready, and a re-run never calls
        it for an issue that already exists, so that a maintainer's move of the card stands.
    """

    ADD_ITEM: ClassVar[str] = (
        "mutation($project: ID!, $content: ID!) "
        "{ addProjectV2ItemById(input: {projectId: $project, contentId: $content}) { item { id } } }"
    )
    SET_STATUS: ClassVar[str] = (
        "mutation($project: ID!, $item: ID!, $field: ID!, $option: String!) "
        "{ updateProjectV2ItemFieldValue(input: {projectId: $project, itemId: $item, fieldId: $field, "
        "value: {singleSelectOptionId: $option}}) { projectV2Item { id } } }"
    )

    def __init__(self, reader: FeatureDraftReader, project_token: str, logger: Optional[Logger] = None) -> None:
        """Create the board.

        Args:
            reader (FeatureDraftReader): The ``gh api`` plumbing.
            project_token (str): The token that can reach the project board.
            logger (Optional[Logger]): Logger instance.
        """
        self.reader = reader
        self.project_token = project_token
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    def load(self, path: str) -> Dict[str, str]:
        """Read the project of the board file.

        Args:
            path (str): The board file.

        Returns:
            Dict[str, str]: The ``project``, ``field`` and ``backlog`` identifiers.

        Raises:
            SECiError: The file does not name them.
        """
        try:
            board = self.reader.mapping(json.loads(Path(path).read_text(encoding="utf-8")))
        except (OSError, json.JSONDecodeError) as error:
            self.logger.error("The board file %s cannot be read.", path)
            raise self.reader.refuse(f"The board file {path} cannot be read.") from error
        project = self.reader.mapping(board.get("project"))
        found = {
            "project": project.get("id"),
            "field": project.get("status_field"),
            "backlog": self.reader.mapping(project.get("status")).get("backlog"),
        }
        if not all(isinstance(value, str) and value for value in found.values()):
            self.logger.error("The board file %s lacks an identifier.", path)
            raise self.reader.refuse(
                f"The board file {path} lacks the project, its status field or its backlog option."
            )
        self.logger.debug("Read the board file %s.", path)
        return {key: str(value) for key, value in found.items()}

    def to_backlog(self, issue: JsonTypes.Object, board: Dict[str, str]) -> None:
        """Add the card of an issue created by this run to the project and set it to Backlog.

        Args:
            issue (JsonTypes.Object): The created issue.
            board (Dict[str, str]): The project identifiers.
        """
        added = self.reader.graphql(
            self.ADD_ITEM, {"project": board["project"], "content": str(issue["node_id"])}, self.project_token
        )
        item = self.reader.mapping(self.reader.mapping(added.get("addProjectV2ItemById")).get("item")).get("id")
        self.reader.graphql(
            self.SET_STATUS,
            {"project": board["project"], "item": str(item), "field": board["field"], "option": board["backlog"]},
            self.project_token,
        )
        self.logger.info("Put the card of #%s in Backlog.", issue.get("number"))
