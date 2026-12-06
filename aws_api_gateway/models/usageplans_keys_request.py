from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UsageplansKeysRequest(SdkBaseModel):
    key_id: str = Field(alias="keyId")
    """The identifier of a UsagePlanKey resource for a plan customer."""

    key_type: str = Field(alias="keyType")
    """The type of a UsagePlanKey resource for a plan customer."""


class UsageplansKeysRequestDict(TypedDict):
    key_id: str
    key_type: str
