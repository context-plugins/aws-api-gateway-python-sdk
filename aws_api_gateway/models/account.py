from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .throttle_settings import ThrottleSettings, ThrottleSettingsDict


class Account(SdkBaseModel):
    cloudwatch_role_arn: Optional[str] = Field(default=UNSET, alias="cloudwatchRoleArn")
    """The ARN of an Amazon CloudWatch role for the current Account."""

    throttle_settings: Optional[ThrottleSettings] = Field(default=UNSET, alias="throttleSettings")
    features: Optional[list[str]] = UNSET
    """A list of features supported for the account. When usage plans are enabled, the features list will include an
    entry of "UsagePlans"."""

    api_key_version: Optional[str] = Field(default=UNSET, alias="apiKeyVersion")
    """The version of the API keys used for the account."""


class AccountDict(TypedDict):
    cloudwatch_role_arn: NotRequired[str]
    throttle_settings: NotRequired[ThrottleSettingsDict]
    features: NotRequired[list[str]]
    api_key_version: NotRequired[str]
