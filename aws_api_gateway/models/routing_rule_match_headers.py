from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .routing_rule_match_header_value import RoutingRuleMatchHeaderValue, RoutingRuleMatchHeaderValueDict


class RoutingRuleMatchHeaders(SdkBaseModel):
    any_of: list[RoutingRuleMatchHeaderValue] = Field(alias="AnyOf")
    """The header name and header value glob to be matched. The matchHeaders condition is matched if any of the header
    name and header value globs are matched."""


class RoutingRuleMatchHeadersDict(TypedDict):
    any_of: list[RoutingRuleMatchHeaderValueDict]
