from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApigatewayBadRequestException(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    """Describes the error encountered."""


class ApigatewayBadRequestExceptionDict(TypedDict):
    message: NotRequired[str]
