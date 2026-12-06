from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.period import PeriodOrStr


class QuotaSettings(SdkBaseModel):
    limit: Optional[int] = UNSET
    """The target maximum number of requests that can be made in a given time period."""

    offset: Optional[int] = UNSET
    """The number of requests subtracted from the given limit in the initial time period."""

    period: Optional[PeriodOrStr] = UNSET
    """The time period in which the limit applies. Valid values are "DAY", "WEEK" or "MONTH"."""


class QuotaSettingsDict(TypedDict):
    limit: NotRequired[int]
    offset: NotRequired[int]
    period: NotRequired[PeriodOrStr]
