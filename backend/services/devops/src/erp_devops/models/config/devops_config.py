from __future__ import annotations

# Third-party imports
from pydantic import BaseModel, ConfigDict


class DevopsConfig(BaseModel):
    """The configuration of the DevOps service, read from ``conf/app.yaml``.

    Notes:
        - **The service has no setting yet.** The specifications name none for the skeleton, and the tickets that
          build its features add theirs.
        - The address and the port are uvicorn's options, never the service's configuration.
        - It is a plain Pydantic model, because the configuration library of the platform is AGPL code that this
          closed service may not link.
    """

    model_config = ConfigDict(extra="forbid", validate_default=True, frozen=True)
