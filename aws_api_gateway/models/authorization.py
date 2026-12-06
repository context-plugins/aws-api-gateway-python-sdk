from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cognito_config import CognitoConfig, CognitoConfigDict


class Authorization(SdkBaseModel):
    cognito_config: Optional[CognitoConfig] = Field(default=UNSET, alias="CognitoConfig")
    none: Optional[dict[str, Any]] = Field(default=UNSET, alias="None")


class AuthorizationDict(TypedDict):
    cognito_config: NotRequired[CognitoConfigDict]
    none: NotRequired[dict[str, Any]]
