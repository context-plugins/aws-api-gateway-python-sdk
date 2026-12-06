from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApigatewayTooManyRequestsException(SdkBaseModel):
    limit_type: Optional[str] = Field(default=UNSET, alias="LimitType")
    """The limit type."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """Describes the error encountered."""


class ApigatewayTooManyRequestsExceptionDict(TypedDict):
    limit_type: NotRequired[str]
    message: NotRequired[str]
