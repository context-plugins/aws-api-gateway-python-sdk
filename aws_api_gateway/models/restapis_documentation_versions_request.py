from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RestapisDocumentationVersionsRequest(SdkBaseModel):
    documentation_version: str = Field(alias="documentationVersion")
    """The version identifier of the new snapshot."""

    stage_name: Optional[str] = Field(default=UNSET, alias="stageName")
    """The stage name to be associated with the new documentation snapshot."""

    description: Optional[str] = UNSET
    """A description about the new documentation snapshot."""


class RestapisDocumentationVersionsRequestDict(TypedDict):
    documentation_version: str
    stage_name: NotRequired[str]
    description: NotRequired[str]
