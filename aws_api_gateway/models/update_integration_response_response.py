from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.content_handling_strategy import ContentHandlingStrategyOrStr


class UpdateIntegrationResponseResponse(SdkBaseModel):
    content_handling_strategy: Optional[ContentHandlingStrategyOrStr] = Field(
        default=UNSET, alias="ContentHandlingStrategy"
    )
    """Supported only for WebSocket APIs. Specifies how to handle response payload content type conversions. Supported
    values are CONVERT_TO_BINARY and CONVERT_TO_TEXT, with the following behaviors: CONVERT_TO_BINARY: Converts a
    response payload from a Base64-encoded string to the corresponding binary blob. CONVERT_TO_TEXT: Converts a response
    payload from a binary blob to a Base64-encoded string. If this property is not defined, the response payload will be
    passed through from the integration response to the route response or method response without modification."""

    integration_response_id: Optional[str] = Field(default=UNSET, alias="IntegrationResponseId")
    """The integration response ID."""

    integration_response_key: Optional[str] = Field(default=UNSET, alias="IntegrationResponseKey")
    """The integration response key."""

    response_parameters: Optional[dict[str, str]] = Field(default=UNSET, alias="ResponseParameters")
    """A key-value map specifying response parameters that are passed to the method response from the backend. The key
    is a method response header parameter name and the mapped value is an integration response header value, a static
    value enclosed within a pair of single quotes, or a JSON expression from the integration response body. The mapping
    key must match the pattern of method.response.header.{name}, where name is a valid and unique header name. The
    mapped non-static value must match the pattern of integration.response.header.{name} or
    integration.response.body.{JSON-expression}, where name is"""

    response_templates: Optional[dict[str, str]] = Field(default=UNSET, alias="ResponseTemplates")
    """The collection of response templates for the integration response as a string-to-string map of key-value pairs.
    Response templates are represented as a key/value map, with a content-type as the key and a template as the
    value."""

    template_selection_expression: Optional[str] = Field(default=UNSET, alias="TemplateSelectionExpression")
    """The template selection expressions for the integration response."""


class UpdateIntegrationResponseResponseDict(TypedDict):
    content_handling_strategy: NotRequired[ContentHandlingStrategyOrStr]
    integration_response_id: NotRequired[str]
    integration_response_key: NotRequired[str]
    response_parameters: NotRequired[dict[str, str]]
    response_templates: NotRequired[dict[str, str]]
    template_selection_expression: NotRequired[str]
