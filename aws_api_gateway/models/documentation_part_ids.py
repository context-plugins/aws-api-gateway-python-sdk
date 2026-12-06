from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DocumentationPartIds(SdkBaseModel):
    ids: Optional[list[str]] = UNSET
    """A list of the returned documentation part identifiers."""

    warnings: Optional[list[str]] = UNSET
    """A list of warning messages reported during import of documentation parts."""


class DocumentationPartIdsDict(TypedDict):
    ids: NotRequired[list[str]]
    warnings: NotRequired[list[str]]
