"""A graph drawn on a laptop is the one CI draws: NumPy runs its baseline kernels on every x86-64 machine (TKT-29).

NumPy picks its SIMD kernels from the CPU at run time, and the AVX-512 ones round otherwise than the AVX2 ones:
the ``backend`` graph, drawn on an AVX2 laptop, was another picture on an AVX-512 GitHub runner.
"""

from __future__ import annotations

import os
import subprocess
from pathlib import Path

import pytest

from erp_harness.docs.graph_drawer import GraphDrawer
from tests.harness.docs.helpers import repository, sources

DISPATCH = "from numpy._core._multiarray_umath import __cpu_dispatch__ as features; print(' '.join(sorted(features)))"


class TestGraphDrawerEnvironment:
    @pytest.mark.parametrize("machine", ["x86_64", "AMD64"])
    def test_on_x86_64_numpy_draws_with_every_dispatched_feature_off(self, tmp_path: Path, machine: str) -> None:
        drawer = GraphDrawer(sources(repository(tmp_path / "root", {})))
        env = drawer.environment(tmp_path / "matplotlib", machine)
        assert env["NPY_DISABLE_CPU_FEATURES"] == GraphDrawer.NUMPY_DISPATCH
        assert env["MPLCONFIGDIR"] == str(tmp_path / "matplotlib")

    def test_on_another_architecture_numpy_is_left_alone_and_the_drawer_warns(
        self, tmp_path: Path, caplog: pytest.LogCaptureFixture
    ) -> None:
        drawer = GraphDrawer(sources(repository(tmp_path / "root", {})))
        env = drawer.environment(tmp_path / "matplotlib", "arm64")
        assert env.get("NPY_DISABLE_CPU_FEATURES") == os.environ.get("NPY_DISABLE_CPU_FEATURES")
        assert "may differ from the one CI draws" in caplog.text

    def test_the_features_turned_off_are_every_one_the_pinned_numpy_dispatches(self) -> None:
        result = subprocess.run(
            [
                "uv",
                "run",
                "--quiet",
                "--offline",
                "--no-project",
                "--isolated",
                "--with",
                GraphDrawer.NUMPY,
                "python",
                "-c",
                DISPATCH,
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        if result.returncode != 0:
            pytest.skip(f"{GraphDrawer.NUMPY} is not in uv's cache: {result.stderr.strip()[-200:]}")
        assert result.stdout.split() == sorted(GraphDrawer.NUMPY_DISPATCH.split())
