from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .identifier_parts import IdentifierParts, IdentifierPartsDict


class RestEndpointIdentifier(SdkBaseModel):
    identifier_parts: Optional[IdentifierParts] = Field(default=UNSET, alias="IdentifierParts")


class RestEndpointIdentifierDict(TypedDict):
    identifier_parts: NotRequired[IdentifierPartsDict]
