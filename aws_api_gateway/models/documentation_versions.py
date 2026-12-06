from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .documentation_version import DocumentationVersion, DocumentationVersionDict


class DocumentationVersions(SdkBaseModel):
    items: Optional[list[DocumentationVersion]] = UNSET
    """The current page of elements from this collection."""

    position: Optional[str] = UNSET
    """The current pagination position in the paged result set."""


class DocumentationVersionsDict(TypedDict):
    items: NotRequired[list[DocumentationVersionDict]]
    position: NotRequired[str]
