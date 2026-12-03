from __future__ import annotations

import pytest
from pydantic import JsonValue, ValidationError

from erp_devops.models.github.enums import UserFeatureLabel
from erp_devops.models.user_features.exceptions.user_feature_exceptions import (
    SEInvalidUserFeatureException,
    SEUserFeatureInvalidIssue,
    SEUserFeatureInvalidLabel,
    SEUserFeatureInvalidTicket,
)
from erp_devops.models.user_features.user_feature import UserFeature


class TestUserFeature:
    def test_defaults(self) -> None:
        feature = UserFeature(issue=312, label=UserFeatureLabel.USER, ticket=313)
        assert feature.issue == 312
        assert feature.label == UserFeatureLabel.USER
        assert feature.ticket == 313

    def test_full_valid_construction(self) -> None:
        feature = UserFeature(issue=1, label="USER", ticket=2)
        assert feature.label is UserFeatureLabel.USER
        assert (feature.issue, feature.ticket) == (1, 2)

    @pytest.mark.parametrize(
        ("name", "error"),
        [
            ("issue", SEUserFeatureInvalidIssue),
            ("label", SEUserFeatureInvalidLabel),
            ("ticket", SEUserFeatureInvalidTicket),
        ],
    )
    def test_none_becomes_the_default(self, name: str, error: type[Exception]) -> None:
        values: dict[str, JsonValue] = {"issue": 312, "label": "USER", "ticket": 313}
        values[name] = None
        with pytest.raises(error):
            UserFeature(**values)

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("issue", 0, SEUserFeatureInvalidIssue),
            ("issue", -3, SEUserFeatureInvalidIssue),
            ("issue", True, SEUserFeatureInvalidIssue),
            ("issue", "312", SEUserFeatureInvalidIssue),
            ("issue", 1.5, SEUserFeatureInvalidIssue),
            ("label", "USER-REPORTED-BUG", SEUserFeatureInvalidLabel),
            ("label", "", SEUserFeatureInvalidLabel),
            ("label", 7, SEUserFeatureInvalidLabel),
            ("label", True, SEUserFeatureInvalidLabel),
            ("ticket", 0, SEUserFeatureInvalidTicket),
            ("ticket", -1, SEUserFeatureInvalidTicket),
            ("ticket", False, SEUserFeatureInvalidTicket),
            ("ticket", "313", SEUserFeatureInvalidTicket),
            ("ticket", 2.0, SEUserFeatureInvalidTicket),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: type[Exception]) -> None:
        values: dict[str, JsonValue] = {"issue": 312, "label": "USER", "ticket": 313}
        values[name] = value
        with pytest.raises(error):
            UserFeature(**values)

    @pytest.mark.parametrize(
        "error",
        [SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket],
    )
    def test_every_field_error_shares_the_base_exception(self, error: type[Exception]) -> None:
        assert issubclass(error, SEInvalidUserFeatureException)

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            UserFeature(issue=312, label="USER", ticket=313, extra="x")

    def test_round_trip(self) -> None:
        feature = UserFeature(issue=312, label=UserFeatureLabel.USER, ticket=313)
        assert UserFeature.model_validate(feature.model_dump()) == feature
        assert UserFeature.model_validate_json(feature.model_dump_json()) == feature
