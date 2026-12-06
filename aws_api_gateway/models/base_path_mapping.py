from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BasePathMapping(SdkBaseModel):
    base_path: Optional[str] = Field(default=UNSET, alias="basePath")
    """The base path name that callers of the API must provide as part of the URL after the domain name."""

    rest_api_id: Optional[str] = Field(default=UNSET, alias="restApiId")
    """The string identifier of the associated RestApi."""

    stage: Optional[str] = UNSET
    """The name of the associated stage."""


class BasePathMappingDict(TypedDict):
    base_path: NotRequired[str]
    rest_api_id: NotRequired[str]
    stage: NotRequired[str]
