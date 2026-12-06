from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApiKeyIds(SdkBaseModel):
    ids: Optional[list[str]] = UNSET
    """A list of all the ApiKey identifiers."""

    warnings: Optional[list[str]] = UNSET
    """A list of warning messages."""


class ApiKeyIdsDict(TypedDict):
    ids: NotRequired[list[str]]
    warnings: NotRequired[list[str]]
