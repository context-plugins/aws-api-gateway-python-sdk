from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stage import Stage, StageDict


class Stages(SdkBaseModel):
    item: Optional[list[Stage]] = UNSET
    """The current page of elements from this collection."""


class StagesDict(TypedDict):
    item: NotRequired[list[StageDict]]
