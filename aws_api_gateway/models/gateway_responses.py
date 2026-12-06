from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .gateway_response import GatewayResponse, GatewayResponseDict


class GatewayResponses(SdkBaseModel):
    items: Optional[list[GatewayResponse]] = UNSET
    """Returns the entire collection, because of no pagination support."""

    position: Optional[str] = UNSET
    """The current pagination position in the paged result set. The GatewayResponse collection does not support
    pagination and the position does not apply here."""


class GatewayResponsesDict(TypedDict):
    items: NotRequired[list[GatewayResponseDict]]
    position: NotRequired[str]
