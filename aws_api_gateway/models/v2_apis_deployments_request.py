from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V2ApisDeploymentsRequest(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description for the deployment resource."""

    stage_name: Optional[str] = Field(default=UNSET, alias="StageName")
    """The name of the Stage resource for the Deployment resource to create."""


class V2ApisDeploymentsRequestDict(TypedDict):
    description: NotRequired[str]
    stage_name: NotRequired[str]
