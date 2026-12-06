from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .routing_rule import RoutingRule, RoutingRuleDict


class ListRoutingRulesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    routing_rules: Optional[list[RoutingRule]] = Field(default=UNSET, alias="RoutingRules")
    """The routing rules."""


class ListRoutingRulesResponseDict(TypedDict):
    next_token: NotRequired[str]
    routing_rules: NotRequired[list[RoutingRuleDict]]
