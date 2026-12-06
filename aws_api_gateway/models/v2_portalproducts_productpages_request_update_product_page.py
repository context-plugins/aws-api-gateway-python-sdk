from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .display_content import DisplayContent, DisplayContentDict


class V2PortalproductsProductpagesRequestUpdateProductPage(SdkBaseModel):
    display_content: Optional[DisplayContent] = Field(default=UNSET, alias="DisplayContent")


class V2PortalproductsProductpagesRequestUpdateProductPageDict(TypedDict):
    display_content: NotRequired[DisplayContentDict]
