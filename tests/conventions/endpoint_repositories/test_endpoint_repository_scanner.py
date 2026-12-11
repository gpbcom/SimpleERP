from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict, List

import pytest

from tests.conventions.endpoint_repositories.endpoint_repository_scanner import EndpointRepositoryScanner


class TestEndpointRepositoryScanner:
    """The tests of the scanner of the endpoints that reach a repository.

    Attributes:
        PACKAGE (ClassVar[str]): The package of the demo service the files are written in.
        ROUTER (ClassVar[str]): The path of the router that the files are written to.
        HEAD (ClassVar[str]): The start of every source written.
    """

    PACKAGE: ClassVar[str] = "backend/demo/src/erp_demo"
    ROUTER: ClassVar[str] = f"{PACKAGE}/api/v1/orders/order.py"
    HEAD: ClassVar[str] = "from __future__ import annotations\n\n"

    def write(self, root: Path, files: Dict[str, str]) -> Path:
        """Write the files of a demo repository on disk, with the files that mark it as a service.

        Args:
            root (Path): The folder to write the files in.
            files (Dict[str, str]): The text of each file to write, by path.

        Returns:
            Path: The same folder, once written.
        """
        base = {"pyproject.toml": "[tool.ruff]\n", "backend/demo/Dockerfile": "FROM scratch\n"}
        for name, text in {**base, **files}.items():
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            (root / name).write_text(text, encoding="utf-8")
        return root

    def places(self, root: Path) -> List[str]:
        """List the places that the scanner reports in a repository.

        Args:
            root (Path): The root of the repository to scan.

        Returns:
            List[str]: The path and the line of each finding.
        """
        return [item.split(" ", 1)[0] for item in EndpointRepositoryScanner(root).repository_calls()]

    @pytest.mark.parametrize(
        "body",
        [
            "    return await OrderRepository().find(order_id)\n",
            "    return await service.repository.find(order_id)\n",
            "    repository = service.repository\n    return await repository.find(order_id)\n",
        ],
    )
    def test_a_call_of_a_repository_in_an_endpoint_is_reported(self, tmp_path: Path, body: str) -> None:
        """Check that an endpoint that builds a repository, or reads the repository of a service, is reported once.

        Args:
            tmp_path (Path): The temporary folder of the test.
            body (str): The body of the endpoint.
        """
        source = f"{self.HEAD}async def read(service, order_id):\n{body}"
        root = self.write(tmp_path, {self.ROUTER: source})
        found = self.places(root)
        assert len(found) == 1
        assert found[0].startswith(f"{self.ROUTER}:")

    def test_an_import_of_storage_in_the_api_is_reported(self, tmp_path: Path) -> None:
        """Check that an import of the storage layer in the API is reported at its line.

        Args:
            tmp_path (Path): The temporary folder of the test.
        """
        source = f"{self.HEAD}from erp_demo.storage.orders.order import OrderRepository\n"
        root = self.write(tmp_path, {self.ROUTER: source})
        assert self.places(root) == [f"{self.ROUTER}:3"]

    def test_a_storage_folder_of_a_shared_library_passes(self, tmp_path: Path) -> None:
        """Check that an import from the ``storage`` folder of a shared library is not reported.

        Args:
            tmp_path (Path): The temporary folder of the test.
        """
        source = f"{self.HEAD}from erp_context.storage.request_context.request_context import RequestContextStore\n"
        root = self.write(tmp_path, {self.ROUTER: source})
        assert self.places(root) == []

    def test_a_call_of_the_service_itself_passes(self, tmp_path: Path) -> None:
        """Check that an endpoint that calls the service itself is not reported.

        Args:
            tmp_path (Path): The temporary folder of the test.
        """
        source = f"{self.HEAD}async def read(service, order_id):\n    return await service.find(order_id)\n"
        root = self.write(tmp_path, {self.ROUTER: source})
        assert self.places(root) == []

    def test_an_import_of_the_service_passes(self, tmp_path: Path) -> None:
        """Check that an import of the service layer in the API is not reported.

        Args:
            tmp_path (Path): The temporary folder of the test.
        """
        source = f"{self.HEAD}from erp_demo.service.orders.order import OrderService\n"
        root = self.write(tmp_path, {self.ROUTER: source})
        assert self.places(root) == []

    def test_a_repository_call_outside_the_api_is_not_reported(self, tmp_path: Path) -> None:
        """Check that a use of a repository outside the API is not reported.

        Args:
            tmp_path (Path): The temporary folder of the test.
        """
        source = f"{self.HEAD}def read(service):\n    return service.repository.find(1)\n"
        root = self.write(tmp_path, {f"{self.PACKAGE}/service/orders/order.py": source})
        assert self.places(root) == []
