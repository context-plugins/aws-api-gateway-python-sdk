from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .routing_rule_action_invoke_api import RoutingRuleActionInvokeApi, RoutingRuleActionInvokeApiDict


class RoutingRuleAction(SdkBaseModel):
    invoke_api: RoutingRuleActionInvokeApi = Field(alias="InvokeApi")


class RoutingRuleActionDict(TypedDict):
    invoke_api: RoutingRuleActionInvokeApiDict
