from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.preview_status import PreviewStatusOrStr
from .status_exception import StatusException, StatusExceptionDict


class Preview(SdkBaseModel):
    preview_status: PreviewStatusOrStr = Field(alias="PreviewStatus")
    """The status of the preview."""

    preview_url: Optional[str] = Field(default=UNSET, alias="PreviewUrl")
    """The URL of the preview."""

    status_exception: Optional[StatusException] = Field(default=UNSET, alias="StatusException")


class PreviewDict(TypedDict):
    preview_status: PreviewStatusOrStr
    preview_url: NotRequired[str]
    status_exception: NotRequired[StatusExceptionDict]
