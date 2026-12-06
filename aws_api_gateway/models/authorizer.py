from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr


class Authorizer(SdkBaseModel):
    id: Optional[str] = UNSET
    """The identifier for the authorizer resource."""

    name: Optional[str] = UNSET
    """The name of the authorizer."""

    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="type")
    """The authorizer type. Valid values are TOKEN for a Lambda function using a single authorization token submitted in
    a custom header, REQUEST for a Lambda function using incoming request parameters, and COGNITO_USER_POOLS for using
    an Amazon Cognito user pool."""

    provider_arns: Optional[list[str]] = Field(default=UNSET, alias="providerARNs")
    """A list of the Amazon Cognito user pool ARNs for the COGNITO_USER_POOLS authorizer. Each element is of this
    format: arn:aws:cognito-idp:{region}:{account_id}:userpool/{user_pool_id}. For a TOKEN or REQUEST authorizer, this
    is not defined."""

    auth_type: Optional[str] = Field(default=UNSET, alias="authType")
    """Optional customer-defined field, used in OpenAPI imports and exports without functional impact."""

    authorizer_uri: Optional[str] = Field(default=UNSET, alias="authorizerUri")
    """Specifies the authorizer's Uniform Resource Identifier (URI). For TOKEN or REQUEST authorizers, this must be a
    well-formed Lambda function URI, for example,
    arn:aws:apigateway:us-west-2:lambda:path/2015-03-31/functions/arn:aws:lambda:us-west-2:{account_id}:function:{lambda_function_name}/invocations.
    In general, the URI has this form arn:aws:apigateway:{region}:lambda:path/{service_api}, where {region} is the same
    as the region hosting the Lambda function, path indicates that the remaining substring in the URI should be treated
    as the path to the resource, including the initial /. For Lambda f"""

    authorizer_credentials: Optional[str] = Field(default=UNSET, alias="authorizerCredentials")
    """Specifies the required credentials as an IAM role for API Gateway to invoke the authorizer. To specify an IAM
    role for API Gateway to assume, use the role's Amazon Resource Name (ARN). To use resource-based permissions on the
    Lambda function, specify null."""

    identity_source: Optional[str] = Field(default=UNSET, alias="identitySource")
    """The identity source for which authorization is requested. For a TOKEN or COGNITO_USER_POOLS authorizer, this is
    required and specifies the request header mapping expression for the custom header holding the authorization token
    submitted by the client. For example, if the token header name is Auth, the header mapping expression is
    method.request.header.Auth. For the REQUEST authorizer, this is required when authorization caching is enabled. The
    value is a comma-separated string of one or more mapping expressions of the specified request parameters. For
    example, if an Auth header, a Name query s"""

    identity_validation_expression: Optional[str] = Field(default=UNSET, alias="identityValidationExpression")
    """A validation expression for the incoming identity token. For TOKEN authorizers, this value is a regular
    expression. For COGNITO_USER_POOLS authorizers, API Gateway will match the aud field of the incoming token from the
    client against the specified regular expression. It will invoke the authorizer's Lambda function when there is a
    match. Otherwise, it will return a 401 Unauthorized response without calling the Lambda function. The validation
    expression does not apply to the REQUEST authorizer."""

    authorizer_result_ttl_in_seconds: Optional[int] = Field(default=UNSET, alias="authorizerResultTtlInSeconds")
    """The TTL in seconds of cached authorizer results. If it equals 0, authorization caching is disabled. If it is
    greater than 0, API Gateway will cache authorizer responses. If this field is not set, the default value is 300. The
    maximum value is 3600, or 1 hour."""


class AuthorizerDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    type_: NotRequired[TypeOrStr]
    provider_arns: NotRequired[list[str]]
    auth_type: NotRequired[str]
    authorizer_uri: NotRequired[str]
    authorizer_credentials: NotRequired[str]
    identity_source: NotRequired[str]
    identity_validation_expression: NotRequired[str]
    authorizer_result_ttl_in_seconds: NotRequired[int]
