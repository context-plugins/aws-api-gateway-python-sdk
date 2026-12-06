from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .usage_plan import UsagePlan, UsagePlanDict


class UsagePlans(SdkBaseModel):
    items: Optional[list[UsagePlan]] = UNSET
    """The current page of elements from this collection."""

    position: Optional[str] = UNSET
    """The current pagination position in the paged result set."""


class UsagePlansDict(TypedDict):
    items: NotRequired[list[UsagePlanDict]]
    position: NotRequired[str]
