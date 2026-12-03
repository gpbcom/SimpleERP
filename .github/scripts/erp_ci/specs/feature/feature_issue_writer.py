from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import ClassVar, Dict, List, Optional

# First-party imports
from erp_ci.commands.models.exceptions import SECiError
from erp_ci.models.json_types import JsonTypes
from erp_ci.specs.feature.feature_draft_reader import FeatureDraftReader


class FeatureIssueWriter:
    """Create the labels, the issues, the sub-issue links and the link comment of the SPECS feature.

    Attributes:
        SPECS_LABEL (str): The label of every issue created.
        APPROVAL_LABEL (str): The label a maintainer removes to approve an issue (D434).
        LINK_MARKER (str): The marker of the comment posted on the USER feature, with the pull request number.
        FEATURE_MARKER (str): The marker of the SPECS feature, with the pull request number.
        TICKET_MARKER (str): The marker of a SPECS ticket, with the pull request number and its index.
        LABEL_COLOURS (Dict[str, str]): The colour of each label made when it is missing.
        reader (FeatureDraftReader): The ``gh api`` plumbing.
        logger (Logger): Logger instance.

    Notes:
        **It never merges, never removes a label and never edits an issue**: it only creates what is missing.
    """

    SPECS_LABEL: ClassVar[str] = "SPECS"
    APPROVAL_LABEL: ClassVar[str] = "needs-maintainer-approval"
    LINK_MARKER: ClassVar[str] = "<!-- erp:specs-feature-link pr={pr} -->"
    FEATURE_MARKER: ClassVar[str] = "<!-- erp:specs-feature pr={pr} -->"
    TICKET_MARKER: ClassVar[str] = "<!-- erp:specs-ticket pr={pr} index={index} -->"
    LABEL_COLOURS: ClassVar[Dict[str, str]] = {"SPECS": "1d76db", "needs-maintainer-approval": "fbca04"}

    def __init__(self, reader: FeatureDraftReader, logger: Optional[Logger] = None) -> None:
        """Create the writer.

        Args:
            reader (FeatureDraftReader): The ``gh api`` plumbing.
            logger (Optional[Logger]): Logger instance.
        """
        self.reader = reader
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    def feature_body(self, pr: int, user_feature: int, summary: str) -> str:
        """Write the body of the SPECS feature.

        Args:
            pr (int): The pull request number.
            user_feature (int): The USER feature.
            summary (str): The summary of the draft.

        Returns:
            str: The body, ending with its marker.
        """
        return (
            f"> [!NOTE]\n> Created from the approved specifications pull request #{pr} of the USER feature "
            f"#{user_feature}. A maintainer approves it by removing the `{self.APPROVAL_LABEL}` label.\n\n"
            f"{summary}\n\n{self.FEATURE_MARKER.format(pr=pr)}"
        )

    def ticket_body(self, pr: int, feature: int, index: int, ticket: Dict[str, str]) -> str:
        """Write the body of one SPECS ticket.

        Args:
            pr (int): The pull request number.
            feature (int): The SPECS feature.
            index (int): The position of the ticket, from 1.
            ticket (Dict[str, str]): The draft ticket.

        Returns:
            str: The body, ending with its marker.
        """
        return (
            f"> [!NOTE]\n> A ticket of the SPECS feature #{feature}, created from the specifications pull request "
            f"#{pr}. A maintainer approves it by removing the `{self.APPROVAL_LABEL}` label.\n\n"
            f"### 📦 Delivers\n\n{ticket['delivers']}\n\n### 🗂️ Where\n\n{ticket['where']}\n\n"
            f"### ✅ Done when\n\n{ticket['done_when']}\n\n{self.TICKET_MARKER.format(pr=pr, index=index)}"
        )

    def ensure_labels(self) -> None:
        """Create each label the issues carry when the repository lacks it.

        Raises:
            SECiError: ``gh`` failed for another reason than a missing label.
        """
        for name, colour in self.LABEL_COLOURS.items():
            result = self.reader.gh.run(["api", f"repos/{self.reader.repo}/labels/{name}"])
            if result.returncode == 0:
                continue
            if "404" not in result.stderr and "Not Found" not in result.stderr:
                self.logger.error("gh could not read the label %s.", name)
                raise SECiError(f"gh api labels failed: {result.stderr.strip()}")
            self.logger.info("Creating the label %s.", name)
            self.reader.post("labels", ["-f", f"name={name}", "-f", f"color={colour}"])

    def create(self, title: str, body: str) -> JsonTypes.Object:
        """Create one issue with both labels.

        Args:
            title (str): The title.
            body (str): The body.

        Returns:
            JsonTypes.Object: The created issue.
        """
        fields = ["-f", f"title={title}", "-f", f"body={body}"]
        fields += ["-f", f"labels[]={self.SPECS_LABEL}", "-f", f"labels[]={self.APPROVAL_LABEL}"]
        issue = self.reader.post("issues", fields)
        self.logger.info("Created issue #%s.", issue.get("number"))
        return issue

    def link_sub_issues(self, feature: JsonTypes.Object, tickets: List[JsonTypes.Object]) -> None:
        """Make each ticket a sub-issue of the feature, the missing ones only.

        Args:
            feature (JsonTypes.Object): The SPECS feature.
            tickets (List[JsonTypes.Object]): The ticket issues.
        """
        path = f"issues/{feature['number']}/sub_issues"
        linked = {item.get("number") for item in self.reader.items(self.reader.get(path))}
        for ticket in tickets:
            if ticket["number"] in linked:
                continue
            self.reader.post(path, ["-F", f"sub_issue_id={ticket['id']}"])
            self.logger.info("Linked #%s under #%s.", ticket["number"], feature["number"])

    def link_comment(self, pr: int, user_feature: int, feature: int) -> bool:
        """Comment on the USER feature to link the SPECS feature, once.

        Args:
            pr (int): The pull request number.
            user_feature (int): The USER feature.
            feature (int): The SPECS feature.

        Returns:
            bool: Whether a comment was posted.
        """
        marker = self.LINK_MARKER.format(pr=pr)
        if any(marker in str(comment.get("body")) for comment in self.reader.comments(user_feature)):
            self.logger.debug("The USER feature #%d is already linked.", user_feature)
            return False
        body = f"{marker}\nThe specifications are approved. Their feature is #{feature}."
        self.reader.post(f"issues/{user_feature}/comments", ["-f", f"body={body}"])
        self.logger.info("Linked #%d from the USER feature #%d.", feature, user_feature)
        return True
