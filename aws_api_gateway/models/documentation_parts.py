from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .documentation_part import DocumentationPart, DocumentationPartDict


class DocumentationParts(SdkBaseModel):
    items: Optional[list[DocumentationPart]] = UNSET
    """The current page of elements from this collection."""

    position: Optional[str] = UNSET
    """The current pagination position in the paged result set."""


class DocumentationPartsDict(TypedDict):
    items: NotRequired[list[DocumentationPartDict]]
    position: NotRequired[str]
