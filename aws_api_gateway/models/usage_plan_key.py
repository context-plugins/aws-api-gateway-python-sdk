from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UsagePlanKey(SdkBaseModel):
    id: Optional[str] = UNSET
    """The Id of a usage plan key."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type of a usage plan key. Currently, the valid key type is API_KEY."""

    value: Optional[str] = UNSET
    """The value of a usage plan key."""

    name: Optional[str] = UNSET
    """The name of a usage plan key."""


class UsagePlanKeyDict(TypedDict):
    id: NotRequired[str]
    type_: NotRequired[str]
    value: NotRequired[str]
    name: NotRequired[str]
