"""Finds what does not hold together in the data model of the specifications (D596)."""

from __future__ import annotations

# Standard library imports
import re
from collections import Counter
from pathlib import Path
from typing import ClassVar, Dict, FrozenSet, List, Tuple

# First-party imports
from tests.conventions.data_model.catalog_entry import CatalogEntry
from tests.conventions.data_model.database_table import DatabaseTable


class DataModelScanner:
    """Scan the pages of the data model: the catalogue of the entities, and the databases described column by column.

    Attributes:
        MODEL (str): The folder of the data model, relative to the root.
        CATALOGS (Tuple[str, ...]): The folders of the catalogue's pages, in the data model.
        ENTITIES (str): The pattern of the entity pages, relative to the root.
        ENTITY_HEADER (str): The first cell of a catalogue table of entities.
        TABLE_HEADER (str): The first cell of a catalogue table of tables without an entity page.
        KINDS (FrozenSet[str]): The kinds of rows.
        DATABASES (FrozenSet[str]): The databases.
        NAME (re.Pattern[str]): A name written as code.
        LINK (re.Pattern[str]): The target of a link.
        SCHEMA (re.Pattern[str]): The sentence that gives a page's schema.
        TABLE (re.Pattern[str]): The title of a table in a database page.
        LATER (re.Pattern[str]): A table that a database page leaves to a later ticket.
        SECTOR (re.Pattern[str]): The schema of a sector.
        STEP (re.Pattern[str]): A step of a lifecycle, from one named state to another.
        BUILT_BY (re.Pattern[str]): The ticket that builds a table, in its ``Built by`` line.
        CONDITION (re.Pattern[str]): The condition of an index.
        WORD (re.Pattern[str]): A name in a condition, or a text between quotes.
        SQL_WORDS (FrozenSet[str]): The words of a condition that name no column.
        TRAIL (FrozenSet[str]): The tables that, with the history tables, the service may never change or delete from.
        COMPANY (str): The table of the companies.
        SHARED (FrozenSet[str]): The databases that hold rows of several companies.
        KNOWN_FROM_OTHERS (Dict[str, FrozenSet[str]]): For each kind whose rows never change, the states that the date
            or the other rows give, so that reaching one changes no row.
        root (Path): The repository root.
    """

    MODEL: ClassVar[str] = "docs/specs/03-technical/data-model"
    CATALOGS: ClassVar[Tuple[str, ...]] = ("services", "sectors")
    ENTITIES: ClassVar[str] = "docs/specs/*/*/data/e-*.md"
    ENTITY_HEADER: ClassVar[str] = "Entity"
    TABLE_HEADER: ClassVar[str] = "Table"
    KINDS: ClassVar[FrozenSet[str]] = frozenset(
        {"record", "document", "line", "entry", "setting", "reference", "computed", "same", "external"}
    )
    DATABASES: ClassVar[FrozenSet[str]] = frozenset({"company", "installation", "devops", "closed service"})
    NAME: ClassVar[re.Pattern[str]] = re.compile(r"`([^`]+)`")
    LINK: ClassVar[re.Pattern[str]] = re.compile(r"\]\(([^)#]+)")
    SCHEMA: ClassVar[re.Pattern[str]] = re.compile(r"Schema\s+`([a-z0-9_]+)`")
    TABLE: ClassVar[re.Pattern[str]] = re.compile(r"^### `([a-z0-9_]+\.[a-z0-9_]+)`$", re.MULTILINE)
    LATER: ClassVar[re.Pattern[str]] = re.compile(r"^\| `([a-z0-9_]+\.[a-z0-9_]+)` \|", re.MULTILINE)
    SECTOR: ClassVar[re.Pattern[str]] = re.compile(r"sc\d{2}")
    STEP: ClassVar[re.Pattern[str]] = re.compile(r"^\s*(\w+)\s*-->\s*(\w+)", re.MULTILINE)
    BUILT_BY: ClassVar[re.Pattern[str]] = re.compile(r"^- \*\*Built by:\*\* \[(T[0-9.]+)\]", re.MULTILINE)
    CONDITION: ClassVar[re.Pattern[str]] = re.compile(r"where `([^`]+)`")
    WORD: ClassVar[re.Pattern[str]] = re.compile(r"'[^']*'|[a-z_]+")
    SQL_WORDS: ClassVar[FrozenSet[str]] = frozenset({"and", "false", "is", "not", "null", "or", "true"})
    TRAIL: ClassVar[FrozenSet[str]] = frozenset({"devops.audit_entry", "devops.copy_read"})
    COMPANY: ClassVar[str] = "platform.company"
    SHARED: ClassVar[FrozenSet[str]] = frozenset({"installation", "closed service"})
    KNOWN_FROM_OTHERS: ClassVar[Dict[str, FrozenSet[str]]] = {
        "entry": frozenset({"Superseded", "Archived", "Erased", "Expired"}),
        "computed": frozenset({"Superseded", "Archived", "Erased", "Expired", "Outdated", "Computed"}),
    }

    def __init__(self, root: Path) -> None:
        """Create the scanner of the data model of a repository.

        Args:
            root (Path): The repository root.
        """
        self.root = root

    ####################################################################################################################
    # Internal Helpers Methods
    ####################################################################################################################

    def _rows(self, text: str) -> List[Dict[str, str]]:
        """Read every row of every Markdown table of a text.

        Args:
            text (str): The Markdown text.

        Returns:
            List[Dict[str, str]]: The cells of each row, by the title of their column.
        """
        rows: List[Dict[str, str]] = []
        header: List[str] = []
        for line in text.splitlines():
            if not line.startswith("|"):
                header = []
                continue
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
            if not header:
                header = cells
            elif set(line) - set("|-: "):
                rows.append(dict(zip(header, cells, strict=False)))
        return rows

    def _entry(self, page: Path, schema: str, row: Dict[str, str]) -> CatalogEntry:
        """Read one row of the catalogue.

        Args:
            page (Path): The page that holds it.
            schema (str): The schema of the page.
            row (Dict[str, str]): The cells of the row.

        Returns:
            CatalogEntry: The row, its entity page given from the root.
        """
        link = self.LINK.search(row.get(self.ENTITY_HEADER, ""))
        entity = (page.parent / link.group(1)).resolve() if link else None
        database = row.get("Database", "").strip("-")
        return CatalogEntry(
            page=page.relative_to(self.root).as_posix(),
            schema=schema,
            entity=entity.relative_to(self.root.resolve()).as_posix() if entity else "",
            table="".join(self.NAME.findall(row[self.TABLE_HEADER])[:1]),
            kind=row["Kind"],
            database=database,
            parents=self.NAME.findall(row.get("Part of", "")),
            links=self.NAME.findall(row.get("Refers to", "")),
        )

    def _entries(self) -> List[CatalogEntry]:
        """Read the whole catalogue.

        Returns:
            List[CatalogEntry]: Every row of every page, the pages sorted by name.
        """
        entries: List[CatalogEntry] = []
        for folder in self.CATALOGS:
            for page in sorted((self.root / self.MODEL / folder).glob("*.md")):
                text = page.read_text(encoding="utf-8")
                schema = self.SCHEMA.search(text)
                if page.name == "README.md":
                    continue
                name = schema.group(1) if schema else ""
                entries += [self._entry(page, name, row) for row in self._rows(text) if "Kind" in row]
        return entries

    def _owners(self) -> Dict[str, CatalogEntry]:
        """Find the row that owns each table of the catalogue.

        Returns:
            Dict[str, CatalogEntry]: The row of each table, by the table's full name.
        """
        return {
            entry.qualified(entry.table): entry for entry in self._entries() if entry.table and entry.kind != "same"
        }

    def _database_pages(self) -> List[Path]:
        """List the pages that describe a whole database.

        Returns:
            List[Path]: The pages, sorted by name.
        """
        return sorted((self.root / self.MODEL).glob("*-database.md"))

    def _tables(self) -> Dict[str, DatabaseTable]:
        """Read every table of the database pages.

        Returns:
            Dict[str, DatabaseTable]: The tables, by their full name.
        """
        tables: Dict[str, DatabaseTable] = {}
        for page in self._database_pages():
            parts = self.TABLE.split(page.read_text(encoding="utf-8"))
            for name, text in zip(parts[1::2], parts[2::2], strict=True):
                body = re.split(r"^## ", text, maxsplit=1, flags=re.MULTILINE)[0]
                rights = re.search(r"^- \*\*Service user may:\*\* (.+)$", body, re.MULTILINE)
                rows = self._rows(body)
                tables[name] = DatabaseTable(
                    page=page.relative_to(self.root).as_posix(),
                    name=name,
                    rights=rights.group(1).split(", ") if rights else [],
                    columns={row["Column"].strip("`"): row["Type"].strip("`") for row in rows if "Column" in row},
                    keys=[
                        (row["Key or index"], self.NAME.findall(row["Columns"]), row["Serves"])
                        for row in rows
                        if "Key or index" in row
                    ],
                    cells=[row["Columns"] for row in rows if "Key or index" in row],
                    empty={row["Column"].strip("`"): row.get("Empty", "") for row in rows if "Column" in row},
                    rules={row["Column"].strip("`"): row.get("Rule", "") for row in rows if "Column" in row},
                    built_by="".join(self.BUILT_BY.findall(body)[:1]),
                )
        return tables

    ####################################################################################################################
    # Publicly Exposed Methods
    ####################################################################################################################

    def tables(self) -> Dict[str, DatabaseTable]:
        """Read every table of the database pages.

        Returns:
            Dict[str, DatabaseTable]: The tables, by their full name, with each column's emptiness and rule.
        """
        return self._tables()

    def entities_not_placed_once(self) -> List[str]:
        """Find the entity pages that the catalogue leaves out, places twice, or that do not exist.

        Returns:
            List[str]: One message per entity page.
        """
        pages = {page.relative_to(self.root).as_posix() for page in self.root.glob(self.ENTITIES)}
        placed = Counter(entry.entity for entry in self._entries() if entry.entity)
        return [f"{page}: placed {placed[page]} times" for page in sorted(pages) if placed[page] != 1] + [
            f"{page}: no such entity page" for page in sorted(set(placed) - pages)
        ]

    def rows_against_their_kind(self) -> List[str]:
        """Find the rows of the catalogue whose kind, database, table or parent do not fit together.

        Returns:
            List[str]: One message per row.
        """
        found = []
        for entry in self._entries():
            where = f"{entry.page}: {entry.table or entry.entity}"
            if not entry.schema:
                found.append(f"{where}: the page gives no schema")
            if entry.kind not in self.KINDS:
                found.append(f"{where}: unknown kind {entry.kind}")
            if bool(entry.table) == (entry.kind == "external"):
                found.append(f"{where}: every kind but external has a table")
            if entry.entity and entry.kind != "external" and entry.database not in self.DATABASES:
                found.append(f"{where}: unknown database {entry.database}")
            if entry.entity and (entry.kind == "line") != bool(entry.parents):
                found.append(f"{where}: a line has a parent, and nothing else has one")
            if entry.entity and entry.kind == "reference" and entry.database == "company":
                found.append(f"{where}: a reference is never in a company database")
        return found

    def fixed_rows_that_change(self) -> List[str]:
        """Find the entries and the computed rows whose entity goes from one state to another.

        Returns:
            List[str]: One message per step of a lifecycle that would change a row.
        """
        owners = self._owners()
        found = []
        for entry in self._entries():
            page = self.root / entry.entity
            owner = owners.get(entry.qualified(entry.table), entry)
            if owner.kind not in self.KNOWN_FROM_OTHERS or not entry.entity or not page.is_file():
                continue
            for before, after in self.STEP.findall(page.read_text(encoding="utf-8")):
                if before != after and after not in self.KNOWN_FROM_OTHERS[owner.kind]:
                    found.append(f"{entry.page}: {entry.table}: {owner.kind} goes from {before} to {after}")
        return found

    def rows_without_their_company(self) -> List[str]:
        """Find the tables of a shared database whose entity has a company that the row does not name.

        Returns:
            List[str]: One message per row: without its company, row-level security cannot isolate it.
        """
        found = []
        for entry in self._entries():
            page = self.root / entry.entity
            if entry.database not in self.SHARED or entry.kind == "same" or not entry.entity or not page.is_file():
                continue
            fields = [row["Name"] for row in self._rows(page.read_text(encoding="utf-8")) if "Validation" in row]
            named = self.COMPANY in [entry.qualified(name) for name in entry.links]
            if not named and any(re.search(r"\bcompany\b", field) for field in fields):
                found.append(f"{entry.page}: {entry.table}: does not name its company")
        return found

    def tables_described_twice(self) -> List[str]:
        """Find the tables that two rows of the catalogue own, or that a database page describes twice.

        Returns:
            List[str]: The full names of the tables.
        """
        owned = Counter(
            entry.qualified(entry.table) for entry in self._entries() if entry.table and entry.kind != "same"
        )
        described = Counter(
            name for page in self._database_pages() for name in self.TABLE.findall(page.read_text(encoding="utf-8"))
        )
        return sorted({table for counts in (owned, described) for table, count in counts.items() if count > 1})

    def links_across_companies(self) -> List[str]:
        """Find the links that a sector or a database shared by companies cannot follow.

        Returns:
            List[str]: One message per link: it needs the table of another sector, or it leads to a company's database
                without saying which company.
        """
        owners = self._owners()
        found = []
        for entry in self._entries():
            names = [entry.qualified(name) for name in [*entry.parents, *entry.links]]
            for name in [*names, entry.table] if entry.kind == "same" else names:
                where = f"{entry.page}: {entry.table or entry.entity} to {name}"
                schema = name.split(".")[0]
                if self.SECTOR.fullmatch(schema) and schema != entry.schema:
                    found.append(f"{where}: the table of another sector")
                target = owners.get(name)
                leaves = entry.database in self.SHARED and target is not None and target.database == "company"
                if leaves and entry.kind != "same" and self.COMPANY not in names:
                    found.append(f"{where}: does not say which company")
        return found

    def links_to_nowhere(self) -> List[str]:
        """Find the links of the catalogue that the database could not hold.

        Returns:
            List[str]: One message per link: its table does not exist, or it is a foreign key to another database, to a
                computed table, or a line's parent in another schema.
        """
        owners = self._owners()
        found = []
        for entry in self._entries():
            repeated = [entry.table] if entry.kind == "same" else []
            for name in [*repeated, *entry.parents, *entry.links]:
                target = owners.get(entry.qualified(name))
                where = f"{entry.page}: {entry.table or entry.entity} to {name}"
                if target is None:
                    found.append(f"{where}: no such table")
                elif entry.kind == "same" or "." in name:
                    continue
                elif entry.database and target.database and target.database != entry.database:
                    found.append(f"{where}: a foreign key from {entry.database} to {target.database}")
                elif target.kind == "computed":
                    found.append(f"{where}: a foreign key to a computed table")
            for name in entry.parents:
                if "." in name:
                    found.append(f"{entry.page}: {entry.table}: its parent {name} is in another schema")
        return found

    def databases_against_the_catalog(self) -> List[str]:
        """Find the tables of the catalogue that their database's page forgets, and the past that it lets change.

        Returns:
            List[str]: One message per table.
        """
        tables = self._tables()
        found = []
        for page in self._database_pages():
            database = page.name.removesuffix("-database.md").replace("-", " ")
            later = set(self.LATER.findall(page.read_text(encoding="utf-8")))
            for name, entry in self._owners().items():
                if entry.database != database:
                    continue
                if name not in tables and name not in later:
                    found.append(f"{name}: not on {page.name}")
        fixed = {name for name, entry in self._owners().items() if entry.kind == "entry"} | self.TRAIL
        for name, table in tables.items():
            if (name in fixed or name.endswith("_history")) and {"change", "delete"} & set(table.rights):
                found.append(f"{name}: the service may change or delete the past")
        return found

    def tables_without_sound_keys(self) -> List[str]:
        """Find the keys and indexes of the database pages that PostgreSQL would refuse, or that serve nothing.

        Returns:
            List[str]: One message per key: not one primary key, a column that does not exist, a foreign key that does
                not match its target's key or has no index, or an index that names no query.
        """
        tables = self._tables()
        found = []
        for table in tables.values():
            if len(table.columns_of("primary key")) != 1:
                found.append(f"{table.name}: not one primary key")
            if "read" not in table.rights:
                found.append(f"{table.name}: no rights for the service's user")
            indexed = [
                columns
                for described, columns, _ in table.keys
                if not described.startswith("foreign key")
                and (" where " not in described or f"where `{''.join(columns[:1])} is not null`" in described)
            ]
            for described, columns, serves in table.keys:
                where = f"{table.name}: {described} ({', '.join(columns)})"
                condition = "".join(self.CONDITION.findall(described))
                tested = [word for word in self.WORD.findall(condition) if not word.startswith("'")]
                missing = [name for name in [*columns, *tested] if name not in {*table.columns, *self.SQL_WORDS}]
                if missing or not columns:
                    found.append(f"{where}: no such column")
                elif described.startswith("foreign key"):
                    target = tables.get("".join(self.NAME.findall(described)[:1]))
                    unique = [key for kind, key, _ in target.keys if kind == "unique"] if target else []
                    keys = [*target.columns_of("primary key"), *unique] if target else []
                    here = [table.columns[column] for column in columns]
                    if target is None or here not in [[target.columns.get(name) for name in key] for key in keys]:
                        found.append(f"{where}: does not match the key of its target")
                    if not any(index[: len(columns)] == columns for index in indexed):
                        found.append(f"{where}: no index")
                elif described.startswith("index") and not serves.strip("- "):
                    found.append(f"{where}: serves no query")
        return found
