from __future__ import annotations

# Standard library imports
from pathlib import Path

# Third-party imports
import pytest

# First-party imports
from erp_harness.layout.paths.mergeable_files import MergeableFiles
from erp_harness.layout.paths.merges.blocks.typescript_blocks_merge import TypescriptBlocksMerge

ROOT = Path(__file__).resolve().parents[6]
ROUTES = "frontend/backoffice/src/router/routes.ts"
ITEMS = "frontend/backoffice/src/navigation/items.ts"
LAST = "  { path: '/:pathMatch(.*)*'"
IDS = "'home' | 'tasks' | 'assistant' | 'me'"
ICONS = "Bot, House, ListChecks, User"


class TestTypescriptBlocksMerge:
    """Tests of the merge of the back office's routes and navigation items, entry by entry (TKT-16)."""

    def _route(self, name: str, title: str = "") -> str:
        """Return a route, as ``routes.ts`` holds them.

        Args:
            name (str): Its name.
            title (str): Its title key, ``nav.<name>`` when empty.

        Returns:
            str: Its lines.
        """
        view = f"() => import('../views/{name}/{name.title()}View.vue')"
        meta = f"meta: {{ titleKey: '{title or f'nav.{name}'}' }}"
        return f"  {{\n    path: '/{name}',\n    name: '{name}',\n    component: {view},\n    {meta},\n  }},\n"

    def _routes(self, *routes: str) -> bytes:
        """Return the real routes with some added before the one that catches every other path.

        Args:
            *routes (str): The routes added.

        Returns:
            bytes: The file.
        """
        text = (ROOT / ROUTES).read_text(encoding="utf-8")
        assert text.count(LAST) == 1
        return text.replace(LAST, "".join(routes) + LAST).encode()

    def _items(self, *names: str, icons: str = ICONS, wrapped: bool = False) -> bytes:
        """Return the real navigation items with some added at the end.

        Args:
            *names (str): The items added.
            icons (str): The icons imported.
            wrapped (bool): Whether the type of the identifiers is written one per line.

        Returns:
            bytes: The file.
        """
        text = (ROOT / ITEMS).read_text(encoding="utf-8")
        ids = " | ".join([IDS, *(f"'{name}'" for name in names)])
        ids = "\n  | " + ids.replace(" | ", "\n  | ") if wrapped else f" {ids}"
        lines = "".join(f"  {{ id: '{name}', labelKey: 'nav.{name}', icon: Bot, placements: [] }},\n" for name in names)
        assert text.count(f" {IDS}") == text.count(ICONS) == 1
        text = text.replace(f" {IDS}", ids).replace(ICONS, icons)
        return (text.removesuffix("]\n") + lines + "]\n").encode()

    def test_the_routes_of_both_tickets_are_kept_whole(self) -> None:
        """Check that two routes added at one place are kept whole, develop's first, the catch-all route last."""
        merged = MergeableFiles().merge(
            ROUTES,
            self._routes(),
            self._routes(self._route("stores")),
            self._routes(self._route("users"), self._route("roles")),
        )
        assert merged == self._routes(self._route("users"), self._route("roles"), self._route("stores"))

    def test_a_route_both_added_in_two_ways_is_left_to_a_person(self) -> None:
        """Check that one path with two different routes is not merged."""
        sides = [self._routes(self._route("stores", title)) for title in ("stores.title", "nav.shops")]
        assert TypescriptBlocksMerge().merged(self._routes(), *sides) is None

    def test_two_fields_of_one_route_are_both_changed(self) -> None:
        """Check that a route both versions changed keeps the two changes, and the same field changed twice does not."""
        route = self._route("stores")
        mine = self._routes(route.replace("name: 'stores'", "name: 'shops'"))
        other = self._routes(route.replace("nav.stores", "stores.title"))
        merged = TypescriptBlocksMerge().merged(self._routes(route), mine, other)
        assert merged == self._routes(
            route.replace("name: 'stores'", "name: 'shops'")
            .replace("nav.", "")
            .replace("titleKey: 'stores", "titleKey: 'stores.title")
        )
        assert TypescriptBlocksMerge().merged(self._routes(route), mine, mine.replace(b"shops", b"malls")) is None

    def test_the_items_the_icons_and_the_identifiers_of_both_tickets_are_kept(self) -> None:
        """Check that the import, the type and the list of the navigation hold what both tickets added."""
        merged = MergeableFiles().merge(
            ITEMS,
            self._items(),
            self._items("stores", icons="Bot, House, ListChecks, Store, User"),
            self._items("audit", icons="Bot, FileSearch, House, ListChecks, User"),
        )
        assert merged == self._items("audit", "stores", icons="Bot, FileSearch, House, ListChecks, Store, User")

    @pytest.mark.parametrize("wrapped", [False, True], ids=["too-long", "already-wrapped"])
    def test_a_type_too_long_is_written_one_name_per_line(self, wrapped: bool) -> None:
        """Check that a union over the line length, or that one version wraps, is written as the front end wraps it.

        Args:
            wrapped (bool): Whether the ticket's version already writes one name per line.
        """
        mine = ["stores"] if wrapped else ["a-first-long-identifier", "a-second-long-identifier"]
        other = ["audit"] if wrapped else ["a-third-long-identifier", "a-fourth-long-identifier"]
        merged = TypescriptBlocksMerge().merged(self._items(), self._items(*mine, wrapped=wrapped), self._items(*other))
        assert merged == self._items(*other, *mine, wrapped=True)

    def test_a_name_one_ticket_removed_stays_removed(self) -> None:
        """Check that an icon one version no longer imports is not brought back."""
        merged = TypescriptBlocksMerge().merged(
            self._items(),
            self._items(icons="Bot, House, User"),
            self._items(icons="Bot, House, ListChecks, Store, User"),
        )
        assert merged == self._items(icons="Bot, House, Store, User")
