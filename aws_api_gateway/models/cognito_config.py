from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CognitoConfig(SdkBaseModel):
    app_client_id: str = Field(alias="AppClientId")
    """The app client ID."""

    user_pool_arn: str = Field(alias="UserPoolArn")
    """The user pool ARN."""

    user_pool_domain: str = Field(alias="UserPoolDomain")
    """The user pool domain."""


class CognitoConfigDict(TypedDict):
    app_client_id: str
    user_pool_arn: str
    user_pool_domain: str
