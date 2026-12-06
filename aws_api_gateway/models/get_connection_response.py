from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .identity import Identity, IdentityDict


class GetConnectionResponse(SdkBaseModel):
    connected_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ConnectedAt")
    """The time in ISO 8601 format for when the connection was established."""

    identity: Optional[Identity] = Field(default=UNSET, alias="Identity")
    last_active_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastActiveAt")
    """The time in ISO 8601 format for when the connection was last active."""


class GetConnectionResponseDict(TypedDict):
    connected_at: NotRequired[RFC3339DateTime]
    identity: NotRequired[IdentityDict]
    last_active_at: NotRequired[RFC3339DateTime]
