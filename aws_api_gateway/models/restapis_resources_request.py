from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RestapisResourcesRequest(SdkBaseModel):
    path_part: str = Field(alias="pathPart")
    """The last path segment for this resource."""


class RestapisResourcesRequestDict(TypedDict):
    path_part: str
