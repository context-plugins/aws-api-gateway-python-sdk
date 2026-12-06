from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V2DomainnamesApimappingsRequest(SdkBaseModel):
    api_id: str = Field(alias="ApiId")
    """The API identifier."""

    api_mapping_key: Optional[str] = Field(default=UNSET, alias="ApiMappingKey")
    """The API mapping key."""

    stage: str = Field(alias="Stage")
    """The API stage."""


class V2DomainnamesApimappingsRequestDict(TypedDict):
    api_id: str
    api_mapping_key: NotRequired[str]
    stage: str
