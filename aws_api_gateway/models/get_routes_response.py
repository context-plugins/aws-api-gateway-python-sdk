from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route import Route, RouteDict


class GetRoutesResponse(SdkBaseModel):
    items: Optional[list[Route]] = Field(default=UNSET, alias="Items")
    """The elements from this collection."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The next page of elements from this collection. Not valid for the last element of the collection."""


class GetRoutesResponseDict(TypedDict):
    items: NotRequired[list[RouteDict]]
    next_token: NotRequired[str]
