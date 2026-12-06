from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpc_link import VpcLink, VpcLinkDict


class VpcLinks(SdkBaseModel):
    items: Optional[list[VpcLink]] = UNSET
    """The current page of elements from this collection."""

    position: Optional[str] = UNSET
    """The current pagination position in the paged result set."""


class VpcLinksDict(TypedDict):
    items: NotRequired[list[VpcLinkDict]]
    position: NotRequired[str]
