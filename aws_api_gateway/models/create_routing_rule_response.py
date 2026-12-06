from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .routing_rule_action import RoutingRuleAction, RoutingRuleActionDict
from .routing_rule_condition import RoutingRuleCondition, RoutingRuleConditionDict


class CreateRoutingRuleResponse(SdkBaseModel):
    actions: Optional[list[RoutingRuleAction]] = Field(default=UNSET, alias="Actions")
    """Represents a routing rule action. The only supported action is invokeApi."""

    conditions: Optional[list[RoutingRuleCondition]] = Field(default=UNSET, alias="Conditions")
    """Represents a condition. Conditions can contain up to two matchHeaders conditions and one matchBasePaths
    conditions. API Gateway evaluates header conditions and base path conditions together. You can only use AND between
    header and base path conditions."""

    priority: Optional[int] = Field(default=UNSET, alias="Priority")
    """Represents the priority of the routing rule."""

    routing_rule_arn: Optional[str] = Field(default=UNSET, alias="RoutingRuleArn")
    """The ARN of the domain name."""

    routing_rule_id: Optional[str] = Field(default=UNSET, alias="RoutingRuleId")
    """The routing rule ID."""


class CreateRoutingRuleResponseDict(TypedDict):
    actions: NotRequired[list[RoutingRuleActionDict]]
    conditions: NotRequired[list[RoutingRuleConditionDict]]
    priority: NotRequired[int]
    routing_rule_arn: NotRequired[str]
    routing_rule_id: NotRequired[str]
