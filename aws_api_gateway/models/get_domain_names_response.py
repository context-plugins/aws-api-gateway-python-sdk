from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .apigateway_domain_name import ApigatewayDomainName, ApigatewayDomainNameDict


class GetDomainNamesResponse(SdkBaseModel):
    items: Optional[list[ApigatewayDomainName]] = Field(default=UNSET, alias="Items")
    """The elements from this collection."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The next page of elements from this collection. Not valid for the last element of the collection."""


class GetDomainNamesResponseDict(TypedDict):
    items: NotRequired[list[ApigatewayDomainNameDict]]
    next_token: NotRequired[str]
