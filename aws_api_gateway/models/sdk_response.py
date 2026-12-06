from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SdkResponse(SdkBaseModel):
    content_type: Optional[str] = Field(default=UNSET, alias="contentType")
    """The content-type header value in the HTTP response."""

    content_disposition: Optional[str] = Field(default=UNSET, alias="contentDisposition")
    """The content-disposition header value in the HTTP response."""

    body: Optional[str] = UNSET
    """The binary blob response to GetSdk, which contains the generated SDK."""


class SdkResponseDict(TypedDict):
    content_type: NotRequired[str]
    content_disposition: NotRequired[str]
    body: NotRequired[str]
