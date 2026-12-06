from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status import StatusOrStr
from .enums.try_it_state_variant_zjnfjd import TryItStateVariantZjnfjdOrStr
from .rest_endpoint_identifier import RestEndpointIdentifier, RestEndpointIdentifierDict
from .status_exception import StatusException, StatusExceptionDict


class ProductRestEndpointPageSummaryNoBody(SdkBaseModel):
    endpoint: str = Field(alias="Endpoint")
    """The endpoint of the product REST endpoint page."""

    last_modified: RFC3339DateTime = Field(alias="LastModified")
    """The timestamp when the product REST endpoint page was last modified."""

    operation_name: Optional[str] = Field(default=UNSET, alias="OperationName")
    """The operation name of the product REST endpoint."""

    product_rest_endpoint_page_arn: str = Field(alias="ProductRestEndpointPageArn")
    """The ARN of the product REST endpoint page."""

    product_rest_endpoint_page_id: str = Field(alias="ProductRestEndpointPageId")
    """The product REST endpoint page identifier."""

    rest_endpoint_identifier: RestEndpointIdentifier = Field(alias="RestEndpointIdentifier")
    status: StatusOrStr = Field(alias="Status")
    """The status."""

    status_exception: Optional[StatusException] = Field(default=UNSET, alias="StatusException")
    try_it_state: TryItStateVariantZjnfjdOrStr = Field(alias="TryItState")
    """The try it state of a product REST endpoint page."""


class ProductRestEndpointPageSummaryNoBodyDict(TypedDict):
    endpoint: str
    last_modified: RFC3339DateTime
    operation_name: NotRequired[str]
    product_rest_endpoint_page_arn: str
    product_rest_endpoint_page_id: str
    rest_endpoint_identifier: RestEndpointIdentifierDict
    status: StatusOrStr
    status_exception: NotRequired[StatusExceptionDict]
    try_it_state: TryItStateVariantZjnfjdOrStr
