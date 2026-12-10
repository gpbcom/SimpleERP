from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path

import pytest
from pydantic import JsonValue

from erp_devops.service.copy.masker import Masker
from erp_models.catalogs.copy.masking.catalog import MaskingCatalog
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.copy.company.snapshot import CompanySnapshot
from erp_models.schema.responses.copy.enums import CopyState

TESTS_DIR = Path(__file__).resolve().parents[3]
SEEDED = TESTS_DIR / "fixtures" / "companies" / "seeded-company.json"
REAL_CATALOG = TESTS_DIR.parent / "conf" / "catalogs" / "masking.yaml"
REFRESHED_AT = datetime(2027, 3, 1, 12, 0, tzinfo=UTC)
PERSONAL_AND_SECRET_VALUES = [
    "Jeanne Martin",
    "jeanne.martin@example.fr",
    "+33 6 12 34 56 78",
    "FR7630006000011234567890189",
    "Paul Durand",
    "paul.durand@example.fr",
    "sk-test-0123456789abcdef",
    "eyJhbGciOi.test.token",
]
PERSONAL_FIELDS = ["name", "first_name", "last_name", "email", "phone", "address", "iban", "bic", "birth_date"]
SECRET_FIELDS = ["password", "token", "api_key", "secret"]
TEXT_PATTERNS = [
    r"[\w.+-]+@[\w-]+\.[\w.]+",
    r"\+\d{2}(?: \d{1,3}){3,5}",
    r"\b[A-Z]{2}\d{2}[A-Z0-9]{11,30}\b",
    r"Bearer\s+[\w.\-]+",
]


def a_catalog() -> MaskingCatalog:
    return MaskingCatalog.model_validate(
        {
            "mask": "***",
            "default": {
                "personal_data_fields": PERSONAL_FIELDS,
                "secret_fields": SECRET_FIELDS,
                "text_patterns": TEXT_PATTERNS,
            },
            "countries": {
                "FR": {
                    "personal_data_fields": [*PERSONAL_FIELDS, "balance"],
                    "secret_fields": SECRET_FIELDS,
                    "text_patterns": TEXT_PATTERNS,
                }
            },
        }
    )


def a_snapshot(country: str = "FR") -> CompanySnapshot:
    snapshot = CompanySnapshot.model_validate_json(SEEDED.read_text(encoding="utf-8"))
    return snapshot.model_copy(update={"country": country})


class TestMasker:
    def test_a_masked_copy_is_ready_and_carries_the_run_and_the_company(self) -> None:
        copy = Masker(a_catalog()).mask(a_snapshot(), RecordId(value="RUN-1"), REFRESHED_AT)
        assert copy.state == CopyState.READY
        assert copy.run_id == RecordId(value="RUN-1")
        assert copy.company_id == CompanyId(value="C-laptop-seeded")
        assert copy.country == "FR"
        assert copy.refreshed_at == REFRESHED_AT

    @pytest.mark.parametrize("value", PERSONAL_AND_SECRET_VALUES)
    def test_no_personal_or_secret_value_survives_in_the_serialised_copy(self, value: str) -> None:
        copy = Masker(a_catalog()).mask(a_snapshot(), RecordId(value="RUN-1"), REFRESHED_AT)
        assert value not in copy.model_dump_json()

    def test_ids_amounts_and_metrics_are_kept(self) -> None:
        copy = Masker(a_catalog()).mask(a_snapshot("DE"), RecordId(value="RUN-1"), REFRESHED_AT)
        assert copy.records["customers"][0]["id"] == "CU-1"
        assert copy.records["users"][0]["id"] == "U-1"
        assert copy.records["customers"][0]["balance"] == 1250.5
        assert any("INV-42" in line for line in copy.logs)
        assert copy.metrics == {"http_requests_per_minute": 12.0, "error_rate": 0.02}
        assert copy.events[0]["kind"] == "invoice.failed"

    def test_a_field_named_in_the_rules_becomes_the_mask(self) -> None:
        copy = Masker(a_catalog()).mask(a_snapshot(), RecordId(value="RUN-1"), REFRESHED_AT)
        assert copy.records["customers"][0]["name"] == "***"
        assert copy.records["customers"][0]["email"] == "***"
        assert copy.records["users"][0]["api_key"] == "***"

    def test_a_field_key_is_matched_without_regard_to_case_at_any_depth(self) -> None:
        snapshot = a_snapshot().model_copy(
            update={
                "records": {"orders": [{"id": "O-1", "buyer": {"contacts": [{"EMAIL": "x@y.fr", "Id": "K-1"}]}}]},
                "events": [{"kind": "k", "payload": {"Password": "hunter2"}}],
            }
        )
        copy = Masker(a_catalog()).mask(snapshot, RecordId(value="RUN-1"), REFRESHED_AT)
        assert copy.records["orders"][0]["buyer"] == {"contacts": [{"EMAIL": "***", "Id": "K-1"}]}
        assert copy.events[0]["payload"] == {"Password": "***"}

    def test_a_value_of_a_masked_field_is_replaced_wherever_it_appears_in_a_string(self) -> None:
        copy = Masker(a_catalog()).mask(a_snapshot(), RecordId(value="RUN-1"), REFRESHED_AT)
        assert copy.events[0]["detail"] == "Customer ***, IBAN ***"

    def test_a_text_pattern_is_replaced_in_logs(self) -> None:
        copy = Masker(a_catalog()).mask(a_snapshot(), RecordId(value="RUN-1"), REFRESHED_AT)
        assert copy.logs[0].endswith("invoice INV-42 failed for ***")
        assert copy.logs[1].endswith("Authorization: ***")

    def test_a_french_company_has_its_balance_masked(self) -> None:
        copy = Masker(a_catalog()).mask(a_snapshot("FR"), RecordId(value="RUN-1"), REFRESHED_AT)
        assert copy.records["customers"][0]["balance"] == "***"

    def test_a_company_of_another_country_falls_back_to_the_default_rules(self) -> None:
        copy = Masker(a_catalog()).mask(a_snapshot("DE"), RecordId(value="RUN-1"), REFRESHED_AT)
        assert copy.records["customers"][0]["balance"] == 1250.5
        assert copy.records["customers"][0]["name"] == "***"

    def test_the_snapshot_given_is_left_untouched(self) -> None:
        snapshot = a_snapshot()
        Masker(a_catalog()).mask(snapshot, RecordId(value="RUN-1"), REFRESHED_AT)
        assert snapshot.records["customers"][0]["name"] == "Jeanne Martin"

    def test_the_real_catalogue_masks_the_seeded_company(self) -> None:
        catalog = MaskingCatalog.load(REAL_CATALOG)
        copy = Masker(catalog).mask(a_snapshot(), RecordId(value="RUN-1"), REFRESHED_AT)
        dumped = copy.model_dump_json()
        for value in PERSONAL_AND_SECRET_VALUES:
            assert value not in dumped
        assert copy.records["customers"][0]["id"] == "CU-1"
        assert copy.records["customers"][0]["balance"] == 1250.5

    @pytest.mark.parametrize(
        ("value", "expected"),
        [
            ("contact jeanne.martin@example.fr now", "contact *** now"),
            ("Bearer abc.def.ghi", "***"),
            ({"Email": "a@b.fr", "id": "CU-1"}, {"Email": "***", "id": "CU-1"}),
            ([{"token": "t"}, "ok", 3, None, True], [{"token": "***"}, "ok", 3, None, True]),
            (42, 42),
        ],
    )
    def test_mask_value_masks_any_value_again_on_read(self, value: JsonValue, expected: JsonValue) -> None:
        assert Masker(a_catalog()).mask_value("DE", value) == expected  # type: ignore[arg-type]

    def test_mask_value_follows_the_country_of_the_company(self) -> None:
        masker = Masker(a_catalog())
        assert masker.mask_value("FR", {"balance": 10}) == {"balance": "***"}
        assert masker.mask_value("DE", {"balance": 10}) == {"balance": 10}

    def test_an_empty_snapshot_gives_an_empty_ready_copy(self) -> None:
        snapshot = CompanySnapshot(company_id=CompanyId(value="C-1"), country="FR", sectors=[])
        copy = Masker(a_catalog()).mask(snapshot, RecordId(value="RUN-2"), REFRESHED_AT)
        assert copy.state == CopyState.READY
        assert copy.records == {}
        assert copy.logs == []
