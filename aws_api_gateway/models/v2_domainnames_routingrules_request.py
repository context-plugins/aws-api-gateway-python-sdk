from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .routing_rule_action import RoutingRuleAction, RoutingRuleActionDict
from .routing_rule_condition import RoutingRuleCondition, RoutingRuleConditionDict


class V2DomainnamesRoutingrulesRequest(SdkBaseModel):
    actions: list[RoutingRuleAction] = Field(alias="Actions")
    """Represents a routing rule action. The only supported action is invokeApi."""

    conditions: list[RoutingRuleCondition] = Field(alias="Conditions")
    """Represents a condition. Conditions can contain up to two matchHeaders conditions and one matchBasePaths
    conditions. API Gateway evaluates header conditions and base path conditions together. You can only use AND between
    header and base path conditions."""

    priority: int = Field(alias="Priority")
    """Represents the priority of the routing rule."""


class V2DomainnamesRoutingrulesRequestDict(TypedDict):
    actions: list[RoutingRuleActionDict]
    conditions: list[RoutingRuleConditionDict]
    priority: int
