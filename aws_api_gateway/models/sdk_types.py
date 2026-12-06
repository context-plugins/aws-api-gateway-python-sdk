from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sdk_type import SdkType, SdkTypeDict


class SdkTypes(SdkBaseModel):
    items: Optional[list[SdkType]] = UNSET
    """The current page of elements from this collection."""


class SdkTypesDict(TypedDict):
    items: NotRequired[list[SdkTypeDict]]
