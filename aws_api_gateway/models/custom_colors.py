from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CustomColors(SdkBaseModel):
    accent_color: str = Field(alias="AccentColor")
    """Represents the accent color."""

    background_color: str = Field(alias="BackgroundColor")
    """Represents the background color."""

    error_validation_color: str = Field(alias="ErrorValidationColor")
    """The errorValidationColor."""

    header_color: str = Field(alias="HeaderColor")
    """Represents the header color."""

    navigation_color: str = Field(alias="NavigationColor")
    """Represents the navigation color."""

    text_color: str = Field(alias="TextColor")
    """Represents the text color."""


class CustomColorsDict(TypedDict):
    accent_color: str
    background_color: str
    error_validation_color: str
    header_color: str
    navigation_color: str
    text_color: str
