from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .endpoint_display_content_response import EndpointDisplayContentResponse, EndpointDisplayContentResponseDict
from .enums.status import StatusOrStr
from .enums.try_it_state_variant_zjnfjd import TryItStateVariantZjnfjdOrStr
from .rest_endpoint_identifier import RestEndpointIdentifier, RestEndpointIdentifierDict
from .status_exception import StatusException, StatusExceptionDict


class UpdateProductRestEndpointPageResponse(SdkBaseModel):
    display_content: Optional[EndpointDisplayContentResponse] = Field(default=UNSET, alias="DisplayContent")
    last_modified: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModified")
    """The timestamp when the product REST endpoint page was last modified."""

    product_rest_endpoint_page_arn: Optional[str] = Field(default=UNSET, alias="ProductRestEndpointPageArn")
    """The ARN of the product REST endpoint page."""

    product_rest_endpoint_page_id: Optional[str] = Field(default=UNSET, alias="ProductRestEndpointPageId")
    """The product REST endpoint page identifier."""

    rest_endpoint_identifier: Optional[RestEndpointIdentifier] = Field(default=UNSET, alias="RestEndpointIdentifier")
    status: Optional[StatusOrStr] = Field(default=UNSET, alias="Status")
    """The status."""

    status_exception: Optional[StatusException] = Field(default=UNSET, alias="StatusException")
    try_it_state: Optional[TryItStateVariantZjnfjdOrStr] = Field(default=UNSET, alias="TryItState")
    """The try it state of a product REST endpoint page."""


class UpdateProductRestEndpointPageResponseDict(TypedDict):
    display_content: NotRequired[EndpointDisplayContentResponseDict]
    last_modified: NotRequired[RFC3339DateTime]
    product_rest_endpoint_page_arn: NotRequired[str]
    product_rest_endpoint_page_id: NotRequired[str]
    rest_endpoint_identifier: NotRequired[RestEndpointIdentifierDict]
    status: NotRequired[StatusOrStr]
    status_exception: NotRequired[StatusExceptionDict]
    try_it_state: NotRequired[TryItStateVariantZjnfjdOrStr]
