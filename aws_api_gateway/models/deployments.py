from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deployment import Deployment, DeploymentDict


class Deployments(SdkBaseModel):
    items: Optional[list[Deployment]] = UNSET
    """The current page of elements from this collection."""

    position: Optional[str] = UNSET
    """The current pagination position in the paged result set."""


class DeploymentsDict(TypedDict):
    items: NotRequired[list[DeploymentDict]]
    position: NotRequired[str]
