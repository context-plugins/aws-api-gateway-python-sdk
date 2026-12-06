from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V2DomainnamesApimappingsRequestUpdateApiMapping(SdkBaseModel):
    api_id: str = Field(alias="ApiId")
    """The API identifier."""

    api_mapping_key: Optional[str] = Field(default=UNSET, alias="ApiMappingKey")
    """The API mapping key."""

    stage: Optional[str] = Field(default=UNSET, alias="Stage")
    """The API stage."""


class V2DomainnamesApimappingsRequestUpdateApiMappingDict(TypedDict):
    api_id: str
    api_mapping_key: NotRequired[str]
    stage: NotRequired[str]
