from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .apigateway_vpc_link import ApigatewayVpcLink, ApigatewayVpcLinkDict


class GetVpcLinksResponse(SdkBaseModel):
    items: Optional[list[ApigatewayVpcLink]] = Field(default=UNSET, alias="Items")
    """A collection of VPC links."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The next page of elements from this collection. Not valid for the last element of the collection."""


class GetVpcLinksResponseDict(TypedDict):
    items: NotRequired[list[ApigatewayVpcLinkDict]]
    next_token: NotRequired[str]
