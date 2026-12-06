from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StatusException(SdkBaseModel):
    exception: Optional[str] = Field(default=UNSET, alias="Exception")
    """The exception."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The error message."""


class StatusExceptionDict(TypedDict):
    exception: NotRequired[str]
    message: NotRequired[str]
