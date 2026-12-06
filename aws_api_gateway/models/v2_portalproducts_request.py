from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V2PortalproductsRequest(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the portal product."""

    display_name: str = Field(alias="DisplayName")
    """The name of the portal product as it appears in a published portal."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The collection of tags. Each tag element is associated with a given resource."""


class V2PortalproductsRequestDict(TypedDict):
    description: NotRequired[str]
    display_name: str
    tags: NotRequired[dict[str, str]]
