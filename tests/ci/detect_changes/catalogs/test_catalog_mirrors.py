from __future__ import annotations

# Standard library imports
from pathlib import Path

# First-party imports
from tests.ci.detect_changes.helpers import (
    IMAGES_KEY,
    SERVICES_KEY,
    TYPESCRIPT_KEY,
    compact,
    detect,
)

I18N = "frontend/packages/i18n"
PLATFORM = "backend/platform"
PLATFORM_ERRORS = f"{PLATFORM}/conf/catalogs/error-codes.yaml"


def write_mirror(root: Path) -> None:
    for name, content in (
        (f"{I18N}/package.json", "{}\n"),
        (f"{PLATFORM}/pyproject.toml", "[project]\nname = 'erp-platform'\n"),
        (f"{PLATFORM}/Dockerfile", "FROM scratch\n"),
    ):
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        (root / name).write_text(content, encoding="utf-8")


class TestCatalogMirrors:
    def test_a_service_catalogue_the_front_end_mirrors_selects_its_front_end_package(self, tmp_path: Path) -> None:
        write_mirror(tmp_path)
        selected = detect(tmp_path, [PLATFORM_ERRORS])
        assert selected[TYPESCRIPT_KEY] == compact([I18N])
        assert selected[SERVICES_KEY] == compact([PLATFORM])
        assert selected[IMAGES_KEY] == compact([{"folder": PLATFORM, "name": "platform"}])

    def test_another_file_of_the_service_selects_no_front_end(self, tmp_path: Path) -> None:
        write_mirror(tmp_path)
        selected = detect(tmp_path, [f"{PLATFORM}/conf/app.yaml"])
        assert selected[TYPESCRIPT_KEY] == "[]"

    def test_a_mirror_without_its_front_end_package_selects_no_front_end(self, tmp_path: Path) -> None:
        write_mirror(tmp_path)
        (tmp_path / I18N / "package.json").unlink()
        selected = detect(tmp_path, [PLATFORM_ERRORS])
        assert selected[TYPESCRIPT_KEY] == "[]"
