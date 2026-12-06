from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MethodSnapshot(SdkBaseModel):
    authorization_type: Optional[str] = Field(default=UNSET, alias="authorizationType")
    """The method's authorization type. Valid values are NONE for open access, AWS_IAM for using AWS IAM permissions,
    CUSTOM for using a custom authorizer, or COGNITO_USER_POOLS for using a Cognito user pool."""

    api_key_required: Optional[bool] = Field(default=UNSET, alias="apiKeyRequired")
    """Specifies whether the method requires a valid ApiKey."""


class MethodSnapshotDict(TypedDict):
    authorization_type: NotRequired[str]
    api_key_required: NotRequired[bool]
