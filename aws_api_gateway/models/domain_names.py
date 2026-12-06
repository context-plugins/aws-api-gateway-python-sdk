from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain_name import DomainName, DomainNameDict


class DomainNames(SdkBaseModel):
    items: Optional[list[DomainName]] = UNSET
    """The current page of elements from this collection."""

    position: Optional[str] = UNSET
    """The current pagination position in the paged result set."""


class DomainNamesDict(TypedDict):
    items: NotRequired[list[DomainNameDict]]
    position: NotRequired[str]
