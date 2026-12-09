from __future__ import annotations

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.schema.requests.request.comment_posting.comment_posting import CommentPosting
from erp_models.schema.requests.request.comment_posting.exceptions import (
    SECommentPostingInvalidText,
    SEInvalidCommentPostingException,
)


class TestCommentPosting:
    def test_defaults(self) -> None:
        assert CommentPosting.model_validate({"text": "Please hurry."}).text == "Please hurry."

    def test_full_valid_construction(self) -> None:
        text = "x" * CommentPosting.TEXT_MAX
        assert CommentPosting.model_validate({"text": text}).model_dump() == {"text": text}

    def test_none_becomes_the_default(self) -> None:
        with pytest.raises(SECommentPostingInvalidText):
            CommentPosting.model_validate({"text": None})

    def test_a_text_is_stripped(self) -> None:
        assert CommentPosting.model_validate({"text": "  hello \n"}).text == "hello"

    @pytest.mark.parametrize("value", [None, "", "   ", 5, True, ["a"]])
    def test_rejects_bad_values(self, value: JsonValue) -> None:
        with pytest.raises(SECommentPostingInvalidText):
            CommentPosting.model_validate({"text": value})

    def test_a_text_past_its_maximum_is_refused(self) -> None:
        with pytest.raises(SECommentPostingInvalidText):
            CommentPosting.model_validate({"text": "x" * (CommentPosting.TEXT_MAX + 1)})

    def test_a_missing_text_is_refused(self) -> None:
        with pytest.raises(ValidationError):
            CommentPosting.model_validate({})

    def test_every_field_error_shares_the_base_exception(self) -> None:
        assert issubclass(SECommentPostingInvalidText, SEInvalidCommentPostingException)
        assert issubclass(SEInvalidCommentPostingException, Exception)

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            CommentPosting.model_validate({"text": "hi", "company": "acme"})

    def test_the_model_is_frozen(self) -> None:
        built = CommentPosting.model_validate({"text": "hi"})
        with pytest.raises(ValidationError):
            built.text = "other"

    def test_round_trip(self) -> None:
        built = CommentPosting.model_validate({"text": "hi"})
        assert CommentPosting.model_validate(built.model_dump()) == built
        assert CommentPosting.model_validate_json(built.model_dump_json()) == built
