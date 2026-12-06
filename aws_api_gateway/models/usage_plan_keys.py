from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .usage_plan_key import UsagePlanKey, UsagePlanKeyDict


class UsagePlanKeys(SdkBaseModel):
    items: Optional[list[UsagePlanKey]] = UNSET
    """The current page of elements from this collection."""

    position: Optional[str] = UNSET
    """The current pagination position in the paged result set."""


class UsagePlanKeysDict(TypedDict):
    items: NotRequired[list[UsagePlanKeyDict]]
    position: NotRequired[str]
