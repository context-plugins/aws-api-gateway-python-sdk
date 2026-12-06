from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .integration_amazon_api_gateway_methods_api import (
    IntegrationAmazonApiGatewayMethodsApi,
    IntegrationAmazonApiGatewayMethodsApiDict,
)
from .method_response import MethodResponse, MethodResponseDict


class Method(SdkBaseModel):
    http_method: Optional[str] = Field(default=UNSET, alias="httpMethod")
    """The method's HTTP verb."""

    authorization_type: Optional[str] = Field(default=UNSET, alias="authorizationType")
    """The method's authorization type. Valid values are NONE for open access, AWS_IAM for using AWS IAM permissions,
    CUSTOM for using a custom authorizer, or COGNITO_USER_POOLS for using a Cognito user pool."""

    authorizer_id: Optional[str] = Field(default=UNSET, alias="authorizerId")
    """The identifier of an Authorizer to use on this method. The authorizationType must be CUSTOM."""

    api_key_required: Optional[bool] = Field(default=UNSET, alias="apiKeyRequired")
    """A boolean flag specifying whether a valid ApiKey is required to invoke this method."""

    request_validator_id: Optional[str] = Field(default=UNSET, alias="requestValidatorId")
    """The identifier of a RequestValidator for request validation."""

    operation_name: Optional[str] = Field(default=UNSET, alias="operationName")
    """A human-friendly operation identifier for the method. For example, you can assign the operationName of ListPets
    for the GET /pets method in the PetStore example."""

    request_parameters: Optional[dict[str, bool]] = Field(default=UNSET, alias="requestParameters")
    """A key-value map defining required or optional method request parameters that can be accepted by API Gateway. A
    key is a method request parameter name matching the pattern of method.request.{location}.{name}, where location is
    querystring, path, or header and name is a valid and unique parameter name. The value associated with the key is a
    Boolean flag indicating whether the parameter is required (true) or optional (false). The method request parameter
    names defined here are available in Integration to be mapped to integration request parameters or templates."""

    request_models: Optional[dict[str, str]] = Field(default=UNSET, alias="requestModels")
    """A key-value map specifying data schemas, represented by Model resources, (as the mapped value) of the request
    payloads of given content types (as the mapping key)."""

    method_responses: Optional[dict[str, MethodResponse]] = Field(default=UNSET, alias="methodResponses")
    """Gets a method response associated with a given HTTP status code."""

    method_integration: Optional[IntegrationAmazonApiGatewayMethodsApi] = Field(
        default=UNSET, alias="methodIntegration"
    )
    authorization_scopes: Optional[list[str]] = Field(default=UNSET, alias="authorizationScopes")
    """A list of authorization scopes configured on the method. The scopes are used with a COGNITO_USER_POOLS authorizer
    to authorize the method invocation. The authorization works by matching the method scopes against the scopes parsed
    from the access token in the incoming request. The method invocation is authorized if any method scopes matches a
    claimed scope in the access token. Otherwise, the invocation is not authorized. When the method scope is configured,
    the client must provide an access token instead of an identity token for authorization purposes."""


class MethodDict(TypedDict):
    http_method: NotRequired[str]
    authorization_type: NotRequired[str]
    authorizer_id: NotRequired[str]
    api_key_required: NotRequired[bool]
    request_validator_id: NotRequired[str]
    operation_name: NotRequired[str]
    request_parameters: NotRequired[dict[str, bool]]
    request_models: NotRequired[dict[str, str]]
    method_responses: NotRequired[dict[str, MethodResponseDict]]
    method_integration: NotRequired[IntegrationAmazonApiGatewayMethodsApiDict]
    authorization_scopes: NotRequired[list[str]]
