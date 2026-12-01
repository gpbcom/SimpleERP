from __future__ import annotations

# First-party imports
from erp_harness.checks.kinds.infra.e2e.machine_load import MachineLoad


class FixedLoad(MachineLoad):
    """A stand-in for the machine: its load for each processor is always ``value``."""

    def __init__(self, value: float) -> None:
        super().__init__()
        self.value = value

    def per_cpu(self) -> float:
        return self.value
