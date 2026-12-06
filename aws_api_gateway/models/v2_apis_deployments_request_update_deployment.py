from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V2ApisDeploymentsRequestUpdateDeployment(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description for the deployment resource."""


class V2ApisDeploymentsRequestUpdateDeploymentDict(TypedDict):
    description: NotRequired[str]
