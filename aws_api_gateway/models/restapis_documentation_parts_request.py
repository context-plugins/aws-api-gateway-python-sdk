from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .documentation_part_location import DocumentationPartLocation, DocumentationPartLocationDict


class RestapisDocumentationPartsRequest(SdkBaseModel):
    location: DocumentationPartLocation
    properties: str
    """The new documentation content map of the targeted API entity. Enclosed key-value pairs are API-specific, but only
    OpenAPI-compliant key-value pairs can be exported and, hence, published."""


class RestapisDocumentationPartsRequestDict(TypedDict):
    location: DocumentationPartLocationDict
    properties: str
