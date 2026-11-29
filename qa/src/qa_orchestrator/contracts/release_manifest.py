from __future__ import annotations

from typing import List, Literal, Optional

from qa_orchestrator.contracts.common import Build, ContractModel, Milestone, SchemaVersion, SpecId, Timestamp


class DeliveredItem(ContractModel):
    """One spec item a build declares delivered.

    Attributes:
        spec_id (str): The spec item.
        status (str): ``delivered``, ``partial`` (with a note) or ``disabled``.
        milestone (str): The milestone that delivered it.
        note (Optional[str]): What is missing when the item is partial.
    """

    spec_id: SpecId
    status: Literal["delivered", "partial", "disabled"]
    milestone: Milestone
    note: Optional[str] = None


class ReleaseManifest(ContractModel):
    """The spec IDs a build delivers (``release-manifest.schema.json``, Appendix B.2).

    Attributes:
        schema_version (str): Contract version, 1.x.
        milestone (str): The milestone of the build.
        build (Build): The build.
        spec_bundle_version (str): The spec bundle the IDs refer to.
        generated_at (datetime): When the manifest was generated.
        delivered (List[DeliveredItem]): Every delivered spec item.
        known_limitations (Optional[List[str]]): What the build knowingly lacks.
    """

    schema_version: SchemaVersion
    milestone: Milestone
    build: Build
    spec_bundle_version: str
    generated_at: Timestamp
    delivered: List[DeliveredItem]
    known_limitations: Optional[List[str]] = None
