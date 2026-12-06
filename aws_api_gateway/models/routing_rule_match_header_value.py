from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RoutingRuleMatchHeaderValue(SdkBaseModel):
    header: str = Field(alias="Header")
    value_glob: str = Field(alias="ValueGlob")


class RoutingRuleMatchHeaderValueDict(TypedDict):
    header: str
    value_glob: str
