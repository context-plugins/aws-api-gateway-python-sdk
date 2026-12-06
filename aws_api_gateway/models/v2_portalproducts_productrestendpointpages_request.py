from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .endpoint_display_content import EndpointDisplayContent, EndpointDisplayContentDict
from .enums.try_it_state_v2_portalproducts_productrestendpointpages_request import (
    TryItStateV2PortalproductsProductrestendpointpagesRequestOrStr,
)
from .rest_endpoint_identifier import RestEndpointIdentifier, RestEndpointIdentifierDict


class V2PortalproductsProductrestendpointpagesRequest(SdkBaseModel):
    display_content: Optional[EndpointDisplayContent] = Field(default=UNSET, alias="DisplayContent")
    rest_endpoint_identifier: RestEndpointIdentifier = Field(alias="RestEndpointIdentifier")
    try_it_state: Optional[TryItStateV2PortalproductsProductrestendpointpagesRequestOrStr] = Field(
        default=UNSET, alias="TryItState"
    )
    """The try it state of the product REST endpoint page."""


class V2PortalproductsProductrestendpointpagesRequestDict(TypedDict):
    display_content: NotRequired[EndpointDisplayContentDict]
    rest_endpoint_identifier: RestEndpointIdentifierDict
    try_it_state: NotRequired[TryItStateV2PortalproductsProductrestendpointpagesRequestOrStr]
