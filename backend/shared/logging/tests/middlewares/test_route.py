from __future__ import annotations

from backend.shared.logging.tests.middlewares.helpers import SampleApp


class TestRoute:
    """Check the feature and endpoint the middleware binds."""

    async def test_the_feature_is_the_tag_and_the_endpoint_the_route_name_before_the_endpoint_runs(
        self, sample_app: SampleApp
    ) -> None:
        """Check that the feature is the tag and the endpoint the route name before the endpoint runs.

        Args:
            sample_app (SampleApp): The sample application behind the middleware.
        """
        async with sample_app.client() as client:
            response = await client.get("/customers/whoami")
        assert response.json()["feature"] == "customers"
        assert response.json()["endpoint"] == "list-customers"

    async def test_an_unknown_path_binds_neither(self, sample_app: SampleApp) -> None:
        """Check that an unknown path binds neither.

        Args:
            sample_app (SampleApp): The sample application behind the middleware.
        """
        async with sample_app.client() as client:
            response = await client.get("/nowhere")
        assert response.status_code == 404
        assert response.json()["feature"] is None
        assert response.json()["endpoint"] is None

    async def test_a_mounted_application_binds_its_mount_path_as_endpoint_and_no_feature(
        self, sample_app: SampleApp
    ) -> None:
        """Check that a mounted application binds its mount path as endpoint and no feature.

        Args:
            sample_app (SampleApp): The sample application behind the middleware.
        """
        async with sample_app.client() as client:
            response = await client.get("/legacy/whoami")
        assert response.status_code == 200
        assert response.json()["feature"] is None
        assert response.json()["endpoint"] == "legacy"

    async def test_the_response_of_an_unknown_path_still_carries_the_request_id(self, sample_app: SampleApp) -> None:
        """Check that the response of an unknown path still carries the request id.

        Args:
            sample_app (SampleApp): The sample application behind the middleware.
        """
        async with sample_app.client() as client:
            response = await client.get("/nowhere", headers={"X-Request-ID": "req-404"})
        assert response.headers["x-request-id"] == "req-404"
