from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .endpoint_configuration import EndpointConfiguration, EndpointConfigurationDict
from .enums.api_key_source_restapis_request import ApiKeySourceRestapisRequestOrStr
from .enums.endpoint_access_mode_restapis_request import EndpointAccessModeRestapisRequestOrStr
from .enums.security_policy_amazon_api_gateway_rest_apis_api import SecurityPolicyAmazonApiGatewayRestApisApiOrStr


class RestapisRequest(SdkBaseModel):
    name: str
    """The name of the RestApi."""

    description: Optional[str] = UNSET
    """The description of the RestApi."""

    version: Optional[str] = UNSET
    """A version identifier for the API."""

    clone_from: Optional[str] = Field(default=UNSET, alias="cloneFrom")
    """The ID of the RestApi that you want to clone from."""

    binary_media_types: Optional[list[str]] = Field(default=UNSET, alias="binaryMediaTypes")
    """The list of binary media types supported by the RestApi. By default, the RestApi supports only UTF-8-encoded text
    payloads."""

    minimum_compression_size: Optional[int] = Field(default=UNSET, alias="minimumCompressionSize")
    """A nullable integer that is used to enable compression (with non-negative between 0 and 10485760 (10M) bytes,
    inclusive) or disable compression (with a null value) on an API. When compression is enabled, compression or
    decompression is not applied on the payload if the payload size is smaller than this value. Setting it to zero
    allows compression for any payload size."""

    api_key_source: Optional[ApiKeySourceRestapisRequestOrStr] = Field(default=UNSET, alias="apiKeySource")
    """The source of the API key for metering requests according to a usage plan. Valid values are: HEADER to read the
    API key from the X-API-Key header of a request. AUTHORIZER to read the API key from the UsageIdentifierKey from a
    custom authorizer."""

    endpoint_configuration: Optional[EndpointConfiguration] = Field(default=UNSET, alias="endpointConfiguration")
    policy: Optional[str] = UNSET
    """A stringified JSON policy document that applies to this RestApi regardless of the caller and Method
    configuration."""

    tags: Optional[dict[str, str]] = UNSET
    """The key-value map of strings. The valid character set is [a-zA-Z+-=._:/]. The tag key can be up to 128 characters
    and must not start with aws:. The tag value can be up to 256 characters."""

    disable_execute_api_endpoint: Optional[bool] = Field(default=UNSET, alias="disableExecuteApiEndpoint")
    """Specifies whether clients can invoke your API by using the default execute-api endpoint. By default, clients can
    invoke your API with the default https://{api_id}.execute-api.{region}.amazonaws.com endpoint. To require that
    clients use a custom domain name to invoke your API, disable the default endpoint"""

    security_policy: Optional[SecurityPolicyAmazonApiGatewayRestApisApiOrStr] = Field(
        default=UNSET, alias="securityPolicy"
    )
    """The Transport Layer Security (TLS) version + cipher suite for this RestApi."""

    endpoint_access_mode: Optional[EndpointAccessModeRestapisRequestOrStr] = Field(
        default=UNSET, alias="endpointAccessMode"
    )
    """The endpoint access mode of the RestApi. Only available for RestApis that use security policies that start with
    SecurityPolicy_."""


class RestapisRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    version: NotRequired[str]
    clone_from: NotRequired[str]
    binary_media_types: NotRequired[list[str]]
    minimum_compression_size: NotRequired[int]
    api_key_source: NotRequired[ApiKeySourceRestapisRequestOrStr]
    endpoint_configuration: NotRequired[EndpointConfigurationDict]
    policy: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    disable_execute_api_endpoint: NotRequired[bool]
    security_policy: NotRequired[SecurityPolicyAmazonApiGatewayRestApisApiOrStr]
    endpoint_access_mode: NotRequired[EndpointAccessModeRestapisRequestOrStr]
