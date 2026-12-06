from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .display_content import DisplayContent, DisplayContentDict


class V2PortalproductsProductpagesRequest(SdkBaseModel):
    display_content: DisplayContent = Field(alias="DisplayContent")


class V2PortalproductsProductpagesRequestDict(TypedDict):
    display_content: DisplayContentDict
