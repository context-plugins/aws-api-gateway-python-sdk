from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ParameterConstraints(SdkBaseModel):
    required: Optional[bool] = Field(default=UNSET, alias="Required")
    """Whether or not the parameter is required."""


class ParameterConstraintsDict(TypedDict):
    required: NotRequired[bool]
