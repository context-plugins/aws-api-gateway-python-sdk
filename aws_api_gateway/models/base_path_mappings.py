from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .base_path_mapping import BasePathMapping, BasePathMappingDict


class BasePathMappings(SdkBaseModel):
    items: Optional[list[BasePathMapping]] = UNSET
    """The current page of elements from this collection."""

    position: Optional[str] = UNSET
    """The current pagination position in the paged result set."""


class BasePathMappingsDict(TypedDict):
    items: NotRequired[list[BasePathMappingDict]]
    position: NotRequired[str]
