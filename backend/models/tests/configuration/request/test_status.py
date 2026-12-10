from __future__ import annotations

from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.configuration.request.exceptions import (
    SEInvalidRequestStatusConfigException,
    SERequestStatusConfigInvalidCommentsPath,
    SERequestStatusConfigInvalidNoticeCatalogPath,
    SERequestStatusConfigInvalidNoticesPath,
    SERequestStatusConfigInvalidOfferChoicesPath,
    SERequestStatusConfigInvalidRatingsPath,
    SERequestStatusConfigInvalidStatusesPath,
    SERequestStatusConfigInvalidStudiedLabel,
    SERequestStatusConfigInvalidVotesPath,
    SERequestStatusConfigInvalidVoteThreshold,
    SERequestStatusConfigInvalidWebhooksPath,
)
from erp_models.configuration.request.status import RequestStatusConfig


class TestRequestStatusConfig:
    def test_defaults(self) -> None:
        config = RequestStatusConfig()
        assert config.vote_threshold == 25
        assert config.studied_label == "studied"
        assert config.statuses_path == "data/request-statuses.jsonl"
        assert config.notices_path == "data/request-notices.jsonl"
        assert config.webhooks_path == "data/request-webhooks.jsonl"
        assert config.votes_path == "data/request-votes.jsonl"
        assert config.comments_path == "data/request-comments.jsonl"
        assert config.ratings_path == "data/request-ratings.jsonl"
        assert config.offer_choices_path == "data/request-offer-choices.jsonl"
        assert config.notice_catalog_path == "conf/catalogs/request-notices.yaml"

    def test_the_vote_threshold_describes_when_a_declined_request_is_studied_again(self) -> None:
        assert RequestStatusConfig.model_fields["vote_threshold"].description == (
            "The votes past which a declined request, already public, is studied again."
        )

    def test_the_model_is_strict_frozen_and_validates_its_defaults(self) -> None:
        assert RequestStatusConfig.model_config["extra"] == "forbid"
        assert RequestStatusConfig.model_config["validate_default"] is True
        assert RequestStatusConfig.model_config["frozen"] is True

    def test_full_valid_construction(self) -> None:
        config = RequestStatusConfig(
            vote_threshold=10,
            studied_label="looked-at",
            statuses_path="var/statuses.jsonl",
            notices_path="var/notices.jsonl",
            webhooks_path="var/webhooks.jsonl",
            votes_path="var/votes.jsonl",
            comments_path="var/comments.jsonl",
            ratings_path="var/ratings.jsonl",
            offer_choices_path="var/offer-choices.jsonl",
            notice_catalog_path="var/notices.yaml",
        )
        assert config.vote_threshold == 10
        assert config.studied_label == "looked-at"
        assert config.statuses_path == "var/statuses.jsonl"
        assert config.notices_path == "var/notices.jsonl"
        assert config.webhooks_path == "var/webhooks.jsonl"
        assert config.votes_path == "var/votes.jsonl"
        assert config.comments_path == "var/comments.jsonl"
        assert config.ratings_path == "var/ratings.jsonl"
        assert config.offer_choices_path == "var/offer-choices.jsonl"
        assert config.notice_catalog_path == "var/notices.yaml"

    def test_a_text_is_stripped(self) -> None:
        assert RequestStatusConfig(studied_label="  seen \n").studied_label == "seen"
        assert RequestStatusConfig(votes_path="  var/v.jsonl ").votes_path == "var/v.jsonl"

    @pytest.mark.parametrize(
        "name",
        [
            "vote_threshold",
            "studied_label",
            "statuses_path",
            "notices_path",
            "webhooks_path",
            "votes_path",
            "comments_path",
            "ratings_path",
            "offer_choices_path",
            "notice_catalog_path",
        ],
    )
    def test_none_becomes_the_default(self, name: str) -> None:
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
            ("statuses_path", "", SERequestStatusConfigInvalidStatusesPath),
            ("statuses_path", 12, SERequestStatusConfigInvalidStatusesPath),
            ("statuses_path", "data/statuses.json", SERequestStatusConfigInvalidStatusesPath),
            ("notices_path", "   ", SERequestStatusConfigInvalidNoticesPath),
            ("notices_path", ["a.jsonl"], SERequestStatusConfigInvalidNoticesPath),
            ("notices_path", "data/notices.csv", SERequestStatusConfigInvalidNoticesPath),
            ("webhooks_path", "", SERequestStatusConfigInvalidWebhooksPath),
            ("webhooks_path", True, SERequestStatusConfigInvalidWebhooksPath),
            ("webhooks_path", "data/webhooks", SERequestStatusConfigInvalidWebhooksPath),
            ("votes_path", "", SERequestStatusConfigInvalidVotesPath),
            ("votes_path", 12, SERequestStatusConfigInvalidVotesPath),
            ("votes_path", "data/votes.jsonl.bak", SERequestStatusConfigInvalidVotesPath),
            ("comments_path", "", SERequestStatusConfigInvalidCommentsPath),
            ("comments_path", 12, SERequestStatusConfigInvalidCommentsPath),
            ("comments_path", "data/comments.json", SERequestStatusConfigInvalidCommentsPath),
            ("ratings_path", "", SERequestStatusConfigInvalidRatingsPath),
            ("ratings_path", True, SERequestStatusConfigInvalidRatingsPath),
            ("ratings_path", "data/ratings.csv", SERequestStatusConfigInvalidRatingsPath),
            ("offer_choices_path", "", SERequestStatusConfigInvalidOfferChoicesPath),
            ("offer_choices_path", ["a.jsonl"], SERequestStatusConfigInvalidOfferChoicesPath),
            ("offer_choices_path", "data/offer-choices", SERequestStatusConfigInvalidOfferChoicesPath),
            ("notice_catalog_path", "", SERequestStatusConfigInvalidNoticeCatalogPath),
            ("notice_catalog_path", 12, SERequestStatusConfigInvalidNoticeCatalogPath),
            ("notice_catalog_path", "conf/notices.jsonl", SERequestStatusConfigInvalidNoticeCatalogPath),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        values: Dict[str, JsonValue] = {name: value}
        with pytest.raises(error) as raised:
            RequestStatusConfig(**values)
        assert isinstance(raised.value, SEInvalidRequestStatusConfigException)

    def test_a_threshold_of_the_minimum_is_accepted(self) -> None:
        config = RequestStatusConfig(vote_threshold=RequestStatusConfig.VOTE_THRESHOLD_MIN)
        assert config.vote_threshold == 1

    @pytest.mark.parametrize(
        ("values", "error"),
        [
            ({"notices_path": "data/request-statuses.jsonl"}, SERequestStatusConfigInvalidNoticesPath),
            ({"webhooks_path": "data/request-statuses.jsonl"}, SERequestStatusConfigInvalidWebhooksPath),
            ({"webhooks_path": "data/request-notices.jsonl"}, SERequestStatusConfigInvalidWebhooksPath),
            ({"votes_path": "data/request-statuses.jsonl"}, SERequestStatusConfigInvalidVotesPath),
            ({"votes_path": "data/request-notices.jsonl"}, SERequestStatusConfigInvalidVotesPath),
            ({"votes_path": "data/request-webhooks.jsonl"}, SERequestStatusConfigInvalidVotesPath),
            ({"comments_path": "data/request-votes.jsonl"}, SERequestStatusConfigInvalidCommentsPath),
            ({"ratings_path": "data/request-comments.jsonl"}, SERequestStatusConfigInvalidRatingsPath),
            ({"offer_choices_path": "data/request-ratings.jsonl"}, SERequestStatusConfigInvalidOfferChoicesPath),
            ({"offer_choices_path": "data/request-statuses.jsonl"}, SERequestStatusConfigInvalidOfferChoicesPath),
            ({"notices_path": " data/request-statuses.jsonl "}, SERequestStatusConfigInvalidNoticesPath),
            (
                {
                    "statuses_path": "a.jsonl",
                    "notices_path": "a.jsonl",
                    "webhooks_path": "a.jsonl",
                    "votes_path": "a.jsonl",
                    "comments_path": "a.jsonl",
                    "ratings_path": "a.jsonl",
                    "offer_choices_path": "a.jsonl",
                },
                SERequestStatusConfigInvalidNoticesPath,
            ),
        ],
    )
    def test_two_equal_paths_raise_the_exception_of_the_later_field(
        self, values: Dict[str, JsonValue], error: Type[Exception]
    ) -> None:
        with pytest.raises(error) as raised:
            RequestStatusConfig(**values)
        assert isinstance(raised.value, SEInvalidRequestStatusConfigException)

    @pytest.mark.parametrize(
        "error",
        [
            SERequestStatusConfigInvalidCommentsPath,
            SERequestStatusConfigInvalidNoticeCatalogPath,
            SERequestStatusConfigInvalidNoticesPath,
            SERequestStatusConfigInvalidOfferChoicesPath,
            SERequestStatusConfigInvalidRatingsPath,
            SERequestStatusConfigInvalidStatusesPath,
            SERequestStatusConfigInvalidStudiedLabel,
            SERequestStatusConfigInvalidVoteThreshold,
            SERequestStatusConfigInvalidVotesPath,
            SERequestStatusConfigInvalidWebhooksPath,
        ],
    )
    def test_the_field_exceptions_subclass_the_base(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEInvalidRequestStatusConfigException)

    def test_the_base_exception_is_an_exception(self) -> None:
        assert issubclass(SEInvalidRequestStatusConfigException, Exception)

    def test_rejects_unknown_keys(self) -> None:
        values: Dict[str, JsonValue] = {"unknown": 1}
        with pytest.raises(ValidationError):
            RequestStatusConfig(**values)

    def test_assigning_an_attribute_is_refused(self) -> None:
        config = RequestStatusConfig()
        with pytest.raises(ValidationError):
            config.vote_threshold = 3  # type: ignore[misc]

    def test_round_trip(self) -> None:
        config = RequestStatusConfig(vote_threshold=7, votes_path="var/votes.jsonl")
        assert RequestStatusConfig.model_validate(config.model_dump()) == config
        assert RequestStatusConfig.model_validate_json(config.model_dump_json()) == config
