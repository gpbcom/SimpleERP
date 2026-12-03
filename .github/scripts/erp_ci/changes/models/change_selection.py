from __future__ import annotations

# Standard library imports
from typing import List, NamedTuple


class ChangeSelection(NamedTuple):
    """What CI checks for one set of changed paths.

    Attributes:
        services (List[str]): The service folders to check, ``backend/<service>``,
            sorted.
        packages (List[str]): The shared Python packages to check, sorted.
        typescript (List[str]): The front-end projects to check, sorted.
        repository (bool): Whether the repository tests must run.
        images (List[str]): The folders whose image is built, sorted.
        terraform (List[str]): The ``infra/terraform/`` folders to validate, sorted.
        helm (bool): Whether the umbrella chart is linted.
        e2e (bool): Whether Playwright runs against the real images: a front-end image is built, or everything is.
    """

    services: List[str]
    packages: List[str]
    typescript: List[str]
    repository: bool
    images: List[str]
    terraform: List[str]
    helm: bool
    e2e: bool
