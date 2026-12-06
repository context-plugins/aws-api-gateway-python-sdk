from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ThrottleSettings(SdkBaseModel):
    burst_limit: Optional[int] = Field(default=UNSET, alias="burstLimit")
    """The API target request burst rate limit. This allows more requests through for a period of time than the target
    rate limit."""

    rate_limit: Optional[float] = Field(default=UNSET, alias="rateLimit")
    """The API target request rate limit."""


class ThrottleSettingsDict(TypedDict):
    burst_limit: NotRequired[int]
    rate_limit: NotRequired[float]
