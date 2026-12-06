from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cors import Cors, CorsDict
from .enums.ip_address_type import IpAddressTypeOrStr
from .enums.protocol_type import ProtocolTypeOrStr


class V2ApisRequest(SdkBaseModel):
    api_key_selection_expression: Optional[str] = Field(default=UNSET, alias="ApiKeySelectionExpression")
    """An API key selection expression. Supported only for WebSocket APIs. See API Key Selection Expressions."""

    cors_configuration: Optional[Cors] = Field(default=UNSET, alias="CorsConfiguration")
    credentials_arn: Optional[str] = Field(default=UNSET, alias="CredentialsArn")
    """This property is part of quick create. It specifies the credentials required for the integration, if any. For a
    Lambda integration, three options are available. To specify an IAM Role for API Gateway to assume, use the role's
    Amazon Resource Name (ARN). To require that the caller's identity be passed through from the request, specify
    arn:aws:iam::*:user/*. To use resource-based permissions on supported AWS services, specify null. Currently, this
    property is not used for HTTP integrations. Supported only for HTTP APIs."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the API."""

    disable_schema_validation: Optional[bool] = Field(default=UNSET, alias="DisableSchemaValidation")
    """Avoid validating models when creating a deployment. Supported only for WebSocket APIs."""

    disable_execute_api_endpoint: Optional[bool] = Field(default=UNSET, alias="DisableExecuteApiEndpoint")
    """Specifies whether clients can invoke your API by using the default execute-api endpoint. By default, clients can
    invoke your API with the default https://{api_id}.execute-api.{region}.amazonaws.com endpoint. To require that
    clients use a custom domain name to invoke your API, disable the default endpoint."""

    ip_address_type: Optional[IpAddressTypeOrStr] = Field(default=UNSET, alias="IpAddressType")
    """The IP address types that can invoke the API."""

    name: str = Field(alias="Name")
    """The name of the API."""

    protocol_type: ProtocolTypeOrStr = Field(alias="ProtocolType")
    """The API protocol."""

    route_key: Optional[str] = Field(default=UNSET, alias="RouteKey")
    """This property is part of quick create. If you don't specify a routeKey, a default route of $default is created.
    The $default route acts as a catch-all for any request made to your API, for a particular stage. The $default route
    key can't be modified. You can add routes after creating the API, and you can update the route keys of additional
    routes. Supported only for HTTP APIs."""

    route_selection_expression: Optional[str] = Field(default=UNSET, alias="RouteSelectionExpression")
    """The route selection expression for the API. For HTTP APIs, the routeSelectionExpression must be ${request.method}
    ${request.path}. If not provided, this will be the default for HTTP APIs. This property is required for WebSocket
    APIs."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The collection of tags. Each tag element is associated with a given resource."""

    target: Optional[str] = Field(default=UNSET, alias="Target")
    """This property is part of quick create. Quick create produces an API with an integration, a default catch-all
    route, and a default stage which is configured to automatically deploy changes. For HTTP integrations, specify a
    fully qualified URL. For Lambda integrations, specify a function ARN. The type of the integration will be HTTP_PROXY
    or AWS_PROXY, respectively. Supported only for HTTP APIs."""

    version: Optional[str] = Field(default=UNSET, alias="Version")
    """A version identifier for the API."""


class V2ApisRequestDict(TypedDict):
    api_key_selection_expression: NotRequired[str]
    cors_configuration: NotRequired[CorsDict]
    credentials_arn: NotRequired[str]
    description: NotRequired[str]
    disable_schema_validation: NotRequired[bool]
    disable_execute_api_endpoint: NotRequired[bool]
    ip_address_type: NotRequired[IpAddressTypeOrStr]
    name: str
    protocol_type: ProtocolTypeOrStr
    route_key: NotRequired[str]
    route_selection_expression: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    target: NotRequired[str]
    version: NotRequired[str]
