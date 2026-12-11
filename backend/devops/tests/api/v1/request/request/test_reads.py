from __future__ import annotations

import asyncio
from typing import List

import httpx
import pytest

from tests.api.v1.helpers import (
    ADVISORY_ID,
    REQUESTS_PATH,
    SECURITY_TEXT,
    a_record,
    is_problem,
)
from tests.api.v1.record_filer import RecordFiler


class TestRequestsReads:
    """The tests of the reads of the requests list and of one request."""

    def references(self, response: httpx.Response) -> List[str]:
        """Read the references of the items of a list response.

        Args:
            response (httpx.Response): The response of the list.

        Returns:
            List[str]: The reference of each item, in the order of the response.
        """
        return [item["reference"] for item in response.json()["items"]]

    async def test_no_request_gives_an_empty_page_with_every_facet(self, client: httpx.AsyncClient) -> None:
        """Check that with no request the list is an empty page with the three facets, all empty.

        Args:
            client (httpx.AsyncClient): The client of the application.
        """
        response = await client.get(REQUESTS_PATH)

        assert response.status_code == 200
        assert response.json() == {
            "items": [],
            "next_cursor": None,
            "total": 0,
            "facets": {"state": {}, "company": {}, "kind": {}},
        }

    async def test_the_first_page_has_a_cursor_that_gives_the_next_page(
        self, client: httpx.AsyncClient, repository: RecordFiler
    ) -> None:
        """Check that the cursor of the first page gives the second page, and that both pages give the same total.

        Args:
            client (httpx.AsyncClient): The client of the application.
            repository (RecordFiler): The repository the records are filed in.
        """
        for number in range(1, 4):
            await repository.create(a_record(f"sub-000{number}"))

        first = await client.get(REQUESTS_PATH, params={"limit": 2})
        second = await client.get(REQUESTS_PATH, params={"limit": 2, "cursor": first.json()["next_cursor"]})

        assert first.status_code == second.status_code == 200
        assert self.references(first) == ["sub-0001", "sub-0002"]
        assert isinstance(first.json()["next_cursor"], str)
        assert self.references(second) == ["sub-0003"]
        assert second.json()["next_cursor"] is None
        assert first.json()["total"] == second.json()["total"] == 3

    async def test_the_server_page_size_is_fifty(self, client: httpx.AsyncClient, repository: RecordFiler) -> None:
        """Check that a list without a limit holds fifty items, and the next page holds the rest.

        Args:
            client (httpx.AsyncClient): The client of the application.
            repository (RecordFiler): The repository the records are filed in.
        """
        for number in range(1, 52):
            await repository.create(a_record(f"sub-{number:04d}"))

        first = await client.get(REQUESTS_PATH)
        second = await client.get(REQUESTS_PATH, params={"cursor": first.json()["next_cursor"]})

        assert len(first.json()["items"]) == 50
        assert first.json()["total"] == 51
        assert self.references(second) == ["sub-0051"]
        assert second.json()["next_cursor"] is None

    @pytest.mark.parametrize("limit", ["0", "-1", "51", "many"])
    async def test_a_limit_outside_one_to_fifty_is_a_422_problem(self, client: httpx.AsyncClient, limit: str) -> None:
        """Check that a limit that is not a number from one to fifty is answered with a 422 problem.

        Args:
            client (httpx.AsyncClient): The client of the application.
            limit (str): The limit sent in the query.
        """
        assert is_problem(await client.get(REQUESTS_PATH, params={"limit": limit}), 422)

    async def test_a_cursor_the_service_did_not_give_is_a_422_problem(
        self, client: httpx.AsyncClient, repository: RecordFiler
    ) -> None:
        """Check that a cursor the service did not give is answered with a 422 problem.

        Args:
            client (httpx.AsyncClient): The client of the application.
            repository (RecordFiler): The repository the records are filed in.
        """
        await repository.create(a_record("sub-0001"))

        assert is_problem(await client.get(REQUESTS_PATH, params={"cursor": "not-a-cursor"}), 422)

    async def test_a_view_the_list_does_not_name_is_a_422_problem(self, client: httpx.AsyncClient) -> None:
        """Check that a view the list does not name is answered with a 422 problem.

        Args:
            client (httpx.AsyncClient): The client of the application.
        """
        assert is_problem(await client.get(REQUESTS_PATH, params={"view": "needs-attention"}), 422)

    async def test_each_filter_and_the_facets_count_the_matching_requests(
        self, client: httpx.AsyncClient, repository: RecordFiler
    ) -> None:
        """Check that the kind, company and state filters keep the matching requests, and the facets count all of them.

        Args:
            client (httpx.AsyncClient): The client of the application.
            repository (RecordFiler): The repository the records are filed in.
        """
        await repository.create(a_record("sub-0001", kind="bug", company="Acme"))
        await repository.create(a_record("sub-0002", kind="bug", company="Beta"))
        await repository.create(a_record("sub-0003", kind="feature", company="Acme"))

        everything = await client.get(REQUESTS_PATH)
        bugs = await client.get(REQUESTS_PATH, params={"kind": "bug"})
        acme = await client.get(REQUESTS_PATH, params={"company": "Acme"})
        active = await client.get(REQUESTS_PATH, params={"state": "Active"})
        closed = await client.get(REQUESTS_PATH, params={"state": "Closed"})

        assert everything.json()["facets"] == {
            "state": {"Active": 3},
            "company": {"Acme": 2, "Beta": 1},
            "kind": {"bug": 2, "feature": 1},
        }
        assert (self.references(bugs), bugs.json()["total"]) == (["sub-0001", "sub-0002"], 2)
        assert bugs.json()["facets"]["kind"] == {"bug": 2}
        assert self.references(acme) == ["sub-0001", "sub-0003"]
        assert active.json()["total"] == 3
        assert (closed.json()["items"], closed.json()["total"]) == ([], 0)

    async def test_the_recently_changed_view_puts_the_last_saved_request_first(
        self, client: httpx.AsyncClient, repository: RecordFiler
    ) -> None:
        """Check that the recently changed view lists the last saved request first, and the all view in creation order.

        Args:
            client (httpx.AsyncClient): The client of the application.
            repository (RecordFiler): The repository the records are filed in.
        """
        for number in (1, 3, 2):
            await repository.create(a_record(f"sub-000{number}"))
            await asyncio.sleep(0.05)

        recent = await client.get(REQUESTS_PATH, params={"view": "recently-changed"})
        everything = await client.get(REQUESTS_PATH, params={"view": "all"})

        assert self.references(recent) == ["sub-0002", "sub-0003", "sub-0001"]
        assert self.references(everything) == ["sub-0001", "sub-0002", "sub-0003"]

    async def test_an_unknown_query_parameter_is_ignored(
        self, client: httpx.AsyncClient, repository: RecordFiler
    ) -> None:
        """Check that a query parameter the list does not know changes nothing.

        Args:
            client (httpx.AsyncClient): The client of the application.
            repository (RecordFiler): The repository the records are filed in.
        """
        await repository.create(a_record("sub-0001"))

        response = await client.get(REQUESTS_PATH, params={"unknown": "1"})

        assert response.status_code == 200
        assert self.references(response) == ["sub-0001"]

    async def test_an_empty_filter_is_sent_to_the_reader_as_it_is(
        self, client: httpx.AsyncClient, repository: RecordFiler
    ) -> None:
        """Check that an empty filter is applied as it is, so a request in no state matching it gives an empty page.

        Args:
            client (httpx.AsyncClient): The client of the application.
            repository (RecordFiler): The repository the records are filed in.
        """
        await repository.create(a_record("sub-0001"))

        response = await client.get(REQUESTS_PATH, params={"state": ""})

        assert response.status_code == 200
        assert (response.json()["items"], response.json()["total"]) == ([], 0)

    async def test_a_request_is_read_by_its_reference_with_exactly_the_fields_of_the_entity(
        self, client: httpx.AsyncClient, repository: RecordFiler
    ) -> None:
        """Check that a request read by its reference gives exactly the fields of the entity.

        Args:
            client (httpx.AsyncClient): The client of the application.
            repository (RecordFiler): The repository the records are filed in.
        """
        await repository.create(a_record("sub-0001", feature=5, ticket=6))

        response = await client.get(f"{REQUESTS_PATH}/sub-0001")

        assert response.status_code == 200
        assert response.json() == {
            "reference": "sub-0001",
            "company": "Acme",
            "reporter": "Ada",
            "kind": "bug",
            "text": "The total is wrong.",
            "status": "received",
            "state": "Active",
            "private": False,
            "issue": 5,
            "examples": ["Invoice 12"],
            "case_state": None,
        }

    async def test_a_request_that_does_not_exist_is_a_404_problem(self, client: httpx.AsyncClient) -> None:
        """Check that the reference of a request that does not exist is answered with a 404 problem.

        Args:
            client (httpx.AsyncClient): The client of the application.
        """
        assert is_problem(await client.get(f"{REQUESTS_PATH}/sub-0009"), 404)

    async def test_a_security_report_is_listed_and_read_as_private_with_no_issue_and_no_text(
        self, client: httpx.AsyncClient, repository: RecordFiler
    ) -> None:
        """Check that a security report is private, with no issue, no text and no advisory, in the list and when read.

        Args:
            client (httpx.AsyncClient): The client of the application.
            repository (RecordFiler): The repository the records are filed in.
        """
        await repository.create(a_record("sub-0001", security=True))

        listed = await client.get(REQUESTS_PATH)
        read = await client.get(f"{REQUESTS_PATH}/sub-0001")

        assert listed.json()["total"] == 1
        for item in (listed.json()["items"][0], read.json()):
            assert item["private"] is True
            assert item["issue"] is None
            assert item.get("text") is None
            assert item["reference"] == "sub-0001"
        for body in (listed.text, read.text):
            assert SECURITY_TEXT not in body
            assert ADVISORY_ID not in body
            assert "advisory" not in body.lower()

    async def test_a_security_report_never_gives_an_issue_even_beside_a_public_request(
        self, client: httpx.AsyncClient, repository: RecordFiler
    ) -> None:
        """Check that a security report gives no issue, while a public request filed beside it gives its own.

        Args:
            client (httpx.AsyncClient): The client of the application.
            repository (RecordFiler): The repository the records are filed in.
        """
        await repository.create(a_record("sub-0001", feature=5, ticket=6))
        await repository.create(a_record("sub-0002", security=True))

        items = (await client.get(REQUESTS_PATH)).json()["items"]

        assert [(item["reference"], item["private"], item["issue"]) for item in items] == [
            ("sub-0001", False, 5),
            ("sub-0002", True, None),
        ]

    async def test_a_security_report_is_read_with_exactly_the_keys_of_the_console(
        self, client: httpx.AsyncClient, repository: RecordFiler
    ) -> None:
        """Check that a security report is read with exactly the keys the console shows.

        Args:
            client (httpx.AsyncClient): The client of the application.
            repository (RecordFiler): The repository the records are filed in.
        """
        await repository.create(a_record("sub-0002", security=True))

        response = await client.get(f"{REQUESTS_PATH}/sub-0002")

        assert response.status_code == 200
        assert response.json() == {
            "reference": "sub-0002",
            "company": "Acme",
            "reporter": "Ada",
            "kind": "bug",
            "text": None,
            "status": "received",
            "state": "Active",
            "private": True,
            "issue": None,
            "examples": [],
            "case_state": "reported",
        }

    async def test_the_requests_routes_are_read_only(self, client: httpx.AsyncClient) -> None:
        """Check that the routes of a request answer 405 to a PUT, a PATCH and a DELETE.

        Args:
            client (httpx.AsyncClient): The client of the application.
        """
        for method in ("PUT", "PATCH", "DELETE"):
            assert (await client.request(method, f"{REQUESTS_PATH}/sub-0001")).status_code == 405

    @pytest.mark.parametrize("reference", ["%20", "%20%20"])
    async def test_a_blank_or_unusable_reference_is_a_404_problem(
        self, client: httpx.AsyncClient, reference: str
    ) -> None:
        """Check that a reference that is blank once decoded is answered with a 404 problem.

        Args:
            client (httpx.AsyncClient): The client of the application.
            reference (str): The encoded blank reference of the path.
        """
        assert is_problem(await client.get(f"{REQUESTS_PATH}/{reference}"), 404)
