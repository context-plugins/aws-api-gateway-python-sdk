from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.authorizer_type import AuthorizerTypeOrStr
from .jwt_configuration import JwtConfiguration, JwtConfigurationDict


class UpdateAuthorizerResponse(SdkBaseModel):
    authorizer_credentials_arn: Optional[str] = Field(default=UNSET, alias="AuthorizerCredentialsArn")
    """Specifies the required credentials as an IAM role for API Gateway to invoke the authorizer. To specify an IAM
    role for API Gateway to assume, use the role's Amazon Resource Name (ARN). To use resource-based permissions on the
    Lambda function, don't specify this parameter. Supported only for REQUEST authorizers."""

    authorizer_id: Optional[str] = Field(default=UNSET, alias="AuthorizerId")
    """The authorizer identifier."""

    authorizer_payload_format_version: Optional[str] = Field(default=UNSET, alias="AuthorizerPayloadFormatVersion")
    """Specifies the format of the payload sent to an HTTP API Lambda authorizer. Required for HTTP API Lambda
    authorizers. Supported values are 1.0 and 2.0. To learn more, see Working with AWS Lambda authorizers for HTTP
    APIs."""

    authorizer_result_ttl_in_seconds: Optional[int] = Field(default=UNSET, alias="AuthorizerResultTtlInSeconds")
    """The time to live (TTL) for cached authorizer results, in seconds. If it equals 0, authorization caching is
    disabled. If it is greater than 0, API Gateway caches authorizer responses. The maximum value is 3600, or 1 hour.
    Supported only for HTTP API Lambda authorizers."""

    authorizer_type: Optional[AuthorizerTypeOrStr] = Field(default=UNSET, alias="AuthorizerType")
    """The authorizer type. Specify REQUEST for a Lambda function using incoming request parameters. Specify JWT to use
    JSON Web Tokens (supported only for HTTP APIs)."""

    authorizer_uri: Optional[str] = Field(default=UNSET, alias="AuthorizerUri")
    """The authorizer's Uniform Resource Identifier (URI). For REQUEST authorizers, this must be a well-formed Lambda
    function URI, for example,
    arn:aws:apigateway:us-west-2:lambda:path/2015-03-31/functions/arn:aws:lambda:us-west-2:{account_id}:function:{lambda_function_name}/invocations.
    In general, the URI has this form: arn:aws:apigateway:{region}:lambda:path/{service_api} , where {region} is the
    same as the region hosting the Lambda function, path indicates that the remaining substring in the URI should be
    treated as the path to the resource, including the initial /. For Lambda functions, this is"""

    enable_simple_responses: Optional[bool] = Field(default=UNSET, alias="EnableSimpleResponses")
    """Specifies whether a Lambda authorizer returns a response in a simple format. If enabled, the Lambda authorizer
    can return a boolean value instead of an IAM policy. Supported only for HTTP APIs. To learn more, see Working with
    AWS Lambda authorizers for HTTP APIs"""

    identity_source: Optional[list[str]] = Field(default=UNSET, alias="IdentitySource")
    """The identity source for which authorization is requested. For a REQUEST authorizer, this is optional. The value
    is a set of one or more mapping expressions of the specified request parameters. The identity source can be headers,
    query string parameters, stage variables, and context parameters. For example, if an Auth header and a Name query
    string parameter are defined as identity sources, this value is route.request.header.Auth,
    route.request.querystring.Name for WebSocket APIs. For HTTP APIs, use selection expressions prefixed with $, for
    example, $request.header.Auth, $request.querystring.N"""

    identity_validation_expression: Optional[str] = Field(default=UNSET, alias="IdentityValidationExpression")
    """The validation expression does not apply to the REQUEST authorizer."""

    jwt_configuration: Optional[JwtConfiguration] = Field(default=UNSET, alias="JwtConfiguration")
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the authorizer."""


class UpdateAuthorizerResponseDict(TypedDict):
    authorizer_credentials_arn: NotRequired[str]
    authorizer_id: NotRequired[str]
    authorizer_payload_format_version: NotRequired[str]
    authorizer_result_ttl_in_seconds: NotRequired[int]
    authorizer_type: NotRequired[AuthorizerTypeOrStr]
    authorizer_uri: NotRequired[str]
    enable_simple_responses: NotRequired[bool]
    identity_source: NotRequired[list[str]]
    identity_validation_expression: NotRequired[str]
    jwt_configuration: NotRequired[JwtConfigurationDict]
    name: NotRequired[str]
