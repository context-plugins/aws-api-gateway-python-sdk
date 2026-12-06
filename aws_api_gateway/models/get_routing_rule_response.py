from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .routing_rule_action import RoutingRuleAction, RoutingRuleActionDict
from .routing_rule_condition import RoutingRuleCondition, RoutingRuleConditionDict


class GetRoutingRuleResponse(SdkBaseModel):
    actions: Optional[list[RoutingRuleAction]] = Field(default=UNSET, alias="Actions")
    """The resulting action based on matching a routing rules condition. Only InvokeApi is supported."""

    conditions: Optional[list[RoutingRuleCondition]] = Field(default=UNSET, alias="Conditions")
    """The conditions of the routing rule."""

    priority: Optional[int] = Field(default=UNSET, alias="Priority")
    """The order in which API Gateway evaluates a rule. Priority is evaluated from the lowest value to the highest
    value."""

    routing_rule_arn: Optional[str] = Field(default=UNSET, alias="RoutingRuleArn")
    """The routing rule ARN."""

    routing_rule_id: Optional[str] = Field(default=UNSET, alias="RoutingRuleId")
    """The routing rule ID."""


class GetRoutingRuleResponseDict(TypedDict):
    actions: NotRequired[list[RoutingRuleActionDict]]
    conditions: NotRequired[list[RoutingRuleConditionDict]]
    priority: NotRequired[int]
    routing_rule_arn: NotRequired[str]
    routing_rule_id: NotRequired[str]
