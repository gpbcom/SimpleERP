from __future__ import annotations

from tests.conventions.endpoint_repositories.endpoint_repository_scanner import EndpointRepositoryScanner
from tests.conventions.helpers import ROOT


class TestEndpointRepositories:
    """The test that no endpoint of the repository reaches a repository."""

    def test_no_endpoint_calls_a_repository(self) -> None:
        """Check that the scan of the real repository finds no endpoint that reads, builds or imports a repository."""
        assert EndpointRepositoryScanner(ROOT).repository_calls() == []
