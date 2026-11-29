from __future__ import annotations

# Standard library imports
from typing import List, NamedTuple, Optional

# First-party imports
from erp_ci.spec_checks.spec_ids.models.spec_id_citation import SpecIdCitation


class SpecIdFile(NamedTuple):
    """One file scanned by ``spec_ids.py --scan``.

    Attributes:
        path (str): The path of the file.
        spec_id (Optional[str]): The ID its file name carries, or None.
        citations (List[SpecIdCitation]): The IDs it cites, in line then column order.
    """

    path: str
    spec_id: Optional[str]
    citations: List[SpecIdCitation]
