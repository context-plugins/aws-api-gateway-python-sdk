from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.connection_type_variant_biczxf import ConnectionTypeVariantBiczxfOrStr
from .enums.content_handling import ContentHandlingOrStr
from .enums.response_transfer_mode import ResponseTransferModeOrStr
from .enums.type_amazon_api_gateway_integrations_api import TypeAmazonApiGatewayIntegrationsApiOrStr
from .integration_response_amazon_api_gateway_methods_api import (
    IntegrationResponseAmazonApiGatewayMethodsApi,
    IntegrationResponseAmazonApiGatewayMethodsApiDict,
)
from .tls_config import TlsConfig, TlsConfigDict


class IntegrationAmazonApiGatewayMethodsApi(SdkBaseModel):
    type_: Optional[TypeAmazonApiGatewayIntegrationsApiOrStr] = Field(default=UNSET, alias="type")
    """Specifies an API method integration type. The valid value is one of the following: For the HTTP and HTTP proxy
    integrations, each integration can specify a protocol (http/https), port and path. Standard 80 and 443 ports are
    supported as well as custom ports above 1024. An HTTP or HTTP proxy integration with a connectionType of VPC_LINK is
    referred to as a private integration and uses a VpcLink to connect API Gateway to a network load balancer of a
    VPC."""

    http_method: Optional[str] = Field(default=UNSET, alias="httpMethod")
    """Specifies the integration's HTTP method type. For the Type property, if you specify MOCK, this property is
    optional. For Lambda integrations, you must set the integration method to POST. For all other types, you must
    specify this property."""

    uri: Optional[str] = UNSET
    """Specifies Uniform Resource Identifier (URI) of the integration endpoint. For HTTP or HTTP_PROXY integrations, the
    URI must be a fully formed, encoded HTTP(S) URL according to the RFC-3986 specification for standard integrations.
    If connectionType is VPC_LINK specify the Network Load Balancer DNS name. For AWS or AWS_PROXY integrations, the URI
    is of the form arn:aws:apigateway:{region}:{subdomain.service|service}:path|action/{service_api}. Here, {Region} is
    the API Gateway region (e.g., us-east-1); {service} is the name of the integrated Amazon Web Services service (e.g.,
    s3); and {subdomain}"""

    connection_type: Optional[ConnectionTypeVariantBiczxfOrStr] = Field(default=UNSET, alias="connectionType")
    """The type of the network connection to the integration endpoint. The valid value is INTERNET for connections
    through the public routable internet or VPC_LINK for private connections between API Gateway and a network load
    balancer in a VPC. The default value is INTERNET."""

    connection_id: Optional[str] = Field(default=UNSET, alias="connectionId")
    """The ID of the VpcLink used for the integration when connectionType=VPC_LINK and undefined, otherwise."""

    credentials: Optional[str] = UNSET
    r"""Specifies the credentials required for the integration, if any. For AWS integrations, three options are
    available. To specify an IAM Role for API Gateway to assume, use the role's Amazon Resource Name (ARN). To require
    that the caller's identity be passed through from the request, specify the string arn:aws:iam::\*:user/\*. To use
    resource-based permissions on supported Amazon Web Services services, specify null."""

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
    """Specifies how the method request body of an unmapped content type will be passed through the integration request
    to the back end without transformation. A content type is unmapped if no mapping template is defined in the
    integration or the content type does not match any of the mapped content types, as specified in requestTemplates.
    The valid value is one of the following: WHEN_NO_MATCH: passes the method request body through the integration
    request to the back end without transformation when the method request content type does not match any content type
    associated with the mapping templates"""

    content_handling: Optional[ContentHandlingOrStr] = Field(default=UNSET, alias="contentHandling")
    """Specifies how to handle request payload content type conversions. Supported values are CONVERT_TO_BINARY and
    CONVERT_TO_TEXT, with the following behaviors: If this property is not defined, the request payload will be passed
    through from the method request to integration request without modification, provided that the passthroughBehavior
    is configured to support payload pass-through."""

    timeout_in_millis: Optional[int] = Field(default=UNSET, alias="timeoutInMillis")
    """Custom timeout between 50 and 29,000 milliseconds. The default value is 29,000 milliseconds or 29 seconds. You
    can increase the default value to longer than 29 seconds for Regional or private APIs only."""

    cache_namespace: Optional[str] = Field(default=UNSET, alias="cacheNamespace")
    """Specifies a group of related cached parameters. By default, API Gateway uses the resource ID as the
    cacheNamespace. You can specify the same cacheNamespace across resources to return the same cached data for requests
    to different resources."""

    cache_key_parameters: Optional[list[str]] = Field(default=UNSET, alias="cacheKeyParameters")
    """A list of request parameters whose values API Gateway caches. To be valid values for cacheKeyParameters, these
    parameters must also be specified for Method requestParameters."""

    integration_responses: Optional[dict[str, IntegrationResponseAmazonApiGatewayMethodsApi]] = Field(
        default=UNSET, alias="integrationResponses"
    )
    """Specifies the integration's responses."""

    tls_config: Optional[TlsConfig] = Field(default=UNSET, alias="tlsConfig")
    response_transfer_mode: Optional[ResponseTransferModeOrStr] = Field(default=UNSET, alias="responseTransferMode")
    """The response transfer mode of the integration."""

    integration_target: Optional[str] = Field(default=UNSET, alias="integrationTarget")
    """The ALB or NLB listener to send the request to."""


class IntegrationAmazonApiGatewayMethodsApiDict(TypedDict):
    type_: NotRequired[TypeAmazonApiGatewayIntegrationsApiOrStr]
    http_method: NotRequired[str]
    uri: NotRequired[str]
    connection_type: NotRequired[ConnectionTypeVariantBiczxfOrStr]
    connection_id: NotRequired[str]
    credentials: NotRequired[str]
    request_parameters: NotRequired[dict[str, str]]
    request_templates: NotRequired[dict[str, str]]
    passthrough_behavior: NotRequired[str]
    content_handling: NotRequired[ContentHandlingOrStr]
    timeout_in_millis: NotRequired[int]
    cache_namespace: NotRequired[str]
    cache_key_parameters: NotRequired[list[str]]
    integration_responses: NotRequired[dict[str, IntegrationResponseAmazonApiGatewayMethodsApiDict]]
    tls_config: NotRequired[TlsConfigDict]
    response_transfer_mode: NotRequired[ResponseTransferModeOrStr]
    integration_target: NotRequired[str]
