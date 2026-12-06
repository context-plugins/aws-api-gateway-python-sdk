from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .portal_theme import PortalTheme, PortalThemeDict


class PortalContent(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the portal."""

    display_name: str = Field(alias="DisplayName")
    """The display name for the portal."""

    theme: PortalTheme = Field(alias="Theme")


class PortalContentDict(TypedDict):
    description: NotRequired[str]
    display_name: str
    theme: PortalThemeDict
