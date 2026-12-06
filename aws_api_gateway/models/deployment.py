from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .method_snapshot import MethodSnapshot, MethodSnapshotDict


class Deployment(SdkBaseModel):
    id: Optional[str] = UNSET
    """The identifier for the deployment resource."""

    description: Optional[str] = UNSET
    """The description for the deployment resource."""

    created_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdDate")
    """The date and time that the deployment resource was created."""

    api_summary: Optional[dict[str, MethodSnapshot]] = Field(default=UNSET, alias="apiSummary")
    """A summary of the RestApi at the date and time that the deployment resource was created."""


class DeploymentDict(TypedDict):
    id: NotRequired[str]
    description: NotRequired[str]
    created_date: NotRequired[RFC3339DateTime]
    api_summary: NotRequired[dict[str, MethodSnapshotDict]]
