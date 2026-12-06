from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .apigateway_authorizer import ApigatewayAuthorizer, ApigatewayAuthorizerDict


class GetAuthorizersResponse(SdkBaseModel):
    items: Optional[list[ApigatewayAuthorizer]] = Field(default=UNSET, alias="Items")
    """The elements from this collection."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The next page of elements from this collection. Not valid for the last element of the collection."""


class GetAuthorizersResponseDict(TypedDict):
    items: NotRequired[list[ApigatewayAuthorizerDict]]
    next_token: NotRequired[str]
