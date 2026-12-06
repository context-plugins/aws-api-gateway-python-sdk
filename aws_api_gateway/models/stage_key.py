from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StageKey(SdkBaseModel):
    rest_api_id: Optional[str] = Field(default=UNSET, alias="restApiId")
    """The string identifier of the associated RestApi."""

    stage_name: Optional[str] = Field(default=UNSET, alias="stageName")
    """The stage name associated with the stage key."""


class StageKeyDict(TypedDict):
    rest_api_id: NotRequired[str]
    stage_name: NotRequired[str]
