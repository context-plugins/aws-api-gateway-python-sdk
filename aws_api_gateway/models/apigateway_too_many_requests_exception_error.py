from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApigatewayTooManyRequestsExceptionError(SdkBaseModel):
    limit_type: Optional[str] = Field(default=UNSET, alias="LimitType")
    """The limit type."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """Describes the error encountered."""


class ApigatewayTooManyRequestsExceptionErrorDict(TypedDict):
    limit_type: NotRequired[str]
    message: NotRequired[str]
