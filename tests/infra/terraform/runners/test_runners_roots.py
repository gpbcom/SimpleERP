from __future__ import annotations

import re
from pathlib import Path
from typing import ClassVar, List

import pytest


class TestRunnersRoots:
    RUNNERS: ClassVar[Path] = Path(__file__).resolve().parents[4] / "infra" / "terraform" / "runners"
    CLOUDS: ClassVar[List[str]] = ["ovhcloud", "scaleway"]
    FILES: ClassVar[List[str]] = ["main.tf", "outputs.tf", "variables.tf", "versions.tf"]
    SOURCES: ClassVar[List[str]] = [
        "../../modules/github-runner-group",
        "../../modules/runners-cluster",
    ]

    def text(self, cloud: str, name: str) -> str:
        return (self.RUNNERS / cloud / name).read_text(encoding="utf-8")

    def root_files(self, cloud: str) -> List[str]:
        return sorted(path.name for path in (self.RUNNERS / cloud).glob("*.tf"))

    def normalised(self, cloud: str, name: str) -> List[str]:
        result: List[str] = []
        after_source = False
        for line in self.text(cloud, name).splitlines():
            line = re.sub(r"\.\./\.\./modules/clouds/(ovhcloud|scaleway)", "../../modules/clouds/CLOUD", line)
            line = re.sub(r"^(\s*)(ovh|scaleway) = \{$", r"\1PROVIDER = {", line)
            if re.match(r'^\s*source\s*=\s*"(ovh/ovh|scaleway/scaleway)"$', line):
                line = re.sub(r'"[^"]*"$', '"PROVIDER_SOURCE"', line)
                result.append(line)
                after_source = True
                continue
            if after_source and re.match(r"^\s*version\s*=", line):
                line = re.sub(r'"[^"]*"$', '"PROVIDER_VERSION"', line)
            after_source = False
            result.append(line)
        return result

    def module_sources(self, cloud: str) -> List[str]:
        return re.findall(r'^\s*source\s*=\s*"([^"]+)"', self.text(cloud, "main.tf"), flags=re.MULTILINE)

    @pytest.mark.parametrize("cloud", CLOUDS)
    def test_each_root_holds_its_four_files_and_its_lock_file(self, cloud: str) -> None:
        assert self.root_files(cloud) == self.FILES
        assert (self.RUNNERS / cloud / ".terraform.lock.hcl").is_file()

    def test_both_roots_hold_the_same_file_names(self) -> None:
        assert self.root_files(self.CLOUDS[0]) == self.root_files(self.CLOUDS[1])

    def test_the_roots_are_identical_once_the_cloud_is_normalised(self) -> None:
        for name in self.FILES:
            assert self.normalised(self.CLOUDS[0], name) == self.normalised(self.CLOUDS[1], name), name

    @pytest.mark.parametrize("cloud", CLOUDS)
    def test_a_root_calls_its_cloud_the_cluster_and_the_runner_group_and_nothing_else(self, cloud: str) -> None:
        expected = sorted([f"../../modules/clouds/{cloud}", *self.SOURCES])
        assert sorted(self.module_sources(cloud)) == expected

    @pytest.mark.parametrize("cloud", CLOUDS)
    def test_no_file_holds_a_provider_or_a_backend_block(self, cloud: str) -> None:
        for name in self.root_files(cloud):
            text = self.text(cloud, name)
            assert 'provider "' not in text, name
            assert not re.search(r"^\s*backend\b", text, flags=re.MULTILINE), name

    @pytest.mark.parametrize("cloud", CLOUDS)
    def test_the_github_provider_is_pinned_to_an_exact_version(self, cloud: str) -> None:
        text = self.text(cloud, "versions.tf")
        match = re.search(r'source\s*=\s*"integrations/github"\s*\n\s*version\s*=\s*"([^"]+)"', text)
        assert match is not None
        assert re.fullmatch(r"\d+\.\d+\.\d+", match.group(1))

    @pytest.mark.parametrize("cloud", CLOUDS)
    def test_terraform_is_required_at_the_pinned_version(self, cloud: str) -> None:
        assert re.search(r'required_version\s*=\s*"1\.17\.2"', self.text(cloud, "versions.tf"))

    @pytest.mark.parametrize("cloud", CLOUDS)
    def test_the_lock_file_names_the_github_provider(self, cloud: str) -> None:
        lock = (self.RUNNERS / cloud / ".terraform.lock.hcl").read_text(encoding="utf-8")
        assert "registry.terraform.io/integrations/github" in lock
