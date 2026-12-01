from __future__ import annotations

from typing import List, Optional

from erp_models.schema.responses.health.health_status import HealthStatus
from erp_platform.service.health.health_service import HealthService


class RecordingHealthService(HealthService):
    """Health service that records the keys its ``get`` receives.

    Attributes:
        keys (List[None]): The keys received, in order.
    """

    def __init__(self) -> None:
        """Create the service with no key recorded."""
        super().__init__()
        self.keys: List[None] = []

    async def get(self, key: None) -> Optional[HealthStatus]:
        """Record the key and answer as the real service does.

        Args:
            key (None): The key asked for.

        Returns:
            Optional[HealthStatus]: The answer of the real service.
        """
        self.keys.append(key)
        return await super().get(key)
