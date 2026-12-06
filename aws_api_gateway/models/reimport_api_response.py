from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .cors import Cors, CorsDict
from .enums.ip_address_type import IpAddressTypeOrStr
from .enums.protocol_type import ProtocolTypeOrStr


class ReimportApiResponse(SdkBaseModel):
    api_endpoint: Optional[str] = Field(default=UNSET, alias="ApiEndpoint")
    """The URI of the API, of the form {api-id}.execute-api.{region}.amazonaws.com. The stage name is typically appended
    to this URI to form a complete path to a deployed API stage."""

    api_gateway_managed: Optional[bool] = Field(default=UNSET, alias="ApiGatewayManaged")
    """Specifies whether an API is managed by API Gateway. You can't update or delete a managed API by using API
    Gateway. A managed API can be deleted only through the tooling or service that created it."""

    api_id: Optional[str] = Field(default=UNSET, alias="ApiId")
    """The API ID."""

    api_key_selection_expression: Optional[str] = Field(default=UNSET, alias="ApiKeySelectionExpression")
    """An API key selection expression. Supported only for WebSocket APIs. See API Key Selection Expressions."""

    cors_configuration: Optional[Cors] = Field(default=UNSET, alias="CorsConfiguration")
    created_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedDate")
    """The timestamp when the API was created."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the API."""

    disable_schema_validation: Optional[bool] = Field(default=UNSET, alias="DisableSchemaValidation")
    """Avoid validating models when creating a deployment. Supported only for WebSocket APIs."""

    disable_execute_api_endpoint: Optional[bool] = Field(default=UNSET, alias="DisableExecuteApiEndpoint")
    """Specifies whether clients can invoke your API by using the default execute-api endpoint. By default, clients can
    invoke your API with the default https://{api_id}.execute-api.{region}.amazonaws.com endpoint. To require that
    clients use a custom domain name to invoke your API, disable the default endpoint."""

    import_info: Optional[list[str]] = Field(default=UNSET, alias="ImportInfo")
    """The validation information during API import. This may include particular properties of your OpenAPI definition
    which are ignored during import. Supported only for HTTP APIs."""

    ip_address_type: Optional[IpAddressTypeOrStr] = Field(default=UNSET, alias="IpAddressType")
    """The IP address types that can invoke the API."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the API."""

    protocol_type: Optional[ProtocolTypeOrStr] = Field(default=UNSET, alias="ProtocolType")
    """The API protocol."""

    route_selection_expression: Optional[str] = Field(default=UNSET, alias="RouteSelectionExpression")
    """The route selection expression for the API. For HTTP APIs, the routeSelectionExpression must be ${request.method}
    ${request.path}. If not provided, this will be the default for HTTP APIs. This property is required for WebSocket
    APIs."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """A collection of tags associated with the API."""

    version: Optional[str] = Field(default=UNSET, alias="Version")
    """A version identifier for the API."""

    warnings: Optional[list[str]] = Field(default=UNSET, alias="Warnings")
    """The warning messages reported when failonwarnings is turned on during API import."""


class ReimportApiResponseDict(TypedDict):
    api_endpoint: NotRequired[str]
    api_gateway_managed: NotRequired[bool]
    api_id: NotRequired[str]
    api_key_selection_expression: NotRequired[str]
    cors_configuration: NotRequired[CorsDict]
    created_date: NotRequired[RFC3339DateTime]
    description: NotRequired[str]
    disable_schema_validation: NotRequired[bool]
    disable_execute_api_endpoint: NotRequired[bool]
    import_info: NotRequired[list[str]]
    ip_address_type: NotRequired[IpAddressTypeOrStr]
    name: NotRequired[str]
    protocol_type: NotRequired[ProtocolTypeOrStr]
    route_selection_expression: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    version: NotRequired[str]
    warnings: NotRequired[list[str]]
