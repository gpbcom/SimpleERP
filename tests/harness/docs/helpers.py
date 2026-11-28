from __future__ import annotations

import importlib.util
import subprocess
from pathlib import Path
from types import ModuleType
from typing import Dict

ROOT = Path(__file__).resolve().parents[3]
SCRIPT = ROOT / ".claude" / "scripts" / "docs" / "readmes.py"
FOLDER = "backend/shared/outbox"
CODE = {f"{FOLDER}/src/erp_outbox/outbox_store.py": "class OutboxStore:\n    pass\n"}
GOOD_README = """<p align="center"><h1 align="center">📦 Outbox</h1></p>

## 📑 Table of contents

- [Overview](#-overview)

## 🔭 Overview

The outbox.

## 💼 Business logic

No event is lost.

## ⚙️ How it works

```mermaid
flowchart LR
    a --> b
```

## 🕸️ Code graph

![graphify graph of backend/shared/outbox](.graphify/graph.svg)

## 📁 Structure

```text
outbox/
└── src/
```
"""


def readmes() -> ModuleType:
    """Load ``.claude/scripts/docs/readmes.py``, which is no package, by its path."""
    spec = importlib.util.spec_from_file_location("readmes", SCRIPT)
    assert spec
    assert spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def write(root: Path, files: Dict[str, str]) -> None:
    for name, text in files.items():
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        (root / name).write_text(text, encoding="utf-8")


def repository(root: Path, files: Dict[str, str]) -> Path:
    """Write ``files`` in a new git repository at ``root``; the check reads tracked and untracked files alike."""
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    write(root, files)
    return root


def stamp_graph(module: ModuleType, root: Path, folder: str, nodes: int) -> None:
    """Write the graph graphify would draw, stamped with the digest of the folder's current sources."""
    files = module.sources(folder, root)
    stamp = f"<!-- graphify sources sha256:{module.digest(folder, files, root)} nodes:{nodes} -->"
    write(root, {f"{folder}/.graphify/graph.svg": f'<?xml version="1.0"?>\n{stamp}\n<svg></svg>\n'})
