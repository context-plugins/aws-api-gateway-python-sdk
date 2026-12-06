from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .custom_colors import CustomColors, CustomColorsDict


class PortalTheme(SdkBaseModel):
    custom_colors: CustomColors = Field(alias="CustomColors")
    logo_last_uploaded: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LogoLastUploaded")
    """The timestamp when the logo was last uploaded."""


class PortalThemeDict(TypedDict):
    custom_colors: CustomColorsDict
    logo_last_uploaded: NotRequired[RFC3339DateTime]
