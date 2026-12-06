from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Tags(SdkBaseModel):
    tags: Optional[dict[str, str]] = UNSET
    """The collection of tags. Each tag element is associated with a given resource."""


class TagsDict(TypedDict):
    tags: NotRequired[dict[str, str]]
