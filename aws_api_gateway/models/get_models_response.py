from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .apigateway_model import ApigatewayModel, ApigatewayModelDict


class GetModelsResponse(SdkBaseModel):
    items: Optional[list[ApigatewayModel]] = Field(default=UNSET, alias="Items")
    """The elements from this collection."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The next page of elements from this collection. Not valid for the last element of the collection."""


class GetModelsResponseDict(TypedDict):
    items: NotRequired[list[ApigatewayModelDict]]
    next_token: NotRequired[str]
