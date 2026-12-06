from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .endpoint_display_content import EndpointDisplayContent, EndpointDisplayContentDict
from .enums.try_it_state_variant_zjnfjd import TryItStateVariantZjnfjdOrStr


class V2PortalproductsProductrestendpointpagesRequestUpdateProductRestEndpointPage(SdkBaseModel):
    display_content: Optional[EndpointDisplayContent] = Field(default=UNSET, alias="DisplayContent")
    try_it_state: Optional[TryItStateVariantZjnfjdOrStr] = Field(default=UNSET, alias="TryItState")
    """The try it state of a product REST endpoint page."""


class V2PortalproductsProductrestendpointpagesRequestUpdateProductRestEndpointPageDict(TypedDict):
    display_content: NotRequired[EndpointDisplayContentDict]
    try_it_state: NotRequired[TryItStateVariantZjnfjdOrStr]
