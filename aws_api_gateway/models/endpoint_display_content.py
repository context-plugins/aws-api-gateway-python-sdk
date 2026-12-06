from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .display_content_overrides import DisplayContentOverrides, DisplayContentOverridesDict


class EndpointDisplayContent(SdkBaseModel):
    none: Optional[dict[str, Any]] = Field(default=UNSET, alias="None")
    overrides: Optional[DisplayContentOverrides] = Field(default=UNSET, alias="Overrides")


class EndpointDisplayContentDict(TypedDict):
    none: NotRequired[dict[str, Any]]
    overrides: NotRequired[DisplayContentOverridesDict]
