from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DisplayContent(SdkBaseModel):
    body: str = Field(alias="Body")
    """The body."""

    title: str = Field(alias="Title")
    """The title."""


class DisplayContentDict(TypedDict):
    body: str
    title: str
