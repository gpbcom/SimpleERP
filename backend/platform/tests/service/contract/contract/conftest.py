from __future__ import annotations

import pytest

from erp_models.outputs.contract.document import OpenApiDocument
from erp_platform.service.contract.contract import ContractService


@pytest.fixture
def generated() -> OpenApiDocument:
    return OpenApiDocument(
        {
            "openapi": "3.1.0",
            "info": {"title": "Platform", "version": "1.0.0"},
            "paths": {"/v1/health": {"get": {"responses": {"200": {"description": "Ok"}}}}},
            "components": {
                "schemas": {
                    "Health": {
                        "type": "object",
                        "properties": {"status": {"type": "string"}, "version": {"type": "string"}},
                    },
                },
            },
        }
    )


@pytest.fixture
def without_version_property() -> OpenApiDocument:
    return OpenApiDocument(
        {
            "openapi": "3.1.0",
            "info": {"title": "Platform", "version": "1.0.0"},
            "paths": {"/v1/health": {"get": {"responses": {"200": {"description": "Ok"}}}}},
            "components": {
                "schemas": {
                    "Health": {"type": "object", "properties": {"status": {"type": "string"}}},
                },
            },
        }
    )


@pytest.fixture
def service() -> ContractService:
    return ContractService()
