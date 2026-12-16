from __future__ import annotations

# Standard library imports
from pathlib import Path

# Third-party imports
import pytest
import yaml

# First-party imports
from erp_harness.layout.paths.mergeable_files import MergeableFiles
from erp_harness.layout.paths.merges.blocks.yaml_blocks_merge import YamlBlocksMerge
from erp_harness.models.json_types import JsonTypes

ROOT = Path(__file__).resolve().parents[6]
COMPOSE = "infra/compose/compose.yaml"
CHART = "infra/helm/Chart.yaml"
VALUES = "infra/helm/values.yaml"


class TestYamlBlocksMerge:
    """Tests of the merge of the Compose file, the umbrella chart and its values, key by key (TKT-16)."""

    def _compose(self, *names: str, port: int = 8000) -> str:
        """Return the real Compose file with some services added after the others, each with its secret.

        Args:
            *names (str): The services.
            port (int): The port the services listen on.

        Returns:
            str: The file.
        """
        text = (ROOT / COMPOSE).read_text(encoding="utf-8")
        service = "\n  # The {0} service.\n  {0}:\n    <<: *platform\n    profiles: [server]\n    ports:\n"
        services = "".join(f'{service.format(name)}      - "{port}"\n' for name in names)
        secrets = "".join(f"  {name}-password:\n    file: ./secrets/{name}/password\n" for name in names)
        assert text.count("\n\nsecrets:\n") == text.count("\n\nvolumes:\n") == 1
        text = text.replace("\n\nsecrets:\n", f"\n{services}\nsecrets:\n")
        return text.replace("\n\nvolumes:\n", f"\n{secrets}\nvolumes:\n")

    def _added(self, name: str, *charts: str) -> str:
        """Return the umbrella chart, or its values, with some charts added at the end.

        Args:
            name (str): The file.
            *charts (str): The charts.

        Returns:
            str: The file.
        """
        entry = {
            CHART: "  - name: {0}\n    version: 0.1.0\n    condition: {0}.enabled\n",
            VALUES: "\n# Install the {0} service.\n{0}:\n  enabled: true\n",
        }
        text = (ROOT / name).read_text(encoding="utf-8")
        return text + "".join(entry[name].format(chart) for chart in charts)

    def test_the_services_and_secrets_of_both_tickets_are_kept_whole(self) -> None:
        """Check that two services added at one place are kept whole with their comments, develop's first."""
        merged = MergeableFiles().merge(
            COMPOSE, self._compose().encode(), self._compose("gateway").encode(), self._compose("identity").encode()
        )
        assert merged == self._compose("identity", "gateway").encode()
        services: JsonTypes.Object = yaml.safe_load(merged)["services"]
        assert {"identity", "gateway", "devops-console"} < set(services)

    @pytest.mark.parametrize("name", [CHART, VALUES])
    def test_the_charts_of_both_tickets_are_kept_whole(self, name: str) -> None:
        """Check that two charts added to the umbrella chart, or to its values, are kept whole, develop's first.

        Args:
            name (str): The file.
        """
        sides = [self._added(name, *charts).encode() for charts in ((), ("gateway",), ("identity", "ai"))]
        assert MergeableFiles().merge(name, *sides) == self._added(name, "identity", "ai", "gateway").encode()

    def test_two_keys_of_one_service_are_both_changed(self) -> None:
        """Check that a service both versions changed keeps the two changes."""
        base = self._compose("gateway")
        merged = YamlBlocksMerge().merged(
            base.encode(),
            base.replace('      - "8000"\n', '      - "8000"\n    restart: always\n').encode(),
            base.replace('      - "8000"\n', '      - "8000"\n      - "9000"\n').encode(),
        )
        expected = base.replace('      - "8000"\n', '      - "8000"\n      - "9000"\n    restart: always\n')
        assert merged == expected.encode()

    def test_a_service_both_added_in_two_ways_is_left_to_a_person(self) -> None:
        """Check that one service name with two different services is not merged."""
        sides = [self._compose("gateway", port=port).encode() for port in (8001, 8002)]
        assert YamlBlocksMerge().merged(self._compose().encode(), *sides) is None

    def test_a_value_both_changed_is_left_to_a_person(self) -> None:
        """Check that one version of the chart changed in two ways is not merged."""
        base, *sides = (f"version: 0.{minor}.0\nname: x\n".encode() for minor in range(1, 4))
        assert YamlBlocksMerge().merged(base, *sides) is None

    def test_a_service_one_ticket_removed_stays_removed(self) -> None:
        """Check that a service one version removed is not brought back by the other's addition."""
        merged = YamlBlocksMerge().merged(
            self._compose("maps").encode(), self._compose().encode(), self._compose("maps", "ai").encode()
        )
        assert merged == self._compose("ai").encode()

    def test_a_level_that_names_one_entry_twice_is_left_to_a_person(self) -> None:
        """Check that a list with two equal items, which no name tells apart, is not merged."""
        assert YamlBlocksMerge().merged(b"- a\n- a\n", b"- a\n- a\n- b\n", b"- a\n- a\n- c\n") is None

    @pytest.mark.parametrize("content", [b"a: 1", b"a: \xff\n"], ids=["no-last-line-break", "no-text"])
    def test_a_version_that_cannot_be_read_is_left_to_a_person(self, content: bytes) -> None:
        """Check that a version with no last line break, or that is no text, is not merged.

        Args:
            content (bytes): The version.
        """
        assert YamlBlocksMerge().merged(b"a: 1\n", content, b"a: 1\nb: 2\n") is None
