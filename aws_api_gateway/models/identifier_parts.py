from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class IdentifierParts(SdkBaseModel):
    method: str = Field(alias="Method")
    """The method of the product REST endpoint."""

    path: str = Field(alias="Path")
    """The path of the product REST endpoint."""

    rest_api_id: str = Field(alias="RestApiId")
    """The REST API ID of the product REST endpoint."""

    stage: str = Field(alias="Stage")
    """The stage of the product REST endpoint."""


class IdentifierPartsDict(TypedDict):
    method: str
    path: str
    rest_api_id: str
    stage: str
