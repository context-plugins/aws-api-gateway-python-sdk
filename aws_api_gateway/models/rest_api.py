from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .endpoint_configuration import EndpointConfiguration, EndpointConfigurationDict
from .enums.api_key_source import ApiKeySourceOrStr
from .enums.api_status import ApiStatusOrStr
from .enums.endpoint_access_mode_amazon_api_gateway_rest_apis_api import (
    EndpointAccessModeAmazonApiGatewayRestApisApiOrStr,
)
from .enums.security_policy_amazon_api_gateway_rest_apis_api import SecurityPolicyAmazonApiGatewayRestApisApiOrStr


class RestApi(SdkBaseModel):
    id: Optional[str] = UNSET
    """The API's identifier. This identifier is unique across all of your APIs in API Gateway."""

    name: Optional[str] = UNSET
    """The API's name."""

    description: Optional[str] = UNSET
    """The API's description."""

    created_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdDate")
    """The timestamp when the API was created."""

    version: Optional[str] = UNSET
    """A version identifier for the API."""

    warnings: Optional[list[str]] = UNSET
    """The warning messages reported when failonwarnings is turned on during API import."""

    binary_media_types: Optional[list[str]] = Field(default=UNSET, alias="binaryMediaTypes")
    """The list of binary media types supported by the RestApi. By default, the RestApi supports only UTF-8-encoded text
    payloads."""

    minimum_compression_size: Optional[int] = Field(default=UNSET, alias="minimumCompressionSize")
    """A nullable integer that is used to enable compression (with non-negative between 0 and 10485760 (10M) bytes,
    inclusive) or disable compression (with a null value) on an API. When compression is enabled, compression or
    decompression is not applied on the payload if the payload size is smaller than this value. Setting it to zero
    allows compression for any payload size."""

    api_key_source: Optional[ApiKeySourceOrStr] = Field(default=UNSET, alias="apiKeySource")
    """The source of the API key for metering requests according to a usage plan. Valid values are: >HEADER to read the
    API key from the X-API-Key header of a request. AUTHORIZER to read the API key from the UsageIdentifierKey from a
    custom authorizer."""

    endpoint_configuration: Optional[EndpointConfiguration] = Field(default=UNSET, alias="endpointConfiguration")
    policy: Optional[str] = UNSET
    """A stringified JSON policy document that applies to this RestApi regardless of the caller and Method
    configuration."""

    tags: Optional[dict[str, str]] = UNSET
    """The collection of tags. Each tag element is associated with a given resource."""

    disable_execute_api_endpoint: Optional[bool] = Field(default=UNSET, alias="disableExecuteApiEndpoint")
    """Specifies whether clients can invoke your API by using the default execute-api endpoint. By default, clients can
    invoke your API with the default https://{api_id}.execute-api.{region}.amazonaws.com endpoint. To require that
    clients use a custom domain name to invoke your API, disable the default endpoint."""

    root_resource_id: Optional[str] = Field(default=UNSET, alias="rootResourceId")
    """The API's root resource ID."""

    security_policy: Optional[SecurityPolicyAmazonApiGatewayRestApisApiOrStr] = Field(
        default=UNSET, alias="securityPolicy"
    )
    """The Transport Layer Security (TLS) version + cipher suite for this RestApi."""

    endpoint_access_mode: Optional[EndpointAccessModeAmazonApiGatewayRestApisApiOrStr] = Field(
        default=UNSET, alias="endpointAccessMode"
    )
    """The endpoint access mode of the RestApi."""

    api_status: Optional[ApiStatusOrStr] = Field(default=UNSET, alias="apiStatus")
    """The ApiStatus of the RestApi."""

    api_status_message: Optional[str] = Field(default=UNSET, alias="apiStatusMessage")
    """The status message of the RestApi. When the status message is UPDATING you can still invoke it."""


class RestApiDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    created_date: NotRequired[RFC3339DateTime]
    version: NotRequired[str]
    warnings: NotRequired[list[str]]
    binary_media_types: NotRequired[list[str]]
    minimum_compression_size: NotRequired[int]
    api_key_source: NotRequired[ApiKeySourceOrStr]
    endpoint_configuration: NotRequired[EndpointConfigurationDict]
    policy: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    disable_execute_api_endpoint: NotRequired[bool]
    root_resource_id: NotRequired[str]
    security_policy: NotRequired[SecurityPolicyAmazonApiGatewayRestApisApiOrStr]
    endpoint_access_mode: NotRequired[EndpointAccessModeAmazonApiGatewayRestApisApiOrStr]
    api_status: NotRequired[ApiStatusOrStr]
    api_status_message: NotRequired[str]
