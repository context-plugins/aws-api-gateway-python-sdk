from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.content_handling_variant_ayijch import ContentHandlingVariantAyijchOrStr


class RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequest(SdkBaseModel):
    selection_pattern: Optional[str] = Field(default=UNSET, alias="selectionPattern")
    """Specifies the selection pattern of a put integration response."""

    response_parameters: Optional[dict[str, str]] = Field(default=UNSET, alias="responseParameters")
    """A key-value map specifying response parameters that are passed to the method response from the back end. The key
    is a method response header parameter name and the mapped value is an integration response header value, a static
    value enclosed within a pair of single quotes, or a JSON expression from the integration response body. The mapping
    key must match the pattern of method.response.header.{name}, where name is a valid and unique header name. The
    mapped non-static value must match the pattern of integration.response.header.{name} or
    integration.response.body.{JSON-expression}, where name mu"""

    response_templates: Optional[dict[str, str]] = Field(default=UNSET, alias="responseTemplates")
    """Specifies a put integration response's templates."""

    content_handling: Optional[ContentHandlingVariantAyijchOrStr] = Field(default=UNSET, alias="contentHandling")
    """Specifies how to handle response payload content type conversions. Supported values are CONVERT_TO_BINARY and
    CONVERT_TO_TEXT, with the following behaviors: If this property is not defined, the response payload will be passed
    through from the integration response to the method response without modification."""


class RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestDict(TypedDict):
    selection_pattern: NotRequired[str]
    response_parameters: NotRequired[dict[str, str]]
    response_templates: NotRequired[dict[str, str]]
    content_handling: NotRequired[ContentHandlingVariantAyijchOrStr]
