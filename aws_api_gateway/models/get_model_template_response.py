from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetModelTemplateResponse(SdkBaseModel):
    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The template value."""


class GetModelTemplateResponseDict(TypedDict):
    value: NotRequired[str]
