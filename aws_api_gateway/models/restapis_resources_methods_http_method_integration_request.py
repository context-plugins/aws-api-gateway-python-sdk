from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.connection_type_variant_biczxf import ConnectionTypeVariantBiczxfOrStr
from .enums.content_handling import ContentHandlingOrStr
from .enums.response_transfer_mode import ResponseTransferModeOrStr
from .enums.type_restapis_resources_methods_http_method_integration_request import (
    TypeRestapisResourcesMethodsHttpMethodIntegrationRequestOrStr,
)
from .tls_config import TlsConfig, TlsConfigDict


class RestapisResourcesMethodsHttpMethodIntegrationRequest(SdkBaseModel):
    type_: TypeRestapisResourcesMethodsHttpMethodIntegrationRequestOrStr = Field(alias="type")
    """Specifies a put integration input's type."""

    integration_http_method: Optional[str] = Field(default=UNSET, alias="integrationHttpMethod")
    """The HTTP method for the integration."""

    uri: Optional[str] = UNSET
    """Specifies Uniform Resource Identifier (URI) of the integration endpoint. For HTTP or HTTP_PROXY integrations, the
    URI must be a fully formed, encoded HTTP(S) URL according to the RFC-3986 specification, for either standard
    integration, where connectionType is not VPC_LINK, or private integration, where connectionType is VPC_LINK. For a
    private HTTP integration, the URI is not used for routing. For AWS or AWS_PROXY integrations, the URI is of the form
    arn:aws:apigateway:{region}:{subdomain.service|service}:path|action/{service_api}. Here, {Region} is the API Gateway
    region (e.g., us-east-1); {s"""

    connection_type: Optional[ConnectionTypeVariantBiczxfOrStr] = Field(default=UNSET, alias="connectionType")
    """The type of the network connection to the integration endpoint. The valid value is INTERNET for connections
    through the public routable internet or VPC_LINK for private connections between API Gateway and a network load
    balancer in a VPC. The default value is INTERNET."""

    connection_id: Optional[str] = Field(default=UNSET, alias="connectionId")
    """The ID of the VpcLink used for the integration. Specify this value only if you specify VPC_LINK as the connection
    type."""

    credentials: Optional[str] = UNSET
    """Specifies whether credentials are required for a put integration."""

    request_parameters: Optional[dict[str, str]] = Field(default=UNSET, alias="requestParameters")
    """A key-value map specifying request parameters that are passed from the method request to the back end. The key is
    an integration request parameter name and the associated value is a method request parameter value or static value
    that must be enclosed within single quotes and pre-encoded as required by the back end. The method request parameter
    value must match the pattern of method.request.{location}.{name}, where location is querystring, path, or header and
    name must be a valid and unique method request parameter name."""

    request_templates: Optional[dict[str, str]] = Field(default=UNSET, alias="requestTemplates")
    """Represents a map of Velocity templates that are applied on the request payload based on the value of the
    Content-Type header sent by the client. The content type value is the key in this map, and the template (as a
    String) is the value."""

    passthrough_behavior: Optional[str] = Field(default=UNSET, alias="passthroughBehavior")
    """Specifies the pass-through behavior for incoming requests based on the Content-Type header in the request, and
    the available mapping templates specified as the requestTemplates property on the Integration resource. There are
    three valid values: WHEN_NO_MATCH, WHEN_NO_TEMPLATES, and NEVER."""

    cache_namespace: Optional[str] = Field(default=UNSET, alias="cacheNamespace")
    """Specifies a group of related cached parameters. By default, API Gateway uses the resource ID as the
    cacheNamespace. You can specify the same cacheNamespace across resources to return the same cached data for requests
    to different resources."""

    cache_key_parameters: Optional[list[str]] = Field(default=UNSET, alias="cacheKeyParameters")
    """A list of request parameters whose values API Gateway caches. To be valid values for cacheKeyParameters, these
    parameters must also be specified for Method requestParameters."""

    content_handling: Optional[ContentHandlingOrStr] = Field(default=UNSET, alias="contentHandling")
    """Specifies how to handle request payload content type conversions. Supported values are CONVERT_TO_BINARY and
    CONVERT_TO_TEXT, with the following behaviors: If this property is not defined, the request payload will be passed
    through from the method request to integration request without modification, provided that the passthroughBehavior
    is configured to support payload pass-through."""

    timeout_in_millis: Optional[int] = Field(default=UNSET, alias="timeoutInMillis")
    """Custom timeout between 50 and 29,000 milliseconds. The default value is 29,000 milliseconds or 29 seconds. You
    can increase the default value to longer than 29 seconds for Regional or private APIs only."""

    tls_config: Optional[TlsConfig] = Field(default=UNSET, alias="tlsConfig")
    response_transfer_mode: Optional[ResponseTransferModeOrStr] = Field(default=UNSET, alias="responseTransferMode")
    """The response transfer mode of the integration."""

    integration_target: Optional[str] = Field(default=UNSET, alias="integrationTarget")
    """The ALB or NLB listener to send the request to."""


class RestapisResourcesMethodsHttpMethodIntegrationRequestDict(TypedDict):
    type_: TypeRestapisResourcesMethodsHttpMethodIntegrationRequestOrStr
    integration_http_method: NotRequired[str]
    uri: NotRequired[str]
    connection_type: NotRequired[ConnectionTypeVariantBiczxfOrStr]
    connection_id: NotRequired[str]
    credentials: NotRequired[str]
    request_parameters: NotRequired[dict[str, str]]
    request_templates: NotRequired[dict[str, str]]
    passthrough_behavior: NotRequired[str]
    cache_namespace: NotRequired[str]
    cache_key_parameters: NotRequired[list[str]]
    content_handling: NotRequired[ContentHandlingOrStr]
    timeout_in_millis: NotRequired[int]
    tls_config: NotRequired[TlsConfigDict]
    response_transfer_mode: NotRequired[ResponseTransferModeOrStr]
    integration_target: NotRequired[str]
