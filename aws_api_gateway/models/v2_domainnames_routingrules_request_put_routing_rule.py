from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .routing_rule_action import RoutingRuleAction, RoutingRuleActionDict
from .routing_rule_condition import RoutingRuleCondition, RoutingRuleConditionDict


class V2DomainnamesRoutingrulesRequestPutRoutingRule(SdkBaseModel):
    actions: list[RoutingRuleAction] = Field(alias="Actions")
    """The routing rule action."""

    conditions: list[RoutingRuleCondition] = Field(alias="Conditions")
    """The routing rule condition."""

    priority: int = Field(alias="Priority")
    """The routing rule priority."""


class V2DomainnamesRoutingrulesRequestPutRoutingRuleDict(TypedDict):
    actions: list[RoutingRuleActionDict]
    conditions: list[RoutingRuleConditionDict]
    priority: int
