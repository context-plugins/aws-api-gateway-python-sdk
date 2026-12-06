from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .product_rest_endpoint_page_summary_no_body import (
    ProductRestEndpointPageSummaryNoBody,
    ProductRestEndpointPageSummaryNoBodyDict,
)


class ListProductRestEndpointPagesResponse(SdkBaseModel):
    items: Optional[list[ProductRestEndpointPageSummaryNoBody]] = Field(default=UNSET, alias="Items")
    """The elements from this collection."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The next page of elements from this collection. Not valid for the last element of the collection."""


class ListProductRestEndpointPagesResponseDict(TypedDict):
    items: NotRequired[list[ProductRestEndpointPageSummaryNoBodyDict]]
    next_token: NotRequired[str]
