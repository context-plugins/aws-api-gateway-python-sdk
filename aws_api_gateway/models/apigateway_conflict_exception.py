from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApigatewayConflictException(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    """Describes the error encountered."""


class ApigatewayConflictExceptionDict(TypedDict):
    message: NotRequired[str]
