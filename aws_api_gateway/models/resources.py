from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource import Resource, ResourceDict


class Resources(SdkBaseModel):
    items: Optional[list[Resource]] = UNSET
    """The current page of elements from this collection."""

    position: Optional[str] = UNSET
    """The current pagination position in the paged result set."""


class ResourcesDict(TypedDict):
    items: NotRequired[list[ResourceDict]]
    position: NotRequired[str]
