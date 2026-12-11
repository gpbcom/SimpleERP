from __future__ import annotations

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.context.log.exceptions import (
    SELogTagsInvalidCompany,
    SELogTagsInvalidEndpoint,
    SELogTagsInvalidFeature,
    SELogTagsInvalidRequest,
)
from erp_models.context.log.tags import LogTags
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.ids.request_id import RequestId


class TestLogTags:
    """The tests of ``LogTags``."""

    def full(self) -> LogTags:
        """Build tags with every field set.

        Returns:
            The tags of the company ``C-12``, the request ``req-1``, the feature ``agent-runs`` and ``list_runs``.
        """
        return LogTags(
            company=CompanyId(value="C-12"),
            request=RequestId(value="req-1"),
            feature="agent-runs",
            endpoint="list_runs",
        )

    def test_defaults(self) -> None:
        """Check that every tag is ``None`` by default."""
        tags = LogTags()
        assert (tags.company, tags.request, tags.feature, tags.endpoint) == (None, None, None, None)

    def test_full_valid_construction(self) -> None:
        """Check that tags built from texts with spaces around them are stripped and equal the full tags."""
        tags = LogTags.model_validate(
            {"company": " C-12 ", "request": " req-1 ", "feature": " agent-runs ", "endpoint": " list_runs "}
        )
        assert tags == self.full()

    def test_none_becomes_the_default(self) -> None:
        """Check that giving ``None`` for every tag gives the default tags."""
        assert (
            LogTags.model_validate({"company": None, "request": None, "feature": None, "endpoint": None}) == LogTags()
        )

    @pytest.mark.parametrize("value", ["", "   ", 42, True, ["C-12"]])
    @pytest.mark.parametrize(
        ("name", "error"),
        [
            ("company", SELogTagsInvalidCompany),
            ("endpoint", SELogTagsInvalidEndpoint),
            ("feature", SELogTagsInvalidFeature),
            ("request", SELogTagsInvalidRequest),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: type[Exception]) -> None:
        """Check that a blank, number, boolean or list value raises the exception of its field.

        Args:
            name (str): The name of the field.
            value (JsonValue): The bad value.
            error (type[Exception]): The exception expected.
        """
        with pytest.raises(error):
            LogTags.model_validate({name: value})

    def test_rejects_unknown_keys(self) -> None:
        """Check that an unknown key is refused."""
        with pytest.raises(ValidationError):
            LogTags.model_validate({"unknown": 1})

    def test_round_trip(self) -> None:
        """Check that the tags are rebuilt equal from their dictionary and from their JSON."""
        tags = self.full()
        assert LogTags.model_validate(tags.model_dump()) == tags
        assert LogTags.model_validate_json(tags.model_dump_json()) == tags

    def test_an_id_of_another_kind_is_refused(self) -> None:
        """Check that a record id given as the company raises ``SELogTagsInvalidCompany``."""
        with pytest.raises(SELogTagsInvalidCompany):
            LogTags.model_validate({"company": RecordId(value="R-1")})
