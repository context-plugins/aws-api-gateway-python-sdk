from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateApiMappingResponse(SdkBaseModel):
    api_id: Optional[str] = Field(default=UNSET, alias="ApiId")
    """The API identifier."""

    api_mapping_id: Optional[str] = Field(default=UNSET, alias="ApiMappingId")
    """The API mapping identifier."""

    api_mapping_key: Optional[str] = Field(default=UNSET, alias="ApiMappingKey")
    """The API mapping key."""

    stage: Optional[str] = Field(default=UNSET, alias="Stage")
    """The API stage."""


class CreateApiMappingResponseDict(TypedDict):
    api_id: NotRequired[str]
    api_mapping_id: NotRequired[str]
    api_mapping_key: NotRequired[str]
    stage: NotRequired[str]
