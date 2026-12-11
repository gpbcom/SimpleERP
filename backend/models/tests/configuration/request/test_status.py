from __future__ import annotations

from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.configuration.request.exceptions import (
    SEInvalidRequestStatusConfigException,
    SERequestStatusConfigInvalidNoticeCatalogPath,
    SERequestStatusConfigInvalidStudiedLabel,
    SERequestStatusConfigInvalidVoteThreshold,
)
from erp_models.configuration.request.status import RequestStatusConfig


class TestRequestStatusConfig:
    """The tests of ``RequestStatusConfig``."""

    def test_defaults(self) -> None:
        """Check that the defaults are a vote threshold of 25, the label ``studied`` and the notice catalog."""
        config = RequestStatusConfig()
        assert config.vote_threshold == 25
        assert config.studied_label == "studied"
        assert config.notice_catalog_path == "conf/catalogs/request-notices.yaml"

    def test_the_vote_threshold_describes_when_a_declined_request_is_studied_again(self) -> None:
        """Check that the description of the vote threshold field is the documented sentence."""
        assert RequestStatusConfig.model_fields["vote_threshold"].description == (
            "The votes past which a declined request, already public, is studied again."
        )

    def test_the_model_is_strict_frozen_and_validates_its_defaults(self) -> None:
        """Check that the model forbids extra keys, validates its defaults and is frozen."""
        assert RequestStatusConfig.model_config["extra"] == "forbid"
        assert RequestStatusConfig.model_config["validate_default"] is True
        assert RequestStatusConfig.model_config["frozen"] is True

    def test_full_valid_construction(self) -> None:
        """Check that every field is kept when all of them are given valid values."""
        config = RequestStatusConfig(
            vote_threshold=10,
            studied_label="looked-at",
            notice_catalog_path="var/notices.yaml",
        )
        assert config.vote_threshold == 10
        assert config.studied_label == "looked-at"
        assert config.notice_catalog_path == "var/notices.yaml"

    def test_a_text_is_stripped(self) -> None:
        """Check that the spaces and line break around the studied label are removed."""
        assert RequestStatusConfig(studied_label="  seen \n").studied_label == "seen"

    @pytest.mark.parametrize(
        "name",
        [
            "vote_threshold",
            "studied_label",
            "notice_catalog_path",
        ],
    )
    def test_none_becomes_the_default(self, name: str) -> None:
        """Check that giving ``None`` for a field gives its default.

        Args:
            name (str): The name of the field.
        """
        values: Dict[str, JsonValue] = {name: None}
        assert getattr(RequestStatusConfig(**values), name) == getattr(RequestStatusConfig(), name)

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("vote_threshold", 0, SERequestStatusConfigInvalidVoteThreshold),
            ("vote_threshold", -3, SERequestStatusConfigInvalidVoteThreshold),
            ("vote_threshold", True, SERequestStatusConfigInvalidVoteThreshold),
            ("vote_threshold", "25", SERequestStatusConfigInvalidVoteThreshold),
            ("vote_threshold", 2.5, SERequestStatusConfigInvalidVoteThreshold),
            ("studied_label", "", SERequestStatusConfigInvalidStudiedLabel),
            ("studied_label", "   ", SERequestStatusConfigInvalidStudiedLabel),
            ("studied_label", 12, SERequestStatusConfigInvalidStudiedLabel),
            ("studied_label", True, SERequestStatusConfigInvalidStudiedLabel),
            ("notice_catalog_path", "", SERequestStatusConfigInvalidNoticeCatalogPath),
            ("notice_catalog_path", 12, SERequestStatusConfigInvalidNoticeCatalogPath),
            ("notice_catalog_path", "conf/notices.jsonl", SERequestStatusConfigInvalidNoticeCatalogPath),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        """Check that a bad value raises the exception of its field, which belongs to the family of the model.

        Args:
            name (str): The name of the field.
            value (JsonValue): The bad value.
            error (Type[Exception]): The exception expected.
        """
        values: Dict[str, JsonValue] = {name: value}
        with pytest.raises(error) as raised:
            RequestStatusConfig(**values)
        assert isinstance(raised.value, SEInvalidRequestStatusConfigException)

    def test_a_threshold_of_the_minimum_is_accepted(self) -> None:
        """Check that the minimum vote threshold, 1, is accepted."""
        config = RequestStatusConfig(vote_threshold=RequestStatusConfig.VOTE_THRESHOLD_MIN)
        assert config.vote_threshold == 1

    @pytest.mark.parametrize(
        "error",
        [
            SERequestStatusConfigInvalidNoticeCatalogPath,
            SERequestStatusConfigInvalidStudiedLabel,
            SERequestStatusConfigInvalidVoteThreshold,
        ],
    )
    def test_the_field_exceptions_subclass_the_base(self, error: Type[Exception]) -> None:
        """Check that each field exception is a subclass of the model base exception.

        Args:
            error (Type[Exception]): The exception expected.
        """
        assert issubclass(error, SEInvalidRequestStatusConfigException)

    def test_the_base_exception_is_an_exception(self) -> None:
        """Check that the model base exception is an ``Exception``."""
        assert issubclass(SEInvalidRequestStatusConfigException, Exception)

    @pytest.mark.parametrize(
        "key",
        [
            "unknown",
            "statuses_path",
            "notices_path",
            "webhooks_path",
            "votes_path",
            "comments_path",
            "ratings_path",
            "offer_choices_path",
        ],
    )
    def test_rejects_unknown_keys_and_the_removed_paths(self, key: str) -> None:
        """Check that an unknown key and each removed path key are refused.

        Args:
            key (str): The key to give.
        """
        values: Dict[str, JsonValue] = {key: "data/x.jsonl"}
        with pytest.raises(ValidationError):
            RequestStatusConfig(**values)

    def test_assigning_an_attribute_is_refused(self) -> None:
        """Check that assigning an attribute of the frozen configuration raises a validation error."""
        config = RequestStatusConfig()
        with pytest.raises(ValidationError):
            config.vote_threshold = 3  # type: ignore[misc]

    def test_round_trip(self) -> None:
        """Check that the configuration is rebuilt equal from its dictionary and from its JSON."""
        config = RequestStatusConfig(vote_threshold=30)
        assert RequestStatusConfig.model_validate(config.model_dump()) == config
        assert RequestStatusConfig.model_validate_json(config.model_dump_json()) == config
