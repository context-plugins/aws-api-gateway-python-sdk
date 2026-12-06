from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .display_order import DisplayOrder, DisplayOrderDict


class V2PortalproductsRequestUpdatePortalProduct(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description."""

    display_name: Optional[str] = Field(default=UNSET, alias="DisplayName")
    """The displayName."""

    display_order: Optional[DisplayOrder] = Field(default=UNSET, alias="DisplayOrder")


class V2PortalproductsRequestUpdatePortalProductDict(TypedDict):
    description: NotRequired[str]
    display_name: NotRequired[str]
    display_order: NotRequired[DisplayOrderDict]
