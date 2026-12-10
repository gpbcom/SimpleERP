from __future__ import annotations

from pathlib import Path

import pytest


class TestPostgresSessionFixture:
    """Tests of the ``postgres_server`` fixture, in a pytest session of its own."""

    CONFTEST = (
        "from erp_testing.plugin.testing_plugin import TestingPlugin\n"
        "\n"
        "\n"
        "def pytest_configure(config):\n"
        "    config.pluginmanager.register(TestingPlugin(), 'erp-testing')\n"
    )

    def test_the_server_is_started_once_for_a_whole_session(self, pytester: pytest.Pytester) -> None:
        """Check that two tests of one session get the same server.

        Args:
            pytester (pytest.Pytester): Runs the inner session.
        """
        seen = pytester.path / "seen.txt"
        pytester.makeconftest(self.CONFTEST)
        pytester.makepyfile(
            test_inner=(
                "def test_first(postgres_server):\n"
                f"    with open({str(seen)!r}, 'a', encoding='utf-8') as out:\n"
                "        out.write(f'{postgres_server.connection.port} {postgres_server.name}\\n')\n"
                "\n"
                "\n"
                "def test_second(postgres_server):\n"
                f"    with open({str(seen)!r}, 'a', encoding='utf-8') as out:\n"
                "        out.write(f'{postgres_server.connection.port} {postgres_server.name}\\n')\n"
            )
        )

        result = pytester.runpytest_subprocess("-p", "no:cacheprovider")

        result.assert_outcomes(passed=2)
        lines = seen.read_text(encoding="utf-8").splitlines()
        assert len(lines) == 2
        assert len(set(lines)) == 1

    def test_without_docker_the_test_fails_and_is_not_skipped(
        self, pytester: pytest.Pytester, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Check that a test that needs the server is an error when Docker is missing.

        Args:
            pytester (pytest.Pytester): Runs the inner session.
            tmp_path (Path): An empty folder, the only one of ``PATH``.
            monkeypatch (pytest.MonkeyPatch): Sets ``PATH``.
        """
        pytester.makeconftest(self.CONFTEST)
        pytester.makepyfile(test_inner="def test_first(postgres_server):\n    pass\n")
        monkeypatch.setenv("PATH", str(tmp_path))

        result = pytester.runpytest_subprocess("-p", "no:cacheprovider")

        result.assert_outcomes(errors=1)
