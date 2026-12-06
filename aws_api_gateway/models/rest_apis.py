from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rest_api import RestApi, RestApiDict


class RestApis(SdkBaseModel):
    items: Optional[list[RestApi]] = UNSET
    """The current page of elements from this collection."""

    position: Optional[str] = UNSET
    """The current pagination position in the paged result set."""


class RestApisDict(TypedDict):
    items: NotRequired[list[RestApiDict]]
    position: NotRequired[str]
