from __future__ import annotations

from typing import Annotated, Literal

from pydantic import AwareDatetime, BaseModel, ConfigDict, Field

SchemaVersion = Annotated[str, Field(pattern=r"^1\.[0-9]+$", description="Contract version, 1.x.")]
Milestone = Annotated[str, Field(pattern=r"^P([0-9]|1[0-2])$", description="A milestone, P0 to P12.")]
RunId = Annotated[str, Field(pattern=r"^P([0-9]|1[0-2])-[0-9a-f]{12}-a[0-9]+$", description="A run ID (§3.2).")]
SpecId = Annotated[str, Field(pattern=r"^SPEC-[A-Z0-9-]+$", description="A spec item ID.")]
DecisionId = Annotated[str, Field(pattern=r"^DR-[0-9]{4}$", description="A decision record ID.")]
RuleId = Annotated[str, Field(pattern=r"^R-[A-Z0-9-]+-[0-9]{3}$", description="A rule ID (§5.2).")]
NeedId = Annotated[str, Field(pattern=r"^N-[a-z0-9-]+-[0-9]{3}$", description="A dossier need ID (§4.5).")]
SourceId = Annotated[str, Field(pattern=r"^S-[0-9]{3}$", description="A dossier source ID.")]
PersonaId = Annotated[str, Field(pattern=r"^[a-z][a-z0-9-]*$", description="A persona ID, kebab-case.")]
ImageDigest = Annotated[str, Field(pattern=r"^sha256:[0-9a-f]{64}$", description="A container image digest.")]
Timestamp = Annotated[AwareDatetime, Field(description="An RFC 3339 date-time with its offset.")]
Severity = Literal["S1", "S2", "S3", "S4"]
Level = Literal["low", "medium", "high"]


class ContractModel(BaseModel):
    """The base of every contract model: an object whose schema says ``additionalProperties: false``.

    Notes:
        The JSON Schemas of ``contracts/`` are the source of truth (CLAUDE.md §4). A model refuses what its schema
        refuses where pydantic can say it, and ``qa validate`` checks documents against the schema itself.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)


class OpenContractModel(BaseModel):
    """The base of a contract object whose schema allows properties it does not list."""

    model_config = ConfigDict(extra="allow", frozen=True)


class Build(ContractModel):
    """The SimpleERP build under test.

    Attributes:
        image_digest (str): The digest of the image the test environment runs.
        version (str): The build version, such as ``0.3.0+build.412``.
    """

    image_digest: ImageDigest
    version: str
