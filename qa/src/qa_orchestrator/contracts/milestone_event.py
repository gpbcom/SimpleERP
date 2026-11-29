from __future__ import annotations

from typing import Literal

from pydantic import Field

from qa_orchestrator.contracts.common import Build, ContractModel, Milestone, SchemaVersion, Timestamp


class SpecBundleRef(ContractModel):
    """The spec bundle a milestone event points to.

    Attributes:
        version (str): The spec bundle version.
        url (str): Where the signed tarball is downloaded from.
        sha256 (str): The digest of the tarball.
    """

    version: str
    url: str
    sha256: str = Field(pattern=r"^[0-9a-f]{64}$")


class TestEnvRef(ContractModel):
    """The test environment a milestone event points to.

    Attributes:
        base_url (str): The public ingress of the QA-mode environment.
    """

    __test__ = False

    base_url: str


class MilestoneEvent(ContractModel):
    """The event the SimpleERP harness sends when a milestone is ready (``milestone-event.schema.json``, §3.1).

    Attributes:
        schema_version (str): Contract version, 1.x.
        event_id (str): The event's unique ID.
        event_type (str): Always ``milestone.ready``.
        milestone (str): The milestone, P0 to P12.
        emitted_at (datetime): When the harness sent it.
        build (Build): The build under test.
        spec_bundle (SpecBundleRef): The spec bundle of the build.
        manifest_url (str): Where the release manifest is read.
        test_env (TestEnvRef): The test environment.
        callback_url (str): Where the verdict is posted.
        reason (str): Why the event was sent.
    """

    schema_version: SchemaVersion
    event_id: str = Field(min_length=6)
    event_type: Literal["milestone.ready"]
    milestone: Milestone
    emitted_at: Timestamp
    build: Build
    spec_bundle: SpecBundleRef
    manifest_url: str
    test_env: TestEnvRef
    callback_url: str
    reason: Literal["milestone_complete", "hotfix", "manual_replay"]
