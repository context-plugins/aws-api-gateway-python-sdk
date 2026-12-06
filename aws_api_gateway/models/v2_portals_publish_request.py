from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V2PortalsPublishRequest(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the portal. When the portal is published, this description becomes the last published
    description."""


class V2PortalsPublishRequestDict(TypedDict):
    description: NotRequired[str]
