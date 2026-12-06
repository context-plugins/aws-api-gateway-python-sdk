from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExportApiResponse(SdkBaseModel):
    body: Optional[str] = UNSET


class ExportApiResponseDict(TypedDict):
    body: NotRequired[str]
