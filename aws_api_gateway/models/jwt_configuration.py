from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class JwtConfiguration(SdkBaseModel):
    audience: Optional[list[str]] = Field(default=UNSET, alias="Audience")
    """A list of the intended recipients of the JWT. A valid JWT must provide an aud that matches at least one entry in
    this list. See RFC 7519. Supported only for HTTP APIs."""

    issuer: Optional[str] = Field(default=UNSET, alias="Issuer")
    """The base domain of the identity provider that issues JSON Web Tokens. For example, an Amazon Cognito user pool
    has the following format: https://cognito-idp.{region}.amazonaws.com/{userPoolId} . Required for the JWT authorizer
    type. Supported only for HTTP APIs."""


class JwtConfigurationDict(TypedDict):
    audience: NotRequired[list[str]]
    issuer: NotRequired[str]
