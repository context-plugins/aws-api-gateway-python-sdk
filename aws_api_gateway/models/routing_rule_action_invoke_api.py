from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RoutingRuleActionInvokeApi(SdkBaseModel):
    api_id: str = Field(alias="ApiId")
    stage: str = Field(alias="Stage")
    strip_base_path: Optional[bool] = Field(default=UNSET, alias="StripBasePath")
    """The strip base path setting."""


class RoutingRuleActionInvokeApiDict(TypedDict):
    api_id: str
    stage: str
    strip_base_path: NotRequired[bool]
