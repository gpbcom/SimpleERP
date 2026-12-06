from __future__ import annotations

# Standard library imports
import re
from datetime import datetime
from logging import Logger, getLogger
from typing import ClassVar, Dict, List, Optional, Pattern, Set

# Third-party imports
from pydantic import JsonValue

# First-party imports
from erp_models.catalogs.copy.masking.catalog import MaskingCatalog
from erp_models.catalogs.copy.masking.rules import MaskingRules
from erp_models.records.copy.company_snapshot.company_snapshot import CompanySnapshot
from erp_models.records.copy.masked_copy.masked_copy import MaskedCopy
from erp_models.schema.responses.copy.summary.enums import CopyState


class Masker:
    """Mask a company's data before an agent reads it (BR-F25-04, BR-F25-01, UC-F25-08, D435).

    Attributes:
        VALUE_LENGTH_MIN (int): The shortest value of a masked field that is also replaced in free text.
        catalog (MaskingCatalog): The masking rules, by country.
        logger (Logger): Logger instance.

    Notes:
        - Three rules apply: fields named in the rules, their values wherever they appear in free text, and the
          text patterns.
        - **Short values are not searched in free text**, since they would damage ids and amounts.
        - **No value is ever logged**, only the number of fields masked.
    """

    VALUE_LENGTH_MIN: ClassVar[int] = 3

    def __init__(self, catalog: MaskingCatalog, logger: Optional[Logger] = None) -> None:
        """Initialise the masker.

        Args:
            catalog (MaskingCatalog): The masking rules, by country.
            logger (Optional[Logger]): Logger instance.
        """
        self.catalog = catalog
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _collect(self, value: JsonValue, names: Set[str], found: Set[str]) -> None:
        """Collect the text values of the masked fields found in a value, at any depth.

        Args:
            value (JsonValue): The value to walk.
            names (Set[str]): The lower-cased names of the masked fields.
            found (Set[str]): The set the values are added to.
        """
        if isinstance(value, dict):
            for key, item in value.items():
                if key.lower() in names:
                    self._collect_texts(item, found)
                else:
                    self._collect(item, names, found)
        elif isinstance(value, list):
            for item in value:
                self._collect(item, names, found)

    def _collect_texts(self, value: JsonValue, found: Set[str]) -> None:
        """Collect every text a masked field holds.

        Args:
            value (JsonValue): The value of a masked field.
            found (Set[str]): The set the texts are added to.
        """
        if isinstance(value, str):
            if len(value.strip()) >= self.VALUE_LENGTH_MIN:
                found.add(value)
        elif isinstance(value, dict):
            for item in value.values():
                self._collect_texts(item, found)
        elif isinstance(value, list):
            for item in value:
                self._collect_texts(item, found)

    def _mask_text(self, text: str, values: List[str], patterns: List[Pattern[str]]) -> str:
        """Mask one text.

        Args:
            text (str): The free text.
            values (List[str]): The values to replace, the longest first.
            patterns (List[Pattern[str]]): The compiled text patterns.

        Returns:
            str: The text with the values and the patterns replaced by the mask.
        """
        for value in values:
            text = text.replace(value, self.catalog.mask)
        for pattern in patterns:
            text = pattern.sub(self.catalog.mask, text)
        self.logger.debug("Masked one text with %d values and %d patterns.", len(values), len(patterns))
        return text

    def _mask_node(
        self,
        value: JsonValue,
        names: Set[str],
        values: List[str],
        patterns: List[Pattern[str]],
        counter: List[int],
    ) -> JsonValue:
        """Mask a value at any depth.

        Args:
            value (JsonValue): The value to mask.
            names (Set[str]): The lower-cased names of the masked fields.
            values (List[str]): The values to replace in free text.
            patterns (List[Pattern[str]]): The compiled text patterns.
            counter (List[int]): A one-item list that counts the fields masked.

        Returns:
            JsonValue: A masked copy of the value, the input left untouched.
        """
        if isinstance(value, str):
            return self._mask_text(value, values, patterns)
        if isinstance(value, list):
            return [self._mask_node(item, names, values, patterns, counter) for item in value]
        if isinstance(value, dict):
            result: Dict[str, JsonValue] = {}
            for key, item in value.items():
                if key.lower() in names:
                    counter[0] += 1
                    result[key] = self.catalog.mask
                else:
                    result[key] = self._mask_node(item, names, values, patterns, counter)
            self.logger.debug("Masked one object of %d keys, %d fields masked so far.", len(value), counter[0])
            return result
        return value

    def _mask_with(self, rules: MaskingRules, value: JsonValue) -> JsonValue:
        """Mask a value with the rules, and the sensitive values found in it.

        Args:
            rules (MaskingRules): The rules of the company's country.
            value (JsonValue): The value to mask.

        Returns:
            JsonValue: The masked value.
        """
        names = set(rules.personal_data_fields) | set(rules.secret_fields)
        found: Set[str] = set()
        self._collect(value, names, found)
        values = sorted(found, key=len, reverse=True)
        patterns = [re.compile(pattern) for pattern in rules.text_patterns]
        counter = [0]
        masked = self._mask_node(value, names, values, patterns, counter)
        self.logger.debug("Masked %d fields and searched %d values in free text.", counter[0], len(values))
        return masked

    ############################
    # Publicly Exposed Methods #
    ############################

    def mask(self, snapshot: CompanySnapshot, run_id: str, refreshed_at: datetime) -> MaskedCopy:
        """Mask a company's snapshot into a ready copy.

        Args:
            snapshot (CompanySnapshot): The data read from production, left untouched.
            run_id (str): The run the copy serves.
            refreshed_at (datetime): When the copy is made.

        Returns:
            MaskedCopy: The ready copy, with its fields, values and patterns masked.
        """
        rules = self.catalog.rules_for(snapshot.country)
        self.logger.debug("Masking company %s with the rules of %s.", snapshot.company_id, snapshot.country)
        records: Dict[str, JsonValue] = {}
        for name, rows in snapshot.records.items():
            records[name] = [dict(row) for row in rows]
        whole: Dict[str, JsonValue] = {
            "records": records,
            "logs": list(snapshot.logs),
            "events": list(snapshot.events),
        }
        masked = self._mask_with(rules, whole)
        copy = MaskedCopy.model_validate(
            {
                "run_id": run_id,
                "company_id": snapshot.company_id,
                "country": snapshot.country,
                "state": CopyState.READY,
                "refreshed_at": refreshed_at,
                "metrics": dict(snapshot.metrics),
                **(masked if isinstance(masked, dict) else {}),
            }
        )
        self.logger.info("Masked the copy of company %s for run %s.", snapshot.company_id, run_id)
        return copy

    def mask_value(self, country: str, value: JsonValue) -> JsonValue:
        """Mask any value again, on read.

        Args:
            country (str): The company's country, which picks the rules.
            value (JsonValue): The value to mask.

        Returns:
            JsonValue: The masked value.
        """
        masked = self._mask_with(self.catalog.rules_for(country), value)
        self.logger.info("Masked a value on read for country %s.", country)
        return masked
