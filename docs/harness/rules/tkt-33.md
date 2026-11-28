# <a id="tkt-33"></a>TKT-33: Harness code follows AGENT.md

A rule of the SimpleERP ticket harness: [all the rules](README.md), and the index every session loads,
[`.claude/rules/tickets.md`](../../../.claude/rules/tickets.md#tkt-33).

**Rule:**

- **Every Python file of the harness follows every rule of `AGENT.md`**, written like the code of P0 in
  `backend/shared/`: one class per file, five Python files per folder at most, nothing at module level but
  `__all__`, no nested function, no `@staticmethod`, the two banners with the sync methods before the async ones,
  `typing` types and never `|`, the three import groups under their comments, a Google docstring on every class and
  method (private ones included), the naming, the `SE` exceptions in `exceptions/` packages re-exported by a sorted
  `__all__`, the messages and the logging. The harness's Python is `.claude/scripts/`, `.claude/hooks/`,
  `.claude/skills/*/scripts/` and `.github/scripts/`. `AGENT.md`, "Harness code", states the differences below.
- **Packages.** The classes of `.claude/` live in the package `erp_harness`, folder `.claude/scripts/erp_harness/`,
  one sub-package per concern (`specs`, `tickets`, `plans`, `markdown`, `github`, `reports`, `docs`, `contracts`,
  `hooks`, and `commands` for the shared base), with its command classes in `<concern>/commands/`, its data holders in
  `<concern>/models/`, its exceptions in `<concern>/models/exceptions/`, and sub-folders by entity type when a folder
  would pass five files. The classes of `.github/scripts/` live in `erp_ci`, folder `.github/scripts/erp_ci/`, the
  same way: CI's sparse checkouts read only `.github/scripts/`, so `erp_ci` never imports `erp_harness`, nor the
  other way round.
- **A command file keeps its path**, because workflows, skills, hook settings, agents and documents call it by path
  (`python3 .claude/skills/ticket/scripts/check_ticket.py <ID>`). It holds only its module docstring (what it does
  and its usage), `from __future__ import annotations`, `import sys` and `from pathlib import Path` under
  `# Standard library imports`, and one `if __name__ == "__main__":` block of three statements: it puts its script
  folder (`.claude/scripts/` or `.github/scripts/`, computed from `Path(__file__)`) first on `sys.path`, imports its
  command class, and calls `sys.exit(<Name>Command().main(sys.argv[1:]))`. That block is the only code at module level
  besides `__all__`, and its import the only one below the top of a file. An executable command file keeps its
  shebang.
- **Commands share a base class**, `HarnessCommand` (`.claude/scripts/erp_harness/commands/harness_command.py`),
  since every command has `main`. A command writes its work in `handle(argv: List[str]) -> int`; `main` configures
  the logging once, to `sys.stderr`, at the level of `ERP_HARNESS_LOG_LEVEL` (`WARNING` by default), then calls it.
  A command prints its results to stdout, and may use `argparse`; every other class returns values and never prints,
  nor reads `sys.argv` or `sys.path`.
- **Standard library only**, as code run by the system's `python3`, which holds `yaml` and nothing else for sure: no
  Pydantic. Data holders are `@dataclass(frozen=True)` or `NamedTuple` classes, one per file, in a `models/`
  sub-package of their concern; constants and compiled regular expressions are `ClassVar` in `UPPER_CASE`.
- **Logging.** A class outside `models` takes `logger: Optional[Logger] = None` as its last constructor argument and
  logs as `AGENT.md` says. **A refusal the command reports itself (its usage, a hook's message on stderr) is logged at
  `INFO`**, so that the stderr of a command run at the default level stays its own.
- **Behaviour is unchanged by a conversion.** Every command line, option, exit code, stdout and stderr at the default
  log level, and every file a command writes stays byte for byte the same, hook protocols included. A conversion
  compares the old command and the new on the real repository before it is handed back.
- **Tests** import the classes (`.claude/scripts` is on pytest's `pythonpath`, `.github/scripts` will be with
  `erp_ci`): `from erp_harness.specs.spec_id_index import SpecIdIndex`. A test that runs a command runs its path as a
  child process. Tests follow `AGENT.md`, "Tests".
- **The backlog.** The harness files not converted yet are their entries in `[tool.ruff.lint.per-file-ignores]` of
  `pyproject.toml`, and nothing else: `.claude/` entries carry the ruff ignores the harness had
  (`D`, `N`, `PT`, `SIM`, `B`, `RUF`, `G`, `E501`), `.github/scripts/` entries none (`[]`). `tests/conventions/`
  skips exactly these files, and fails on an entry that names no command file of the repository (a removed file, a
  glob, a package file) and on an entry whose ignores differ from the others of its folder. Converting a file means
  removing its line, so that ruff's full rules and every convention test judge it; a new harness file is written to
  this standard and never added to the list.

**Why:** the person asked on 2026-11-28: "ensure that the harness code is written with the same standard as the other
Python code written as defined in CLAUDE.md and AGENT.md, and like the code written during the P0 milestone". The
harness had 492 module-level functions, 405 module-level assignments, 6 nested functions, 145 definitions without a
docstring, a file of several classes and a folder of ten files, in 37 files and 12,521 lines, with ruff loosened for
the whole of `.claude/`, and scripts reaching each other through `sys.path` at import time. Code that agents read and
change on every ticket was the one code of the repository that no rule judged. A backlog written in one list, which
shrinks file by file and cannot grow, lets the conversion land in steps without loosening a converted file again.

**Check:** the tests of `tests/conventions/harness/` pass (each rule of `harness_scanner.py` catches its violation on a
tree the test writes, a file of the backlog is not judged until its line goes, a stale or uneven backlog entry is
found, and the real repository passes), the other tests of `tests/conventions/` pass on the converted harness files,
`tests/harness/commands/test_harness_command.py` passes (the logs go to stderr only), and CI runs
`uv run ruff check .claude .github/scripts tests` with the full rules on every converted file;
`grep -n 'tkt-33' .claude/rules/tickets.md docs/harness/rules/tkt-33.md` finds the index entry and the heading.
