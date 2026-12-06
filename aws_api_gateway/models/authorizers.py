from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authorizer import Authorizer, AuthorizerDict


class Authorizers(SdkBaseModel):
    items: Optional[list[Authorizer]] = UNSET
    """The current page of elements from this collection."""

    position: Optional[str] = UNSET
    """The current pagination position in the paged result set."""


class AuthorizersDict(TypedDict):
    items: NotRequired[list[AuthorizerDict]]
    position: NotRequired[str]
