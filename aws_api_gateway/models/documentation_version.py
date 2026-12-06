from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class DocumentationVersion(SdkBaseModel):
    version: Optional[str] = UNSET
    """The version identifier of the API documentation snapshot."""

    created_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdDate")
    """The date when the API documentation snapshot is created."""

    description: Optional[str] = UNSET
    """The description of the API documentation snapshot."""


class DocumentationVersionDict(TypedDict):
    version: NotRequired[str]
    created_date: NotRequired[RFC3339DateTime]
    description: NotRequired[str]
