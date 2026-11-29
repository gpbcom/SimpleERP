from __future__ import annotations

# Standard library imports
from pathlib import Path
from typing import Dict

# A small workspace in both layouts: the models library, two libraries and two services, one of each layout.
# ``erp-outbox`` imports ``events/envelope.py``, which imports ``events/stamps.py`` (relative import); ``sales``
# imports ``erp_models.money`` (re-exported by ``money/__init__.py``) and depends on ``erp-outbox``; ``billing``, a
# service of the layout D576, imports the submodule ``paging.cursor_page``; nothing imports ``ids/company_id.py``.
MODELS = "backend/models"
SOURCE = "backend/models/src/erp_models"
OUTBOX = "backend/shared/outbox"
LOGGING = "backend/shared/logging"
SALES = "backend/services/sales"
BILLING = "backend/billing"
WORKSPACE: Dict[str, str] = {
    f"{MODELS}/pyproject.toml": "[project]\nname = 'erp-models'\n",
    f"{SOURCE}/__init__.py": "",
    f"{SOURCE}/base/__init__.py": "",
    f"{SOURCE}/base/erp_model.py": "class ErpModel: ...\n",
    f"{SOURCE}/catalogs/__init__.py": "",
    f"{SOURCE}/catalogs/yaml_catalog.py": "class YamlCatalog: ...\n",
    f"{SOURCE}/exceptions/__init__.py": "from erp_models.exceptions.se_error import SEError\n",
    f"{SOURCE}/exceptions/se_error.py": "class SEError(Exception): ...\n",
    f"{SOURCE}/money/__init__.py": "from erp_models.money.money import Money\n",
    f"{SOURCE}/money/money.py": "from erp_models.base.erp_model import ErpModel\n\n\nclass Money(ErpModel): ...\n",
    f"{SOURCE}/events/__init__.py": "",
    f"{SOURCE}/events/envelope.py": "from .stamps import stamp\n\n\nclass Envelope: ...\n",
    f"{SOURCE}/events/stamps.py": "def stamp() -> None: ...\n",
    f"{SOURCE}/paging/__init__.py": "",
    f"{SOURCE}/paging/cursor_page.py": "class CursorPage: ...\n",
    f"{SOURCE}/ids/__init__.py": "",
    f"{SOURCE}/ids/company_id.py": "class CompanyId: ...\n",
    f"{MODELS}/tests/money/test_money.py": "from erp_models.money.money import Money\n",
    f"{MODELS}/tests/events/envelope/test_envelope_fields.py": "",
    f"{OUTBOX}/pyproject.toml": "[project]\nname = 'erp-outbox'\n",
    f"{OUTBOX}/src/erp_outbox/store.py": "from erp_models.events.envelope import Envelope\n",
    f"{LOGGING}/pyproject.toml": "[project]\nname = 'erp_logging'\n",
    f"{LOGGING}/src/erp_logging/setup.py": "import logging\n",
    f"{SALES}/pyproject.toml": "[project]\nname = 'sales'\ndependencies = ['erp-outbox>=0.1', 'fastapi']\n",
    f"{SALES}/Dockerfile": "FROM scratch\n",
    f"{SALES}/src/erp_sales/app.py": "from erp_models.money import Money\n",
    f"{BILLING}/pyproject.toml": "[project]\nname = 'billing'\n",
    f"{BILLING}/Dockerfile": "FROM scratch\n",
    f"{BILLING}/tests/test_pages.py": "from erp_models.paging import cursor_page\n",
}


def write_workspace(root: Path, extra: Dict[str, str]) -> Path:
    for relative, content in {**WORKSPACE, **extra}.items():
        path = root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    return root
