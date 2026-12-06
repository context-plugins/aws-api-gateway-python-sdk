from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.deployment_status import DeploymentStatusOrStr


class UpdateDeploymentResponse(SdkBaseModel):
    auto_deployed: Optional[bool] = Field(default=UNSET, alias="AutoDeployed")
    """Specifies whether a deployment was automatically released."""

    created_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedDate")
    """The date and time when the Deployment resource was created."""

    deployment_id: Optional[str] = Field(default=UNSET, alias="DeploymentId")
    """The identifier for the deployment."""

    deployment_status: Optional[DeploymentStatusOrStr] = Field(default=UNSET, alias="DeploymentStatus")
    """The status of the deployment: PENDING, FAILED, or SUCCEEDED."""

    deployment_status_message: Optional[str] = Field(default=UNSET, alias="DeploymentStatusMessage")
    """May contain additional feedback on the status of an API deployment."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description for the deployment."""


class UpdateDeploymentResponseDict(TypedDict):
    auto_deployed: NotRequired[bool]
    created_date: NotRequired[RFC3339DateTime]
    deployment_id: NotRequired[str]
    deployment_status: NotRequired[DeploymentStatusOrStr]
    deployment_status_message: NotRequired[str]
    description: NotRequired[str]
