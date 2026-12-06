from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cors import Cors, CorsDict
from .enums.ip_address_type_v2_apis_request import IpAddressTypeV2ApisRequestOrStr


class V2ApisRequestUpdateApi(SdkBaseModel):
    api_key_selection_expression: Optional[str] = Field(default=UNSET, alias="ApiKeySelectionExpression")
    """An API key selection expression. Supported only for WebSocket APIs. See API Key Selection Expressions."""

    cors_configuration: Optional[Cors] = Field(default=UNSET, alias="CorsConfiguration")
    credentials_arn: Optional[str] = Field(default=UNSET, alias="CredentialsArn")
    """This property is part of quick create. It specifies the credentials required for the integration, if any. For a
    Lambda integration, three options are available. To specify an IAM Role for API Gateway to assume, use the role's
    Amazon Resource Name (ARN). To require that the caller's identity be passed through from the request, specify
    arn:aws:iam::*:user/*. To use resource-based permissions on supported AWS services, don't specify this parameter.
    Currently, this property is not used for HTTP integrations. If provided, this value replaces the credentials
    associated with the quick create integrat"""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the API."""

    disable_schema_validation: Optional[bool] = Field(default=UNSET, alias="DisableSchemaValidation")
    """Avoid validating models when creating a deployment. Supported only for WebSocket APIs."""

    disable_execute_api_endpoint: Optional[bool] = Field(default=UNSET, alias="DisableExecuteApiEndpoint")
    """Specifies whether clients can invoke your API by using the default execute-api endpoint. By default, clients can
    invoke your API with the default https://{api_id}.execute-api.{region}.amazonaws.com endpoint. To require that
    clients use a custom domain name to invoke your API, disable the default endpoint."""

    ip_address_type: Optional[IpAddressTypeV2ApisRequestOrStr] = Field(default=UNSET, alias="IpAddressType")
    """The IP address types that can invoke your API or domain name."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the API."""

    route_key: Optional[str] = Field(default=UNSET, alias="RouteKey")
    """This property is part of quick create. If not specified, the route created using quick create is kept. Otherwise,
    this value replaces the route key of the quick create route. Additional routes may still be added after the API is
    updated. Supported only for HTTP APIs."""

    route_selection_expression: Optional[str] = Field(default=UNSET, alias="RouteSelectionExpression")
    """The route selection expression for the API. For HTTP APIs, the routeSelectionExpression must be ${request.method}
    ${request.path}. If not provided, this will be the default for HTTP APIs. This property is required for WebSocket
    APIs."""

    target: Optional[str] = Field(default=UNSET, alias="Target")
    """This property is part of quick create. For HTTP integrations, specify a fully qualified URL. For Lambda
    integrations, specify a function ARN. The type of the integration will be HTTP_PROXY or AWS_PROXY, respectively. The
    value provided updates the integration URI and integration type. You can update a quick-created target, but you
    can't remove it from an API. Supported only for HTTP APIs."""

    version: Optional[str] = Field(default=UNSET, alias="Version")
    """A version identifier for the API."""


class V2ApisRequestUpdateApiDict(TypedDict):
    api_key_selection_expression: NotRequired[str]
    cors_configuration: NotRequired[CorsDict]
    credentials_arn: NotRequired[str]
    description: NotRequired[str]
    disable_schema_validation: NotRequired[bool]
    disable_execute_api_endpoint: NotRequired[bool]
    ip_address_type: NotRequired[IpAddressTypeV2ApisRequestOrStr]
    name: NotRequired[str]
    route_key: NotRequired[str]
    route_selection_expression: NotRequired[str]
    target: NotRequired[str]
    version: NotRequired[str]
