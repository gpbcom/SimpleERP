from __future__ import annotations

# Standard library imports
import re
from logging import Logger, getLogger
from typing import ClassVar, List, Optional, Pattern, Tuple

# First-party imports
from erp_devops.models.sanitising.sanitiser_catalog import SanitiserCatalog


class SummarySanitiser:
    """Remove names, amounts and company data from a user's summary before the ticket is written (BR-F25-02).

    Attributes:
        TITLE_LENGTH_MAX (int): The longest title, in characters.
        SENTENCE_END (Pattern[str]): Where the first sentence ends: a full stop, ``!`` or ``?`` before a space or
            the end, or a line break.
        WHITESPACE (Pattern[str]): A run of whitespace.
        catalog (SanitiserCatalog): The patterns and the replacement text.
        patterns (List[Pattern[str]]): The catalogue patterns, compiled once.
        logger (Logger): Logger instance.

    Notes:
        - **The known values are replaced before the patterns.** A known name or company may hold digits or
          punctuation (``Acme 24``), which a pattern would cut in two and leave a recognisable fragment. Replacing
          the whole value first removes it entire, and the patterns then see only what is left.
        - It is deterministic and calls no AI.
        - It logs how many replacements it made, never the text.
    """

    TITLE_LENGTH_MAX: ClassVar[int] = 120
    SENTENCE_END: ClassVar[Pattern[str]] = re.compile(r"[.!?]+(?:\s|$)|\n")
    WHITESPACE: ClassVar[Pattern[str]] = re.compile(r"\s+")

    def __init__(self, catalog: SanitiserCatalog, logger: Optional[Logger] = None) -> None:
        """Compile the catalogue patterns.

        Args:
            catalog (SanitiserCatalog): The patterns and the replacement text.
            logger (Optional[Logger]): Logger instance.
        """
        self.catalog = catalog
        self.patterns = [re.compile(pattern) for pattern in catalog.patterns]
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _replace(self, text: str, known_values: List[str]) -> Tuple[str, int]:
        """Replace the known values, then the catalogue patterns.

        Args:
            text (str): The raw text.
            known_values (List[str]): The values to remove, whatever their case.

        Returns:
            Tuple[str, int]: The text with its whitespace untouched, and the number of replacements.
        """
        count = 0
        for value in sorted((item.strip() for item in known_values if item.strip()), key=len, reverse=True):
            text, made = re.subn(re.escape(value), self.catalog.replacement, text, flags=re.IGNORECASE)
            count += made
        for pattern in self.patterns:
            text, made = pattern.subn(self.catalog.replacement, text)
            count += made
        self.logger.debug("Made %d replacements.", count)
        return text, count

    ############################
    # Publicly Exposed Methods #
    ############################

    def sanitise(self, text: str, known_values: List[str]) -> str:
        """Remove every known value and every catalogue match from a text.

        Args:
            text (str): The raw text.
            known_values (List[str]): The values to remove, whatever their case.

        Returns:
            str: The text with each match replaced and its whitespace collapsed.
        """
        replaced, _ = self._replace(text, known_values)
        return self.WHITESPACE.sub(" ", replaced).strip()

    def title(self, text: str, known_values: List[str]) -> str:
        """Build a ticket title from the first sentence of a text.

        Args:
            text (str): The raw text.
            known_values (List[str]): The values to remove, whatever their case.

        Returns:
            str: The sanitised first sentence, cut at ``TITLE_LENGTH_MAX``.

        Notes:
            The text is sanitised before it is cut, so that a full stop inside a removed amount or name does not end
            the sentence.
        """
        replaced, _ = self._replace(text.strip(), known_values)
        match = self.SENTENCE_END.search(replaced)
        sentence = replaced[: match.start()] if match else replaced
        title = self.WHITESPACE.sub(" ", sentence).strip()[: self.TITLE_LENGTH_MAX].rstrip()
        self.logger.debug("Built a title of %d characters.", len(title))
        return title
