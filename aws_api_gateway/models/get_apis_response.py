from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api import Api, ApiDict


class GetApisResponse(SdkBaseModel):
    items: Optional[list[Api]] = Field(default=UNSET, alias="Items")
    """The elements from this collection."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The next page of elements from this collection. Not valid for the last element of the collection."""


class GetApisResponseDict(TypedDict):
    items: NotRequired[list[ApiDict]]
    next_token: NotRequired[str]
