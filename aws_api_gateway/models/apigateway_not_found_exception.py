from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApigatewayNotFoundException(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    """Describes the error encountered."""

    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """The resource type."""


class ApigatewayNotFoundExceptionDict(TypedDict):
    message: NotRequired[str]
    resource_type: NotRequired[str]
