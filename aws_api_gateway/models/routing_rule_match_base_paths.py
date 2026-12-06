from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RoutingRuleMatchBasePaths(SdkBaseModel):
    any_of: list[str] = Field(alias="AnyOf")
    """The string of the case sensitive base path to be matched."""


class RoutingRuleMatchBasePathsDict(TypedDict):
    any_of: list[str]
