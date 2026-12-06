from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .endpoint_display_content_response import EndpointDisplayContentResponse, EndpointDisplayContentResponseDict
from .enums.status_get_product_rest_endpoint_page_response import StatusGetProductRestEndpointPageResponseOrStr
from .enums.try_it_state import TryItStateOrStr
from .rest_endpoint_identifier import RestEndpointIdentifier, RestEndpointIdentifierDict
from .status_exception import StatusException, StatusExceptionDict


class GetProductRestEndpointPageResponse(SdkBaseModel):
    display_content: Optional[EndpointDisplayContentResponse] = Field(default=UNSET, alias="DisplayContent")
    last_modified: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModified")
    """The timestamp when the product REST endpoint page was last modified."""

    product_rest_endpoint_page_arn: Optional[str] = Field(default=UNSET, alias="ProductRestEndpointPageArn")
    """The ARN of the product REST endpoint page."""

    product_rest_endpoint_page_id: Optional[str] = Field(default=UNSET, alias="ProductRestEndpointPageId")
    """The product REST endpoint page identifier."""

    raw_display_content: Optional[str] = Field(default=UNSET, alias="RawDisplayContent")
    """The raw display content of the product REST endpoint page."""

    rest_endpoint_identifier: Optional[RestEndpointIdentifier] = Field(default=UNSET, alias="RestEndpointIdentifier")
    status: Optional[StatusGetProductRestEndpointPageResponseOrStr] = Field(default=UNSET, alias="Status")
    """The status of the product REST endpoint page."""

    status_exception: Optional[StatusException] = Field(default=UNSET, alias="StatusException")
    try_it_state: Optional[TryItStateOrStr] = Field(default=UNSET, alias="TryItState")
    """The try it state."""


class GetProductRestEndpointPageResponseDict(TypedDict):
    display_content: NotRequired[EndpointDisplayContentResponseDict]
    last_modified: NotRequired[RFC3339DateTime]
    product_rest_endpoint_page_arn: NotRequired[str]
    product_rest_endpoint_page_id: NotRequired[str]
    raw_display_content: NotRequired[str]
    rest_endpoint_identifier: NotRequired[RestEndpointIdentifierDict]
    status: NotRequired[StatusGetProductRestEndpointPageResponseOrStr]
    status_exception: NotRequired[StatusExceptionDict]
    try_it_state: NotRequired[TryItStateOrStr]
