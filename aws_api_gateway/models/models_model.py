from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .model import Model, ModelDict


class ModelsModel(SdkBaseModel):
    items: Optional[list[Model]] = UNSET
    """The current page of elements from this collection."""

    position: Optional[str] = UNSET
    """The current pagination position in the paged result set."""


class ModelsModelDict(TypedDict):
    items: NotRequired[list[ModelDict]]
    position: NotRequired[str]
